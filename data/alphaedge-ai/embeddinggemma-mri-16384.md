# alphaedge-ai/embeddinggemma-mri-16384

## Resumen

embeddinggemma-mri-16384 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en la lengua maorí (código ISO `mi`). Se ha obtenido mediante la técnica de *trimming*, que reduce el vocabulario del modelo original de 262.144 tokens a 16.384 tokens, eliminando los tokens poco relevantes para el maorí y conservando los más frecuentes en ese idioma. El resultado es un modelo un 61,36 % más pequeño en parámetros (118.838.016 frente a 307.581.696) y con un vocabulario un 93,75 % menor.

El modelo se usa con la librería `sentence-transformers` y está orientado a tareas de similitud semántica y recuperación de información (sentence-similarity). Al estar basado en la arquitectura `gemma3_text` de Google, hereda su diseño transformer y su licencia Gemma. Su relevancia radica en que permite desplegar un modelo de embeddings multilingüe reducido y específico para maorí, con un tamaño de repositorio de 0,5 GB, lo que facilita su uso en entornos con recursos limitados o en aplicaciones de búsqueda semántica en lengua maorí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text) |
| Parámetros totales | 118.838.016 (según model card); 114.119.424 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | maorí (mi) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura `gemma3_text`. La modificación principal es la reducción del vocabulario mediante *trimming*: se minó un conjunto de 158.804 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes en maorí y se recortó el vocabulario de 262.144 a 16.384 tokens. Esto reduce el tamaño de la matriz de embeddings y, con ello, el número total de parámetros en un 61,36 %.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni sobre si se aplicaron técnicas de RLHF o DPO. La model card no detalla innovaciones técnicas adicionales más allá del propio proceso de trimming.

## Capacidades

- Generación de embeddings de texto para tareas de similitud semántica y recuperación de información.
- Codificación de consultas (`encode_query`) y documentos (`encode_document`) mediante la API de `sentence-transformers`.
- Cálculo de similitudes entre embeddings para ranking de documentos.
- Especialización en lengua maorí (código `mi`).
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Búsqueda semántica en maorí: el modelo permite indexar documentos en maorí y recuperar los más relevantes para una consulta dada mediante similitud de embeddings, gracias a su vocabulario especializado en ese idioma.
- Sistemas de preguntas y respuestas sobre corpus maoríes: se pueden generar embeddings de fragmentos de texto y emparejarlos con la consulta del usuario para localizar pasajes relevantes.
- Clasificación y agrupamiento de textos en maorí: los embeddings sirven como representación para tareas de clustering o clasificación supervisada sobre documentos en esa lengua.
- Deduplicación de contenidos en maorí: comparando embeddings de documentos se pueden detectar duplicados o textos muy similares en un corpus.
- Recomendación de contenidos: en plataformas con contenido en maorí, el modelo puede calcular similitudes entre ítems para sugerir lecturas o recursos relacionados.
- Integración en pipelines de RAG (retrieval-augmented generation): el modelo actúa como recuperador de fragmentos en maorí para alimentar a un modelo generativo, aprovechando su tamaño reducido (0,5 GB) para despliegues ligeros.
- Filtrado de relevancia en motores de búsqueda: se puede usar para reordenar resultados de búsqueda léxica según similitud semántica en maorí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8 M de parámetros y pesos en safetensors, el modelo ocupa aproximadamente 0,5 GB en el repositorio, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, dado su tamaño reducido.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` y endpoints de Hugging Face; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-mri-16384 | 118.838.016 | 16.384 | maorí (mi) | Gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe | Gemma | Hugging Face |
| Otros modelos de embeddings para maorí | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo es una versión reducida y especializada del original de Google: frente a embeddinggemma-300m, sacrifica cobertura multilingüe y tamaño de vocabulario a cambio de un modelo un 61,36 % más pequeño y orientado exclusivamente al maorí. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está especializado únicamente en maorí; su rendimiento en otros idiomas no está documentado y probablemente sea limitado tras el trimming del vocabulario.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente al modelo original.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero la calidad de las representaciones puede degradarse en dominios o vocabulario no cubiertos por el vocabulario recortado.
- Restricciones de licencia: el uso está gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial.
- El modelo no está afiliado ni respaldado por Google.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con textos largos.
- El número de parámetros difiere entre la model card (118.838.016) y los metadatos del Hub (114.119.424); conviene verificarlo antes de dimensionar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mri-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
