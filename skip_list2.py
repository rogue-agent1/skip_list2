#!/usr/bin/env python3
"""Skip List — probabilistic balanced search with O(log n) operations."""
import random

class SkipNode:
    def __init__(self, key=None, val=None, level=0):
        self.key, self.val = key, val
        self.forward = [None] * (level + 1)

class SkipList:
    MAX_LEVEL = 16; P = 0.5
    def __init__(self):
        self.header = SkipNode(level=self.MAX_LEVEL)
        self.level = 0; self.size = 0
    def _random_level(self):
        lvl = 0
        while random.random() < self.P and lvl < self.MAX_LEVEL: lvl += 1
        return lvl
    def insert(self, key, val=None):
        update = [None] * (self.MAX_LEVEL + 1); current = self.header
        for i in range(self.level, -1, -1):
            while current.forward[i] and current.forward[i].key < key: current = current.forward[i]
            update[i] = current
        current = current.forward[0]
        if current and current.key == key: current.val = val; return
        lvl = self._random_level()
        if lvl > self.level:
            for i in range(self.level + 1, lvl + 1): update[i] = self.header
            self.level = lvl
        node = SkipNode(key, val, lvl)
        for i in range(lvl + 1):
            node.forward[i] = update[i].forward[i]; update[i].forward[i] = node
        self.size += 1
    def search(self, key):
        current = self.header
        for i in range(self.level, -1, -1):
            while current.forward[i] and current.forward[i].key < key: current = current.forward[i]
        current = current.forward[0]
        return current.val if current and current.key == key else None
    def delete(self, key):
        update = [None] * (self.MAX_LEVEL + 1); current = self.header
        for i in range(self.level, -1, -1):
            while current.forward[i] and current.forward[i].key < key: current = current.forward[i]
            update[i] = current
        current = current.forward[0]
        if not current or current.key != key: return False
        for i in range(self.level + 1):
            if update[i].forward[i] != current: break
            update[i].forward[i] = current.forward[i]
        while self.level > 0 and not self.header.forward[self.level]: self.level -= 1
        self.size -= 1; return True
    def range_query(self, lo, hi):
        current = self.header
        for i in range(self.level, -1, -1):
            while current.forward[i] and current.forward[i].key < lo: current = current.forward[i]
        current = current.forward[0]; result = []
        while current and current.key <= hi: result.append((current.key, current.val)); current = current.forward[0]
        return result

if __name__ == "__main__":
    random.seed(42); sl = SkipList()
    for i in [3,6,7,9,12,19,17,26,21,25]: sl.insert(i, f"v{i}")
    print(f"Search 19: {sl.search(19)}")
    print(f"Range [7,21]: {sl.range_query(7, 21)}")
    sl.delete(12); print(f"After delete 12, search: {sl.search(12)}")
    print(f"Size: {sl.size}")
