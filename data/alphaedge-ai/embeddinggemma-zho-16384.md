# alphaedge-ai/embeddinggemma-zho-16384

## Resumen

embeddinggemma-zho-16384 es un modelo de embeddings de texto para similitud semantica en chino, derivado de google/embeddinggemma-300m mediante la tecnica de trimming (reduccion del vocabulario) aplicada por el usuario alphaedge-ai. El modelo reduce el vocabulario original de 262.144 tokens a 16.384 tokens (un 93,75% menos), lo que recorta el tamano del modelo de 307,5 millones a 118,8 millones de parametros (un 61,36% menos). El objetivo es ofrecer un encoder mas ligero y rapido para tareas de recuperacion y busqueda semantica en chino, manteniendo la arquitectura Gemma 3 text del modelo base.

La relevancia de este modelo radica en que demuestra como el pruning de vocabulario puede reducir drasticamente el coste computacional y de almacenamiento de un modelo de embeddings sin cambiar su arquitectura interna. Con un repo de 0,5 GB y 114,1 millones de parametros en los metadatos del Hub, es adecuado para despliegues con recursos limitados donde el idioma principal sea el chino. El modelo se publica bajo los terminos de uso de Gemma y no esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (encoder transformer, base google/embeddinggemma-300m) |
| Parametros totales | 118.838.016 (segun model card); 114.119.424 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | zh (chino) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un encoder de la familia Gemma 3 text disenado para generar representaciones vectoriales de texto. La modificacion principal es el trimming del vocabulario: se reduce de 262.144 a 16.384 tokens, lo que elimina la matriz de embeddings de tokens de gran tamano y reduce el numero total de parametros en un 61,36%. El vocabulario reducido se selecciona mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientada al idioma chino.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el propio procedimiento de trimming documentado en el blog de Hugging Face "Introduction to Trimming", que permite especializar un modelo multilingue a un idioma concreto reduciendo el vocabulario y, con ello, el coste de inferencia y almacenamiento. El modelo se distribuye con la libreria sentence-transformers y expone las funciones encode_query y encode_document para generar embeddings de consultas y documentos por separado.

## Capacidades

- Generacion de embeddings de texto para similitud semantica en chino.
- Soporte de recuperacion de informacion mediante encode_query y encode_document, con calculo de similitudes entre consultas y documentos.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- Capacidades multilingues limitadas al chino (idioma declarado: zh).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes, al tratarse de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en chino: el modelo genera embeddings de consultas y documentos para rankear resultados por similitud coseno, adecuado para motores de busqueda interna con corpus en chino.
- Sistemas de recomendacion de contenido: permite calcular similitud entre articulos, productos o publicaciones en chino para sugerir elementos relacionados.
- Deduplicacion y agrupacion de documentos: al ser un encoder ligero (118,8 millones de parametros), puede procesar grandes volumenes de texto chino para detectar duplicados o clusterizar tematicamente.
- RAG (generacion aumentada por recuperacion): se usa como recuperador en pipelines donde los documentos estan en chino, aprovechando la separacion entre encode_query y encode_document.
- Clasificacion de textos por similitud a prototipos: se pueden generar embeddings de etiquetas o ejemplos representativos y asignar categorias a nuevos textos chinos por vecino mas cercano.
- Despliegue en entornos con recursos limitados: su tamano reducido (repo de 0,5 GB) permite servirlo en CPUs o GPUs consumer para tareas de embeddings en produccion con presupuesto ajustado.
- Moderacion o filtrado de contenido: comparando embeddings de textos entrantes contra embeddings de referencia de contenido no deseado en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 millones de parametros en safetensors, la huella en memoria es de aproximadamente 0,5 GB en precision de almacenamiento, y puede reducirse con cuantizacion aunque no se documentan formatos soportados.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia poder alojarlo, aunque no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente, dado su tamano inferior a 0,5 GB en disco; no se confirma con datos del autor.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles del Hub; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-zho-16384 | 118,8 M (model card) | no disponible | zh | gemma | Hugging Face (20 descargas) |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingue (segun modelo base) | gemma | Hugging Face |
| Otros modelos de embeddings en chino | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base google/embeddinggemma-300m es la referencia directa: tiene 307,6 millones de parametros y un vocabulario de 262.144 tokens, frente a los 118,8 millones y 16.384 tokens de esta version. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en chino; su rendimiento en otros idiomas no esta documentado y previsiblemente sera degradado tras el trimming del vocabulario.
- No hay benchmarks publicados que permitan verificar la perdida de calidad respecto al modelo base tras la reduccion de vocabulario.
- La licencia Gemma Terms of Use impone restricciones y obligaciones para uso comercial; es necesario revisar los terminos antes de desplegar en produccion.
- El modelo no esta afiliado ni respaldado por Google, aunque derive de un modelo de Google.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de sesgos y alucinacion: no documentado por el autor; en embeddings, el riesgo se manifiesta como recuperaciones erroneas o sesgadas segun los datos de mineria.
- La longitud de contexto no esta especificada, lo que dificulta planificar el troceado de documentos largos.
- El numero de descargas (20) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-zho-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
