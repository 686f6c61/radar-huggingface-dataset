# alphaedge-ai/embeddinggemma-tur-16384

## Resumen

`embeddinggemma-tur-16384` es una version recortada (trimmed) del modelo de embeddings `google/embeddinggemma-300m`, especializada en turco y publicada por el usuario `alphaedge-ai`. El recorte se ha realizado mediante reduccion del vocabulario: se pasa de 262.144 tokens a 16.384 tokens (una reduccion del 93,75%), lo que reduce el numero de parametros totales de 307.581.696 a 118.838.016 (un 61,36% menos) y el tamano del repositorio a unos 0,5 GB.

El modelo mantiene el pipeline `sentence-similarity` y la libreria `sentence-transformers`, por lo que se usa para generar representaciones vectoriales de textos en turco orientadas a busqueda semantica, recuperacion de informacion y similitud entre frases. Su interes practico radica en que conserva la arquitectura `gemma3_text` del modelo base pero con una huella mucho menor, lo que facilita el despliegue en entornos con recursos limitados y reduce el coste de almacenamiento de embeddings.

El recorte se apoya en un conjunto de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, empleado para identificar el subconjunto de vocabulario relevante para el turco. El modelo se distribuye bajo los terminos de uso de Gemma y no esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder, modelo de embeddings) |
| Parametros totales | 118.838.016 (118,8 M); el modelo base tenia 307.581.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag indica relacion `quantized` con el base) |
| Idiomas soportados | turco (tr) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors (libreria sentence-transformers) |

Datos adicionales del Hub: tamano del repositorio 0,5 GB, 23 descargas, 0 likes, creado el 2025-12-04 y actualizado el 2026-12-14. Etiquetas relevantes: `trimmed`, `text-embeddings-inference`, `endpoints_compatible`, `region:us`.

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de la familia Gemma 3 con arquitectura `gemma3_text`. Sobre esa base se aplica la tecnica de *trimming* descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario del tokenizador y se recortan las filas correspondientes de la matriz de embeddings de entrada y de la capa de salida, eliminando tokens poco relevantes para el idioma objetivo.

La seleccion del vocabulario se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al turco. El resultado es un vocabulario de 16.384 tokens frente a los 262.144 originales, y un modelo de 118,8 M de parametros frente a 307,6 M. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion completa del dataset ni si hubo fases de ajuste posteriores (RLHF, DPO u otras) especificas para esta version recortada.

## Capacidades

- Generacion de embeddings de texto para similitud entre frases y recuperacion semantica (`pipeline_tag: sentence-similarity`).
- Codificacion diferenciada de consultas y documentos mediante `encode_query` y `encode_document`, tal como muestra el ejemplo de uso de la model card.
- Calculo de similitudes entre embeddings con el metodo `similarity` de sentence-transformers.
- Especializacion en turco: el vocabulario recortado esta optimizado para ese idioma.
- Compatible con `text-embeddings-inference` y con endpoints del Hub (`endpoints_compatible`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Busqueda semantica en turco: indexar documentos en turco y recuperar los mas relevantes para una consulta mediante `encode_query` sobre la consulta y `encode_document` sobre los fragmentos, comparando con similitud coseno. El modelo es adecuado por su especializacion en turco y su tamano reducido.
- Sistemas RAG (generacion aumentada por recuperacion): generar embeddings de chunks de documentacion en turco para alimentar un recuperador vectorial antes de pasar el contexto a un modelo generativo.
- Deduplicacion y agrupacion de textos: calcular embeddings de un corpus turco y agrupar por similitud para detectar duplicados o clusters tematicos.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas en turco para asignar categorias sin entrenamiento supervisado.
- Motor de recomendacion de contenido: representar articulos o productos en turco y recomendar elementos similares a partir de la similitud entre vectores.
- Filtrado de moderacion o spam: comparar mensajes entrantes en turco con embeddings de referencia de contenido indeseado para priorizar revision.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,5 GB en disco y 118,8 M de parametros, es viable en contenedores pequenos o en CPU para cargas de embedding por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de reduccion (vocabulario de 262.144 a 16.384 tokens, 93,75%; parametros de 307.581.696 a 118.838.016, 61,36%) y el numero de textos usados para la mineria (200.000), sin metricas de recuperacion o similitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 M de parametros en safetensors, la huella en memoria es de aproximadamente 0,5 GB en precision completa, y menor con cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en practicamente cualquier GPU consumer moderna.
- Cabe en GPU consumer: si, por el reducido numero de parametros (118,8 M) y el tamano del repositorio (0,5 GB).
- Opciones de despliegue: `sentence-transformers` (libreria indicada en la model card), `text-embeddings-inference` (tag `text-embeddings-inference`) y endpoints del Hub (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-tur-16384 | 118,8 M | 16.384 | turco | Gemma Terms of Use | Hugging Face (23 descargas) |
| google/embeddinggemma-300m | 307,6 M | 262.144 | multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings en turco | no disponible | no disponible | turco | no disponible | no disponible |

La comparativa directa con el modelo base muestra la reduccion de parametros (61,36%) y de vocabulario (93,75%) a cambio de una especializacion en turco. No se dispone de datos de rendimiento comparado para cuantificar la perdida o ganancia de calidad.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens esta optimizado para turco; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- No se han publicado benchmarks que permitan verificar la calidad de los embeddings tras el recorte; conviene evaluar en el dominio concreto antes de usar en produccion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperacion erronea si los embeddings no representan bien el dominio objetivo.
- La licencia Gemma Terms of Use impone condiciones de uso; es necesario revisarlas antes de un uso comercial.
- El modelo no esta afiliado ni respaldado por Google, segun indica la propia model card.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre cuantizaciones oficiales.
- El numero de descargas (23) y likes (0) es bajo, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-tur-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv:2509.20354): https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
