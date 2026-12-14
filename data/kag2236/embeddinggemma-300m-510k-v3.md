# kag2236/embeddinggemma-300m-510k-v3

## Resumen

kag2236/embeddinggemma-300m-510k-v3 es un modelo de embeddings de frases (sentence embeddings) obtenido mediante ajuste fino (fine-tuning) supervisado de google/embeddinggemma-300m, el modelo denso de embeddings publicado por Google. Lo desarrolla el usuario kag2236, no Google, y se distribuye a través de Hugging Face con la librería sentence-transformers. Su propósito es la similitud semántica y la extracción de características densas para tareas de recuperación de información, con especialización aparente en documentos regulatorios del ámbito sanitario (fichas técnicas de dispositivos médicos, registros tipo FDA).

El modelo conserva la arquitectura y el tamaño del modelo base: una red transformer de tipo gemma3_text con 302.863.104 parámetros (aproximadamente 300 millones), lo que lo sitúa en la gama ligera de embeddings, apto para inferencia en CPU y en GPUs de consumo. El ajuste fino se realizó sobre un conjunto de datos de 47.836 ejemplos (según los tags del repositorio) empleando funciones de pérdida basadas en contrastive learning: CachedMultipleNegativesRankingLoss y MultipleNegativesRankingLoss.

Es relevante para quien necesite un modelo de recuperación semántica compacto y especializado en dominios técnicos y regulatorios, con resultados declarados notables en recuperación de información (Accuracy@10 de 0,9667 y Recall@10 de 0,8991 sobre un conjunto de evaluación interno). Al derivar de la familia Gemma, hereda las capacidades multilingües del modelo base, aunque el autor no documenta explícitamente los idiomas soportados ni la licencia en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gemma3_text), encoder de embeddings |
| Parametros totales | 302.863.104 (aprox. 300 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (heredados del modelo base google/embeddinggemma-300m) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible |
| Libreria | sentence-transformers |
| Tarea pipeline | sentence-similarity / feature-extraction |
| Tamano del repositorio | 1.3 GB |
| Dataset de entrenamiento | 47.836 ejemplos (dataset_size:47836) |
| Funciones de perdida | CachedMultipleNegativesRankingLoss, MultipleNegativesRankingLoss |
| Modelo base | google/embeddinggemma-300m |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del encoder google/embeddinggemma-300m, que emplea la arquitectura gemma3_text en configuración densa. No se trata de un modelo generativo, sino de un encoder que produce representaciones vectoriales densas de frases y documentos, optimizadas para similitud semántica. El fine-tuning se realizó con la librería sentence-transformers mediante la clase de entrenamiento estándar, con las funciones de pérdida CachedMultipleNegativesRankingLoss y MultipleNegativesRankingLoss, ambas variantes de contrastive learning que aprovechan negativos en el mismo lote para mejorar la discriminación entre pares positivos y negativos.

El conjunto de entrenamiento contiene 47.836 ejemplos, según los metadatos del repositorio. Los ejemplos de la model card (widget de demostración) muestran pares de consulta-documento del ámbito de dispositivos médicos y registros regulatorios estadounidenses (formularios FDA, descripciones de productos sanitarios), lo que sugiere una especialización en recuperación de información sobre documentación técnica y regulatoria. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas adicionales como decodificación especulativa o atención lineal (no aplicables a un encoder de embeddings).

## Capacidades

- Generación de embeddings densos de frases y documentos para similitud semántica y recuperación de información.
- Extracción de características (feature-extraction) para downstream tasks como clasificación, clustering o reranking.
- Recuperación de información (information retrieval) con resultados declarados en el conjunto de evaluación interno del autor.
- Soporte de prefijos de tarea en la entrada (por ejemplo, "task: search result | query: ..." y "title: ... | text: ..."), tal como se observa en los ejemplos de la model card.
- Capacidades multilingües heredadas del modelo base Gemma (no documentadas explícitamente por el autor).
- Compatible con text-embeddings-inference y endpoints de Hugging Face (tag endpoints_compatible).
- Integración directa con sentence-transformers.
- No soporta tool calling, agentes, visión ni audio (es un encoder de embeddings, no un modelo generativo).

## Casos de uso

- Búsqueda semántica en bases de documentación regulatoria sanitaria: indexar fichas técnicas de dispositivos médicos y formularios FDA, y recuperar los documentos más relevantes para una consulta en lenguaje natural, aprovechando la especialización del fine-tuning en este dominio.
- Motor de recuperación para asistentes de atención al cliente en el sector sanitario: dado que el modelo maneja descripciones técnicas de productos, puede alimentar un pipeline RAG que responda preguntas sobre compatibilidades, indicaciones de uso o números de referencia.
- Deduplicación y clustering de documentos regulatorios: generar embeddings de miles de registros y agrupar documentos casi idénticos o detectar duplicados semánticos en corpus de dispositivos médicos.
- Reranking en pipelines de búsqueda híbrida: combinar búsqueda léxica (BM25) con los embeddings del modelo para mejorar la precisión de los primeros resultados en un buscador interno.
- Clasificación de textos técnicos: usar los embeddings como características de entrada para un clasificador ligero que etiquete documentos por categoría de dispositivo o tipo de trámite regulatorio.
- Sistemas de recomendación de documentación: sugerir al usuario fichas técnicas o registros relacionados con el documento que está consultando, mediante similitud coseno entre embeddings.
- Indexación para búsqueda en aplicaciones con recursos limitados: al ser un modelo de 300 M de parámetros, puede desplegarse en CPU o en GPUs de consumo para servir búsquedas semánticas en tiempo real sin infraestructura pesada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,7667 |
| Cosine Accuracy@10 | 0,9667 |
| Cosine Precision@10 | 0,1673 |
| Cosine Recall@10 | 0,8991 |
| Cosine NDCG@10 | 0,8160 |
| Cosine MRR@10 | 0,8364 |
| Cosine MAP@100 | 0,7693 |

Tarea evaluada: information-retrieval. Conjunto de evaluación: "dev monitor" (interno del autor, no un benchmark público estándar). No se han publicado resultados en benchmarks públicos como MMLU, MTEB o BEIR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 300 M de parámetros, en FP32 ocupa aproximadamente 1,2 GB de pesos; en FP16/BF16, unos 0,6 GB. La VRAM total dependerá del tamaño de lote y de la longitud de secuencia, pero con lotes pequeños cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; para alto throughput se recomiendan A100, H100 o L40S; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM; también funciona en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (nativo), text-embeddings-inference (tag endpoints_compatible), Hugging Face Inference Endpoints, y potencialmente ONNX o cuantización a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kag2236/embeddinggemma-300m-510k-v3 | 302,9 M | no disponible | no disponible | Hugging Face | Fine-tune especializado en documentación regulatoria sanitaria; resultados solo en eval interno |
| google/embeddinggemma-300m | 300 M aprox. | no disponible | no disponible en la informacion | Hugging Face | Modelo base; capacidades generales de embeddings, sin especialización documentada |
| BAAI/bge-small-en-v1.5 | 33 M | 512 tokens | MIT | Hugging Face | Modelo de embeddings ligero y muy extendido; solo inglés; menor tamaño |
| intfloat/multilingual-e5-small | 118 M | 512 tokens | MIT | Hugging Face | Multilingüe, ampliamente usado en RAG; menor tamaño que el modelo evaluado |

La comparativa se limita a modelos de la misma categoría (embeddings densos de tamaño pequeño-medio). No se dispone de datos de rendimiento comparables en benchmarks públicos para el modelo evaluado, por lo que la comparación cuantitativa no es posible con la información disponible.

## Limitaciones y advertencias

- La licencia no está documentada en la ficha del modelo; antes de usarlo en producción comercial es imprescindible verificar la licencia del modelo base google/embeddinggemma-300m y la del propio fine-tune.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; además, se evalúan sobre un conjunto interno ("dev monitor"), no sobre benchmarks públicos estándar como MTEB o BEIR, por lo que no son directamente comparables con otros modelos.
- El ajuste fino está aparentemente especializado en documentación regulatoria sanitaria (dispositivos médicos, formularios FDA); su rendimiento en otros dominios puede degradarse respecto al modelo base.
- No se documentan los idiomas soportados; aunque hereda el multilingüismo de Gemma, el fine-tuning podría haber sesgado el modelo hacia el inglés técnico-regulatorio.
- No se documenta la longitud máxima de contexto; los modelos de la familia Gemma suelen tener ventanas limitadas, lo que restringe la indexación de documentos largos sin fragmentación previa.
- Riesgo de alucinación no aplicable en sentido generativo (es un encoder), pero sí riesgo de recuperaciones semánticamente plausibles pero incorrectas; conviene validar con métricas de recuperación en el dominio propio.
- Sesgos heredados del corpus de entrenamiento del modelo base y del dataset de fine-tuning (documentación regulatoria estadounidense), lo que puede infrarepresentar otras jurisdicciones o idiomas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un modelo de autor individual sin comunidad consolidada ni garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kag2236/embeddinggemma-300m-510k-v3
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Paper de Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Multiple Negatives Ranking (arxiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper de contrastive learning (arxiv:1807.03748): https://arxiv.org/abs/1807.03748
- Librería sentence-transformers: https://www.sbert.net/
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
