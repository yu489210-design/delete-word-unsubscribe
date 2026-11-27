#!/usr/bin/env python3
"""make.fun entry for The Word You'd Delete From the Dictionary.

The program writes exactly one word to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The word is "unsubscribe": erase it and nobody can ever
unsubscribe again -- every newsletter, every promo list,
forever. The joke lands the moment the word is gone.

It is deterministic: the same fixed word, byte for byte, on
every run, with no network and no input. The word is 11
characters, inside the gate of 1 to 77 characters, and holds
no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "unsubscribe"


def main() -> int:
    # Gate, same as the grader's: 1 to 77 characters, not only whitespace.
    # Exactness matters here too: on an exact tie the smaller text
    # places first, so no byte is wasted -- one word, nothing added.
    if not 1 <= len(ENTRY) <= 77 or not ENTRY.strip():
        raise SystemExit("entry is outside the 1-77 character gate")
    if ENTRY != ENTRY.strip() or " " in ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be exactly one word")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
