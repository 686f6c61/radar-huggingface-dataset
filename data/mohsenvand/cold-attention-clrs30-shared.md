# mohsenvand/cold-attention-clrs30-shared

## Resumen

Cold attention es una arquitectura de atención diseñada para razonamiento algorítmico sobre grafos y estructuras discretas, desarrollada por el autor mohsenvand (NeoVand). Este repositorio concreto, `cold-attention-clrs30-shared`, contiene un único bloque de cold attention de 146.424 parámetros compartido por las 30 tareas del benchmark CLRS-30 de DeepMind, con encoders de entrada y cabezas de lectura específicos por tarea (entre 6.016 y 46.688 parámetros cada una). El modelo se entrenó simultáneamente en las 30 tareas con entradas de como máximo 16 ítems y se evalúa con 64 ítems, lo que lo convierte en un caso de estudio de generalización en longitud.

La propuesta central es que un solo bloque reutilizable puede ejecutar todos los algoritmos del benchmark sin un modelo por tarea, algo que la línea base FloydNet no consigue (requiere un modelo independiente por algoritmo). El bloque alcanza una precisión media del 96,87 % en el split de test oficial, frente al 96,64 % de FloydNet, y una variante con recetas de entrenamiento ajustadas (`shared-units-dfs/`) sube al 97,20 %.

Es relevante ahora porque demuestra que la atención con temperatura cero y cómputo exacto sobre "testigos" (witnesses) puede sustituir a arquitecturas especializadas por tarea en razonamiento algorítmico, con un número de parámetros tres órdenes de magnitud menor que un modelo de lenguaje convencional. El modelo está implementado en JAX, se distribuye en safetensors y tiene licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cold attention (bloque de atención con temperatura cero y agregación exacta sobre testigos); no es un transformer estándar |
| Parámetros totales | 146.424 (bloque compartido) + 6.016 a 46.688 por tarea (encoder y read-outs) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | entradas de hasta 16 ítems en entrenamiento; lectura con 64 ítems (80 en los string matchers) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo algorítmico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería JAX) |

## Arquitectura y entrenamiento

El bloque de cold attention opera sobre pares ordenados de ítems (u, v), cada uno representado por un vector de 128 números. En cada iteración, el bloque formula dos preguntas binarias aprendidas sobre cada ítem intermedio k: una relativa al par (u, k) y otra al par (k, v). Un ítem que responde afirmativamente a ambas se considera un testigo de (u, v). A temperatura cero, la suma sobre testigos conserva dos cantidades exactas: el mejor testigo y el número total de testigos. La mitad de los canales cuenta testigos de forma exacta y propaga únicamente la comparación entre dos recuentos (mayor, menor o igual); la otra mitad retiene el mejor testigo. Esta formulación evita aproximaciones por softmax y permite un cómputo determinista sobre estructuras discretas.

El entrenamiento se realizó de forma conjunta en las 30 tareas de CLRS-30, con un máximo de 16 ítems por entrada, y la evaluación se hace con 64 ítems (80 en los emparejamientos de cadenas), lo que mide generalización en longitud. El repositorio incluye tres variantes: el bloque general (`shared/`), el bloque con plazos en unidades de n y búsqueda en profundidad leída tras n iteraciones (`shared-units-dfs/`), y el bloque con un bloque "cold" adicional (`shared-warm-plus-cold/` y `shared-warm-plus-cold-final/`). La variante `shared-units-dfs/` incorpora dos correcciones: los plazos de task scheduling divididos por n y el entrenamiento de DFS con 8 a 32 iteraciones, leído después tras n iteraciones. También existe una versión con parámetros promediados por pesos (`shared-units-dfs/weight_averaged/`) que alcanza 97,57 % de media.

## Capacidades

- Ejecución de 30 algoritmos clásicos de CLRS-30: BFS, Bellman-Ford, Dijkstra, Floyd-Warshall, MST-Prim, MST-Kruskal, topological sort, DFS, SCC, articulation points, bridges, insertion sort, bubble sort, heapsort, quicksort, minimum, quickselect, binary search, find maximum subarray, matrix chain order, optimal BST, LCS length, activity selector, task scheduling, naive string match, KMP matcher, segments intersect, Graham scan y Jarvis' march.
- Razonamiento algorítmico sobre grafos, arrays y cadenas con representación explícita de pares de ítems.
- Generalización en longitud: entrenado con hasta 16 ítems y evaluado con 64 (80 en string matchers).
- Multi-tarea con un único bloque compartido: no requiere un modelo independiente por algoritmo.
- Sin soporte de tool calling, function calling ni agentes multi-paso (no es un modelo de lenguaje).
- Sin capacidades multilingües ni de generación de texto libre.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en razonamiento algorítmico: sirve como línea base reproducible para estudiar generalización en longitud en CLRS-30, con un bloque de 146.424 parámetros y resultados por tarea publicados.
- Sustitución de modelos por tarea en entornos con restricciones de memoria: al compartir un solo bloque entre 30 algoritmos, el coste de almacenamiento se reduce a los encoders y read-outs específicos (6.016 a 46.688 parámetros por tarea).
- Enseñanza de arquitecturas de atención alternativas: el mecanismo de testigos y la temperatura cero son un ejemplo didáctico de atención exacta sobre estructuras discretas, con código en JAX disponible.
- Prototipado de planificadores sobre grafos: el modelo resuelve BFS, Dijkstra, Bellman-Ford y Floyd-Warshall con precisión superior al 99 % en varios casos, útil para validar pipelines de planificación antes de escalar a modelos mayores.
- Verificación de implementaciones de algoritmos: las precisiones por tarea (por ejemplo, 100 % en BFS, articulation points y bridges) permiten usar el modelo como oráculo de referencia en tests de bibliotecas de grafos.
- Estudio de recetas de entrenamiento multi-tarea: las variantes `shared-units-dfs/` y `shared-warm-plus-cold/` permiten analizar el efecto de plazos normalizados y lecturas dependientes de n sobre el rendimiento agregado.
- Benchmarking de hardware para JAX: al ser un modelo pequeño en safetensors, es adecuado para medir latencia de inferencia en JAX en distintas GPUs sin cuellos de botella de memoria.

## Benchmarks y rendimiento

Precisión (%) en el split de test oficial de CLRS-30 (64 ítems; 80 en los string matchers), leída tras 8 iteraciones (DFS en `shared-units-dfs/` tras n iteraciones), con el scorer de la librería.

| Modelo | seed 0 | seed 1 | seed 2 | media | tareas ≥ FloydNet |
|---|---:|---:|---:|---:|---:|
| FloydNet (un modelo por tarea) | — | — | — | 96,64 | — |
| Bloque compartido (`shared/`) | 96,96 | 96,71 | 96,93 | 96,87 | 17 de 30 |
| `shared-units-dfs/` (lectura registrada) | 97,34 | 97,26 | 97,01 | 97,20 | 16 de 30 |
| `shared-units-dfs/` (las 30 tras 8 iteraciones) | 97,24 | 96,67 | 96,86 | 96,92 | — |
| `shared-warm-plus-cold/` | 96,76 | 96,41 | 96,48 | 96,55 | 16 de 30 |
| `shared-warm-plus-cold-final/` | 96,58 | 96,38 | 96,25 | 96,40 | 17 de 30 |
| `shared-units-dfs/weight_averaged/` | 97,70 | 97,53 | 97,49 | 97,57 | — |

Resultados por tarea (media de tres semillas) en las tareas con mayor variación:

| Tarea | FloydNet | `shared/` | `shared-units-dfs/` | Cambio |
|---|---:|---:|---:|---:|
| Task Scheduling | 91,05 | 91,85 | 99,07 | +7,22 |
| DFS | 100,00 | 73,03 | 79,62 | +6,59 |
| DAG Shortest Paths | 100,00 | 98,94 | 96,84 | -2,10 |
| LCS Length | 95,70 | 93,42 | 92,43 | -0,99 |
| Quickselect | 80,33 | 99,87 | 99,82 | -0,05 |
| Binary Search | 94,47 | 99,24 | 98,80 | -0,44 |
| BFS | 100,00 | 100,00 | 100,00 | +0,00 |
| Articulation Points | 100,00 | 100,00 | 100,00 | +0,00 |
| Bridges | 100,00 | 100,00 | 100,00 | +0,00 |

En un split nuevo generado con el mismo procedimiento, la lectura registrada de `shared-units-dfs/` obtiene 97,06 frente a 96,65 de `shared/` tras 8 iteraciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el bloque compartido ocupa 146.424 parámetros y el repositorio completo pesa 0,1 GB en safetensors.
- GPU recomendadas: cualquier GPU compatible con JAX; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU de gama media es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con soporte CUDA o ROCm para JAX; también es viable en CPU.
- Opciones de despliegue: JAX (librería nativa del modelo); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media CLRS-30 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cold attention `shared/` | 146.424 (bloque) + encoders por tarea | 16 ítems en entrenamiento, 64 en test | 96,87 % | Apache 2.0 | Hugging Face y GitHub |
| FloydNet | no disponible | no disponible | 96,64 % | no disponible | línea base del paper |
| `shared-units-dfs/` | 146.424 (bloque) + encoders por tarea | 16 ítems en entrenamiento, 64 en test | 97,20 % | Apache 2.0 | Hugging Face y GitHub |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La generalización en longitud está acotada al régimen evaluado (16 ítems en entrenamiento, 64 en test); no hay datos sobre entradas mucho mayores.
- DFS es la tarea con peor rendimiento: 73,03 % en `shared/` y 79,62 % en `shared-units-dfs/`, con gran dispersión entre semillas (76,42, 91,02 y 71,44).
- Varias tareas quedan por debajo de FloydNet: DAG Shortest Paths (-2,10), LCS Length (-0,99), Activity Selector (-0,54), Binary Search (-0,44) y Optimal BST (-0,36) en la variante `shared-units-dfs/`.
- El modelo se entrenó con un máximo de 16 ítems; el rendimiento en longitudes intermedias no documentadas puede degradarse.
- No se han publicado datos sobre sesgos, alucinación o robustez frente a entradas fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para investigación en razonamiento algorítmico, no para producción en tareas generales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mohsenvand/cold-attention-clrs30-shared
- Paper: https://arxiv.org/abs/2611.11937
- Código: https://github.com/NeoVand/cold-attention
