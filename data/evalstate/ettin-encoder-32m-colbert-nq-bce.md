# evalstate/ettin-encoder-32m-colbert-nq-bce

## Resumen

Ettin-encoder-32m-colbert-nq-bce es un modelo de recuperación de información multi-vector basado en el encoder Ettin de 32 millones de parámetros de JHU CLSP, adaptado con una cabeza y entrenamiento de tipo ColBERT (late interaction). Lo publica el usuario evalstate como un fine-tune generado a partir de `jhu-clsp/ettin-encoder-32m`, pensado para búsqueda semántica eficiente en escenarios donde el coste computacional y la huella de memoria son críticos.

El modelo resuelve el problema de la recuperación densa a nivel de token: en lugar de producir un único vector por documento, genera una matriz de embeddings por token y calcula la similitud mediante MaxSim, lo que permite un ranking más fino sin renunciar a un encoder minúsculo. Se ha entrenado sobre el dataset Natural Questions con negativos duros y una función de pérdida BCE sigmoidea multi-vector, según declara el autor.

Su relevancia actual radica en la combinación de tamaño (31,9 millones de parámetros, repo de 0,3 GB) con licencia MIT y compatibilidad con la librería sentence-transformers y con text-embeddings-inference, lo que lo hace desplegable en entornos con recursos muy limitados y en pipelines de búsqueda a gran escala. Es un modelo solo para inglés y de extracción de features, no generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin) con cabeza multi-vector ColBERT (late interaction) |
| Parametros totales | 31.883.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no declarada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-32m`, un encoder de la familia Ettin basada en ModernBERT de apenas 32 millones de parámetros. Sobre esa base se aplica un esquema ColBERT de interacción tardía: cada token de la consulta y del documento se proyecta a un embedding y la puntuación se obtiene mediante MaxSim (suma sobre tokens de consulta del máximo de similitud coseno con los tokens del documento). Esto produce representaciones multi-vector en lugar de un único vector denso.

El entrenamiento se realizó sobre Natural Questions con negativos duros, empleando la pérdida `MultiVectorSigmoidBCELoss` (BCE sigmoidea multi-vector) y un dataset de 96.658 ejemplos según los metadatos del repo. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de destilación o ajuste adicional. El modelo se generó con el framework de entrenamiento de sentence-transformers (`generated_from_trainer`).

## Capacidades

- Extracción de features y representaciones multi-vector para recuperación de información (pipeline `feature-extraction`).
- Ranking por late interaction (MaxSim) sobre pares consulta-documento.
- Búsqueda semántica en inglés con negativos duros entrenados sobre NQ.
- Compatible con la API de sentence-transformers para codificar consultas y documentos.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face (`endpoints_compatible`).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo thinking.
- Multilingüismo: limitado a inglés.

## Casos de uso

- Búsqueda semántica de bajo coste: indexar corpus en inglés con un encoder de 32M y recuperar pasajes mediante MaxSim; el reducido tamaño permite indexar millones de documentos con poca memoria.
- Reranking ligero en pipelines RAG: usar el modelo como segunda etapa de ranking sobre los candidatos de un retriever BM25 o denso, aprovechando la granularidad token a token.
- Búsqueda en dispositivos con recursos limitados: al ocupar 0,3 GB en safetensors, puede desplegarse en CPU o GPUs de gama baja para aplicaciones de búsqueda locales.
- Question answering sobre bases documentales: entrenado sobre Natural Questions, es adecuado para localizar el pasaje que responde a una pregunta en inglés.
- Filtrado previo en sistemas de recomendación de contenido textual: puntuar pares consulta-documento con late interaction para ordenar resultados.
- Evaluación y prototipado de arquitecturas ColBERT: al ser un modelo pequeño y con licencia MIT, sirve como banco de pruebas para experimentos de recuperación multi-vector.
- Servicio de embeddings en producción con text-embeddings-inference: integración directa en un endpoint compatible con la infraestructura de Hugging Face.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Dataset | Metrica | Valor |
|---|---|---|
| NanoMSMARCO | Accuracy@1 | 0,38 |
| NanoMSMARCO | Accuracy@3 | 0,64 |
| NanoMSMARCO | Accuracy@5 | 0,78 |
| NanoMSMARCO | Accuracy@10 | 0,84 |
| NanoMSMARCO | Precision@1 | 0,38 |
| NanoMSMARCO | Precision@3 | 0,2133 |
| NanoMSMARCO | Precision@5 | 0,1560 |
| NanoMSMARCO | Precision@10 | 0,0840 |
| NanoMSMARCO | Recall@1 | 0,38 |
| NanoMSMARCO | Recall@3 | 0,64 |
| NanoMSMARCO | Recall@5 | 0,78 |
| NanoMSMARCO | Recall@10 | 0,84 |
| NanoMSMARCO | NDCG@10 | 0,6145 |
| NanoMSMARCO | MRR@10 | 0,5417 |
| NanoMSMARCO | MAP@100 | 0,5511 |
| NanoNQ | Accuracy@1 | 0,48 |
| NanoNQ | Accuracy@3 | 0,66 |
| NanoNQ | Accuracy@5 | 0,72 |
| NanoNQ | Accuracy@10 | 0,76 |
| NanoNQ | Precision@1 | 0,48 |
| NanoNQ | Precision@3 | 0,22 |
| NanoNQ | Precision@5 | 0,1520 |
| NanoNQ | Precision@10 | 0,08 |
| NanoNQ | Recall@1 | 0,45 |
| NanoNQ | Recall@3 | 0,61 |
| NanoNQ | Recall@5 | 0,68 |
| NanoNQ | Recall@10 | 0,72 |
| NanoNQ | NDCG@10 | 0,5965 |
| NanoNQ | MRR@10 | 0,5757 |
| NanoNQ | MAP@100 | 0,5553 |

No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un modelo de recuperación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (31,9M de parámetros); el consumo real depende del tamaño de lote y de la longitud de las secuencias al generar representaciones multi-vector.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. También es viable en CPU.
- Cabe en cualquier GPU consumer, incluso en tarjetas integradas o en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints de Hugging Face; también puede exportarse a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evalstate/ettin-encoder-32m-colbert-nq-bce | 31,9 M | no disponible | ColBERT multi-vector | MIT | Hugging Face |
| jhu-clsp/ettin-encoder-32m (base) | 32 M | no disponible | Encoder denso | MIT | Hugging Face |
| ColBERTv2 (checkpoints oficiales) | ~110 M (BERT base) | 512 tokens | ColBERT multi-vector | BSD-3 / MIT segun checkpoint | Hugging Face y repos oficiales |

No se dispone en la información proporcionada de resultados comparativos directos entre estos modelos en los mismos benchmarks.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- Es un modelo de recuperación, no generativo: no responde preguntas ni genera texto por sí mismo.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- Entrenado sobre Natural Questions con negativos duros, por lo que puede generalizar peor en dominios muy distintos (código, textos legales, conversaciones).
- El tamaño reducido (32M) implica menor capacidad de representación que encoders de cientos de millones de parámetros; el rendimiento en tareas complejas será inferior.
- La longitud de contexto no está declarada; conviene validar el comportamiento con secuencias largas antes de usarlo en producción.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `jhu-clsp/ettin-encoder-32m` y de los datos de entrenamiento.
- Riesgo de sesgos heredados de los datos de entrenamiento (Natural Questions), no documentados por el autor.
- Sin garantías de mantenimiento: el repo tiene 45 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evalstate/ettin-encoder-32m-colbert-nq-bce
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Paper de ColBERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
