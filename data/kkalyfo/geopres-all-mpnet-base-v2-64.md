# kkalyfo/geopres-all-mpnet-base-v2-64

## Resumen

GeoPres projection es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo (Konstantinos Kalyfommatos) bajo el identificador `kkalyfo/geopres-all-mpnet-base-v2-64`. No es un modelo de lenguaje ni un encoder autonomo: es una matriz lineal `W` de 64 x 768 entrenada para proyectar los embeddings de 768 dimensiones producidos por `sentence-transformers/all-mpnet-base-v2` a un espacio de 64 dimensiones, preservando las distancias euclideas por pares entre los vectores originales.

El problema que aborda es el coste de almacenamiento y de computo asociado a los embeddings de alta dimensionalidad en sistemas de recuperacion y busqueda semantica. Reducir de 768 a 64 dimensiones implica una compresion de 12x en el volumen de los vectores indexados, lo que abarata el almacenamiento en bases de datos vectoriales y acelera las busquedas por similitud, con la contrapartida de una perdida controlada de informacion geometrica.

La relevancia del artefacto es metodologica: frente a alternativas post-hoc como PCA o UMAP, GeoPres optimiza explicitamente la preservacion de distancias, y el trabajo esta respaldado por el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). El backbone esta congelado y no se incluye en el repositorio, que ocupa 0.0 GB; la inferencia consiste en una unica multiplicacion de matrices.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 64 x 768) sobre embeddings congelados de all-mpnet-base-v2 |
| Parametros totales | 49.152 (matriz de proyeccion); el backbone no se incluye |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga via libreria `geopres` con `from_pretrained`) |

## Arquitectura y entrenamiento

El artefacto es una transformacion lineal aprendida `W` de 64 x 768 que mapea el espacio de embeddings de 768 dimensiones de `sentence-transformers/all-mpnet-base-v2` a un espacio de 64 dimensiones. El backbone MPNet subyacente esta congelado y no forma parte del repositorio: la model card indica explicitamente que no se incluye y que la inferencia se reduce a una multiplicacion de matrices. El entrenamiento de `W` se realizo con la herramienta GeoPres, cuyo objetivo es preservar las distancias euclideas por pares entre los embeddings originales, en lugar de optimizar una reconstruccion tipo PCA.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO, algo esperable al tratarse de una proyeccion y no de un modelo generativo. La innovacion destacable es el propio metodo GeoPres: una reduccion post-hoc que prioriza la fidelidad geometrica del espacio comprimido, respaldada por el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). La entrada debe calcularse con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento.

## Capacidades

- Proyeccion de embeddings: transforma vectores de 768 dimensiones de all-mpnet-base-v2 en vectores de 64 dimensiones.
- Preservacion de distancias: mantiene las distancias euclideas por pares entre embeddings, lo que conserva la estructura de similitud para tareas de recuperacion.
- Encoder integrado: la clase `GeoPres` permite pasar texto directamente y obtener el embedding reducido en una sola llamada.
- Proyeccion desacoplada: la clase `Projection` permite reducir embeddings ya calculados (por ejemplo, procedentes de TEI o de una base de datos vectorial) sin descargar el backbone.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.
- Capacidades multilingues: no disponibles; dependen del backbone all-mpnet-base-v2, no declaradas en la model card.

## Casos de uso

- Busqueda semantica a gran escala: indexar los embeddings comprimidos a 64 dimensiones en una base de datos vectorial reduce el almacenamiento 12x y acelera el calculo de similitudes, manteniendo la estructura de distancias gracias al objetivo de entrenamiento.
- Deduplicacion de documentos: comparar pares de embeddings reducidos para detectar contenido duplicado o casi duplicado en corpus grandes, con menor coste de memoria que usando los vectores de 768 dimensiones.
- Clustering y topic modeling: agrupar embeddings de 64 dimensiones con k-means o HDBSCAN es mas rapido y menos sensible a la maldicion de la dimensionalidad que operar en 768 dimensiones.
- Recomendacion por similitud de contenido: calcular vecinos mas cercanos entre items descritos textualmente usando los vectores reducidos, adecuado para catalogos con millones de entradas.
- Clasificacion ligera downstream: alimentar un clasificador lineal o una regresion logistica con embeddings de 64 dimensiones, reduciendo el numero de parametros del cabezal y el coste de entrenamiento.
- Migracion incremental de pipelines: usar `Projection` para recomprimir embeddings ya almacenados en una base de datos vectorial sin reencodificar el corpus completo, siempre que se hayan generado con all-mpnet-base-v2 y el mismo preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para la proyeccion: despreciable; la matriz de 64 x 768 ocupa unos 49.152 parametros (menos de 1 MB en fp32).
- VRAM para el backbone: all-mpnet-base-v2 ronda los 110 millones de parametros, aproximadamente 0,4 GB en fp32 y 0,2 GB en fp16, mas el coste de activaciones.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) es suficiente para el backbone; la proyeccion en si puede ejecutarse en CPU.
- Cabe en GPU consumer: si, tanto el backbone como la proyeccion.
- Opciones de despliegue: libreria `geopres` (`pip install geopres`); el backbone puede servirse con Text Embeddings Inference (TEI) y aplicar despues `Projection.project` sobre los vectores devueltos.
- Latencia y throughput: no disponibles; al ser una multiplicacion de matrices, el coste de la proyeccion es marginal frente al del encoder.

## Comparativa con modelos similares

| Modelo / metodo | Dimension de salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoPres all-mpnet-base-v2-64 | 64 | Proyeccion lineal entrenada para preservar distancias | no disponible | Hugging Face, PyPI |
| PCA post-hoc sobre all-mpnet-base-v2 | configurable (64) | Reduccion lineal no supervisada | no aplica | scikit-learn |
| UMAP post-hoc sobre all-mpnet-base-v2 | configurable (64) | Reduccion no lineal | no aplica | umap-learn |
| Matryoshka Representation Learning (modelos MRL) | multiples (64 a 768) | Entrenamiento del encoder con dimensiones anidadas | segun modelo | Hugging Face |

La diferencia principal frente a PCA y UMAP es que GeoPres optimiza explicitamente la preservacion de distancias euclideas por pares; frente a MRL, GeoPres es una reduccion post-hoc que no requiere reentrenar el encoder. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del backbone: la entrada debe ser embeddings de `sentence-transformers/all-mpnet-base-v2` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion degrada la preservacion de distancias.
- Perdida de informacion: la compresion de 768 a 64 dimensiones descarta capacidad representacional; tareas que dependan de matices finos pueden verse afectadas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no declarados: el comportamiento multilingue depende del backbone y no esta documentado para este artefacto.
- Sin datos de benchmarks: no hay evidencia publicada en la model card sobre la calidad de la preservacion de distancias en tareas downstream concretas.
- Trazabilidad limitada: 52 descargas y 0 likes en el momento de la consulta; el paper asociado esta fechado en EACL 2027, por lo que la validacion por pares puede no estar consolidada.
- No es un modelo generativo: no debe emplearse para generacion de texto, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-64
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Paper (OpenReview): https://openreview.net/forum?id=vAWo3CIzqp
- Repositorio de codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
