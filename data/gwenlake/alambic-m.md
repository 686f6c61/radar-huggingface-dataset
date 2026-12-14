# gwenlake/alambic-m

## Resumen

Alambic-M es un reranker (cross-encoder) especializado en texto biomédico y clínico, desarrollado por Gwenlake. Con 120 millones de parámetros, su función es puntuar la relevancia de un pasaje respecto a una consulta, lo que lo hace adecuado para la segunda etapa de pipelines de recuperación aumentada por generación (RAG) sobre literatura médica, ensayos clínicos y preguntas de dominio sanitario.

El modelo se obtiene por destilación listwise de las puntuaciones de Qwen3-Reranker-4B (el profesor), y es uno de los tres modelos de la familia Alambic (S, M y L). Su relevancia actual radica en que supera en los benchmarks médicos del autor a rerankers mucho mayores, como Qwen3-Reranker-0.6B (cinco veces más grande) y mxbai-rerank-large-v2 (doce veces más grande), manteniendo un coste computacional que permite su ejecución sin GPU.

Arquitectura ModernBERT de 16 capas con tamaño oculto de 768, inicializada desde BioClinical-ModernBERT-base. Acepta entradas de hasta 8.192 tokens (aunque se entrenó con 1.024) y está disponible únicamente en inglés bajo licencia Apache 2.0. No es un modelo generativo: no produce texto ni ofrece consejo médico, solo devuelve puntuaciones de relevancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder (16 capas, hidden size 768, early exit de un encoder de 22 capas) |
| Parametros totales | 119.515.393 (~120M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con 1.024 tokens; acepta hasta 8.192 |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con cuantizacion via transformers/sentence-transformers, pero no se listan formatos oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Alambic-M es un cross-encoder basado en ModernBERT: recibe el par consulta-pasaje de forma conjunta y emite una puntuación de relevancia. Consta de 16 capas con tamaño oculto de 768 y se inicializa desde el checkpoint BioClinical-ModernBERT-base de Thomas Sounack, lo que le aporta un sesgo de dominio clínico desde el arranque. No requiere instrucciones ni prefijos especiales en la entrada.

El entrenamiento consistió en destilación listwise de las puntuaciones de Qwen3-Reranker-4B sobre aproximadamente 257.000 listas de candidatos. La composición incluye preguntas biomédicas, consultas sintéticas sobre resúmenes de PubMed y ensayos clínicos generadas por un modelo generador de pesos abiertos, y consultas largas que exigen razonamiento; en estas últimas se combina un segundo profesor más potente, Nemotron-3.5-Rerank-8B. Los datos de entrenamiento se filtraron contra todos los conjuntos de test antes del entrenamiento para evitar contaminación.

## Capacidades

- Ranking de relevancia consulta-pasaje en dominio biomédico y clínico (cross-encoder).
- Recuperación sobre literatura médica (PubMed, resúmenes), ensayos clínicos y tareas de question answering médico.
- Manejo de consultas largas y con requisitos de razonamiento (hasta 8.192 tokens de entrada).
- Sin necesidad de instrucciones ni prefijos: entrada directa query + passage.
- Ejecución en CPU: no requiere GPU para inferencia.
- Integración con sentence-transformers (CrossEncoder) y con transformers (AutoModelForSequenceClassification).
- Compatible con text-embeddings-inference (tag del Hub) y endpoints.
- Capacidades multilingües: no (solo inglés).
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- RAG sobre literatura biomédica: reordenar los 100 candidatos recuperados por BM25 o un retriever denso antes de pasarlos a un LLM generador, mejorando la precisión del contexto en dominios como NFCorpus o SciFact.
- Búsqueda en ensayos clínicos: puntuar candidatos de TREC Clinical Trials 2021/2022 para localizar estudios relevantes a una consulta de inclusión/exclusión de pacientes.
- Question answering médico: filtrar pasajes de referencia en sistemas de respuesta a preguntas clínicas, reduciendo el ruido que llega al modelo generativo.
- Búsqueda semántica en repositorios de PubMed: reordenar resultados de búsqueda sobre millones de resúmenes usando el modelo como segunda etapa, con la ventaja de que cabe en CPU.
- Sistemas de soporte documental en entornos sanitarios: ordenar guías clínicas y protocolos internos por relevancia a una consulta, sin GPU dedicada.
- Filtrado de candidatos en pipelines de vigilancia científica: priorizar artículos relevantes en flujos de revisión de literatura, con throughput de 24,9 pares/segundo en CPU de 8 hilos.
- Despliegue en entornos con recursos limitados: al ejecutarse sin GPU, permite integrar reranking de calidad en servicios edge o servidores modestos.

## Benchmarks y rendimiento

nDCG@10 tras reordenar los 100 mejores candidatos de la primera etapa. HAKARI es la puntuación del leaderboard (0-100).

| Modelo | Parámetros | bio-en | Clinical trials | HAKARI medical | MTEB medical |
|---|---|---|---|---|---|
| Alambic-S | 68M | 0.322 | 0.400 | 39.3 | 0.361 |
| **Alambic-M** | 120M | **0.352** | **0.403** | **43.6** | **0.390** |
| Alambic-L | 310M | 0.360 | 0.414 | 44.6 | 0.399 |
| ettin-reranker-150m | 150M | 0.294 | 0.376 | 37.0 | 0.344 |
| MedCPT-Cross-Encoder | 110M | 0.279 | 0.354 | 33.4 | 0.297 |
| jina-reranker-v2-base | 278M | 0.293 | 0.355 | 37.8 | 0.340 |
| Qwen3-Reranker-0.6B | 0.6B | 0.345 | 0.376 | 41.5 | 0.383 |
| Qwen3-Reranker-4B (profesor) | 4B | 0.384 | 0.407 | 48.2 | 0.429 |

Fuera del dominio biomédico, el modelo queda ligeramente por debajo de un reranker general del mismo tamaño:

| Benchmark | Alambic-M | ettin-reranker-150m |
|---|---|---|
| NanoBEIR (13 datasets) | 0.700 | 0.715 |
| MTEB(eng, v2), 10 tareas de retrieval | 0.550 | 0.575 |

Velocidad (pares por segundo, entradas de hasta 512 tokens):

| Hardware | Alambic-M |
|---|---|
| Una GPU H100, bf16 | 3.047 |
| CPU, 8 hilos (Intel Xeon Platinum 8468), fp32 | 24,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (120M parámetros) y unos 0,25 GB en bf16/fp16; el tamaño del repo es de 0,5 GB.
- GPU recomendadas: H100 para máximo throughput (3.047 pares/s en bf16); cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: sentence-transformers (CrossEncoder), transformers, text-embeddings-inference (tag del Hub) y endpoints compatibles.
- Latencia y throughput: 24,9 pares/s en CPU de 8 hilos (fp32, entradas de 512 tokens). En CPU conviene ordenar los candidatos por longitud antes de agrupar en lotes: las puntuaciones son idénticas y el reranking de 100 candidatos resulta entre 2,4 y 2,9 veces más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | bio-en | HAKARI medical | Licencia | Dominio |
|---|---|---|---|---|---|---|
| Alambic-M | 120M | 8.192 | 0.352 | 43.6 | Apache 2.0 | Biomédico |
| ettin-reranker-150m | 150M | no disponible | 0.294 | 37.0 | no disponible | General |
| MedCPT-Cross-Encoder | 110M | no disponible | 0.279 | 33.4 | no disponible | Biomédico |
| Qwen3-Reranker-0.6B | 0.6B | no disponible | 0.345 | 41.5 | no disponible | General |

Alambic-M supera a todos los rerankers de tamaño comparable y a Qwen3-Reranker-0.6B en los benchmarks médicos del autor, aunque queda por debajo del profesor de 4B, especialmente en consultas que exigen razonamiento multi-paso. En dominio general es ligeramente inferior a ettin-reranker-150m.

## Limitaciones y advertencias

- Solo inglés: no soporta consultas ni pasajes en otros idiomas.
- Especializado en dominio biomédico: en retrieval general rinde por debajo de rerankers generales del mismo tamaño (NanoBEIR 0.700 frente a 0.715).
- Las consultas de entrenamiento son sintéticas, lo que puede introducir un sesgo de distribución respecto a consultas reales de usuarios.
- La brecha restante frente a rerankers grandes se concentra en consultas que requieren razonamiento multi-paso.
- No es un modelo generativo: no produce respuestas, no da consejo médico y no es una herramienta de soporte a la decisión clínica.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las puntuaciones de relevancia pueden ser poco fiables fuera del dominio o con consultas ambiguas.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que su validación por la comunidad es todavía escasa.

## Enlaces

- Hugging Face: https://huggingface.co/gwenlake/alambic-m
- Modelo base: https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base
- Alambic-S: https://huggingface.co/gwenlake/alambic-s
- Alambic-L: https://huggingface.co/gwenlake/alambic-l
- Repositorio de sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Paper de ModernBERT: no disponible en la información proporcionada
- Blog o demo oficial: no disponible en la información proporcionada
