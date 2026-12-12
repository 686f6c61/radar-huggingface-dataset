# mohsenvand/cold-attention-clrs30-variants

## Resumen

`cold-attention-clrs30-variants` es una colección de bloques de atención entrenados ("cold attention") que acompañan al artículo *Attention at Absolute Zero* (arXiv:2611.11937), del autor mohsenvand. No es un modelo de lenguaje generativo, sino un conjunto de modelos de razonamiento algorítmico evaluados sobre el benchmark CLRS-30 de DeepMind. Cada variante corresponde a una tarea algorítmica concreta (ordenación topológica, componentes fuertemente conexas, Dijkstra, Kruskal, LCS, etc.) y a un bloque de cómputo específico (compare_first, census, pair_numbers, dp_program, item_memory).

El propósito del repositorio es alojar las variantes *auxiliares* que el artículo reporta junto a sus resultados principales: controles, entrenamientos alternativos, lecturas alternativas y fallos registrados. Se mantienen separadas del release principal (`cold-attention-clrs30`) para que las tablas de este último contengan únicamente los modelos elegidos por el artículo. Todos los modelos se entrenaron con entradas de como máximo 16 ítems (20 para los emparejadores de cadenas) y se evalúan sobre el split de test oficial (64 ítems; 80 para los emparejadores de cadenas).

La relevancia es fundamentalmente de investigación: estos bloques sirven para estudiar generalización en longitud (*length generalization*) y razonamiento algorítmico con mecanismos de atención, no para despliegue en producción como asistentes conversacionales. El repositorio pesa 0,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloques de atención ("cold attention") sobre CLRS-30; librería JAX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenamiento hasta 16 ítems (20 para emparejadores de cadenas); test 64 ítems (80 para emparejadores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería JAX) |

## Arquitectura y entrenamiento

La arquitectura se basa en bloques de atención denominados "cold attention", entrenados por tarea sobre el benchmark CLRS-30. Cada variante combina una tarea algorítmica con un bloque de cómputo específico: `compare_first` (comparación de posiciones), `census` (recuento de unidades o bucles), `pair_numbers` (emparejamiento de números), `dp_program` (programación dinámica) e `item_memory` (memoria por ítem). La lectura de los resultados se realiza en el primer bucle cuyos bits igualan los del bucle anterior, con un tope de n bucles para n ítems.

El entrenamiento se realizó con entradas de un máximo de 16 ítems (20 para los emparejadores de cadenas) y se evaluó sobre el split de test oficial de 64 ítems (80 para los emparejadores), lo que permite medir generalización en longitud. Algunas variantes usan pools de entrenamiento modificados respecto a la librería estándar: por ejemplo, `scc_multi_entry_pool/` entrena con un pool rico en componentes fuertemente conexas a las que se entra desde varios puntos, y `recurrence_given_learned_tests/` emplea tests aprendidos en lugar de la recurrencia dada. El número de semillas varía entre 1 y 3 según la variante. No se dispone de información sobre el número total de tokens, la composición del dataset ni el uso de RLHF o DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Razonamiento algorítmico sobre tareas de CLRS-30: ordenación topológica, componentes fuertemente conexas, Dijkstra, Bellman-Ford, DAG Shortest Paths, MST-Kruskal, MST-Prim, Floyd-Warshall, BFS, DFS, búsqueda binaria, ordenaciones (bubble, insertion, heapsort, quicksort, quickselect), LCS, Optimal BST, Matrix Chain Order, KMP, Naive String Match, Graham Scan, Jarvis' March, Segments Intersect, Activity Selector, Articulation Points, Bridges, Task Scheduling, Minimum y Find Max. Subarray.
- Generalización en longitud: entrenado con hasta 16 ítems y evaluado con 64 ítems (hasta 20 y 80 respectivamente para emparejadores de cadenas).
- Ejecución de bloques de cómputo especializados por tarea (`compare_first`, `census`, `pair_numbers`, `dp_program`, `item_memory`).
- No soporta tool calling, function calling, agentes, razonamiento multi-step genérico, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.
- No dispone de visión, audio ni generación de texto libre.

## Casos de uso

- Investigación en generalización en longitud: usar las variantes para reproducir los experimentos del artículo sobre cómo los bloques de atención mantienen el rendimiento al pasar de 16 a 64 ítems en tareas como ordenación topológica o Dijkstra.
- Estudio de fallos registrados: analizar `first_registered_seeds/` en Quickselect (16,19 de test) o `item_memory/` en DFS (21,58) y KMP (13,33) para entender qué configuraciones de bloque no generalizan y por qué.
- Ablación de mecanismos de lectura: comparar `recurrence_given/` frente a `recurrence_given_learned_tests/` en Find Max. Subarray (100,00 frente a 45,95) para medir el impacto de sustituir la recurrencia dada por tests aprendidos.
- Evaluación de pools de entrenamiento: usar `scc_multi_entry_pool/` para estudiar cómo un pool rico en componentes multi-entrada eleva el test de SCC de 90,02 a 98,21 frente a `positions_compared_only/`.
- Reproducibilidad de resultados: cargar los checkpoints con JAX y safetensors para verificar las medias de test reportadas por tarea y semilla en el split oficial.
- Desarrollo de nuevos bloques de atención: emplear estas variantes como línea base para proponer mecanismos alternativos de atención sobre CLRS-30 y comparar contra las medias publicadas.
- Docencia e ilustración de razonamiento algorítmico: mostrar en un curso cómo un bloque de atención resuelve tareas concretas (p. ej. `item_memory/` con 100,00 en BFS, Dijkstra o Binary Search) y dónde falla (Floyd-Warshall con 23,89).

## Benchmarks y rendimiento

Resultados de test (media sobre semillas) reportados en la model card para las variantes incluidas:

| Variante | Tarea | Bloque | Semillas | Test (media) |
|---|---|---|---:|---:|
| `positions_compared_only/` | SCC | compare_first | 3 | 90,02 |
| `positions_compared_only/` | Topological Sort | compare_first | 3 | 100,00 |
| `scc_multi_entry_pool/` | SCC | compare_first | 3 | 98,21 |
| `random_positions/` | Task Scheduling | compare_first | 3 | 98,35 |
| `deadline_units/` | Task Scheduling | census | 3 | 99,34 |
| `n_loops/` | DFS | census | 3 | 86,75 |
| `open_start/` | Bellman-Ford | pair_numbers | 1 | 100,00 |
| `open_start/` | DAG Shortest Paths | pair_numbers | 1 | 100,00 |
| `open_start/` | Dijkstra | pair_numbers | 1 | 100,00 |
| `open_start/` | MST-Kruskal | pair_numbers | 1 | 100,00 |
| `recurrence_given/` | Find Max. Subarray | dp_program | 3 | 100,00 |
| `recurrence_given/` | LCS Length | dp_program | 3 | 100,00 |
| `recurrence_given/` | Optimal BST | dp_program | 1 | 100,00 |
| `recurrence_given_learned_tests/` | Find Max. Subarray | dp_program | 1 | 45,95 |
| `recurrence_given_learned_tests/` | LCS Length | dp_program | 1 | 97,85 |
| `recurrence_given_learned_tests/` | Optimal BST | dp_program | 1 | 74,61 |
| `stored_count/` | KMP Matcher | dp_program | 3 | 100,00 |
| `stored_count/` | Naive String Match | dp_program | 3 | 100,00 |
| `product_pair_number/` | Segments Intersect | compare_first | 3 | 44,30 |
| `item_memory/` | Activity Selector | item_memory | 1 | 99,82 |
| `item_memory/` | Articulation Points | item_memory | 1 | 69,62 |
| `item_memory/` | Bellman-Ford | item_memory | 1 | 100,00 |
| `item_memory/` | BFS | item_memory | 1 | 100,00 |
| `item_memory/` | Binary Search | item_memory | 1 | 100,00 |
| `item_memory/` | Bridges | item_memory | 1 | 75,73 |
| `item_memory/` | Bubble Sort | item_memory | 1 | 100,00 |
| `item_memory/` | DAG Shortest Paths | item_memory | 1 | 100,00 |
| `item_memory/` | DFS | item_memory | 1 | 21,58 |
| `item_memory/` | Dijkstra | item_memory | 1 | 100,00 |
| `item_memory/` | Find Max. Subarray | item_memory | 1 | 29,93 |
| `item_memory/` | Floyd-Warshall | item_memory | 1 | 23,89 |
| `item_memory/` | Graham Scan | item_memory | 1 | 77,63 |
| `item_memory/` | Heapsort | item_memory | 1 | 99,51 |
| `item_memory/` | Insertion Sort | item_memory | 1 | 100,00 |
| `item_memory/` | Jarvis' March | item_memory | 1 | 81,43 |
| `item_memory/` | KMP Matcher | item_memory | 1 | 13,33 |
| `item_memory/` | LCS Length | item_memory | 1 | 85,25 |
| `item_memory/` | Matrix Chain Order | item_memory | 1 | 86,78 |
| `item_memory/` | Minimum | item_memory | 1 | 100,00 |
| `item_memory/` | MST-Kruskal | item_memory | 1 | 85,11 |
| `item_memory/` | MST-Prim | item_memory | 1 | 80,13 |
| `item_memory/` | Naive String Match | item_memory | 1 | 18,85 |
| `item_memory/` | Optimal BST | item_memory | 1 | 68,02 |
| `item_memory/` | Quickselect | item_memory | 1 | 100,00 |
| `item_memory/` | Quicksort | item_memory | 1 | 100,00 |
| `item_memory/` | Segments Intersect | item_memory | 1 | 88,65 |
| `item_memory/` | SCC | item_memory | 1 | 36,52 |
| `item_memory/` | Task Scheduling | item_memory | 1 | 97,82 |
| `item_memory/` | Topological Sort | item_memory | 1 | 63,23 |
| `first_registered_seeds/` | Quickselect | compare_first | 2 | 16,19 |

Desglose por semilla de `positions_compared_only/`:

| Tarea | Bloque | Semilla | Test | Val |
|---|---|---:|---:|---:|
| SCC | compare_first | 0 | 88,53 | 100,00 |
| SCC | compare_first | 1 | 91,31 | 100,00 |
| SCC | compare_first | 2 | 90,23 | 100,00 |
| Topological Sort | compare_first | 0 | 100,00 | 100,00 |
| Topological Sort | compare_first | 1 | 100,00 | 100,00 |
| Topological Sort | compare_first | 2 | 100,00 | 100,00 |

Desglose por semilla de `scc_multi_entry_pool/`:

| Tarea | Bloque | Semilla | Test | Val |
|---|---|---:|---:|---:|
| SCC | compare_first | 0 | 98,00 | 100,00 |
| SCC | compare_first | 1 | 97,46 | 100,00 |
| SCC | compare_first | 2 | 99,17 | 100,00 |

No se han publicado en la información disponible resultados comparativos con otros modelos más allá de las variantes internas del propio artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo pesa 0,1 GB, por lo que el conjunto de checkpoints es muy ligero, pero no se especifica el tamaño por variante.
- GPU recomendadas: no disponible. Al estar implementado en JAX, puede ejecutarse en GPU NVIDIA con soporte CUDA o en TPU; no se detallan requisitos mínimos.
- Cabe en GPU de consumo: previsiblemente sí dada la naturaleza de los bloques de atención y el tamaño del repositorio, pero no se confirma en la información disponible.
- Opciones de despliegue: JAX con safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cold-attention-clrs30-variants` | Bloques de atención por tarea (CLRS-30) | no disponible | hasta 16 ítems en entrenamiento; 64 en test | Apache-2.0 | Hugging Face |
| `cold-attention-clrs30` (release principal del mismo autor) | Bloques de atención por tarea (CLRS-30) | no disponible | no disponible | Apache-2.0 (presumible) | Hugging Face |
| `cold-attention-scc-committee` (mismo autor) | Bloques de atención para SCC | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de razonamiento algorítmico sobre CLRS-30 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas abiertas ni mantiene conversaciones.
- Entrenado con entradas de hasta 16 ítems (20 para emparejadores de cadenas); la generalización a longitudes muy superiores a 64 ítems (80 en emparejadores) no está garantizada.
- Varias variantes presentan fallos registrados con rendimiento muy bajo: Quickselect en `first_registered_seeds/` (16,19), KMP en `item_memory/` (13,33), Naive String Match en `item_memory/` (18,85), DFS en `item_memory/` (21,58) y Floyd-Warshall en `item_memory/` (23,89). No deben usarse como referencia de calidad en esas tareas.
- El pool de entrenamiento de `scc_multi_entry_pool/` no es el de la librería estándar, lo que limita la comparabilidad directa con otras variantes.
- Algunas variantes tienen una sola semilla (`open_start/`, `recurrence_given/` parcialmente, `item_memory/` y `first_registered_seeds/`), por lo que la varianza entre ejecuciones no está caracterizada.
- No se han documentado sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje natural.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero al ser un artefacto de investigación conviene revisar los términos del artículo y del código asociado antes de integrarlo en productos.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mohsenvand/cold-attention-clrs30-variants
- Paper: https://arxiv.org/abs/2611.11937 (arXiv:2611.11937)
- Código: https://github.com/NeoVand/cold-attention
- Paquete `witness_clrs/`: https://github.com/NeoVand/cold-attention/tree/main/witness_clrs
- Release principal (referenciado en la model card): `cold-attention-clrs30`
- Repositorio de comité para SCC (referenciado en la model card): `cold-attention-scc-committee`
