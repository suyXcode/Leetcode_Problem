
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        # Create graph and indegree array
        graph = [[] for _ in range(n + m)]
        inDegrees = [0] * (n + m)

        # Map each group to an imaginary node (group + n)
        for i in range(len(group)):
            if group[i] == -1:
                continue

            graph[group[i] + n].append(i)
            inDegrees[i] += 1

        # Build dependency graph
        for i in range(len(beforeItems)):
            for b in beforeItems[i]:

                u = b if group[b] == -1 else group[b] + n
                v = i if group[i] == -1 else group[i] + n

                if u == v:
                    # Both items belong to the same group
                    graph[b].append(i)
                    inDegrees[i] += 1

                else:
                    # Dependency between different groups
                    graph[u].append(v)
                    inDegrees[v] += 1

        # Topological sorting using DFS
        ans = []

        for i in range(n + m):
            if inDegrees[i] == 0:
                self.dfs(graph, i, inDegrees, n, ans)

        return ans if len(ans) == n else []

    def dfs(self, graph, u, inDegrees, n, ans):

        # Add actual items, not imaginary group nodes
        if u < n:
            ans.append(u)

        # Mark node as visited
        inDegrees[u] = -1

        for v in graph[u]:
            inDegrees[v] -= 1

            if inDegrees[v] == 0:
                self.dfs(graph, v, inDegrees, n, ans)
