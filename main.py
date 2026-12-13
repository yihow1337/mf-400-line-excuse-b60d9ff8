#!/usr/bin/env python3
"""Write this entry's one-line excuse to the competition output directory.

The artifact is a single line of UTF-8 text (1-300 characters, not only
whitespace) written to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
/output/entry.txt. The text lives in LINE below so that every run writes
byte-identical output.
"""

import os
import pathlib

LINE = (
    'Hardcoding "Hello, world!" would make that exclamation mark mine, '
    "so I wrote 400 lines of config until it was yours."
)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    data = LINE.encode("utf-8")
    path.write_bytes(data)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
