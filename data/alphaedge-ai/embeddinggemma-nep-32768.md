# alphaedge-ai/embeddinggemma-nep-32768

## Resumen

embeddinggemma-nep-32768 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en el idioma nepalí (código ISO `ne`). Se trata de una versión "trimmed" (podada) del modelo original de Google: se ha reducido el vocabulario de 262.144 a 32.768 tokens mediante la técnica de trimming, lo que reduce el tamaño total del modelo en un 57,27 % (de 307.581.696 a 131.420.928 parámetros) y lo hace más ligero para despliegue en entornos con recursos limitados.

El modelo conserva la arquitectura de embeddinggemma-300m (familia gemma3_text, codificador tipo transformer) y se distribuye en formato safetensors para su uso con la librería sentence-transformers. Su propósito es generar representaciones vectoriales para tareas de similitud semántica y recuperación de información (retrieval) en nepalí, un idioma con menor cobertura en modelos multilingües generalistas.

Es relevante porque demuestra una estrategia práctica de adaptación de modelos multilingües a un idioma concreto reduciendo drásticamente el vocabulario, lo que permite embeddings más compactos y rápidos sin reentrenar desde cero. El modelo tiene un uso muy limitado (19 descargas, 0 likes) y está pensado para experimentación o despliegues de nicho en nepalí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer codificador para embeddings) |
| Parametros totales | 131.420.928 (según model card); 126.702.336 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (ne) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión podada de google/embeddinggemma-300m, un modelo de embeddings de texto de la familia Gemma 3 (gemma3_text). La modificación principal es la reducción del vocabulario de 262.144 a 32.768 tokens (una reducción del 87,50 %), aplicada mediante la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". Esta poda elimina tokens poco relevantes para el nepalí, reduciendo el tamaño de la matriz de embeddings y, con ello, el número total de parámetros en un 57,27 %.

El proceso de selección de tokens se realizó con 29.721 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento adicional, la composición completa del dataset ni si hubo etapas de ajuste fino, RLHF o DPO tras la poda. El modelo base EmbeddingGemma se describe en el paper arXiv:2509.20354 (Vera et al., 2025).

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información en nepalí.
- Soporte de codificación diferenciada de consultas y documentos (`encode_query` y `encode_document`), típico de modelos de retrieval.
- Cálculo de similitudes entre embeddings mediante la API de sentence-transformers.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles según los tags del Hub.
- Capacidades multilingües: limitadas al nepalí según el campo `language: ne` de la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en nepalí: indexar un corpus de documentos en nepalí y recuperar los más relevantes para una consulta mediante similitud coseno entre embeddings de consulta y de documento.
- Sistemas de preguntas y respuestas (RAG) para nepalí: usar el modelo como codificador en un pipeline de retrieval aumentado por generación, aprovechando su tamaño reducido para desplegarlo junto a un LLM en infraestructura modesta.
- Deduplicación de contenido en nepalí: detectar documentos o fragmentos casi duplicados comparando embeddings, útil en curación de datasets o moderación de contenido.
- Clasificación y agrupamiento de textos: agrupar noticias, reseñas o tickets en nepalí por similitud semántica sin necesidad de etiquetas.
- Recomendación de contenido: calcular similitud entre ítems (artículos, productos) descritos en nepalí para sistemas de recomendación basados en contenido.
- Filtrado y enrutamiento de consultas: clasificar consultas entrantes en nepalí hacia distintos flujos o departamentos comparando su embedding con prototipos por categoría.
- Evaluación de calidad de traducciones: medir la similitud semántica entre un texto original en nepalí y su traducción o paráfrasis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~127-131 millones de parámetros en safetensors (repo de 0,5 GB), la inferencia en fp32 requiere aproximadamente 0,5 GB de VRAM; en fp16/bf16 alrededor de 0,25-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores, e incluso en CPU para cargas moderadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: sentence-transformers (librería principal), Text Embeddings Inference (TEI, según los tags del Hub) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-nep-32768 | 131.420.928 (model card) / 126.702.336 (Hub) | 32.768 | nepalí | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe | gemma | Hugging Face |
| Otros modelos de embeddings para nepalí | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base google/embeddinggemma-300m: el modelo podado reduce parámetros en un 57,27 % y vocabulario en un 87,50 %, a cambio de especializarse únicamente en nepalí y perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en nepalí; su rendimiento en otros idiomas, incluido el castellano, no está documentado y probablemente sea degradado tras la poda del vocabulario.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los vectores generados pueden no capturar matices semánticos finos si la poda eliminó tokens relevantes.
- La poda del vocabulario puede degradar el rendimiento en dominios con vocabulario técnico o préstamos lingüísticos no representados en los 29.721 textos usados para la selección de tokens.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial y las obligaciones de atribución derivadas de la licencia Gemma.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- Existe una discrepancia menor entre el número de parámetros de la model card (131.420.928) y los metadatos del Hub (126.702.336); conviene verificarlo antes de planificar recursos.
- El modelo tiene muy poca adopción (19 descargas, 0 likes) y no se han publicado benchmarks que validen su calidad frente al modelo base.
- No se documenta la longitud de contexto máxima; debe asumirse la del modelo base EmbeddingGemma, pero no está confirmada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nep-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
