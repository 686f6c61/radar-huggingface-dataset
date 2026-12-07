# kkalyfo/geopres-qwen3-embedding-0.6b-64

## Resumen

GeoPres projection: Qwen/Qwen3-Embedding-0.6B -> 64 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo (Konstantinos Kalyfommatos) bajo el identificador `kkalyfo/geopres-qwen3-embedding-0.6b-64`. No es un modelo de lenguaje ni un modelo de embeddings autonomo: es una matriz de proyeccion lineal `W` de 64 x 1024 entrenada con la libreria GeoPres para preservar las distancias euclideas por pares entre los embeddings producidos por `Qwen/Qwen3-Embedding-0.6B`.

El problema que resuelve es el coste de almacenar y consultar embeddings de 1024 dimensiones en bases de datos vectoriales. Al proyectar a 64 dimensiones se reduce el espacio de almacenamiento y el coste computacional de la busqueda por similitud en un factor de 16, manteniendo la estructura geometrica del espacio original. El backbone Qwen3-Embedding-0.6B permanece congelado y no se incluye en el repositorio; la inferencia consiste en una unica multiplicacion de matrices.

Es relevante para equipos que ya operan un pipeline de recuperacion con Qwen3-Embedding-0.6B y necesitan abaratar almacenamiento o latencia sin reentrenar el modelo base. El trabajo subyacente se describe en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). El repositorio tiene un tamano de 0.0 GB, lo que es coherente con un unico tensor de pesos de 64 x 1024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal post-hoc (matriz `W` de 64 x 1024); no es un transformer |
| Parametros totales | 65.536 (64 x 1024), mas los sesgos si los hubiera; no disponible el detalle exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; hereda la del backbone Qwen3-Embedding-0.6B, no disponible en esta ficha |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (depende del backbone Qwen3-Embedding-0.6B) |
| Licencia | No disponible |
| Formato de pesos | Pesos cargables via `geopres` (`from_pretrained`); formato de fichero no especificado, no disponible |

## Arquitectura y entrenamiento

El artefacto es una transformacion lineal `W` que mapea embeddings de 1024 dimensiones a 64 dimensiones. Se entrena con la metodologia GeoPres, cuyo objetivo es preservar las distancias euclideas por pares del espacio original, a diferencia de reducciones como PCA o proyecciones aleatorias que no optimizan explicitamente esa preservacion. El backbone `Qwen/Qwen3-Embedding-0.6B` se mantiene congelado y no forma parte del repositorio: la proyeccion se aplica sobre embeddings ya calculados.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de regularizacion o validacion cruzada. El unico detalle tecnico confirmado es la dimension de entrada (1024) y de salida (64), y que la inferencia es una unica multiplicacion de matrices. La model card advierte que la entrada debe calcularse con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento, lo que implica que un uso incorrecto del backbone degrada la calidad de la proyeccion.

## Capacidades

- Reduccion de dimensionalidad de embeddings de 1024 a 64 dimensiones preservando distancias euclideas por pares.
- Dos modos de uso: `GeoPres.from_pretrained(...).embed([...])` codifica texto y reduce en un paso; `Projection.from_pretrained(...).project(embeddings)` reduce embeddings ya calculados sin descargar el backbone.
- Compatible con embeddings provenientes de TEI, bases de datos vectoriales o trabajos por lotes, siempre que procedan de Qwen3-Embedding-0.6B con el mismo preprocesado.
- No genera texto, no razona, no ejecuta codigo ni soporta tool calling: es exclusivamente un componente de post-procesado de embeddings.
- No tiene capacidades multilingues propias; hereda las del backbone.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reduccion de costes de almacenamiento en bases de datos vectoriales: proyectar a 64 dimensiones reduce el espacio por vector en un factor de 16 respecto a 1024, lo que abarata el almacenamiento en indices como FAISS, Qdrant o pgvector en colecciones de millones de documentos.
- Aceleracion de busqueda por similitud: la distancia euclidea sobre 64 dimensiones es mas barata de calcular que sobre 1024, lo que reduce la latencia de consultas en recuperacion densa a gran escala.
- Pipelines existentes con Qwen3-Embedding-0.6B: si ya se generan embeddings con ese backbone, se puede aplicar la proyeccion sin reentrenar ni cambiar el modelo base, usando `Projection.project` sobre los vectores almacenados o en vuelo.
- Despliegue en entornos con memoria limitada: al no requerir el backbone para proyectar, se puede separar el calculo de embeddings (servicio TEI) de la reduccion (proceso ligero con la matriz de 64 x 1024).
- Deduplicacion y clustering de documentos: las distancias preservadas permiten agrupar documentos por similitud semantica sobre vectores de 64 dimensiones, reduciendo el coste de algoritmos como k-means o DBSCAN sobre grandes corpus.
- Experimentacion en investigacion sobre reduccion post-hoc: el artefacto sirve como referencia reproducible para comparar GeoPres con PCA, UMAP o proyecciones aleatorias sobre el mismo backbone, dado que el paper esta publicado en EACL 2027.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable para la proyeccion sola (matriz de 64 x 1024, del orden de 256 KB en float32); el coste real depende del backbone Qwen3-Embedding-0.6B si se usa el modo `embed`.
- GPU recomendadas: cualquier GPU consumer sirve para la proyeccion; para el backbone de 0.6B, una RTX 4090 o superior es suficiente, y tambien una GPU de 8-16 GB.
- Cabe en GPU consumer: si, tanto la proyeccion como el backbone de 0.6B.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`); el backbone puede servirse con TEI, vLLM u otro servidor de embeddings y la proyeccion aplicarse por separado.
- Latencia y throughput: no disponibles; al ser una multiplicacion de matrices, la proyeccion anade un coste marginal frente al calculo del embedding del backbone.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-qwen3-embedding-0.6b-64 | Proyeccion lineal post-hoc | 64 | 65.536 (matriz) | No disponible | Hugging Face, paquete geopres |
| PCA sobre Qwen3-Embedding-0.6B | Reduccion lineal estadistica | Configurable (p. ej. 64) | Ninguno (se ajusta por SVD) | Depende del backbone | Implementacion propia |
| Proyeccion aleatoria (Johnson-Lindenstrauss) | Reduccion lineal aleatoria | Configurable | Ninguno | Ninguna | Implementacion propia |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; el paper de GeoPres (EACL 2027) es la referencia para evaluar la preservacion de distancias frente a PCA y proyecciones aleatorias.

## Limitaciones y advertencias

- Solo es valido para embeddings de `Qwen/Qwen3-Embedding-0.6B` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion en el preprocesado invalida la proyeccion.
- No es un modelo autonomo: sin el backbone no produce embeddings a partir de texto.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del backbone Qwen3-Embedding-0.6B por separado.
- La reduccion a 64 dimensiones puede degradar la calidad de recuperacion en tareas que dependan de matices finos; no se han publicado metricas de recall o nDCG en esta ficha.
- El repositorio tiene 57 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente nula.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma propias; estos dependen enteramente del backbone.
- La fecha de creacion indicada (2026-11-23) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-qwen3-embedding-0.6b-64
- Backbone: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
