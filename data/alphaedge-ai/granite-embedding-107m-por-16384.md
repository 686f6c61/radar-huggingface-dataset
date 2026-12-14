# alphaedge-ai/granite-embedding-107m-por-16384

## Resumen

`alphaedge-ai/granite-embedding-107m-por-16384` es un modelo de embeddings de frases derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la técnica de *trimming* de vocabulario, especializado en portugués. El autor del derivado es alphaedge-ai, mientras que el modelo original lo desarrolla IBM dentro de la familia Granite. El problema que resuelve es el coste de memoria y almacenamiento de un modelo multilingüe de 107M de parámetros cuando solo se necesita un idioma: al recortar el vocabulario de 250.002 a 16.384 tokens, el modelo pasa a 17.284.992 parámetros, una reducción del 83,84 %.

La arquitectura subyacente es XLM-RoBERTa (encoder transformer), reutilizada por Granite Embedding para tareas de similitud semántica y recuperación. El recorte de vocabulario se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente usados en portugués y eliminar el resto. El resultado es un modelo de embeddings mucho más ligero, adecuado para despliegues con recursos limitados, aunque con la contrapartida de perder capacidad multilingüe.

Es relevante ahora porque el *trimming* se ha consolidado como una técnica práctica para reducir el tamaño de modelos de embeddings sin reentrenar, y porque la licencia Apache 2.0 y el formato safetensors/SentenceTransformers facilitan su integración en pipelines de búsqueda semántica y RAG en producción. El nombre del modelo incluye "16384", que corresponde al tamaño de vocabulario recortado, no a la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa heredado de `ibm-granite/granite-embedding-107m-multilingual`. No se ha reentrenado: la modificación consiste en el recorte del vocabulario. El vocabulario original de 250.002 tokens se redujo a 16.384 tokens (93,45 % de reducción) tras minar 200.000 textos en portugués del dataset `lbourdois/fineweb-2-trimming`. Los tokens poco frecuentes en portugués se eliminaron y la matriz de embeddings se recortó en consecuencia, lo que explica la caída de 106.994.304 a 17.284.992 parámetros (83,84 %).

La innovación técnica es precisamente el método de *trimming* descrito en el blog de Hugging Face "Introduction to trimming": se seleccionan los tokens más relevantes para el idioma objetivo y se eliminan las filas correspondientes de la matriz de embeddings, manteniendo el resto de pesos intactos. No hay información sobre RLHF, DPO ni datos de entrenamiento adicionales en la model card. El modelo original de IBM sí se entrenó con datos multilingües y técnicas de contraste para similitud semántica, pero esos detalles no se detallan aquí.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información en portugués.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), pensada para pipelines de búsqueda.
- Cálculo de similitudes entre embeddings mediante `model.similarity`.
- Soporte de *sentence-transformers*, integrable con `text-embeddings-inference` y endpoints compatibles.
- Capacidad multilingüe muy limitada: solo portugués; el resto de idiomas puede degradarse por la eliminación de tokens.
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento; es un modelo puramente de embeddings.
- No dispone de etiquetas think ni funcionalidades generativas.

## Casos de uso

- Búsqueda semántica en portugués: indexar documentos y consultas con `encode_document` y `encode_query` para recuperar los fragmentos más relevantes por similitud coseno, aprovechando el reducido tamaño del modelo.
- RAG sobre corpus en portugués: usar el modelo como retriever en pipelines de generación aumentada, con un footprint de memoria muy inferior al del modelo multilingüe original.
- Deduplicación de contenido: calcular embeddings de artículos o registros en portugués y agrupar por similitud para eliminar duplicados en bases de datos.
- Clasificación semántica de tickets o incidencias: comparar el embedding de un texto entrante con embeddings de referencia de categorías predefinidas para asignar etiquetas.
- Motor de recomendación de contenido: generar embeddings de ítems y usuarios en portugués y recomendar por proximidad semántica en un espacio vectorial compacto.
- Despliegue en entornos con recursos limitados: al tener 17M de parámetros y un repo de 0,1 GB, puede ejecutarse en CPU o GPU de gama baja para servicios de embeddings a pequeña escala.
- Filtrado de spam o contenido similar: comparar embeddings de mensajes con patrones conocidos para detectar duplicados o campañas repetidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (MTEB, retrieval, similitud) ni comparaciones numéricas con el modelo original, solo las estadísticas de reducción de vocabulario y parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17M de parámetros), aproximadamente 70 MB en fp16 y menos de 40 MB en int8; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada pueden ejecutarlo.
- Cabe en GPU de consumo y en CPU sin problemas; es adecuado para entornos edge.
- Opciones de despliegue: sentence-transformers, `text-embeddings-inference`, y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado en la model card).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera baja latencia y alto throughput en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-por-16384 | 17.284.992 | no disponible | pt | Apache 2.0 | Derivado recortado, 16.384 tokens de vocabulario |
| ibm-granite/granite-embedding-107m-multilingual | 106.994.304 | no disponible | multilingüe | Apache 2.0 | Modelo base original, vocabulario de 250.002 tokens |
| Otros modelos de embeddings en portugués | no disponible | no disponible | pt | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en portugués; el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo original.
- No hay métricas publicadas que confirmen que el rendimiento en portugués se mantiene respecto al original; la model card afirma que "debería" comportarse de forma similar, sin evidencia numérica.
- Riesgo de alucinación no aplica directamente (no genera texto), pero los embeddings pueden producir similitudes engañosas en dominios muy especializados.
- Sesgos heredados del modelo base y de los datos de minería (fineweb-2), no evaluados en la model card.
- La longitud de contexto no está documentada; no se debe asumir que soporta secuencias largas sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM.
- El modelo tiene muy pocas descargas (26) y ningún "like", lo que sugiere poca validación comunitaria; para producción conviene evaluarlo contra el modelo original en el corpus concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-por-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
