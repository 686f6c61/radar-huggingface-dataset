# kkalyfo/geopres-gte-multilingual-base-256

## Resumen

`kkalyfo/geopres-gte-multilingual-base-256` es un artefacto de reduccion de dimensionalidad, no un modelo de lenguaje completo: se trata de un mapa lineal `W` de 256 x 768 entrenado con el metodo GeoPres para proyectar los embeddings de 768 dimensiones del modelo `Alibaba-NLP/gte-multilingual-base` a un espacio de 256 dimensiones, preservando las distancias euclideas por pares entre vectores. Lo publica el autor kkalyfo (Konstantinos Kalyfommatos) junto al articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y la libreria `geopres` disponible en PyPI.

La relevancia practica esta en el ahorro de almacenamiento y coste de busqueda vectorial: reducir de 768 a 256 dimensiones multiplica por tres la compresion del indice y acelera las operaciones de distancia, con un control explicito de la distorsion geometrica gracias al objetivo de preservacion de distancias de GeoPres. El backbone no se incluye en el repositorio (0,0 GB): es un modelo congelado que solo se descarga si se usa la API de codificacion de texto de la libreria.

El repositorio tiene un uso muy bajo (37 descargas, 0 likes, creado en noviembre de 2026) y la model card no declara licencia, idiomas ni pipeline, por lo que la evaluacion en produccion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyeccion matricial) 256 x 768 entrenado sobre embeddings congelados del backbone `Alibaba-NLP/gte-multilingual-base` |
| Parametros totales | 256 x 768 = 196.608 pesos en la matriz de proyeccion (no disponible el numero exacto de parametros del backbone, que no se incluye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del backbone `Alibaba-NLP/gte-multilingual-base` segun su propia documentacion |
| Tipos de cuantizacion | no disponible; la proyeccion es una multiplicacion matricial que admite precision reducida (fp16/bf16/fp32) sin cuantizacion especifica documentada |
| Idiomas soportados | no disponible (en la practica, los del backbone multilingue `gte-multilingual-base`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se declara safetensors ni GGUF); el paquete `geopres` carga los pesos con `from_pretrained` |

## Arquitectura y entrenamiento

El componente publicado es una capa de proyeccion lineal de rango 256 que actua sobre embeddings de 768 dimensiones. El entrenamiento se realizo con GeoPres, cuyo objetivo es preservar las distancias euclideas por pares del espacio original de embeddings: en lugar de optimizar una tarea supervisada concreta (recuperacion, clasificacion), se entrena la matriz `W` para minimizar la distorsion de la geometria de los vectores. El backbone `Alibaba-NLP/gte-multilingual-base` permanece congelado y no se descarga cuando solo se aplica la matriz a embeddings ya calculados.

La model card indica que las entradas deben ser embeddings producidos por `Alibaba-NLP/gte-multilingual-base` con exactamente el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion en ese pipeline invalida la equivalencia geometrica aprendida. La inferencia consiste en una unica multiplicacion matricial, de coste despreciable frente a la codificacion (768 x 256 por vector). No se documenta en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se uso alineacion por RLHF/DPO, lo cual no resulta aplicable a un mapa de proyeccion.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto de 768 a 256 dimensiones mediante una matriz lineal.
- Preservacion de distancias euclideas por pares, orientada a mantener la estructura de vecindades del espacio original.
- API de codificacion end-to-end: `GeoPres.from_pretrained(...)` descarga tambien el backbone y expone `model.embed(textos)`, que devuelve tensores de forma (n, 256).
- API de proyeccion independiente: `Projection.from_pretrained(...)` aplica `project(embeddings)` sobre matrices (n, 768) ya existentes, sin descargar ni cargar el backbone.
- Encajable entre un servicio de embeddings (TEI, base de datos vectorial, proceso por lotes) y el indice, sin reindexar en tiempo real.
- No realiza generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio.
- Capacidades multilingues: no declaradas en la model card; dependen del backbone `gte-multilingual-base` (no disponible como dato del repositorio).

## Casos de uso

- Busqueda semantica sobre corpus multilingues: se codifica el texto con el backbone `gte-multilingual-base`, se proyecta a 256 dimensiones con `Projection.project` y se indexa; el indice ocupa aproximadamente un tercio que el de 768 dimensiones, y la geometria de vecindades se conserva segun el objetivo de GeoPres.
- Recuperacion aumentada (RAG) en produccion: sustituir embeddings de 768 por su proyeccion de 256 reduce la memoria del indice FAISS/pgvector/HNSW y el coste de la distancia coseno o euclidea, manteniendo el pipeline de codificacion intacto.
- Reprocesado de indices existentes sin re-codificar: si ya se dispone de vectores (n, 768) de `gte-multilingual-base` almacenados, `Projection.project` permite generar el indice reducido en una pasada de CPU, sin volver a pasar textos por el encoder.
- Clustering y deduplicacion de documentos: la preservacion de distancias por pares hace las metricas de similitud mas estables entre el espacio original y el proyectado, util para agrupar noticias, tickets o registros duplicados con algoritmos de clustering sobre 256 dimensiones.
- Clasificacion y regresion sobre embeddings: encadenar la proyeccion a un clasificador ligero (regresion logistica, MLP) reduce el numero de entradas del clasificador y el coste de entrenamiento, manteniendo la informacion geometrica relevante.
- Sistemas con presupuesto de memoria o de ancho de banda reducido: entornos edge, contenedores con limite de RAM o cargas por lotes sobre vectores en los que un factor 3 en el tamano del vector traduce directamente en latencia de transferencia y de lectura de disco.
- Filtrado por similitud a gran escala: en deduplicacion de datasets de entrenamiento, la proyeccion a 256 dimensiones acelera el paso de pares candidatos antes de una verificacion mas precisa en el espacio de 768.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La matriz de proyeccion ocupa 196.608 pesos (unos 0,8 MB en fp32 y 0,4 MB en fp16/bf16), por lo que la proyeccion sola cabe en CPU y no requiere GPU.
- Para la API `GeoPres.from_pretrained` y `embed()`, los requisitos son los del backbone `Alibaba-NLP/gte-multilingual-base`, no declarados en la informacion disponible.
- La API `Projection` elimina la necesidad de cargar el backbone y puede ejecutarse por lotes en CPU o heterogenea con NumPy/PyTorch.
- Opciones de despliegue: libreria `geopres` (PyPI); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; el backbone es congelado y la inferencia de la proyeccion es una unica multiplicacion matricial.
- GPU recomendadas: no aplicable para la proyeccion; para el backbone, no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del vector | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `kkalyfo/geopres-gte-multilingual-base-256` | 196.608 pesos en la matriz (backbone aparte) | 256 | no disponible | no disponible | Publicado en HF, 37 descargas |
| `Alibaba-NLP/gte-multilingual-base` (backbone original) | no disponible | 768 | no disponible en esta ficha | no disponible | Dependencia obligatoria, modelo congelado |
| Alternativas de reduccion post-hoc (PCA, Matryoshka, etc.) | no disponible | 256 (tipico) | no disponible | no disponible en esta informacion | No disponibles como comparativa verificada |

No se dispone de datos verificados de benchmarks ni de licencia para ninguna de las alternativas, de modo que la comparativa cuantitativa no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no declara licencia; no puede asumirse uso comercial sin confirmarlo con el autor.
- Es una proyeccion, no un codificador: no acepta texto directamente si no se dispone del backbone `Alibaba-NLP/gte-multilingual-base`.
- La validez de la proyeccion depende de replicar exactamente el pipeline de embeddings del backbone (pooling, normalizacion y prefijos) empleado en el entrenamiento; cambiarlo degrada la preservacion de distancias.
- La reduccion a 256 dimensiones es necesariamente con perdida: se preservan distancias por pares, pero no hay garantia de que tareas especificas (clasificacion fina, recuperacion de cola larga) se mantengan sin evaluacion propia.
- No hay benchmarks publicados, ni metricas de recuperacion, ni evaluacion multilingue en la informacion disponible.
- Uso muy bajo y modelo reciente (creado en noviembre de 2026): sin validacion de terceros ni soporte activo documentado.
- La model card no declara idiomas, tamano de contexto ni requisitos; cualquier uso en produccion debe acompanarse de una evaluacion en el dominio concreto.
- Posibles sesgos heredados de los datos de entrenamiento del backbone y de la seleccion de pares usados para entrenar la matriz; no se documenta la composicion del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-256
- Articulo (arXiv 2612.29450, EACL 2027): https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete en PyPI: https://pypi.org/project/geopres/
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
