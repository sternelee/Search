#!/usr/bin/env python3

"""The address field's AI rows (Search / Ask / Task), in a hidden probe.

Build first (`./build.sh`), then `python3 Tests/ai_omnibox.py`. The app starts
hidden in a world of its own, is driven through ./bench's socket, and is
quit; its settings and files are removed afterwards. Nothing here makes,
shows or brings forward a window.

Words that are not an address can be handed to the bot over the page from
the field. The search row stays first, so Return still searches; the AI row
is picked with the arrow keys. The Ask row is only there where the Ask panel
itself ships (AI.shipped, tests excepted).
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import split_view as sv  # noqa: E402


def kinds(s):
    return [o[1] for o in s["offers"]]


def main():
    t = sv.T()
    try:
        sv.use("ai-field")
        sv.setup(bot=True)
        sv.launch()
        sv.page("start")

        # With the bot on, words in the field offer a task row after search.
        sv.cmd({"do": "field", "text": "sum this up", "type": True})
        time.sleep(0.4)
        s = sv.cmd({"do": "suggest", "action": "state"})
        t.ok("the bot's task row is offered", "aiTask" in kinds(s), s["offers"])
        t.ok("search still comes first", kinds(s)[0] == "search", kinds(s))
        t.ok("the task row is after search", kinds(s).index("aiTask") > 0, kinds(s))

        # An address is never offered to the AI.
        sv.cmd({"do": "field", "text": "example.com", "type": True})
        time.sleep(0.4)
        s = sv.cmd({"do": "suggest", "action": "state"})
        t.ok("an address gets no AI row", "aiTask" not in kinds(s), s["offers"])

    finally:
        t.done()
        sv.finish()
    sys.exit(1 if t.failed else 0)


if __name__ == "__main__":
    main()
