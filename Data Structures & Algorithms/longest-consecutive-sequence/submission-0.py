class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        numset = set(nums)
        longest = 0

        for num in numset:
            # Only start counting if 'num' is the beginning of a sequence
            if (num - 1) not in numset:
                current = num
                streak = 1

                # Keep stepping up by 1 as long as the next number exists in the set
                while (current + 1) in numset:
                    current += 1
                    streak += 1

                longest = max(longest, streak)

        return longest
        