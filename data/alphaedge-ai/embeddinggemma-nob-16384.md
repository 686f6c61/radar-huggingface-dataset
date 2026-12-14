# alphaedge-ai/embeddinggemma-nob-16384

## Resumen

`alphaedge-ai/embeddinggemma-nob-16384` es una version podada (trimming) de `google/embeddinggemma-300m`, un modelo de embeddings de texto derivado de la arquitectura Gemma 3. El autor, alphaedge-ai, ha reducido el vocabulario original de 262.144 tokens a 16.384, lo que disminuye el numero de parametros un 61,36% (de 307.581.696 a 118.838.016) y el tamano del repositorio a unos 0,5 GB. El objetivo es obtener un encoder de frases ligero y especializado en noruego bokmal (codigo `nb`), optimizado para tareas de similitud semantica y recuperacion de informacion en ese idioma.

La poda se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del idioma y eliminar el resto del vocabulario. El modelo conserva la interfaz de `sentence-transformers` (metodos `encode_query` y `encode_document`) y es compatible con Text Embeddings Inference y endpoints. Su relevancia actual radica en que permite desplegar un modelo de embeddings multilingue de calidad en entornos con recursos limitados, reduciendo el consumo de memoria y el tiempo de inferencia a cambio de una cobertura linguistica restringida al noruego bokmal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 3 (gemma3_text), encoder de frases para embeddings |
| Parametros totales | 118.838.016 (segun la model card); 114.119.424 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | noruego bokmal (nb) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de texto basado en la arquitectura Gemma 3 orientado a la generacion de representaciones vectoriales de frases. La modificacion principal es la reduccion del vocabulario de 262.144 a 16.384 tokens mediante trimming: se analizaron 200.000 textos en noruego bokmal del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original aparecen con frecuencia en ese idioma y se eliminaron los restantes. Esto reduce la matriz de embeddings de entrada y la capa de salida, lo que explica la disminucion del 61,36% en parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El proceso de trimming esta documentado en el blog de Hugging Face citado en la model card.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Soporte de consultas y documentos diferenciados mediante `encode_query` y `encode_document`.
- Compatible con la libreria `sentence-transformers` y con Text Embeddings Inference.
- Compatible con endpoints de Hugging Face.
- Especializado en noruego bokmal; no se documenta soporte para otros idiomas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Busqueda semantica en noruego bokmal: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes en un corpus noruego, aprovechando su especializacion linguistica y su reducido tamano.
- Sistemas de recomendacion de contenido: se pueden calcular similitudes entre articulos o productos descritos en noruego bokmal para sugerir elementos relacionados.
- Clasificacion de textos por similitud: agrupar documentos noruegos en categorias comparando sus embeddings con prototipos de cada clase.
- Deduplicacion de documentos: detectar textos casi identicos en un corpus noruego comparando embeddings con un umbral de similitud.
- RAG (generacion aumentada por recuperacion) en noruego: usar el modelo como retriever en un pipeline RAG para un asistente que responda preguntas sobre documentacion en noruego bokmal.
- Moderacion de contenido: comparar mensajes de usuarios con embeddings de referencia para detectar contenido similar a casos conocidos.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,5 GB y tener 118 millones de parametros, puede ejecutarse en CPUs o GPUs de gama baja para tareas de embeddings en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,5 GB, por lo que en fp16 o int8 el consumo seria menor.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU seria suficiente.
- Cabe en GPU consumer: si, dado su tamano reducido (unos 0,5 GB en disco).
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference, endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-nob-16384 | 118.838.016 | no disponible | nb | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingue (no detallado) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para noruego | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado mas directo es su base `google/embeddinggemma-300m`, del que se diferencia por un vocabulario 93,75% menor (16.384 frente a 262.144 tokens), un 61,36% menos de parametros y una especializacion exclusiva en noruego bokmal. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en noruego bokmal; su rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente tras la poda del vocabulario.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming; existe riesgo de degradacion respecto al modelo base.
- La licencia Gemma Terms of Use impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de pipelines con documentos largos.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de sesgos heredados del modelo base y del dataset de mineria utilizado; no se documenta analisis de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nob-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
