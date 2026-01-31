#!/usr/bin/env python3
"""
separate_squares.py

Create a list of square values of numbers between a user-specified range (inclusive),
then separate the squared values into odd and even lists.

Usage:
  - Interactive: python separate_squares.py
  - Command-line: python separate_squares.py --start 1 --end 10
"""

from typing import Tuple, List
import argparse
import sys


def squares_in_range(start: int, end: int) -> Tuple[List[int], List[int], List[int]]:
    """
    Return (squares, even_squares, odd_squares) for integers from start to end inclusive.

    If start > end, the function will swap them so the range is still inclusive and ascending.
    """
    if start > end:
        start, end = end, start

    squares = [n * n for n in range(start, end + 1)]
    even_squares = [s for s in squares if s % 2 == 0]
    odd_squares = [s for s in squares if s % 2 != 0]
    return squares, even_squares, odd_squares


def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Generate squares in a range and separate odd/even values.")
    p.add_argument("--start", type=int, help="Start of the integer range (inclusive).")
    p.add_argument("--end", type=int, help="End of the integer range (inclusive).")
    return p.parse_args(argv)


def prompt_for_int(prompt_text: str) -> int:
    while True:
        try:
            return int(input(prompt_text))
        except ValueError:
            print("Please enter a valid integer.")


def main(argv=None):
    args = parse_args(argv)

    if args.start is None or args.end is None:
        print("Enter the integer range (inclusive).")
        start = prompt_for_int("Start: ")
        end = prompt_for_int("End: ")
    else:
        start, end = args.start, args.end

    squares, even_squares, odd_squares = squares_in_range(start, end)

    print(f"\nRange: {start} to {end} (inclusive)")
    print(f"Squares ({len(squares)}): {squares}")
    print(f"Even squares ({len(even_squares)}): {even_squares}")
    print(f"Odd squares ({len(odd_squares)}): {odd_squares}")


if __name__ == "__main__":
    main(sys.argv[1:])