# alphaedge-ai/embeddinggemma-hat-16384

## Resumen

`embeddinggemma-hat-16384` es una versión recortada (trimmed) del modelo de embeddings `google/embeddinggemma-300m`, publicada por el usuario `alphaedge-ai` y optimizada específicamente para el criollo haitiano (código ISO `ht`). El modelo base es un transformer de la familia Gemma 3 orientado a generación de representaciones vectoriales de texto (sentence similarity), y esta variante reduce su vocabulario de 262.144 a 16.384 tokens mediante la técnica de trimming, lo que elimina el 93,75% de las entradas del vocabulario y reduce el número de parámetros en un 61,36%.

La utilidad principal es disponer de un encoder de frases ligero (unos 118,8 millones de parámetros) para tareas de búsqueda semántica, recuperación aumentada (RAG) y clustering en criollo haitiano, un idioma de bajos recursos donde los modelos multilingües genéricos suelen desperdiciar gran parte de su vocabulario en tokens que nunca se usan. Al recortar el vocabulario, se reduce el tamaño del repositorio a unos 0,5 GB y se acelera la inferencia, manteniendo la arquitectura y los pesos del modelo original en las filas de embedding que sí se conservan.

Es relevante ahora porque el trimming se ha consolidado como una técnica práctica para adaptar modelos multilingües a un idioma concreto sin reentrenar desde cero, y porque el modelo es compatible con `sentence-transformers` y con Text Embeddings Inference (TEI), lo que facilita su despliegue en pipelines de recuperación de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base tiene variantes cuantizadas, esta variante no las documenta) |
| Idiomas soportados | criollo haitiano (`ht`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/embeddinggemma-300m`, un encoder de la familia Gemma 3 (`gemma3_text`) diseñado para producir embeddings de frases y documentos. La modificación aplicada es exclusivamente de vocabulario: se ha recortado el vocabulario original de 262.144 tokens a 16.384 tokens, conservando las filas de la matriz de embedding correspondientes a los tokens seleccionados y descartando el resto. El resultado pasa de 307.581.696 parámetros a 118.838.016 (reducción del 61,36%), y el repositorio ocupa aproximadamente 0,5 GB.

La selección de tokens se realizó mediante minería sobre 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`, un dataset pensado para aplicar trimming a modelos multilingües. No se documenta en la model card si hubo reentrenamiento posterior, ajuste fino, RLHF o DPO; la información disponible indica únicamente la reducción de vocabulario y el uso del método de trimming descrito en el blog de Hugging Face. La relación con el modelo base se etiqueta como `quantized` en los metadatos del Hub.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica (`pipeline: sentence-similarity`).
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), con cálculo de similitudes y ranking.
- Recuperación de información y búsqueda semántica en criollo haitiano.
- Integración con `sentence-transformers` y con Text Embeddings Inference (TEI), con endpoints compatibles.
- Capacidad multilingüe limitada al idioma objetivo: el vocabulario recortado está optimizado para `ht`, no para otros idiomas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en criollo haitiano: indexar un corpus de documentos en `ht` con `encode_document` y recuperar los fragmentos más relevantes para una consulta con `encode_query`, usando el ranking por similitud coseno. El vocabulario reducido a 16.384 tokens cubre el idioma objetivo sin el coste de un vocabulario multilingüe completo.
- RAG (recuperación aumentada) para asistentes en criollo haitiano: usar el modelo como encoder del componente de recuperación en un pipeline que alimente a un LLM generador, aprovechando su tamaño reducido (0,5 GB) para desplegarlo junto al generador en la misma infraestructura.
- Clustering y deduplicación de textos: agrupar noticias, comentarios o documentos en `ht` por similitud de embeddings para detectar duplicados o organizar contenidos por temática.
- Clasificación zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas para clasificar contenido en criollo haitiano sin entrenar un clasificador supervisado.
- Sistemas de recomendación de contenido: calcular similitud entre ítems (artículos, vídeos, publicaciones) a partir de sus descripciones textuales en `ht` para generar recomendaciones.
- Moderación y detección de contenido similar: comparar mensajes entrantes con una base de mensajes etiquetados como problemáticos mediante similitud vectorial, como primera capa de filtrado.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,5 GB y tener 118,8 millones de parámetros, puede ejecutarse en CPU o en GPU de gama baja para servicios de embeddings a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8 millones de parámetros en fp32 serían aproximadamente 0,48 GB de pesos, y en fp16 unos 0,24 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) e incluso en CPU, dado el tamaño del modelo.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), y cualquier runtime compatible con safetensors y arquitectura `gemma3_text`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-hat-16384` | 118,8 M | no disponible | `ht` | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307,6 M | no disponible | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para `ht` | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base `google/embeddinggemma-300m`: esta variante reduce parámetros un 61,36% y vocabulario un 93,75%, a cambio de perder cobertura de idiomas distintos del criollo haitiano. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens está optimizado para criollo haitiano; el rendimiento en otros idiomas, incluido el español, será previsiblemente muy inferior al del modelo base.
- No se documentan evaluaciones de calidad (benchmarks de recuperación o similitud) para esta variante recortada, por lo que no hay evidencia publicada de que mantenga el rendimiento del modelo original en `ht`.
- La licencia es Gemma Terms of Use, con las restricciones y obligaciones que establece dicho acuerdo; el modelo no está afiliado ni respaldado por Google.
- Riesgo de alucinación no aplica directamente a un encoder de embeddings, pero sí la limitación de que la similitud vectorial puede producir recuperaciones erróneas si el corpus contiene dominios o vocabulario poco representados en los 200.000 textos usados para la minería de tokens.
- No se especifica la longitud máxima de contexto del modelo, dato relevante para decidir el tamaño de los fragmentos a indexar.
- El modelo tiene un uso muy reducido en el Hub (29 descargas, 0 likes) y fue creado en diciembre de 2025, por lo que carece de validación comunitaria extensa.
- Al ser una variante derivada y no oficial, no recibe mantenimiento ni actualizaciones de Google.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-hat-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
