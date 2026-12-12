# mohsenvand/cold-attention-clrs30

## Resumen

Cold attention es una capa de atención diseñada para razonamiento algorítmico exacto, presentada en el artículo "Attention at absolute zero" (arXiv:2611.11937). A diferencia de la atención estándar, que promedia evidencias mediante softmax, cold attention suma evidencias sobre sus testigos y lee la suma a una temperatura; cuando la temperatura tiende a cero, la suma conserva dos cantidades exactas: la puntuación del mejor testigo y el número de testigos que la alcanzan. El resto de la red recibe únicamente comparaciones entre esas cantidades, lo que permite un razonamiento discreto y generalización en longitud.

Este repositorio recoge los modelos entrenados de cold attention sobre las 30 tareas del benchmark CLRS-30 de DeepMind. Cada modelo es un bloque pequeño de aproximadamente 150.000 parámetros, entrenado por separado en cada algoritmo, con entradas de como máximo 16 elementos y evaluado a 64. En total contiene 152 modelos (30 tareas, cinco variantes de bloque, tres semillas cada una, cinco para compare-first quickselect). Es relevante porque demuestra que una arquitectura de atención pura, sin recurrencia explícita ni memoria externa, puede igualar o superar a FloydNet en tareas algorítmicas clásicas manteniendo generalización de longitud.

Los pesos están en formato safetensors sobre JAX, con licencia Apache 2.0. No es un modelo de lenguaje: es un conjunto de modelos de investigación para estudiar atención, generalización y razonamiento algorítmico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque de atención con testigos (cold attention), bucles iterativos y lectura por regla fija |
| Parámetros totales | ~150.000 por bloque (una configuración) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada de hasta 16 elementos en entrenamiento; evaluado a 64 elementos |
| Tipos de cuantización | no disponible (pesos en safetensors/JAX, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería JAX) |

## Arquitectura y entrenamiento

Cada par ordenado de elementos (u, v) porta un vector de 128 números. En cada iteración, el bloque formula dos preguntas aprendidas de sí/no a cada elemento intermedio k: un test sobre el par (u, k) y otro sobre el par (k, v). Un elemento que supera ambos es un testigo de (u, v). La mitad de los 128 canales cuentan sus testigos de forma exacta y transmiten solo comparaciones entre dos recuentos ("más", "igual"); la otra mitad conservan el mejor testigo. El bloque se itera y su respuesta se lee mediante una regla fija.

Existen cinco variantes de bloque. En el ajuste general, los números de entrada entran a través del embedding aprendido (bloques `census` y `census_bilinear`, este último con tests bilineales de rango 2 y 320.000 pasos de entrenamiento). En el ajuste cold, los números permanecen en registros exactos y solo entran al estado aprendido sus comparaciones (bloques `cold`, `compare_first` y `pair_numbers`). El bloque `cold` no recibe números de entrada; `compare_first` recibe solo comparaciones y se detiene cuando sus bits dejan de cambiar (como máximo n iteraciones); `pair_numbers` añade un número por par construido (suma de mejor camino o cuello de botella) y se detiene cuando bits y números se estabilizan (como máximo 4n iteraciones). El entrenamiento se realizó de forma independiente por tarea con tres semillas (cinco en quickselect).

## Capacidades

- Resolución exacta de 30 algoritmos clásicos del benchmark CLRS-30: búsqueda en anchura y profundidad, Bellman-Ford, Dijkstra, Floyd-Warshall, Prim, Kruskal, ordenaciones (inserción, burbuja, heapsort, quicksort), búsqueda binaria, quickselect, subarray máximo, ordenación de cadenas de matrices, BST óptimo, LCS, selección de actividades, planificación de tareas, emparejamiento de cadenas (naive y KMP), intersección de segmentos, Graham scan y Jarvis march, entre otros.
- Generalización en longitud: entrenado con hasta 16 elementos, evaluado con 64.
- Razonamiento discreto y exacto en las variantes cold, con comparaciones en lugar de promedios.
- No soporta tool calling, function calling, agentes ni capacidades multilingües (no es un modelo generativo de lenguaje).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en razonamiento algorítmico: usar los modelos como referencia reproducible para estudiar cómo una capa de atención puede resolver tareas discretas sin recurrencia, comparando variantes general y cold sobre el mismo conjunto de tareas.
- Estudio de generalización en longitud: entrenar o evaluar con entradas de hasta 16 elementos y medir el comportamiento a 64, útil para analizar qué mecanismos preservan la exactitud al crecer la entrada.
- Diseño de capas de atención: el bloque `census` (una sola configuración para las 30 tareas, media de 97,04) sirve como componente de referencia para experimentos con atención que sustituya softmax por recuentos de testigos.
- Benchmarking de arquitecturas: comparar nuevas propuestas contra la tabla publicada de FloydNet y cold attention en las 30 tareas de CLRS-30, con métricas por tarea y semilla.
- Reproducción de resultados: el repositorio companion incluye REPRODUCE.md con el procedimiento de verificación de cada modelo, lo que permite replicar cifras en un entorno JAX.
- Demostración interactiva: la página demo del repositorio companion ejecuta estos modelos en el navegador, útil para docencia o divulgación sobre atención y algoritmos.
- Análisis de simetrías por tarea: la selección del mejor bloque por tarea (best.json) permite estudiar qué variante encaja con la estructura del problema (por ejemplo, `compare_first` en ordenaciones y búsquedas, `pair_numbers` en caminos mínimos).

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el mejor bloque por tarea con FloydNet. La media sobre las 30 tareas es 98,47 para la selección por tarea (optimista) frente a 96,64 de FloydNet; el bloque `census` por sí solo, con una única configuración para las 30 tareas, promedia 97,04 (semillas 97,14, 97,07, 96,91).

| Tarea | FloydNet | Mejor bloque | Media test (semillas) |
|---|---:|---|---:|
| BFS | 100,00 | `census` | 100,00 (3) |
| Bellman-Ford | 100,00 | `pair_numbers` | 100,00 (3) |
| Dijkstra | 97,67 | `pair_numbers` | 100,00 (3) |
| DAG Shortest Paths | 100,00 | `pair_numbers` | 100,00 (3) |
| Floyd-Warshall | 96,20 | `pair_numbers` | 100,00 (3) |
| MST-Prim | 99,67 | `pair_numbers` | 99,98 (3) |
| Topological Sort | 100,00 | `cold` | 100,00 (3) |
| DFS | 100,00 | `compare_first` | 100,00 (3) |
| SCC | 90,07 | `census` | 90,61 (3) |
| Articulation Points | 100,00 | `census` | 100,00 (3) |
| Bridges | 100,00 | `census` | 100,00 (3) |
| MST-Kruskal | 99,63 | `pair_numbers` | 100,00 (3) |
| Insertion Sort | 100,00 | `compare_first` | 100,00 (3) |
| Bubble Sort | 100,00 | `compare_first` | 100,00 (3) |
| Heapsort | 100,00 | `compare_first` | 100,00 (3) |
| Quicksort | 100,00 | `compare_first` | 100,00 (3) |
| Minimum | 100,00 | `compare_first` | 100,00 (3) |
| Quickselect | 80,33 | `compare_first` | 100,00 (5) |
| Binary Search | 94,47 | `compare_first` | 100,00 (3) |
| Find Max. Subarray | 86,20 | `census` | 87,86 (3) |
| Matrix Chain Order | 91,50 | `census` | 99,80 (3) |
| Optimal BST | 82,87 | `census` | 82,71 (3) |
| LCS Length | 95,70 | `census` | 95,66 (3) |
| Activity Selector | 95,30 | `compare_first` | 99,94 (3) |
| Task Scheduling | 91,05 | `compare_first` | 99,86 (3) |
| Naive String Match | 100,00 | `census` | 99,07 (3) |
| KMP Matcher | 99,43 | `census` | 99,15 (3) |
| Segments Intersect | 99,90 | `census_bilinear` | 99,79 (3) |
| Graham Scan | 99,63 | `census` | 99,80 (3) |
| Jarvis' March | 99,50 | `census` | 99,92 (3) |

Comparación por bloque: el bloque `census` supera a FloydNet en 10 tareas, empata en 7 y queda por debajo en 13. Algunos casos llamativos: DFS con `census` cae a 72,97 frente a 100,00 de FloydNet, mientras que `compare_first` alcanza 100,00; en Optimal BST, `census` (82,71) queda ligeramente por debajo de FloydNet (82,87). En general, la selección por tarea oculta una varianza considerable entre bloques.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB por bloque en precisión completa (≈150.000 parámetros), con el repositorio completo de 0,2 GB en disco.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada sirve para inferencia.
- Cabe holgadamente en GPU de consumo, incluida gama baja.
- Opciones de despliegue: JAX (librería nativa del modelo); no hay versiones publicadas para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje. La demo del repositorio companion permite ejecución en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media CLRS-30 (64 elementos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cold attention (mejor bloque por tarea) | ~150.000 | 16 entrenamiento / 64 evaluación | 98,47 | Apache 2.0 | Hugging Face + GitHub |
| Cold attention (`census`, una configuración) | ~150.000 | 16 / 64 | 97,04 | Apache 2.0 | Hugging Face + GitHub |
| FloydNet | no disponible | no disponible | 96,64 | no disponible | referencia del paper |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes.
- Entrenado por tarea de forma independiente: no existe un modelo único que resuelva las 30 tareas; la media de 98,47 es una selección optimista por tarea.
- Generalización limitada al régimen probado: entrenamiento con hasta 16 elementos y evaluación a 64; no hay datos sobre entradas mayores.
- Rendimiento desigual entre bloques: por ejemplo, DFS con `census` cae a 72,97, y Optimal BST no supera a FloydNet en ninguna variante.
- Sin cuantizaciones publicadas ni integración con frameworks de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).
- Idiomas no aplicables; no hay evaluación multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es de investigación algorítmica, no de producción conversacional.
- No se han documentado sesgos ni riesgos de alucinación en el sentido de modelos generativos; el riesgo principal es interpretar mal el alcance del benchmark (tareas sintéticas de CLRS-30) como capacidad general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsenvand/cold-attention-clrs30
- Paper: https://arxiv.org/abs/2611.11937
- Repositorio companion (código, entrenamiento y demo): https://github.com/NeoVand/cold-attention
- Guía de reproducción: https://github.com/NeoVand/cold-attention/blob/main/REPRODUCE.md
