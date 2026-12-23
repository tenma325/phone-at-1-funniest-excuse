"""One percent of battery, spent entirely on a grand farewell.

The joke treats a dying phone like a stage actor who refuses to
leave quietly. Instead of rationing that final sliver of charge
for something sensible, the phone announces it saved the power
for a theatrical goodbye, then blames the owner for burning
through it with forty seven screenshots of the lock screen.
Every milliamp, the phone insists, was worth the drama.

This little program keeps that single line exactly as written
and delivers it to the output file the bounty requests, so the
excuse arrives intact, punctuation, em dash and all.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "I saved my last 1% for a dramatic exit — your 47 screenshots "
    "of the lock screen were worth every milliamp, goodbye forever."
)


def battery_mood(percent: int) -> str:
    """Describe how a phone feels at a given charge level."""
    if percent <= 1:
        return "ready for a dramatic exit"
    if percent <= 20:
        return "nervous but still polite"
    return "calm and fully operational"


def count_screenshots(line: str) -> int:
    """Pull the screenshot count out of the excuse for the report."""
    for token in line.replace("—", " ").split():
        if token.isdigit():
            return int(token)
    return 0


def farewell_is_final(line: str) -> bool:
    """Check the goodbye really does close the show for good."""
    return line.rstrip(".").endswith("goodbye forever")


def render_entry() -> str:
    """Return the excuse as one single line, ready to write."""
    return " ".join(ENTRY.split())


def main() -> None:
    line = render_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(line)} characters)")
    print(f"battery mood at 1%: {battery_mood(1)}")
    print(f"screenshots blamed: {count_screenshots(line)}")
    print(f"farewell is final: {farewell_is_final(line)}")


if __name__ == "__main__":
    main()
