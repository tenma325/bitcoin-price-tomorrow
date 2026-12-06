"""Bitcoin Price Tomorrow: One Number, One Reason.

Written for the make.fun bounty 'Bitcoin Price Tomorrow: One
Number, One Reason' (u-jackxyz72): a short text holding exactly
two things, one specific Bitcoin price in USD and one sentence
of reasoning, with no range, no band and no second guess.

The call is a single exact figure, stated once. The reasoning
names a concrete mechanism instead of a mood: short positioning
crowded into a thin weekend book, so one strong spot bid forces
buybacks and the squeeze does the lifting.

Because the brief bans several prices, the entry deliberately
contains only one number at all - the call itself - and lets the
mechanism carry the argument without quoting levels.

Short and readable beats long and hedged, so the whole entry is
the number, the mechanism and nothing else - no chart, no essay
and no second figure waiting in the wings as an escape hatch.
"""

from pathlib import Path

ENTRY = (
    "91,250 USD - crowded short positioning into a thin weekend "
    "book means one strong spot bid forces buybacks, and that "
    "squeeze does the lifting."
)


def price_call_holds(line: str) -> bool:
    """Check the entry is one exact price plus one reason sentence.

    Exactly one numeric price may appear, because a second number
    would read as a range or a hedge, and the reasoning has to
    name its mechanism - the short squeeze - out loud.
    """
    import re

    numbers = re.findall(r"\d[\d,]*", line)
    return (
        "\n" not in line
        and len(numbers) == 1
        and "squeeze" in line
        and "buybacks" in line
    )


def reason_beat_count(line: str) -> int:
    """Count the concrete parts of the one-sentence reasoning.

    Crowded shorts, a thin book and forced buybacks are the three
    moving parts of the squeeze argument, so this helper tallies
    them to make sure the reason is a mechanism, not a slogan.
    """
    beats = ("crowded short", "thin weekend", "buybacks")
    return sum(1 for beat in beats if beat in line)


def main() -> None:
    assert reason_beat_count(ENTRY) == 3, "the reason must name its mechanism"
    assert price_call_holds(ENTRY), "the call must stay a single number"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
