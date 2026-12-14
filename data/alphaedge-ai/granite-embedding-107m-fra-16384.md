# alphaedge-ai/granite-embedding-107m-fra-16384

## Resumen

Granite-embedding-107m-fra-16384 es un modelo de embeddings de frases especializado en frances, derivado de ibm-granite/granite-embedding-107m-multilingual mediante una tecnica de recorte de vocabulario conocida como trimming. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.002 tokens a solo 16.384 tokens, lo que se traduce en una disminucion del 93,45% en el tamano del vocabulario y del 83,84% en el numero de parametros (de 106.994.304 a 17.284.992).

El modelo resuelve el problema del sobredimensionamiento de los embeddings multilingues cuando solo se necesita un idioma: al eliminar los tokens poco frecuentes en frances, el modelo conserva practicamente el mismo rendimiento en esa lengua con una huella de memoria mucho menor. Es relevante para despliegues en produccion con recursos limitados, busqueda semantica en corpus franceses y sistemas RAG donde el coste de almacenamiento e inferencia de embeddings es critico.

La arquitectura subyacente es un transformer XLM-RoBERTa (heredada del modelo base de IBM Granite), con licencia Apache 2.0 y formato de pesos safetensors. El modelo se distribuye a traves de sentence-transformers y es compatible con text-embeddings-inference y endpoints del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa (derivado de granite-embedding-107m-multilingual) |
| Parametros totales | 17.284.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-embedding-107m-multilingual, un encoder transformer basado en XLM-RoBERTa con 106.994.304 parametros y un vocabulario multilingue de 250.002 tokens. La intervencion aplicada es el trimming de vocabulario: se seleccionan los 16.384 tokens mas relevantes para el frances y se eliminan el resto, junto con las filas correspondientes de la matriz de embeddings, lo que reduce el modelo a 17.284.992 parametros.

La seleccion de tokens se realizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming, un corpus de texto frances. No se especifica en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o RLHF tras el recorte; el autor indica que el modelo recortado deberia comportarse de forma similar al original en frances. La innovacion principal es puramente de eficiencia: mantener la calidad del embedding original con una fraccion del coste de memoria.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y ranking.
- Busqueda semantica y recuperacion de informacion (retrieval) en frances.
- Soporte de la API encode_query y encode_document de sentence-transformers, con pooling asimetrico query/documento.
- Calculo de similitudes coseno mediante model.similarity.
- Compatible con text-embeddings-inference y endpoints del Hub.
- Capacidades multilingues: limitadas al frances; el autor advierte que puede no funcionar bien en otras lenguas.
- No soporta tool calling, agentes, vision ni audio (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda semantica en corpus franceses: indexar documentos en frances y recuperar los mas relevantes para una consulta, aprovechando el vocabulario reducido para un indice de embeddings mas compacto.
- Sistemas RAG (retrieval-augmented generation) en frances: generar embeddings de chunks y consultas para alimentar un LLM generativo, con menor coste de almacenamiento vectorial que el modelo original.
- Deduplicacion y clustering de documentos: agrupar textos semanticamente similares en grandes volumenes de contenido frances usando la similitud coseno del modelo.
- Moderacion y clasificacion de contenido: comparar mensajes o articulos contra prototipos de referencia para detectar tematicas o similitudes.
- Recomendacion de contenido: calcular similitud entre articulos, productos o publicaciones en frances para sistemas de recomendacion.
- Despliegue en entornos con recursos limitados: al tener solo 17,3 millones de parametros y un repo de 0,1 GB, cabe en CPU y en GPUs de consumo, ideal para servicios de embeddings a gran escala con presupuesto ajustado.
- Filtrado previo en pipelines multilingues: usar este modelo como primera etapa rapida para contenido frances y delegar otras lenguas al modelo multilingue completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (17,3 M de parametros, ~69 MB de pesos); en fp16 aproximadamente 35 MB, mas overhead de activaciones.
- GPU recomendadas: cualquier GPU moderna; el modelo es lo bastante pequeno para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints del Hub; no se indica soporte explicito de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| granite-embedding-107m-fra-16384 | 17.284.992 | 16.384 | fr | Apache 2.0 | no disponible |
| ibm-granite/granite-embedding-107m-multilingual | 106.994.304 | 250.002 | multilingue | Apache 2.0 | no disponible |
| Otros modelos de embeddings franceses | no disponible | no disponible | fr | no disponible | no disponible |

La comparativa principal es con su modelo base: el recorte reduce parametros un 83,84% y vocabulario un 93,45%, a costa de perder cobertura multilingue. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en frances: el autor advierte que puede no funcionar bien en otras lenguas porque se eliminaron los tokens no frecuentes en frances.
- El recorte de vocabulario puede degradar ligeramente la calidad frente al modelo original, aunque el autor espera un comportamiento similar en frances.
- Riesgo de peor rendimiento en dominios con vocabulario tecnico o jerga no representada en los 200.000 textos de minado.
- No es un modelo generativo: no produce texto, solo embeddings.
- No se dispone de informacion sobre sesgos especificos del modelo recortado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM Granite.
- No se documentan la longitud de contexto maxima ni los tipos de cuantizacion soportados, lo que limita la planificacion de despliegues con secuencias largas.
- El modelo tiene 0 likes y fue creado en 2026; su adopcion y validacion externa son limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-fra-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
