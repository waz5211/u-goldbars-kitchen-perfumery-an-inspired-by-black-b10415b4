#!/usr/bin/env python3
"""Write an original DIY perfume recipe inspired by Black Opium's notes."""

import os
from pathlib import Path

ENTRY = """Midnight Roast Bloom — inspired by Black Opium, not its formula

Pear and pink pepper sparkle over jasmine; coffee melts into vanilla, patchouli and cedar — a midnight café, flowers on the table.

Make 30.00g (0.01g scale):
Perfumer's alcohol 24.00g
Vanilla absolute, 10% in alcohol 2.00g
Jasmine absolute, 10% 0.90g
Cedarwood (Virginia) oil 0.80g
Coffee CO2 extract 0.60g
Orange blossom absolute, 10% 0.60g
Pear accord / ester blend 0.45g
Patchouli oil 0.45g
Pink pepper oil 0.20g

Method:
1. In amber glass, weigh patchouli, cedar, vanilla, coffee; swirl.
2. Add jasmine, orange blossom, pear, pink pepper; rest 10 min.
3. Add alcohol in thirds, swirling each time; cap, shake 30 seconds.
4. Macerate dark/cool 21-28 days: shake daily week 1, then weekly. Chill 24h, paper-filter if hazy, rest 7 days, bottle.

Wear 1-2 sprays. Patch test: dab inner elbow, wait 24h; stop if red/itchy. Avoid eyes/broken skin; keep from flame/children; dilute if sensitive."""


def output_dir() -> Path:
    """Resolve where entry.txt is written.

    Precedence: an explicit OUTPUT_DIR environment variable wins (used by
    graders and local tests); otherwise fall back to /output when it exists
    and is writable (the container convention); otherwise ./output so a
    plain local run never needs root or a pre-created directory.
    """
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured)
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output
    return Path("./output")


def main() -> None:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
