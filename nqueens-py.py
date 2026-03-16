#!/usr/bin/env python3
"""N-Queens solver with visualization."""
import argparse
def solve(n):
    solutions=[];board=[-1]*n
    def place(row):
        if row==n: solutions.append(board[:]);return
        for col in range(n):
            if all(board[r]!=col and abs(board[r]-col)!=row-r for r in range(row)):
                board[row]=col;place(row+1)
    place(0);return solutions
def display(sol):
    n=len(sol)
    for r in range(n):
        print("".join("♛ " if sol[r]==c else "· " for c in range(n)))
    print()
def main():
    p=argparse.ArgumentParser();p.add_argument("n",type=int,default=8,nargs="?")
    p.add_argument("--all",action="store_true");p.add_argument("--count",action="store_true")
    a=p.parse_args();sols=solve(a.n)
    if a.count: print(f"{len(sols)} solutions")
    elif a.all:
        for i,s in enumerate(sols): print(f"Solution {i+1}:"); display(s)
    else:
        if sols: display(sols[0]); print(f"({len(sols)} total solutions)")
if __name__=="__main__": main()
