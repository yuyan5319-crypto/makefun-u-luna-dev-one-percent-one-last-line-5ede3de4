#!/usr/bin/env python3
"""One Percent, One Last Line.

A smartphone clinging to its last 1 percent of battery gets one final
sentence. This program writes that sentence to entry.txt in the output
directory and checks it against the gate before and after writing.
"""

import os
import re
import sys

# The phone has seen things. Years of drops, late-night searches and a
# screenshots folder nobody ever cleans out. It is not fading quietly;
# it is handing in its notice.
LINE = (
    "Before I go, know this: I survived your drops, your 3am searches "
    "and 4,000 screenshots, so this 1 percent is not dying, it is quitting."
)

# A sentence ends with . ! or ? only when whitespace or the end of the
# text follows, so things like "3 a.m." do not count as extra sentences.
SENTENCE_END = re.compile(r"[.!?](?:\s|$)")


def check(text):
    """Raise AssertionError unless text passes the one-line gate."""
    assert text.strip(), "the line must not be blank"
    assert "\n" not in text and "\r" not in text, "the line must be one line"
    assert 1 <= len(text) <= 159, f"length {len(text)} is outside 1..159"
    endings = SENTENCE_END.findall(text)
    assert len(endings) == 1, f"expected one sentence, found {len(endings)}"


def main():
    check(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not match the line we wrote"
    check(written)

    print(f"wrote {len(written)} characters to {path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
