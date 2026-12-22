# dleemiller/AbsoluteZero-v2-xl

## Resumen

AbsoluteZero-v2-xl es un cross-encoder de la familia ModernBERT, afinado por el autor independiente dleemiller a partir del modelo base jhu-clsp/ettin-encoder-1b. Con 1.031 millones de parámetros y una ventana de contexto no especificada en la información disponible, está diseñado como un "modelo universal zero-shot" para tareas de clasificación y puntuación de pares de textos: inferencia de lenguaje natural (NLI), reranking, similitud semántica, clasificación zero-shot, evaluación automática (LLM-judge) y moderación de contenido.

Su relevancia radica en que unifica en un solo checkpoint tareas que habitualmente requieren modelos separados (un cross-encoder para reranking, otro para NLI, otro para reward modeling), lo que simplifica despliegues en pipelines de RAG, evaluación de respuestas generadas y filtrado de contenido. El entrenamiento se realizó sobre más de 1.500 millones de tokens de datos curados de NLI, STS, reranking, QA y preferencias.

La ficha se basa únicamente en los metadatos del Hub y la model card; muchos detalles de arquitectura, cuantización y despliegue no están publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) como cross-encoder |
| Parámetros totales | 1.031.269.123 (~1,03 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería sentence-transformers) |
| Modelo base | jhu-clsp/ettin-encoder-1b |
| Tamaño del repositorio | 8,3 GB |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

AbsoluteZero-v2-xl es un cross-encoder basado en ModernBERT, derivado por fine-tuning de jhu-clsp/ettin-encoder-1b (un encoder de 1 B de parámetros). Al ser un cross-encoder, procesa pares de textos (consulta-documento, premisa-hipótesis, respuesta-respuesta) de forma conjunta en una sola pasada, lo que permite modelar interacciones token a token entre ambos textos a cambio de un coste de inferencia mayor que el de un bi-encoder.

Según la model card, el modelo se entrenó sobre más de 1.500 millones de tokens de datos curados que cubren NLI, similitud semántica (STS), reranking, question answering y datos de preferencia para LLM-judge. Se menciona conocimiento por destilación (knowledge-distillation) entre las etiquetas del modelo. Los pesos liberados incluyen la temperatura de calibración de OpenNLI (T = 1,13), de modo que con `apply_softmax=True` las probabilidades devueltas están calibradas. No se detalla la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Inferencia de lenguaje natural (NLI): clasificación de pares premisa-hipótesis en entailment, neutral y contradiction.
- Reranking de documentos para pipelines de recuperación (interfaz `rank()`).
- Similitud semántica entre textos (interfaz `similarity()`), con salida calibrada.
- Clasificación zero-shot mediante NLI.
- Evaluación automática de respuestas (LLM-judge) con interfaz `judge()`, orientada a modelos de recompensa y comparación de preferencias.
- Question answering extractivo sobre pares pregunta-contexto (interfaz `ask()`).
- Moderación de contenido y comprobaciones de seguridad (interfaz `moderate()`).
- Grading o puntuación de respuestas generadas (interfaz `grade()`).
- Procesamiento de pares de textos en una sola pasada (cross-encoder), no generación de texto libre.
- Solo inglés; no se declaran capacidades multilingües.

## Casos de uso

- Reranking en pipelines RAG: dado un conjunto de documentos recuperados por un retriever bi-encoder (por ejemplo BM25 o un modelo de embeddings), AbsoluteZero-v2-xl reordena los top-k candidatos con `rank()`. En NanoBEIR obtiene nDCG@10 medio de 0,693, con picos de 0,928 en HotpotQA y 0,917 en FEVER, lo que lo hace adecuado como segunda etapa de recuperación en sistemas de preguntas y respuestas.
- Evaluación automática de respuestas de LLM (LLM-judge): con `judge()` y los pesos calibrados, puede puntuar pares de respuestas generadas en tareas de preferencia, útil para construir datasets de RLHF o para control de calidad en pipelines de generación.
- Detección de contradicciones en bases de conocimiento: la tarea NLI permite comprobar si una afirmación extraída de un documento contradice otra fuente; el Skill Index NLI de 63,7 sobre OpenNLI lo respalda como filtro de consistencia factual.
- Clasificación zero-shot de tickets o documentos: sin entrenamiento adicional, el modelo puede asignar etiquetas definidas como hipótesis NLI, lo que simplifica la categorización de correos, incidencias o reseñas en inglés.
- Moderación de contenido: la interfaz `moderate()` y la puntuación de seguridad de RewardBench 2 (73,6) permiten filtrar respuestas o comentarios antes de publicarlos, como capa previa a un clasificador específico.
- Deduplicación y agrupación semántica de textos: con `similarity()` (Spearman 0,926 en STS-B) se pueden detectar duplicados casi idénticos en corpus de noticias, informes o documentación técnica.
- Búsqueda de respuestas sobre pasajes: con `ask()` se puede localizar la respuesta a una pregunta dentro de un contexto dado, útil en asistentes documentales de dominio cerrado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| OpenNLI Leaderboard v0.3.2 | Skill Index (overall) | 58,7 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: NLI | 63,7 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: Reasoning | 54,2 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: Grounding | 54,7 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: Summarization | 56,4 |
| OpenNLI Leaderboard v0.3.2 | Skill Index: Domain | 64,4 |
| STS Benchmark (test) | Pearson | 0,926 |
| STS Benchmark (test) | Spearman | 0,926 |
| RewardBench 2 (test) | Mean accuracy | 54,2 |
| RewardBench 2 (test) | Factuality | 40,2 |
| RewardBench 2 (test) | Precise IF | 37,5 |
| RewardBench 2 (test) | Math | 52,5 |
| RewardBench 2 (test) | Safety | 73,6 |
| RewardBench 2 (test) | Focus | 93,7 |
| RewardBench 2 (test) | Ties | 27,9 |
| NanoBEIR (test, BM25 top-100) | nDCG@10 (mean) | 0,693 |
| NanoBEIR | nDCG@10: ClimateFEVER | 0,308 |
| NanoBEIR | nDCG@10: DBPedia | 0,728 |
| NanoBEIR | nDCG@10: FEVER | 0,917 |
| NanoBEIR | nDCG@10: FiQA2018 | 0,559 |
| NanoBEIR | nDCG@10: HotpotQA | 0,928 |
| NanoBEIR | nDCG@10: MSMARCO | 0,656 |
| NanoBEIR | nDCG@10: NFCorpus | 0,567 |
| NanoBEIR | nDCG@10: NQ | 0,715 |
| NanoBEIR | nDCG@10: QuoraRetrieval | 0,912 |
| NanoBEIR | nDCG@10: SCIDOCS | 0,518 |
| NanoBEIR | nDCG@10: SciFact | 0,812 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 1,03 B de parámetros en fp16 ocupa aproximadamente 2 GB de pesos; en fp32, unos 4 GB. No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni estimaciones de VRAM por el autor.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3090 o RTX 4090 en fp16, aunque no se ha verificado ni documentado.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 1 B, pero sin datos publicados que lo confirmen.
- Opciones de despliegue: la model card indica compatibilidad con text-embeddings-inference (TEI) y endpoints compatibles del Hub; el uso principal es la librería sentence-transformers. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible. Como referencias de la misma familia de cross-encoders de reranking y NLI en inglés, se pueden citar:

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AbsoluteZero-v2-xl | ~1,03 B | No disponible | Apache 2.0 | Cross-encoder multi-tarea (NLI, reranking, judge, moderación) |
| jhu-clsp/ettin-encoder-1b | ~1 B | No disponible | No disponible | Modelo base del que deriva; encoder ModernBERT generalista |
| Cross-encoders BERT-base (p. ej. ms-marco-MiniLM) | ~110 M | ~512 tokens | Apache 2.0 / MIT según variante | Reranking especializado, menor tamaño y menor coste |

La comparación cuantitativa de rendimiento frente a estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse solo en inglés, el comportamiento fuera de ese idioma no está garantizado.
- Riesgo de alucinación: al ser un cross-encoder de clasificación y puntuación, no genera texto libre, por lo que el riesgo de alucinación se traslada a las puntuaciones: un score alto no garantiza corrección factual (Factuality 40,2 en RewardBench 2 es moderada).
- Limitaciones de contexto o idioma: solo inglés; la longitud máxima de contexto no está publicada, lo que impide planificar entradas largas con seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no obstante, el modelo base jhu-clsp/ettin-encoder-1b debería verificarse por separado.
- Caveats para producción: los benchmarks son autoinformados y no verificados; el modelo tiene muy pocas descargas (3) y ningún like, por lo que la validación comunitaria es mínima. Las interfaces `rank()`, `similarity()`, `judge()`, `ask()`, `grade()` y `moderate()` son propias del autor y requieren revisar su implementación antes de integrarlas. No hay cuantizaciones oficiales publicadas, lo que complica el despliegue en entornos con VRAM limitada.

## Enlaces

- Hugging Face: https://huggingface.co/dleemiller/AbsoluteZero-v2-xl
- OpenNLI Leaderboard (Space): https://huggingface.co/spaces/dleemiller/open-nli-leaderboard
- Dataset RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Dataset STS Benchmark: https://huggingface.co/datasets/sentence-transformers/stsb
- Dataset NanoBEIR-en: https://huggingface.co/datasets/sentence-transformers/NanoBEIR-en
