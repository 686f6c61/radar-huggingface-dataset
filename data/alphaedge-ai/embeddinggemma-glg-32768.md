# alphaedge-ai/embeddinggemma-glg-32768

## Resumen

embeddinggemma-glg-32768 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en gallego (gl). Se ha obtenido mediante la técnica de trimming: se reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens, lo que disminuye el tamaño del modelo un 57,27% (de 307,6 millones a 131,4 millones de parámetros) manteniendo la arquitectura original basada en gemma3_text.

El modelo está pensado para tareas de similitud semántica y recuperación de información en gallego, con una biblioteca sentence-transformers y compatibilidad con text-embeddings-inference y endpoints. Al reducir el vocabulario a los tokens más relevantes para el gallego, se consigue un modelo más ligero y rápido de desplegar sin renunciar a la calidad de representación en ese idioma.

Es relevante ahora porque permite desplegar búsqueda semántica y RAG en gallego con un modelo de 126,7 millones de parámetros (0,5 GB en el repositorio), apto para hardware modesto, y porque el trimming se ha convertido en una técnica práctica para adaptar modelos multilingües grandes a idiomas concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), modelo de embeddings |
| Parametros totales | 126.702.336 (metadatos Hub); la model card indica 131.420.928 tras el trimming |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base tiene relación quantized) |
| Idiomas soportados | gallego (gl) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión recortada de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La modificación principal es el trimming del vocabulario: se pasa de 262.144 tokens a 32.768 tokens, una reducción del 87,50% en el tamaño del vocabulario, lo que reduce el número de parámetros del modelo un 57,27%. La selección de tokens se realizó minando 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming.

No se proporcionan detalles sobre el proceso de entrenamiento posterior al trimming (número de tokens de entrenamiento, si hubo ajuste fino, RLHF o DPO) ni sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card solo documenta las estadísticas del trimming y la procedencia del modelo base.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información en gallego.
- Soporte de codificación separada de consultas y documentos (encode_query y encode_document).
- Cálculo de similitudes entre embeddings para ranking de documentos.
- Integración con sentence-transformers.
- Compatibilidad con text-embeddings-inference y endpoints.
- Capacidades multilingües limitadas al gallego (idioma declarado: gl).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en gallego: indexar documentos en gallego y recuperar los más relevantes para una consulta mediante similitud coseno entre embeddings de consulta y documento.
- RAG (generación aumentada por recuperación) en gallego: usar el modelo como recuperador en un pipeline RAG para responder preguntas sobre corpus en gallego, aprovechando su ligereza para despliegue en servidores modestos.
- Clasificación de textos en gallego: agrupar o etiquetar documentos por similitud semántica en tareas de moderación, triaje o categorización.
- Deduplicación de contenidos: detectar documentos duplicados o casi duplicados en gallego comparando embeddings.
- Sistemas de recomendación de contenido: calcular similitud entre artículos o publicaciones en gallego para sugerir contenido relacionado.
- Búsqueda dentro de aplicaciones y sitios web en gallego: integrar el modelo en un servicio de text-embeddings-inference para búsqueda semántica de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB y el modelo tiene 126,7 millones de parámetros; en precisión completa (fp32) rondaría los 0,5 GB de pesos, y en fp16/bf16 aproximadamente 0,25 GB, más overhead de activaciones.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas consumer como RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-glg-32768 | 126,7 M (131,4 M segun model card) | no disponible | gallego | gemma | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingue | gemma | Hugging Face |
| Otros modelos de embeddings en gallego | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base google/embeddinggemma-300m es multilingüe y más grande; esta versión recortada es un 57,27% más pequeña y está especializada en gallego. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de un modelo entrenado con datos web, puede heredar sesgos del corpus original.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la calidad de recuperación depende de la representación semántica; no se han publicado evaluaciones.
- Limitaciones de contexto o idioma: el modelo está especializado en gallego (gl) y el trimming del vocabulario puede degradar el rendimiento en otros idiomas.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no está afiliado ni respaldado por Google.
- Caveats para producción: no se han publicado benchmarks ni datos de latencia; conviene validar la calidad de recuperación en el dominio concreto antes de desplegar. La discrepancia entre el número de parámetros de los metadatos del Hub (126.702.336) y la model card (131.420.928) debe tenerse en cuenta al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-glg-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
