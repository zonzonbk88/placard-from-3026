#!/usr/bin/env python3
"""Placard from 3026 — make.fun entry.

Writes one single-sentence museum wall card (year 3026) explaining a 2026
household object — the television remote control — to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-280
characters, not only whitespace, and a single sentence.
"""

import os

ENTRY = (
    "By 2026 the average household owned four remote controls, "
    "three of which controlled nothing, "
    "and the fourth a television sold in 2019."
)


def main() -> None:
    entry = ENTRY

    # No leading/trailing whitespace.
    assert entry == entry.strip(), "entry has leading/trailing whitespace"
    # Non-empty and within the 1-280 character gate.
    assert 1 <= len(entry) <= 280, f"entry length {len(entry)} outside 1-280"
    assert entry.strip(), "entry is only whitespace"
    # Single sentence: exactly one sentence-terminating period, at the end.
    assert entry.endswith("."), "entry must end with a period"
    assert entry.count(".") == 1, "entry must contain exactly one period"
    assert "?" not in entry and "!" not in entry, "entry must be one sentence"
    # One line, no hidden extra sentences or padding.
    assert "\n" not in entry, "entry must be a single line"

    # No double spaces left over from joining the sentence parts.
    assert "  " not in entry, "entry contains a double space"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)

    # Read back and verify the written file matches the asserted entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == entry, "written entry differs from asserted entry"
    assert 1 <= len(written) <= 280, "written entry outside 1-280 chars"

    print(f"Wrote /output/entry.txt ({len(entry)} chars)")
    print(entry)


if __name__ == "__main__":
    main()
