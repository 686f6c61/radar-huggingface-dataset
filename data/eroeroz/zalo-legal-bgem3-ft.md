# EroEroz/zalo-legal-bgem3-ft

## Resumen

zalo-legal-bgem3-ft es un modelo de embeddings de frases (sentence-transformers) especializado en recuperación de texto legal en vietnamita. Lo desarrolla el usuario EroEroz como parte de un proyecto capstone (FA26AI48) y se construye mediante fine-tuning del backbone BAAI/bge-m3, un transformer denso de aproximadamente 568 millones de parámetros que produce vectores de 1024 dimensiones. El objetivo es mejorar la recuperación de artículos legales relevantes a partir de consultas en lenguaje natural, una tarea crítica en sistemas de asistencia jurídica y búsqueda documental.

El ajuste se realiza sobre el split de entrenamiento del dataset Zalo AI 2021 Legal Text Retrieval, con un corpus de 61.425 artículos y particiones article-disjoint (2.153 preguntas de entrenamiento, 240 de desarrollo y 788 de test). La innovación principal es el uso de CachedMultipleNegativesRankingLoss con negativos duros generados por BM25 y por el propio modelo base, lo que permite refinar la representación semántica sin prefijos de instrucción y con una longitud máxima de secuencia de 512 tokens.

Es relevante ahora porque demuestra que un fine-tuning ligero y reproducible sobre bge-m3 puede mejorar sustancialmente la recuperación legal en un idioma de recursos medios como el vietnamita. No obstante, el modelo base AITeamVN/Vietnamese_Embedding obtiene mejores resultados en el conjunto de desarrollo, por lo que este modelo debe considerarse un control experimental más que un estado del arte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (encoder) basado en BAAI/bge-m3, solo cabeza densa |
| Parametros totales | ~568 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_seq_length configurado) |
| Tipos de cuantizacion | no disponible (pesos en FP16 en el repo) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte del backbone de BAAI/bge-m3 (revisión 5617a9f61b028005a4858fdac845db406aefb181), un encoder transformer denso de aproximadamente 568 millones de parámetros que genera embeddings de 1024 dimensiones. En este fine-tuning se utiliza únicamente la cabeza densa, sin las cabezas multi-vector ni sparse de bge-m3. El entrenamiento se realiza con la pérdida CachedMultipleNegativesRankingLoss sobre tripletas (pregunta, artículo gold, 4 negativos duros). Los negativos se seleccionan combinando BM25 y los 50 mejores resultados del modelo base, con un margen de 0,95 veces el coseno del gold y excluyendo copias de texto idénticas al gold.

Los datos provienen del dataset Zalo Legal (copia de GreenNode, revisión 12d76d4d), con un corpus de 61.425 artículos y particiones article-disjoint: 2.153 preguntas de entrenamiento, 240 de desarrollo y 788 de test. Se emplea learning rate 2e-5 (grid {1e-5, 2e-5}), batch global 64, warmup del 10%, longitud máxima 512, precisión fp16 y early stopping sobre nDCG@10 en desarrollo (paciencia 1, máximo 5 épocas). Se publican tres semillas (s42, s43, s44) con la época elegida para cada una (s42 época 1; s43 y s44 época 2). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información.
- Búsqueda y ranking de artículos legales en vietnamita a partir de consultas en lenguaje natural.
- Recuperación densa (dense retrieval) sin necesidad de prefijos de instrucción.
- Soporte de similitud coseno entre consultas y documentos de hasta 512 tokens.
- Integración con la librería sentence-transformers y con endpoints compatibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Capacidad multilingüe limitada al vietnamita según la model card.

## Casos de uso

- Búsqueda jurídica interna: indexar el corpus de 61.425 artículos legales y recuperar los más relevantes para una consulta de un abogado, usando similitud coseno sobre embeddings de 1024 dimensiones con ventana de 512 tokens.
- Asistencia a la ciudadanía: construir un motor de preguntas frecuentes legales que devuelva artículos concretos ante consultas en vietnamita, aprovechando el ajuste sobre el dataset Zalo Legal.
- Sistemas RAG (retrieval-augmented generation): usar el modelo como recuperador denso en un pipeline que alimente a un LLM generador con los artículos legales pertinentes, reduciendo alucinaciones al anclar la respuesta en texto normativo.
- Deduplicación y agrupación de documentos legales: calcular embeddings de fragmentos de 512 tokens para detectar artículos o cláusulas duplicadas o semánticamente equivalentes.
- Evaluación comparativa de retrievers: emplear las tres semillas publicadas (s42, s43, s44) como línea base reproducible en experimentos de recuperación legal en vietnamita.
- Clasificación y enrutamiento de consultas: usar la similitud entre una consulta y un conjunto de artículos de referencia para dirigir la consulta al área legal correspondiente.
- Búsqueda semántica en portales gubernamentales: desplegar el modelo en un servicio de búsqueda que devuelva normativa relevante sin depender de coincidencia exacta de palabras clave.

## Benchmarks y rendimiento

Resultados de recuperación densa medidos con nDCG@10 en el split de desarrollo (240 preguntas):

| Modelo | dev nDCG@10 | test nDCG@10 |
|---|---|---|
| zalo-legal-bgem3-ft s42 | 0,7387 | pendiente |
| zalo-legal-bgem3-ft s43 | 0,7379 | pendiente |
| zalo-legal-bgem3-ft s44 | 0,7401 | pendiente |
| BAAI/bge-m3 (base) | 0,6569 | pendiente |
| AITeamVN/Vietnamese_Embedding (base) | 0,7828 | pendiente |

El fine-tuning mejora al modelo base bge-m3 en aproximadamente 8 puntos de nDCG@10 en desarrollo, pero queda por debajo de AITeamVN/Vietnamese_Embedding (0,7828). No se han publicado resultados en el split de test ni benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,2 GB solo para pesos (568 M de parámetros), más overhead de activaciones y tokenizador; en la práctica se recomienda al menos 2-3 GB.
- GPU recomendadas: NVIDIA A100, H100 o L4 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y servicio de baja concurrencia.
- Cabe en GPUs de consumo: sí, en tarjetas con 4 GB o más de VRAM en FP16; también puede ejecutarse en CPU para volúmenes bajos.
- Opciones de despliegue: sentence-transformers (nativo), vLLM con soporte de embeddings, Text Embeddings Inference (TEI), FastAPI con sentence-transformers, y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y del tamaño del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | dev nDCG@10 (Zalo Legal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zalo-legal-bgem3-ft | ~568 M | 512 | 0,7387-0,7401 | MIT | Hugging Face (repo propio) |
| BAAI/bge-m3 (base) | ~568 M | 8192 (nativo) | 0,6569 | MIT | Hugging Face |
| AITeamVN/Vietnamese_Embedding | no disponible | no disponible | 0,7828 | no disponible | Hugging Face |

El modelo comparte backbone con bge-m3, por lo que su ventaja es el ajuste específico al dominio legal vietnamita. Frente a AITeamVN/Vietnamese_Embedding, el modelo ajustado queda por debajo en el conjunto de desarrollo, aunque este último no está especializado exclusivamente en el corpus legal. La comparación en el split de test está pendiente para los tres modelos.

## Limitaciones y advertencias

- El modelo está especializado en vietnamita; su rendimiento en otros idiomas no está validado y probablemente sea deficiente.
- La ventana de contexto efectiva es de 512 tokens, inferior a la longitud nativa de bge-m3 (hasta 8192), lo que limita la recuperación de documentos largos sin fragmentación.
- Solo se utiliza la cabeza densa; no se aprovechan las capacidades multi-vector ni sparse del modelo base.
- Los resultados en el split de test están pendientes, por lo que la generalización no está confirmada.
- El modelo no supera a AITeamVN/Vietnamese_Embedding en desarrollo; debe tratarse como un control experimental, no como estado del arte.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la recuperación puede devolver artículos irrelevantes si la consulta está fuera del dominio legal del corpus.
- Sesgos conocidos: no documentados en la información disponible; el corpus Zalo Legal puede reflejar sesgos de la normativa vietnamita.
- Licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del dataset de entrenamiento (Zalo AI 2021) para usos derivados.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EroEroz/zalo-legal-bgem3-ft
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Modelo de comparación AITeamVN/Vietnamese_Embedding: https://huggingface.co/AITeamVN/Vietnamese_Embedding
- Dataset Zalo AI 2021 Legal Text Retrieval (copia GreenNode): no disponible enlace directo en la información proporcionada
- Repositorio de código y protocolo (rama huy/zalo-rq2-embedding, artifacts/zalo-legal/rq2/): no disponible enlace directo en la información proporcionada
