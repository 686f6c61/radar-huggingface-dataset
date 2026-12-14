# alphaedge-ai/embeddinggemma-zul-16384

## Resumen

embeddinggemma-zul-16384 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en el idioma zulú (zu). Se ha obtenido mediante la técnica de trimming, que reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que diminuye el tamaño del modelo un 61,36% (de 307.581.696 a 118.838.016 parámetros) manteniendo la arquitectura subyacente gemma3_text.

El modelo está pensado para tareas de similitud semántica y recuperación de información en zulú, con una ventana de contexto de 16.384 tokens (según indica el nombre del repositorio). Su relevancia radica en ofrecer una alternativa ligera y desplegable en entornos con recursos limitados para un idioma de bajos recursos como el zulú, donde los modelos multilingües generalistas suelen tener un rendimiento inferior y un coste computacional mayor.

La ficha se basa exclusivamente en la información disponible en el Hub de Hugging Face y en la model card del autor; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), modelo de embeddings de frases |
| Parametros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (según nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Zulú (zu) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión recortada (trimmed) de google/embeddinggemma-300m, que a su vez se basa en la arquitectura gemma3_text. La modificación principal consiste en la reducción del vocabulario de 262.144 a 16.384 tokens mediante la técnica de trimming, lo que elimina tokens poco relevantes para el zulú y reduce el tamaño del modelo en un 61,36%. El proceso de minería de vocabulario utilizó 116.693 textos del conjunto de datos lbourdois/fineweb-2-trimming.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset de preentrenamiento original, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card únicamente documenta el proceso de trimming y las estadísticas de reducción.

## Capacidades

- Generación de embeddings de frases para tareas de similitud semántica y recuperación de información.
- Codificación de consultas (encode_query) y documentos (encode_document) mediante la librería sentence-transformers.
- Cálculo de similitudes entre consultas y documentos para ranking.
- Soporte específico para el idioma zulú.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en zulú: el modelo puede indexar documentos en zulú y recuperar los más relevantes para una consulta dada mediante similitud de embeddings, gracias a su ventana de contexto de hasta 16.384 tokens.
- Sistemas de preguntas y respuestas (RAG) en zulú: integrado en un pipeline de recuperación aumentada, permite seleccionar fragmentos relevantes de una base documental antes de pasarlos a un modelo generativo.
- Clasificación de textos en zulú: los embeddings generados pueden alimentar clasificadores lineales para categorizar noticias, reseñas o tickets de soporte.
- Deduplicación y agrupamiento de documentos: la similitud entre embeddings permite detectar contenido duplicado o agrupar documentos temáticamente en corpus en zulú.
- Recomendación de contenido: en plataformas con contenido en zulú, el modelo puede calcular similitudes entre ítems para sugerir artículos o recursos relacionados.
- Moderación de contenido: comparando embeddings de mensajes con embeddings de referencias etiquetadas, se pueden detectar mensajes similares a contenido no deseado.
- Evaluación de calidad de traducciones: comparando el embedding de una traducción al zulú con el de la frase original (o con traducciones de referencia) para medir proximidad semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene aproximadamente 118,8 millones de parámetros y un tamaño de repositorio de 0,5 GB en safetensors; en precisión fp32 ocuparía en torno a 0,5 GB de VRAM, y en fp16 alrededor de 0,25 GB (estimación basada en el número de parámetros, no confirmada por el autor).
- GPU recomendadas: no disponible; por su tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) debería poder ejecutarlo, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU con al menos 1-2 GB de VRAM libres, aunque no se especifica oficialmente.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (según tags del Hub); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-zul-16384 | 118,8 M | 16.384 (según nombre) | Zulú | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | No disponible en la información | Multilingüe (no detallado) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para zulú | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de información sobre alternativas específicas para zulú en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en zulú; su rendimiento en otros idiomas no está documentado y previsiblemente será deficiente tras el recorte de vocabulario.
- El proceso de trimming puede degradar el rendimiento en comparación con el modelo base original; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero los embeddings pueden reflejar sesgos presentes en los datos de entrenamiento originales.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- La longitud de contexto de 16.384 tokens se deduce del nombre del repositorio y no está confirmada explícitamente en la model card.
- Existe una discrepancia entre el número de parámetros de la model card (118.838.016) y los metadatos del Hub (114.119.424); no se aclara la causa.
- No se documentan tipos de cuantización ni requisitos de hardware oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-zul-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
