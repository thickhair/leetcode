#
# @lc app=leetcode.cn id=3 lang=python3
#
# [3] 无重复字符的最长子串
#

# @lc code=start
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        tmp =[]
        res = 0
        for i in s:
            if i in tmp:
                tmp.clear()
            tmp.append(i)
            res = max(res, len(tmp))
        return res

s = Solution()
print(s.lengthOfLongestSubstring("dvdf"))
                
# @lc code=end

