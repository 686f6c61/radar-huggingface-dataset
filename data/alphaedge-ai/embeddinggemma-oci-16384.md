# alphaedge-ai/embeddinggemma-oci-16384

## Resumen

`embeddinggemma-oci-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, publicado por `alphaedge-ai` y optimizado específicamente para el occitano mediante la técnica de *trimming* (reducción del vocabulario). El modelo original tiene 307,6 millones de parámetros y un vocabulario de 262.144 tokens; esta versión recorta el vocabulario a 16.384 tokens, lo que reduce el tamaño a 118,8 millones de parámetros (un 61,36% menos) y el vocabulario un 93,75%.

La reducción se realizó a partir de 70.426 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al occitano, lo que permite mantener la calidad de representación en ese idioma con una huella de memoria y disco mucho menor. Es relevante porque demuestra una vía práctica para adaptar modelos de embeddings multilingües a idiomas de bajos recursos sin reentrenar desde cero, facilitando su despliegue en entornos con recursos limitados.

El modelo se distribuye en formato `safetensors` bajo la librería `sentence-transformers`, con un tamaño de repositorio de 0,5 GB, y está pensado para tareas de similitud semántica y recuperación de información en occitano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), derivada de google/embeddinggemma-300m |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | occitano (oc) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto basado en la arquitectura `gemma3_text`. La modificación principal consiste en aplicar *trimming*: se reduce el vocabulario del tokenizador de 262.144 a 16.384 tokens, seleccionando los tokens más relevantes para el occitano mediante minería sobre 70.426 textos del dataset `lbourdois/fineweb-2-trimming`. Como consecuencia, se recortan también las filas correspondientes de la matriz de embeddings de entrada y de la capa de salida, lo que reduce el número de parámetros de 307.581.696 a 118.838.016.

No se dispone de información sobre el número de tokens de entrenamiento adicionales, la composición completa del dataset ni si hubo fases de ajuste fino o preferencia (RLHF/DPO) tras el recorte. La innovación técnica destacable es precisamente el método de trimming, que permite especializar un modelo multilingüe a un idioma concreto con una reducción drástica de tamaño sin reentrenar la red completa.

## Capacidades

- Generación de embeddings de frases y documentos para tareas de similitud semántica.
- Recuperación de información y ranking de documentos mediante similitud coseno.
- Soporte de codificación diferenciada de consultas y documentos (`encode_query` / `encode_document`).
- Especialización en occitano, con vocabulario reducido a 16.384 tokens orientado a ese idioma.
- Integración con `sentence-transformers` y con `text-embeddings-inference` (endpoints compatibles).
- No dispone de capacidades de generación de texto, tool calling, agentes ni visión: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en corpus en occitano: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes mediante similitud coseno, con un tamaño reducido que facilita indexar colecciones grandes.
- Sistemas de preguntas y respuestas sobre documentación en occitano: se indexan fragmentos con `encode_document` y se recuperan los más cercanos a la consulta del usuario antes de pasarlos a un modelo generativo.
- Clasificación y agrupamiento de textos en occitano: los embeddings permiten clustering de noticias, foros o documentos por temática sin necesidad de etiquetas.
- Detección de duplicados y near-duplicates en archivos digitalizados en occitano: la similitud entre embeddings permite identificar contenido repetido en corpus de archivo.
- Recomendación de contenido en plataformas en occitano: se calculan embeddings de ítems y usuarios para sugerir artículos o recursos relacionados.
- Filtrado y deduplicación de datasets de entrenamiento: el modelo sirve para detectar ejemplos redundantes en pipelines de curación de datos en occitano.
- Despliegue en entornos con recursos limitados: al tener 118,8 millones de parámetros y un repositorio de 0,5 GB, puede ejecutarse en CPU o GPU de gama media para servicios de búsqueda interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 118,8 millones de parámetros en `safetensors`, la inferencia en precisión completa requiere aproximadamente 0,5 GB de pesos; con cuantización a 8 bits o 4 bits el consumo se reduce aún más (no se especifican formatos de cuantización en la información disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; también es viable en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o inferiores, dado su tamaño reducido.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (endpoints compatibles), y potencialmente `llama.cpp` u Ollama si se generan pesos GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-oci-16384 | 118,8 M | no disponible | occitano | gemma | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingüe | gemma | Hugging Face |
| Modelos de embeddings para occitano de otros autores | no disponible | no disponible | occitano | no disponible | no disponible |

El modelo comparativo principal es su base `google/embeddinggemma-300m`: comparte arquitectura y licencia, pero esta versión reduce parámetros un 61,36% y vocabulario un 93,75% a cambio de especializarse en occitano. No se dispone de información sobre otros modelos de embeddings específicos para occitano en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en occitano; su rendimiento en otros idiomas puede degradarse significativamente tras el recorte de vocabulario.
- No se han publicado benchmarks que cuantifiquen la pérdida de calidad frente al modelo base; se recomienda evaluar en el caso de uso concreto antes de producción.
- La licencia `gemma` (Gemma Terms of Use) impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- Riesgo de sesgos heredados del modelo base y del corpus de minería (`lbourdois/fineweb-2-trimming`), no documentados.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar el tamaño de los fragmentos a indexar.
- El número de descargas (22) y likes (0) es muy bajo, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-oci-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
