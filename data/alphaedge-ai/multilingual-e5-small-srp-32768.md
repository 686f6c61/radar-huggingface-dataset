# alphaedge-ai/multilingual-e5-small-srp-32768

## Resumen

multilingual-e5-small-srp-32768 es un modelo de embeddings de frases (sentence-transformers) derivado de intfloat/multilingual-e5-small, publicado por alphaedge-ai. No es un modelo generativo: produce vectores densos para tareas de similitud semantica, recuperacion de informacion y ranking. Su particularidad es que ha sido sometido a una tecnica de trimming (poda de vocabulario) para especializarlo en serbio, reduciendo el vocabulario original de 250.037 tokens a 32.768 y el numero de parametros de 117.653.760 a 34.222.464, un 70,91% menos.

El modelo conserva la arquitectura BERT del original y la interfaz de sentence-transformers, por lo que es compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face. La reduccion de tamano (repo de 0,1 GB) lo hace atractivo para despliegues con memoria limitada o para indexar grandes volumenes de documentos en serbio sin el coste de almacenamiento del modelo completo.

Es relevante ahora porque el ecosistema de embeddings multilingues tiende a modelos sobredimensionados para lenguas concretas: el trimming permite conservar el rendimiento en un idioma especifico con una fraccion de los recursos. La contrapartida es que el modelo pierde capacidad multilingue y solo debe usarse con texto en serbio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 34.222.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | serbio (sr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder BERT de 12 capas con vocabulario multilingue de 250.037 tokens. Sobre esa base se aplico trimming: se identificaron los tokens mas frecuentes en un corpus de 200.000 textos en serbio del dataset lbourdois/fineweb-2-trimming y se recorto el vocabulario a 32.768 entradas, reindexando la matriz de embeddings y las capas asociadas. Esto elimina el 86,89% de los tokens del vocabulario y reduce los parametros un 70,91%.

No se realizo un reentrenamiento completo ni un ajuste con RLHF/DPO: el modelo conserva los pesos del original para los tokens conservados. La model card no detalla el numero de tokens de entrenamiento del modelo base ni si hubo una fase de fine-tuning posterior al trimming. El modelo base emplea prefijos de instruccion (query: y passage:) para consultas y documentos, que se mantienen en la interfaz encode_query y encode_document.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion densa.
- Codificacion diferenciada de consultas y documentos mediante encode_query y encode_document.
- Busqueda semantica y ranking en serbio.
- Clustering y deduplicacion de textos en serbio.
- Clasificacion de textos por similitud con prototipos.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en serbio: indexar un corpus de documentos serbios con encode_document y recuperar los mas relevantes ante una consulta con encode_query, aprovechando el reducido tamano del indice.
- RAG sobre documentacion interna en serbio: usar el modelo como retriever en un pipeline de recuperacion aumentada, con un footprint de 0,1 GB que permite ejecutarlo junto al generador en la misma GPU.
- Deduplicacion de contenidos: calcular embeddings de articulos o registros y agrupar por similitud coseno para eliminar duplicados en bases de datos serbias.
- Clasificacion y enrutado de tickets: comparar la consulta del usuario con embeddings de categorias predefinidas para asignar el departamento adecuado.
- Moderacion y filtrado: detectar textos proximos a patrones conocidos (spam, contenido prohibido) mediante similitud con ejemplos etiquetados.
- Sistemas de recomendacion de contenido: generar embeddings de articulos y perfiles de usuario para recomendar items por afinidad semantica.
- Despliegue en entornos con recursos limitados: servir el modelo en CPU o en GPUs de gama baja para aplicaciones de embeddings en produccion con latencia aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en fp32 (34,2 M de parametros); en la practica, unos pocos cientos de MB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona bien en T4, L4, RTX 3060 y superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face, ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU y aceptable en CPU para lotes moderados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-srp-32768 | 34,2 M | no disponible | serbio | MIT | Version podada del e5-small, 0,1 GB |
| intfloat/multilingual-e5-small | 117,7 M | no disponible | multilingue | MIT | Modelo base, 100+ idiomas, mayor footprint |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingue | MIT | Mayor capacidad, mas recursos |
| Otros modelos especificos de serbio | no disponible | no disponible | serbio | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Solo soporta serbio: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del serbio sera deficiente.
- No es un modelo generativo: no produce texto, solo embeddings.
- Riesgo de perdida de calidad en dominios con vocabulario especializado no representado en el corpus de minado (200.000 textos de fineweb-2).
- La longitud de contexto no esta documentada; conviene validar el truncado por defecto de sentence-transformers antes de indexar documentos largos.
- La model card no reporta evaluaciones cuantitativas del rendimiento tras el trimming; se asume similitud con el original, pero no esta verificado.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minado.
- Alucinacion: no aplica directamente al ser un modelo de embeddings, pero los sistemas que lo usan como retriever pueden recuperar pasajes irrelevantes si el corpus no esta bien segmentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-srp-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Multilingual E5: https://arxiv.org/abs/2402.05672
