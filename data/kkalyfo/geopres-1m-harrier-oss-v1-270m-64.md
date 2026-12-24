# kkalyfo/geopres-1m-harrier-oss-v1-270m-64

## Resumen

GeoPres 1M Harrier OSS v1 270M 64 es una matriz de proyección lineal de 64 × 640 entrenada con el método GeoPres para reducir de 640 a 64 dimensiones los embeddings generados por el modelo `microsoft/harrier-oss-v1-270m`. No es un modelo de lenguaje en sí: es un adaptador post-hoc que se aplica sobre embeddings ya calculados con el backbone congelado de Microsoft. Lo publica el usuario `kkalyfo`, autor del repositorio GeoPres, y acompaña al articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (arXiv:2612.29450, EACL 2027).

El problema que resuelve es el coste de almacenar y consultar embeddings de 640 dimensiones en indices vectoriales: la proyeccion permite reducir 10 veces el numero de dimensiones con una unica multiplicacion matricial (640 → 64) manteniendo las distancias euclideas por pares del espacio original. Es relevante en recuperacion semantica, RAG y busqueda vectorial a gran escala, donde la memoria y el ancho de banda del indice dominan el coste.

Esta variante concreta se ha entrenado con 1 millon de puntos en lugar de los 10 millones empleados en el articulo, segun indica la propia model card. El repositorio de Hugging Face tiene un tamano de 0,0 GB, es decir, solo contiene la matriz y su configuracion, sin los pesos del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 64 × 640) sobre embeddings congelados de `microsoft/harrier-oss-v1-270m` |
| Parametros totales | 40.960 (matriz 64 × 640); el backbone no esta incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card no lo explicita; el repo ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El componente es una transformacion lineal `W` de 640 a 64 dimensiones, entrenada con GeoPres (repositorio `konstantinoskalyfommatos/geopres`, paquete `pip install geopres`) para preservar las distancias euclideas por pares entre embeddings del backbone `microsoft/harrier-oss-v1-270m`. El backbone permanece congelado y no se distribuye dentro del repositorio: en inferencia solo se ejecuta una multiplicacion de matrices.

El entrenamiento de esta variante usa 1 millon de puntos de datos, frente a los 10 millones del articulo original, tal como advierte la model card. No se detalla en la informacion disponible la composicion del dataset, el regimen de optimizacion ni si se aplico algun ajuste posterior. El modelo se invoca mediante la libreria `geopres` (integrada en el Hub como `library_name: geopres`), con dos modos: `GeoPres` para codificar texto y reducir en un solo paso, y `Projection` para proyectar embeddings ya existentes.

## Capacidades

- Reduccion de dimensionalidad de embeddings: transforma vectores de 640 a 64 dimensiones mediante una unica multiplicacion matricial.
- Preservacion de distancias: la matriz se entrena para conservar las distancias euclideas por pares del espacio original.
- Proyeccion de embeddings existentes: `Projection.project` transforma tensores `(n, 640)` a `(n, 64)` sin descargar el backbone ni volver a codificar texto.
- Pipeline integrado de codificacion: `GeoPres.embed` codifica texto y reduce en una sola llamada si se dispone del backbone.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: no es un LLM, es una matriz de proyeccion.
- Requisito de compatibilidad estricto: la entrada debe ser embeddings de `microsoft/harrier-oss-v1-270m` calculados con el mismo pooling, normalizacion y prefijos usados en el entrenamiento.

## Casos de uso

- Reduccion de indices vectoriales en producción: sustituir en un indice (FAISS, Qdrant, Milvus, pgvector) los vectores de 640 dimensiones por vectores de 64 reduce el uso de memoria y disco aproximadamente 10x y acelera la busqueda, manteniendo la estructura de distancias del espacio original.
- Sistemas RAG a gran escala: en un pipeline que ya usa `microsoft/harrier-oss-v1-270m` como recuperador, aplicar `Projection.project` a los embeddings almacenados sin re-codificar el corpus, solo re-proyectando una vez el indice.
- Reduccion de coste de almacenamiento en bases de datos: en un batch job que persiste millones de embeddings en un vector store, este modelo permite la migracion dimension a dimension (640 → 64) sin cambiar el modelo de embeddings ni el pipeline de ingesta.
- Experimentacion academica de reduccion de dimensionalidad: el articulo y su codigo permiten reproducir el estudio comparativo de metodos post-hoc (PCA, proyecciones entrenadas, cuantizacion) usando esta matriz de 40.960 parametros como baseline.
- Busqueda semantica en entornos con memoria limitada: en despliegues en dispositivo o contenedores con RAM acotada, la proyeccion permite mantener el indice en memoria donde los vectores de 640 dimensiones no cabrian.
- Integracion en servicios de inferencia existentes (TEI, jobs de calculo): como `Projection` solo necesita la matriz, puede aplicarse a embeddings previamente calculados en cualquier servicio, sin descargar el backbone en el nodo de proyeccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para la proyeccion: despreciable; la matriz ocupa aproximadamente 40.960 valores (del orden de 160 KB en fp32), cabe en CPU y en cualquier GPU.
- VRAM del backbone (solo si se usa el modo `GeoPres.embed`): `microsoft/harrier-oss-v1-270m` tiene 270 millones de parametros; no se especifica cuantizacion en la informacion disponible, por lo que la VRAM exacta debe consultarse en la model card del backbone.
- GPU recomendadas: la proyeccion no requiere GPU dedicada; el backbone es de tamano 270M, apto para GPU consumer tipo RTX 3060, 4060, 4090 o incluso inferencia en CPU.
- Despliegue: la proyeccion se invoca con la libreria `geopres` (`GeoPres.from_pretrained` o `Projection.from_pretrained`). No se mencionan integraciones con vLLM, llama.cpp, Ollama, TGI ni formatos GGUF en la informacion disponible.
- Latencia y throughput: no se han publicado cifras; la model card indica que la inferencia de la proyeccion es una unica multiplicacion de matrices.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoPres 1M Harrier OSS v1 270M 64 (`kkalyfo`) | 40.960 (matriz 64 × 640) | 64 | no disponible | no disponible | Hugging Face + PyPI (`geopres`) |
| `microsoft/harrier-oss-v1-270m` (backbone sin reducir) | 270M | 640 | no disponible | no disponible | Hugging Face |
| Alternativas post-hoc (PCA, random projection, Matryoshka) | no disponible | configurable | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos para comparar el rendimiento de retencion de distancia de esta proyeccion frente a PCA, proyecciones aleatorias u otras tecnicas; la model card solo remite al articulo arXiv:2612.29450 para las comparaciones del metodo radical.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de texto; solo sirve para proyectar embeddings de 640 a 64 dimensiones. No genera texto ni tiene capacidades multiplas nonlinearas.
- Dependencia estricta del backbone: la proyeccion solo es valida para embeddings de `microsoft/harrier-oss-v1-270m` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; usarla con otro modelo o con otra configuracion de codificacion produce resultados sin sentido.
- Variante reducida: entrenada con 1 millon de puntos en lugar de los 10 millones del articulo, por lo que la retencion de distancias puede ser inferior a la reportada en el paper.
- Licencia no disponible: no se ha declarado la licencia en el repositorio, por lo que no puede asumirse su uso comercial sin contacto previo con el autor.
- Idiomas no disponibles: aunque hereda el comportamiento multilengue del backbone, la informacion del repositorio no lo especifica.
- Repositorio sin descargas ni likes (0 en ambos contadores) en el momento de la consulta, lo que indica una publicacion muy reciente (24 de diciembre de 2026) y sin validacion externa por la comunidad; fiarse de la calidad del metodo solo por el articulo.
- Riesgo de perdida adicional de informacion al aplicar una proyeccion lineal (aunque optimizada para preservar distancias) sobre embeddings que ya son una compresion del texto original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-harrier-oss-v1-270m-64
- Backbone: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Articulo: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete en PyPI: https://pypi.org/project/geopres/
