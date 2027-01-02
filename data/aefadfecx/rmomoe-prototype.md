# aefadfecx/rmomoe-prototype

## Resumen

RMoMoE (recurrent mixture of mixture-of-experts) es un prototipo de investigación publicado por el usuario aefadfecx en Hugging Face. Propone una alternativa al enrutamiento estándar top-k de las capas MoE: en lugar de que una única compuerta seleccione los expertos por token, cada token recorre un árbol de routers que puede enviarlo hacia abajo a un hijo, lateralmente a un hermano, hacia arriba al padre, invocar un experto o detenerse. La idea central es que el coste de enrutamiento escale con la profundidad del árbol (aproximadamente log N) en vez de con el número de expertos N, y que el árbol pueda crecer durante el entrenamiento dividiendo routers y expertos congestionados y podando los inactivos.

El repositorio contiene código PyTorch para todas las variantes, experimentos pequeños en CPU y un piloto con FineWeb-Edu en una H100. No se han publicado pesos entrenados: se trata de un prototipo de investigación con resultados preliminares de una sola semilla y a pequeña escala. La relevancia actual es metodológica: documenta de forma transparente qué partes del diseño funcionan (el pooling de ramas) y cuáles no (los movimientos laterales y ascendentes, que casi nunca se eligen), lo que resulta útil para investigadores que exploran enrutamiento condicional y computación adaptativa.

Según la model card, en Tiny Shakespeare (carácter, ~2,6M parámetros, 1.500 pasos) el top-2 MoE estándar alcanza una pérdida de validación de 1,572 frente a 1,693 de la mejor variante de árbol, y en FineWeb-Edu (~60M parámetros, 1B tokens) el top-2 llega a 3,792 frente a 3,858 del árbol crecido. Existe una ejecución grande en curso en una H100 que partió de unos 0,47B parámetros y amplió el presupuesto hasta unos 2,0B parámetros totales, con unos 0,3B parámetros activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas MoE de enrutamiento jerárquico en árbol (routers con movimientos down, sideways, up, call y halt); variantes pool, beam, cap, graph, grow y dense |
| Parametros totales | No disponible como peso publicado. La ejecución grande en curso parte de ~0,47B y amplía el presupuesto a ~2,0B (24 capas, anchura 1024, 8 expertos de 512 neuronas por capa al inicio; presupuesto final de 24.832 neuronas por capa) |
| Parametros activos | ~0,3B más embeddings en la ejecución grande (2.560 neuronas de experto por capa y por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No se publican pesos; el repositorio contiene código PyTorch (`library_name: pytorch`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only pequeño (`LM` en `code/rgmoe.py`) con capas de enrutamiento alternativas: `RouterGraphMoE`, `CapRouterMoE`, árboles pooled y beam, además de `TopKMoE` y `DenseFFN` como líneas base. En el árbol, cada router solo ve resúmenes de lo que pueden hacer las ramas inferiores, de modo que el coste de enrutamiento crece con la profundidad (aproximadamente log N) y no con el número de expertos. Durante el entrenamiento el árbol puede crecer: los expertos con mucha carga se ensanchan, los anchos se dividen en dos, los routers congestionados se dividen y los expertos inactivos se podan, manteniendo fijo el cómputo por token. Hay tres implementaciones del árbol creciente: `code/grow_pool.py` (pool de neuronas compartido, usado en las ejecuciones grandes), `code/grow.py` (por experto) y `code/grow_v1.py` (primera versión).

El entrenamiento se realizó sobre Tiny Shakespeare a nivel de carácter y sobre FineWeb-Edu (`HuggingFaceFW/fineweb-edu`). No se mencionan RLHF ni DPO. Los experimentos comparan pérdida por llamada a experto, no tiempo de pared, porque el prototipo itera en Python sobre saltos y expertos; una comparación justa de velocidad requeriría un kernel de despacho fusionado como MegaBlocks. La model card cita los artículos arXiv 1701.06538, 2006.16668, 2101.03961, 2605.08292, 2506.18945, 2605.13247, 2407.04153 y 2604.14419 como referencias del repositorio.

## Capacidades

- Generación de texto a nivel de carácter y de subpalabras (tokenizador GPT-2 mencionado en `code/train.py`) en inglés.
- Enrutamiento condicional con árbol de routers y presupuesto de cómputo por token controlable mediante `--ponder-coef` y `--min-calls`.
- Crecimiento dinámico del árbol durante el entrenamiento (división y poda de expertos y routers).
- Variantes de enrutamiento intercambiables: top-k, pool, beam estilo PEER, cap, graph, grow y dense.
- Pooling de ramas: varias ramas pueden ganar y sus salidas se suman ponderadas por probabilidad de ruta.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según el campo `language` de la model card.

## Casos de uso

- Investigación en enrutamiento MoE: el repositorio permite reproducir y comparar top-1, top-2, árbol pooled, árbol con capacidades y árbol creciente bajo el mismo código y las mismas líneas base.
- Estudio de escalado de routers jerárquicos: los scripts `code/run_all.sh` y `code/run_*.sh` permiten lanzar las rondas de experimentos y medir si el coste de enrutamiento crece con log N en lugar de con N.
- Experimentos de crecimiento de red: `code/grow_pool.py` y los scripts de Slurm (`cluster/grow_1b.sh`) sirven para probar presupuestos de tamaño que cambian durante el entrenamiento sin romper la función aprendida.
- Validación de implementaciones de MoE: `code/test_rgmoe.py`, `code/test_accum.py`, `code/test_prune_grace.py` y `code/test_resize.py` comprueban presupuestos de enrutamiento, equivalencia de gradientes con micro-lotes, retraso de poda y conservación de función al redimensionar el pool.
- Reproducción en CPU de bajo coste: los experimentos de Tiny Shakespeare se ejecutan en unos minutos en 4 núcleos, lo que sirve para docencia y para validar ideas antes de gastar GPU.
- Referencia metodológica para ablation studies: la model card documenta qué componentes (movimientos laterales y ascendentes, bids, reserva, atajos) no superan el nivel de ruido (~0,02 de pérdida), útil para descartar líneas de diseño.

## Benchmarks y rendimiento

Tiny Shakespeare, nivel de carácter, ~2,6M parámetros, 1.500 pasos (pérdida de validación, menor es mejor):

| Variante | Pérdida de validación |
|---|---|
| FFN denso del tamaño de todos los expertos (4x cómputo) | 1,542 |
| Top-2 MoE estándar (8 expertos) | 1,572 |
| FFN denso con el cómputo del top-2 | 1,585 |
| Árbol pooled con router ancho (mejor variante de árbol) | 1,693 |
| Árbol con enrutamiento por capacidades, solo movimientos down | 1,727 |
| Top-1 MoE estándar | 1,755 |
| Primer árbol de routers (straight-through Gumbel, todos los movimientos) | 1,842 |

FineWeb-Edu (~60M parámetros, 1B tokens):

| Variante | Pérdida de validación |
|---|---|
| Top-2 MoE | 3,792 |
| Árbol crecido | 3,858 |
| Árbol crecido (comparación con árbol fijo de tamaño inicial) | 3,902 |
| Árbol crecido (comparación con árbol fijo de tamaño final) | 3,887 |

Otros resultados reportados: en una tarea de búsqueda en dos partes, las cadenas entre ambas mitades alcanzaron el 98% con entrenamiento conjunto frente al 70% tras injerto y fusión; en una tarea de composición f(g(x)) con pares nunca vistos, todos los modelos, incluidos los densos, quedaron cerca del azar (6%). La ejecución grande en H100 completó su primer trabajo de 24 horas en el paso 61.235 (~2B tokens) y continúa encadenando trabajos; su curva de pérdida y la línea base top-2 a la misma escala aún no estaban publicadas.

## Requisitos de hardware

- VRAM estimada: no disponible para pesos publicados (no hay pesos). Para la ejecución grande en curso (~2,0B parámetros totales, ~0,3B activos) no se indica el consumo de memoria; se ejecuta en una H100.
- GPU recomendadas: H100 para el piloto de FineWeb-Edu y la ejecución grande (`cluster/grow_1b.sh`); los experimentos de Tiny Shakespeare se ejecutan en CPU (4 núcleos, unos minutos por ejecución) y aceptan `--device cuda`.
- Cabe en GPU de consumo: no hay datos publicados. El prototipo en CPU demuestra que los experimentos pequeños (~2,6M parámetros) caben en cualquier equipo; para las variantes de 60M no se especifica el hardware.
- Opciones de despliegue: no disponible; el repositorio solo incluye scripts propios de entrenamiento (`code/train.py`) y scripts de Slurm. No hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que el prototipo itera en Python sobre saltos y expertos y recomienda comparar pérdida por llamada a experto en lugar de tiempo de pared; una comparación de velocidad requeriría un kernel fusionado como MegaBlocks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de enrutamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMoMoE (este) | ~2,0B en la ejecución en curso; sin pesos | no disponible | Árbol de routers con movimientos down/sideways/up/call/halt y crecimiento dinámico | Apache 2.0 | Código en Hugging Face; sin pesos |
| Top-2 MoE (línea base del propio repositorio) | ~2,6M (Tiny Shakespeare) y ~60M (FineWeb) | no disponible | Top-2 de 8 expertos | Apache 2.0 (mismo repositorio) | Código en el mismo repositorio |
| PEER (referencia citada, variante beam del repositorio) | no disponible | no disponible | Árbol de expertos muy pequeños | no disponible | Referencia bibliográfica, no incluida |
| Switch Transformer / GShard (referencias arXiv 1701.06538 y 2101.03961) | no disponible en la información proporcionada | no disponible | Top-1 o top-2 MoE clásico | no disponible | Artículos citados |

## Limitaciones y advertencias

- No se han publicado pesos entrenados; el repositorio es únicamente código y resultados de experimentos.
- Todos los resultados son de una sola semilla y a pequeña escala (Tiny Shakespeare y FineWeb-Edu a ~60M parámetros), según la propia model card.
- El enrutamiento en árbol sigue por detrás de un top-2 MoE con el mismo cómputo en todas las variantes probadas en CPU y en FineWeb-Edu.
- Los movimientos ascendentes y laterales casi nunca se eligen durante el entrenamiento; bids, puntuación de reserva y enlaces de atajo cambian la pérdida menos que el nivel de ruido (~0,02).
- Ningún modelo probado compone pares no vistos en la tarea f(g(x)); todos los modelos, incluidos los densos, quedaron cerca del 6% (azar).
- La ejecución grande está en progreso y no había curva de pérdida ni línea base top-2 publicada en la información disponible.
- El prototipo es lento: itera en Python sobre saltos y expertos, por lo que no es adecuado para inferencia en producción sin un kernel fusionado.
- Idioma limitado al inglés y contexto no documentado; riesgo de alucinación no evaluado en la información disponible.
- La licencia Apache 2.0 permite uso comercial del código, pero no hay pesos ni evaluación de calidad en producción.
- Los riesgos de sesgo no se han analizado en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/aefadfecx/rmomoe-prototype
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Referencias arXiv citadas en los tags: arxiv.org/abs/1701.06538, arxiv.org/abs/2006.16668, arxiv.org/abs/2101.03961, arxiv.org/abs/2605.08292, arxiv.org/abs/2506.18945, arxiv.org/abs/2605.13247, arxiv.org/abs/2407.04153, arxiv.org/abs/2604.14419
- Resultados completos del repositorio: `docs/results.md` (dentro del repositorio de Hugging Face)
- Corpus Tiny Shakespeare para los experimentos en CPU: https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt
