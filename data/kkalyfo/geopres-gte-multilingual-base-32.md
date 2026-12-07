# kkalyfo/geopres-gte-multilingual-base-32

## Resumen

GeoPres projection: Alibaba-NLP/gte-multilingual-base -> 32 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo. No es un modelo de lenguaje ni un encoder de texto propiamente dicho: es un mapa lineal `W` de forma 32 x 768 entrenado con la herramienta GeoPres para proyectar embeddings producidos por el modelo `Alibaba-NLP/gte-multilingual-base` (768 dimensiones) a un espacio de solo 32 dimensiones, preservando las distancias euclideas por pares entre los embeddings originales.

El problema que resuelve es el coste de almacenamiento y de computo en busqueda vectorial y recuperacion semantica. Mantener indices densos de 768 dimensiones es caro en memoria y en latencia; comprimir esos vectores a 32 dimensiones reduce el espacio del indice en un factor de 24 y acelera las busquedas, siempre que la estructura geometrica se conserve lo suficiente para que el ranking de vecinos mas proximos no se degrade.

El proyecto se apoya en el articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y se distribuye como paquete de Python (`geopres`) con dos modos de uso: codificar texto y reducir en un solo paso, o proyectar embeddings ya calculados externamente. El backbone esta congelado y no se incluye en el repositorio, cuyo tamano es de 0.0 GB, coherente con un unico tensor de pesos de 32 x 768.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mapa lineal (proyeccion) de 32 x 768 sobre embeddings congelados de `Alibaba-NLP/gte-multilingual-base` |
| Parametros totales | 24.576 (matriz 32 x 768); el backbone no se incluye |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (depende del backbone multilingue) |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos cargables via `geopres`, libreria `geopres`) |

## Arquitectura y entrenamiento

El artefacto es una transformacion lineal post-hoc: se entrena una matriz `W` de 32 x 768 que proyecta cada embedding de 768 dimensiones del backbone a 32 dimensiones. El criterio de entrenamiento es la preservacion de distancias euclideas por pares entre los embeddings originales, es decir, un objetivo geometrico supervisado por la propia estructura del espacio de embeddings, no por etiquetas de tarea. El backbone `Alibaba-NLP/gte-multilingual-base` permanece congelado y no forma parte del repositorio.

La inferencia consiste en una unica multiplicacion matricial, lo que hace que el coste anadido sea despreciable frente a la codificacion. La model card advierte que la entrada debe ser embeddings del backbone calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; de lo contrario, la proyeccion no es valida. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, algo esperable al no tratarse de un modelo generativo.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto de 768 a 32 dimensiones mediante una proyeccion lineal entrenada.
- Preservacion de distancias euclideas por pares, orientada a mantener la calidad de la busqueda por similitud tras la compresion.
- Dos modos de uso: codificacion y reduccion en un paso (`GeoPres.embed`) o proyeccion de embeddings ya existentes (`Projection.project`).
- Proyeccion por lotes: acepta matrices de forma (n, 768) y devuelve (n, 32).
- Integracion con pipelines externos (TEI, bases de datos vectoriales, trabajos por lotes) sin necesidad de descargar el backbone.
- Capacidades linguisticas y semanticas heredadas del backbone multilingue `gte-multilingual-base`, no declaradas de forma explicita en esta ficha.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Compresion de indices vectoriales en produccion: proyectar un indice existente de embeddings `gte-multilingual-base` de 768 a 32 dimensiones reduce el espacio de almacenamiento en un factor de 24 y disminuye el ancho de banda de memoria en la busqueda por similitud, manteniendo la geometria de distancias.
- Busqueda semantica de baja latencia en CPU: con vectores de 32 dimensiones, el calculo de similitud coseno o euclidea es mucho mas barato, lo que permite servir recuperacion en hardware modesto o en el borde.
- Deduplicacion y agrupamiento de documentos a gran escala: proyectar embeddings y aplicar clustering o deteccion de near-duplicates sobre representaciones compactas para procesar corpus de millones de documentos con menos memoria.
- Sistemas de recomendacion basados en contenido: representar items y consultas en 32 dimensiones para calcular similitudes en tiempo real dentro de un servicio con presupuesto de latencia ajustado.
- Filtrado previo en pipelines RAG de dos etapas: usar la proyeccion de 32 dimensiones como recuperador rapido y recalcular con los embeddings completos solo los candidatos mas prometedores.
- Analitica y visualizacion de embeddings: reducir a 32 dimensiones antes de aplicar tecnicas de visualizacion o modelos downstream ligeros, conservando la estructura de distancias mejor que una reduccion no supervisada.
- Migracion de infraestructura vectorial: reutilizar embeddings ya calculados y almacenados, aplicando la matriz de proyeccion sin volver a codificar el corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para la proyeccion: practicamente nula; la matriz de 32 x 768 ocupa unos 98 KB en fp32 (24.576 parametros x 4 bytes).
- VRAM para el pipeline completo: la determina el backbone `Alibaba-NLP/gte-multilingual-base` (encoder de ~300 M de parametros), no esta proyeccion; en fp16 se situa en torno a 0,6-1 GB de pesos, mas activaciones segun longitud de secuencia y tamano de lote.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para el backbone; la proyeccion en si puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`) para la proyeccion; el backbone puede servirse con Text Embeddings Inference (TEI), vLLM u otros servidores de embeddings, y la matriz aplicarse despues sobre los vectores devueltos.
- Latencia y throughput: no disponible; la proyeccion anade una unica multiplicacion matricial por lote, de coste despreciable frente a la codificacion.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Backbone requerido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geopres-gte-multilingual-base-32 (este) | proyeccion lineal post-hoc | 32 | `gte-multilingual-base` | no disponible | Hugging Face, paquete `geopres` |
| Backbone `Alibaba-NLP/gte-multilingual-base` | encoder de embeddings | 768 | no aplica | no disponible en esta ficha | Hugging Face |
| Reduccion via PCA post-hoc | proyeccion lineal no supervisada | configurable | cualquiera | depende de la implementacion | generica |
| Matryoshka Representation Learning (modelos MRL) | embeddings truncables entrenados | multiples (p. ej. 64-768) | integrado en el modelo | depende del modelo | Hugging Face |

La diferencia frente a PCA es que GeoPres optimiza explicitamente la preservacion de distancias por pares, y frente a MRL que aqui la reduccion es post-hoc y no requiere reentrenar el encoder.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts; solo transforma vectores.
- Solo es valido para embeddings de `Alibaba-NLP/gte-multilingual-base` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; otra configuracion invalida la proyeccion.
- La compresion de 768 a 32 dimensiones es agresiva (factor 24) y puede degradar la precision del ranking de vecinos mas proximos en tareas exigentes; conviene validar la recall en el corpus concreto antes de adoptarla en produccion.
- Licencia no declarada: no hay garantia explicita de uso comercial; debe verificarse antes de desplegar.
- Idiomas soportados no declarados en esta ficha; dependen del backbone multilingue.
- Repositorio con 53 descargas y 0 likes: proyecto muy reciente (creado en noviembre de 2026) y con poca validacion externa.
- El backbone no se incluye en el repositorio; hay que descargarlo por separado para el modo de codificacion completa.
- Al ser una transformacion lineal fija, no se adapta a dominios nuevos ni a cambios en la distribucion de los embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-32
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Paper (EACL 2027): https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
