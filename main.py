#!/usr/bin/env python3
"""Write the Midnight Pantry Rescue recipe card to the output directory.

The card lives in entry.txt next to this file. It is copied verbatim, with
LF line endings written as bytes so every run produces identical output on
any platform.
"""

import os
import pathlib

SOURCE = pathlib.Path(__file__).with_name("entry.txt")
CARD = SOURCE.read_text(encoding="utf-8").replace("\r\n", "\n")

# The gate accepts UTF-8 text of 1 to 1000 characters that is not only
# whitespace; the brief asks for 600 to 950. Fail here, not in the sandbox.
assert CARD.strip(), "card is empty"
assert 600 <= len(CARD) <= 950, f"card is {len(CARD)} chars, want 600-950"


def main():
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(CARD.encode("utf-8"))
    print(f"wrote {target} ({len(CARD)} chars)")


if __name__ == "__main__":
    main()
