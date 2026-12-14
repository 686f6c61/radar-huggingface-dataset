# alphaedge-ai/granite-embedding-107m-deu-16384

## Resumen

granite-embedding-107m-deu-16384 es un modelo de embeddings de frases derivado de ibm-granite/granite-embedding-107m-multilingual mediante la tecnica de trimming (reduccion del vocabulario), especializado en aleman. Lo publica el usuario alphaedge-ai y su proposito es ofrecer un encoder de similitud semantica mucho mas ligero que el original, manteniendo un comportamiento similar para textos en aleman. La reduccion es notable: el vocabulario pasa de 250.002 a 16.384 tokens (93,45% menos) y el modelo de 106.994.304 a 17.284.992 parametros (83,84% menos), lo que se traduce en un repositorio de apenas 0,1 GB.

El modelo conserva la arquitectura del original, un transformer tipo XLM-RoBERTa, y se distribuye en formato safetensors con integracion para sentence-transformers. Al ser un modelo de embeddings y no un modelo generativo, su funcion es producir vectores densos para busqueda semantica, recuperacion aumentada (RAG), clustering y deduplicacion de documentos en aleman.

Su relevancia actual reside en el coste de despliegue: al reducir drasticamente el tamano de la matriz de embeddings y del vocabulario, permite ejecutar recuperacion semantica en aleman en hardware modesto, con menor latencia y menor huella de memoria que el modelo multilingue completo, a cambio de perder cobertura en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa (encoder) |
| Parametros totales | 17.284.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors en el repositorio; no se detallan variantes GGUF/ONNX en la informacion disponible |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-embedding-107m-multilingual, un encoder XLM-RoBERTa entrenado para similitud de frases. Sobre esa base se aplica trimming: se analiza un corpus de 200.000 textos en aleman procedentes del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario son realmente utilizados, y se recorta el vocabulario de 250.002 a 16.384 entradas. Las filas de la matriz de embeddings correspondientes a tokens descartados se eliminan, lo que explica la reduccion de parametros de 106.994.304 a 17.284.992. No se realiza un reentrenamiento completo del encoder segun la informacion disponible; el ajuste es estructural sobre el vocabulario.

La innovacion tecnica es precisamente esa poda de vocabulario guiada por datos: mantiene la dimensionalidad de los embeddings y las capas del transformer, pero elimina capacidad no utilizada para el aleman. El resultado es un modelo que deberia comportarse de forma similar al original en aleman, con mucha menor memoria, aunque degradado para otros idiomas cuyos tokens fueron eliminados.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica en aleman.
- Recuperacion de informacion (retrieval) mediante encode_query y encode_document.
- Busqueda semantica y ranking por similitud coseno.
- Clustering y deduplicacion de textos en aleman.
- Integracion con sentence-transformers y con text-embeddings-inference (tag endpoints_compatible).
- No es un modelo generativo: no produce texto, no razona de forma multi-paso ni soporta tool calling.
- Capacidad multilingue limitada: solo aleman de forma fiable.

## Casos de uso

- Busqueda semantica en corpus alemanes: indexar documentos con encode_document y consultar con encode_query para recuperar pasajes relevantes por significado y no por coincidencia exacta, aprovechando el reducido tamano del modelo.
- RAG sobre documentacion en aleman: generar embeddings de chunks y de la pregunta del usuario para alimentar un LLM generativo con contexto pertinente, con baja latencia gracias a los 17,3M de parametros.
- Deduplicacion de registros: calcular embeddings de entradas de una base de datos y agrupar las que superan un umbral de similitud para eliminar duplicados en catalogos o CRM en aleman.
- Clasificacion y clustering de tickets de soporte: agrupar consultas de clientes en aleman por tematica usando los embeddings como caracteristicas de entrada a un clasificador ligero.
- Moderacion y filtrado de contenido: comparar mensajes entrantes con una lista de referencia de textos problematicos mediante similitud semantica.
- Motor de recomendacion de articulos: representar articulos y preferencias del usuario en el mismo espacio vectorial para sugerir contenido relacionado en aleman.
- Despliegue en entornos con recursos limitados: servir el modelo con text-embeddings-inference en CPU o GPU pequenas alli donde el modelo multilingue completo no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las estadisticas de reduccion (vocabulario 250.002 a 16.384 tokens, parametros 106.994.304 a 17.284.992) y afirma que el modelo recortado deberia rendir de forma similar al original en aleman, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 17,3M de parametros en fp32 el modelo ocupa aproximadamente 70 MB, y en fp16 alrededor de 35 MB, mas el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (RTX 3060, RTX 4090, etc.) e incluso en CPU sin problema.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag endpoints_compatible), y despliegue via Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano cabe esperar latencias muy bajas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-deu-16384 | 17.284.992 | 16.384 | de | Apache 2.0 | Version recortada, solo aleman |
| ibm-granite/granite-embedding-107m-multilingual | 106.994.304 | 250.002 | multilingue | Apache 2.0 | Modelo base, mayor cobertura idiomatica |
| Otros encoders de embeddings alemanes | no disponible | no disponible | de | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Solo soporta aleman de forma fiable; los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento multilingue se degrada.
- No es un modelo generativo: no puede usarse para chat, razonamiento ni generacion de codigo.
- Riesgo de perdida de calidad en dominios con vocabulario muy especializado (terminos tecnicos, jerga) que no aparecieron en el corpus de minado de 200.000 textos.
- No se han publicado evaluaciones cuantitativas que confirmen la equivalencia con el modelo original en aleman.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset utilizado.
- Al ser un derivado de un modelo de IBM, la trazabilidad y el mantenimiento dependen del publicador alphaedge-ai, no del equipo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-deu-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/granite-embedding-107m-16384.png
