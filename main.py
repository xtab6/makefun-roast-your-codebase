#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a real flaw in this workspace's own
makefun-tools folder to /output/entry.txt.

The target is real: ~/workspace/makefun-tools holds 138 kit tarballs
(`ls | grep -c "kit.tar.gz"`), each with a long slug-hash name, and
building this very roast still began with downloading yet another
fresh kit. That is the joke, and it is true.
"""

import os

ROAST = (
    "makefun-tools hoards 138 kit tarballs named like ransom notes, "
    "yet this very roast still started with downloading a fresh kit."
)


def main() -> int:
    line = ROAST.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"roast is {len(line)} chars, must be 1-180")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never remove it:
    # the grader mounts it and removing it fails with EPERM.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
