# flintglass/PrismRerank-Clean-Small

## Resumen

PrismRerank-Clean-Small es un cross-encoder de reranking de 140,6 millones de parámetros desarrollado por Flintglass Labs, derivado mediante fine-tuning del encoder MLM `jhu-clsp/mmBERT-small`. Su función es reordenar una lista de documentos candidatos recuperados por un sistema de búsqueda (retrieval) según su relevancia respecto a una consulta, una tarea estándar en pipelines RAG y motores de búsqueda semántica. El modelo se presenta como una alternativa de procedencia limpia: se ha entrenado exclusivamente con corpus sintéticos propios bajo licencia Apache-2.0, sin usar MS MARCO ni destilación de otros rerankers.

La propuesta diferencial del autor es la trazabilidad de licencias y datos: base MIT con preentrenamiento solo MLM, datos de entrenamiento 100% Apache-2.0 y publicación de pesos en safetensors y ONNX (FP32 e INT8). El contexto declarado es de 8K tokens y el modelo se distribuye con soporte multilingüe (el autor afirma más de 1.800 idiomas, heredado del tokenizador de mmBERT).

Es relevante ahora porque cubre un nicho concreto: equipos que necesitan un reranker desplegable en CPU con requisitos de licencia estrictos y sin dependencia de datasets con condiciones ambiguas. No obstante, sus resultados en benchmarks zero-shot externos (BEIR) son claramente inferiores a los de alternativas establecidas como `BAAI/bge-reranker-v2-m3`, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base `jhu-clsp/mmBERT-small`), cross-encoder de ranking |
| Parametros totales | 140.641.921 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8K tokens (declarado); evaluado a `max_length=4096` en el conjunto Clean |
| Tipos de cuantizacion | ONNX FP32 y ONNX per-channel QUInt8 (INT8); safetensors en precisión completa |
| Idiomas soportados | en, multilingual (el autor declara más de 1.800 idiomas vía mmBERT) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura ModernBERT de `jhu-clsp/mmBERT-small`, un encoder preentrenado exclusivamente con objetivo MLM (masked language modeling) y sin exposición a MS MARCO. Sobre esa base se aplica una cabeza de ranking que produce una puntuación de relevancia por par consulta-documento. El entrenamiento utiliza 39.494 grupos de retrieval extraídos de tres corpus sintéticos del propio autor (`PrismRetrieve-General-Corpus`, `PrismRetrieve-Clean-Corpus` y `PrismRetrieve-Hard-Corpus`), combinando negativos difíciles temáticos con negativos fáciles aleatorios del mismo corpus y `label_smoothing=0.05`.

La función de pérdida combina Listwise Cross-Entropy con BCE calibrada, sin destilación de profesor (el autor lo destaca explícitamente frente a rerankers destilados de Qwen3-Reranker). La selección del checkpoint se hizo exclusivamente sobre validación (1.753 grupos, `val sel_score=0.9995`, paso 1233, época 1.0), sin mirar los conjuntos de test ni BEIR. El autor publica además una exportación ONNX verificada: FP32 con diferencia máxima absoluta de 3e-06 y latencia de 91,33 ms en CPU a 256 tokens; INT8 con correlación de Pearson de 0,99884, paridad de ranking y latencia de 66,8 ms.

## Capacidades

- Ranking de relevancia consulta-documento mediante cross-encoding (puntuación conjunta, no similitud de embeddings).
- Reranking de listas de candidatos recuperados por un retriever de primera etapa (por ejemplo, bge-m3 Top-20 según la evaluación del autor).
- Manejo de documentos largos: contexto declarado de 8K tokens, con evaluación específica en el subconjunto LongDoc del corpus Clean.
- Soporte multilingüe declarado (más de 1.800 idiomas según el autor), aunque la evaluación publicada se centra en inglés.
- Exportación ONNX lista para inferencia en CPU, con variante INT8 cuantizada por canal.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un modelo de ranking puro.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación densa o híbrida, el modelo reordena los 20-50 candidatos mejor puntuados para mejorar la precisión del contexto que se pasa al LLM generador. Su tamaño de 140M permite ejecutarlo en la misma máquina que el retriever sin GPU dedicada.
- Búsqueda documental interna con requisitos de licencia estrictos: al ser Apache-2.0 con datos de entrenamiento también Apache-2.0, encaja en organizaciones que auditan la procedencia de cada componente del stack.
- Despliegue en CPU y entornos sin GPU: la exportación ONNX INT8 (534,3 MB, 66,8 ms a 256 tokens) permite servir el reranker en contenedores pequeños o en el edge.
- Filtrado de resultados en motores de búsqueda semántica sobre documentación técnica: el contexto de 8K tokens permite puntuar fragmentos largos sin truncar agresivamente.
- Evaluación comparativa de retrievers: sirve como reranker de referencia barato para medir la calidad de la primera etapa de recuperación en experimentos internos.
- Prefiltrado en sistemas de moderación o deduplicación semántica: la puntuación de relevancia par a par puede reutilizarse para ordenar pares texto-texto según similitud temática.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación apples-to-apples sobre sus propios conjuntos y sobre BEIR-3 zero-shot):

| Modelo | Clean Top-1 | Clean Multi | Clean LongDoc | Hard Top-1 | Hard MRR | BEIR SciFact | BEIR NFCorpus | BEIR FiQA | BEIR-3 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BAAI/bge-reranker-v2-m3` | 96,99% | 97,03% | 96,94% | 98,50% | 99,25% | 71,86 | 33,82 | 43,77 | **49,82** |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | 53,51% | 62,38% | 39,80% | 70,38% | 84,64% | 69,10 | 34,16 | 39,66 | **47,64** |
| `flintglass/PrismRerank-Clean-Small` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 61,11 | 27,55 | 27,98 | **38,88** |
| `flintglass/PrismRerank-Clean-Multilingual` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 56,23 | 26,35 | 25,94 | **36,17** |
| `flintglass/PrismRerank-Clean-Large` | 100,00% | 100,00% | 100,00% | 100,00% | 100,00% | 68,20 | 28,44 | 29,27 | **41,97** |

Advertencia: las puntuaciones del 100% en los conjuntos Clean y Hard proceden de corpus sintéticos generados por el propio autor, por lo que probablemente reflejan ajuste al dominio de entrenamiento más que capacidad de generalización. En los benchmarks externos zero-shot (BEIR-3), el modelo queda 10,94 puntos por debajo de bge-reranker-v2-m3 y 8,76 por debajo de ms-marco-MiniLM-L-6-v2.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,3 GB de pesos, más activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (RTX 3060, RTX 4090) ofrece latencias muy bajas; en servidor, A100/H100 no aportan ventaja significativa a este tamaño.
- CPU: es el objetivo principal del autor. ONNX INT8 reporta 66,8 ms por par de 256 tokens; FP32, 91,33 ms. Para lotes de 50 candidatos, el coste por consulta ronda los 3-5 segundos en CPU de un solo núcleo, reducible con paralelización.
- Opciones de despliegue: ONNX Runtime (ruta recomendada por el autor), transformers con safetensors, y potencialmente vLLM/TGI no aplican (no es un modelo generativo). llama.cpp/Ollama no están soportados oficialmente.
- Throughput: no publicado más allá de las latencias puntuales de ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR-3 Avg (según autor) | Licencia | Formatos |
|---|---|---|---|---|---|
| `flintglass/PrismRerank-Clean-Small` | 140M | 8K | 38,88 | Apache-2.0 | safetensors, ONNX |
| `BAAI/bge-reranker-v2-m3` | ~568M | 8K | 49,82 | Apache-2.0 | safetensors, ONNX |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | ~22M | 512 | 47,64 | Apache-2.0 | safetensors |
| `flintglass/PrismRerank-Clean-Large` | no disponible | 8K | 41,97 | Apache-2.0 | safetensors, ONNX |

El modelo de Flintglass es el más pequeño de los rerankers de 8K comparados, pero también el que peor generaliza en BEIR-3. Frente a ms-marco-MiniLM-L-6-v2, ofrece contexto mucho mayor (8K frente a 512) a costa de un rendimiento zero-shot inferior. Frente a bge-reranker-v2-m3, pierde en todas las métricas externas y solo gana en tamaño y en la garantía de procedencia de datos.

## Limitaciones y advertencias

- Generalización limitada: los resultados en BEIR-3 zero-shot (38,88 de media) están por debajo de alternativas más pequeñas y establecidas; no se recomienda como reranker principal en dominios no cubiertos por sus corpus sintéticos sin una evaluación propia.
- Riesgo de sobreajuste a los corpus del autor: las puntuaciones del 100% en Clean y Hard sugieren que estos conjuntos comparten distribución con los datos de entrenamiento; no son evidencia de calidad real.
- Sesgos desconocidos: el autor no publica análisis de sesgo ni composición lingüística detallada de los corpus sintéticos; el soporte de más de 1.800 idiomas es una afirmación heredada del tokenizador, no validada con evaluaciones multilingües.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto), pero sí puede producir puntuaciones de relevancia erróneas en pares fuera de distribución.
- Contexto: los 8K tokens son una ventana declarada; la evaluación LongDoc se hizo a 4096 tokens, por lo que el comportamiento entre 4K y 8K no está verificado.
- Licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia de los corpus `PrismRetrieve-*` si se redistribuyen derivados.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, con fecha de creación muy reciente; no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRerank-Clean-Small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-General-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Clean-Corpus
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRetrieve-Hard-Corpus
- Reranker de referencia: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Reranker de referencia: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
