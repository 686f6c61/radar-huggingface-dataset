# alphaedge-ai/embeddinggemma-mlg-32768

## Resumen

embeddinggemma-mlg-32768 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en malgache (código ISO `mg`). Es el resultado de aplicar la técnica de "trimming" sobre el vocabulario original: se reduce de 262.144 a 32.768 tokens, lo que recorta el número de parámetros un 57,27 % (de 307.581.696 a 131.420.928 según la model card; los metadatos del Hub reportan 126.702.336 parámetros de pesos completos). El identificador del repositorio alude a una longitud de contexto de 32.768 tokens en el nombre, aunque la model card no documenta explícitamente la ventana de contexto.

El modelo resuelve un problema muy concreto: desplegar búsqueda semántica y recuperación de información en malgache con un footprint notablemente menor que el modelo base, manteniendo la arquitectura Gemma 3 de texto y la interfaz de sentence-transformers. Es relevante porque el malgache es un idioma de bajos recursos y los modelos multilingües genéricos diluyen capacidad en su vocabulario; recortar el vocabulario a los tokens relevantes para ese idioma reduce tamaño de disco (repo de 0,5 GB), memoria y coste de inferencia.

La ficha se basa únicamente en la información pública del repositorio de Hugging Face y de la model card; los datos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 de texto (`gemma3_text`), encoder de embeddings |
| Parametros totales | 131.420.928 según model card; 126.702.336 según metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el nombre del repo indica 32.768 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el tag `base_model:quantized` indica relación de cuantización respecto al base, no formatos ofrecidos) |
| Idiomas soportados | Malgache (`mg`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Tamano del repo | 0,5 GB |
| Pipeline | sentence-similarity |
| Modelo base | google/embeddinggemma-300m |
| Dataset de minado | lbourdois/fineweb-2-trimming |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un encoder de texto de la familia Gemma 3 orientado a representaciones vectoriales de frases y documentos. Sobre ese base se aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se mina un conjunto de textos del idioma objetivo (en este caso 99.745 textos de lbourdois/fineweb-2-trimming) para identificar los tokens del vocabulario original realmente relevantes para el malgache, se conservan esos tokens más los especiales y se recorta la matriz de embeddings de entrada y la capa de salida al nuevo tamaño de vocabulario de 32.768 tokens.

El resultado es una reducción del 87,50 % en tamaño de vocabulario y del 57,27 % en parámetros totales (307.581.696 a 131.420.928). No se documenta en la información disponible si hubo reentrenamiento adicional, ajuste fino posterior al recorte, ni detalles sobre datos de entrenamiento, RLHF o DPO; el modelo se distribuye como artefacto de inferencia para similitud semántica. La innovación técnica destacable es precisamente el recorte de vocabulario como método de compresión específico por idioma, que reduce memoria de embeddings y tamaño de checkpoint sin cambiar la arquitectura del transformer.

## Capacidades

- Generación de embeddings de frases y documentos en malgache mediante `encode_query` y `encode_document`.
- Cálculo de similitud semántica y ranking de documentos (`model.similarity`).
- Búsqueda semántica y recuperación de información (retrieval) en malgache.
- Agrupamiento (clustering) y deduplicación de textos por similitud vectorial.
- Clasificación zero-shot por similitud con etiquetas textuales.
- Integración con la librería sentence-transformers y con Text Embeddings Inference (tag `text-embeddings-inference`, `endpoints_compatible`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No soporta visión ni audio.
- Capacidad multilingüe limitada al malgache; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Búsqueda semántica en malgache: indexar un corpus de documentos en malgache con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más similares; el recorte de vocabulario reduce el coste de almacenar y servir el índice vectorial.
- Motor de preguntas y respuestas extractivo (RAG): usar el modelo como retriever en un pipeline RAG sobre documentación en malgache, donde el tamaño reducido del checkpoint (0,5 GB) permite desplegarlo en infraestructura modesta junto al generador.
- Deduplicación de datasets en malgache: calcular embeddings de un corpus de fineweb y agrupar textos con similitud alta para eliminar duplicados antes de entrenar otros modelos.
- Clasificación de contenido sin etiquetas: representar cada categoría con una frase en malgache y asignar documentos por similitud coseno, útil para moderación o triaje de noticias.
- Recomendación de contenido: construir un sistema de recomendación de artículos o noticias en malgache comparando el embedding del artículo con el perfil vectorial del usuario.
- Búsqueda interna en aplicaciones: integrar el modelo vía Text Embeddings Inference en un endpoint compatible con la API de embeddings para dotar de búsqueda semántica a una aplicación con usuarios malgache-parlantes.
- Análisis de similitud entre consultas: detectar consultas duplicadas o reformulaciones en un sistema de atención al cliente en malgache comparando embeddings de las consultas entrantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta estadísticas de compresión (vocabulario de 262.144 a 32.768 tokens, parámetros de 307.581.696 a 131.420.928) y el número de textos usados para el minado (99.745), sin métricas de recuperación o similitud (MTEB u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 131 millones de parámetros (126,7 millones según el Hub), en fp32 ocupa aproximadamente 0,5 GB de pesos; en fp16/bf16 alrededor de 0,25 GB; en cuantización de 8 bits, unos 0,13 GB. A esto hay que sumar la memoria de activaciones, que depende de la longitud de secuencia y del tamaño de batch.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funcionan A100, H100, L4, T4, RTX 4090, RTX 3090 y GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para cargas por lotes pequeños.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TGI para embeddings, tag `text-embeddings-inference`), y exportación a ONNX u otros formatos compatibles con sentence-transformers; no se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| embeddinggemma-mlg-32768 | 131.420.928 (model card) | 32.768 | No disponible (nombre sugiere 32.768) | Malgache | Gemma Terms of Use | Trimmed para malgache, repo 0,5 GB |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | No disponible en esta ficha | Multilingüe | Gemma Terms of Use | Modelo base original, sin recorte |
| Otros modelos de embeddings para malgache | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de información en la búsqueda |

La comparación directa con el modelo base muestra la ganancia de compresión: 57,27 % menos parámetros y 87,50 % menos vocabulario, a cambio de perder cobertura de idiomas distintos del malgache. No se dispone de datos de rendimiento comparado con el base ni con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al estar especializado en malgache y minado sobre fineweb-2, puede heredar los sesgos de ese corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la similitud semántica puede devolver recuperaciones incorrectas con falsos positivos; no hay métricas publicadas que acoten la precisión.
- Limitaciones de contexto o idioma: el modelo está entrenado y recortado solo para malgache; su uso en otros idiomas degradará la calidad porque el vocabulario eliminado no puede representar esos tokens. La longitud de contexto no está documentada en la model card.
- Restricciones de licencia: se rige por los Gemma Terms of Use; es necesario revisar y aceptar dichos términos antes de uso comercial. El modelo no está afiliado ni respaldado por Google.
- Caveat para producción: el modelo tiene 22 descargas y 0 likes, sin benchmarks ni validación externa publicada; conviene evaluar su calidad de recuperación en el dominio concreto antes de desplegarlo.
- El tag `base_model:quantized` indica que el artefacto se considera una versión cuantizada/recortada del base, lo que puede afectar a la compatibilidad con herramientas que esperan el vocabulario original de 262.144 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mlg-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
