# kkalyfo/geopres-1m-harrier-oss-v1-270m-128

## Resumen

`kkalyfo/geopres-1m-harrier-oss-v1-270m-128` no es un modelo de lenguaje propiamente dicho, sino una proyeccion lineal entrenada con la metodologia GeoPres para reducir la dimensionalidad de los embeddings producidos por `microsoft/harrier-oss-v1-270m`. El artefacto consiste en una matriz `W` de 128 x 640 que comprime vectores de 640 dimensiones a 128 preservando las distancias euclideas por pares entre ellos, es decir, la geometria del espacio de embeddings original.

Lo publica el usuario de Hugging Face `kkalyfo` en el contexto del trabajo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (preprint arXiv:2612.29450, aceptado en EACL 2027). Su relevancia practica es directa: reduciendo la dimension de 640 a 128 se obtienen indices vectoriales aproximadamente cinco veces mas pequenos y busquedas mas rapidas, con perdida geometrica controlada por entrenamiento, sin necesidad de reentrenar ni modificar el modelo backbone.

La version publicada se entreno con 1 millon de puntos de datos en lugar de los 10 millones empleados en el articulo, segun advierte el propio autor en la model card. El backbone permanece congelado y no se distribuye en este repositorio; el repositorio ocupa 0.0 GB, lo que es coherente con contener unicamente la matriz de proyeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal post-hoc (matriz W de 128 x 640 sobre embeddings congelados de `microsoft/harrier-oss-v1-270m`) |
| Parametros totales | 81.920 valores en la matriz de proyeccion (128 x 640); el backbone no esta incluido en el repositorio |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del backbone `harrier-oss-v1-270m`, no especificada en la informacion disponible) |
| Tipos de cuantizacion | no disponible (la inferencia es un unico producto matricial; la cuantizacion de la matriz no se documenta) |
| Idiomas soportados | no disponibles (dependen del backbone encoder, no documentados en la ficha) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se indica si es safetensors, .npy u otro); se carga mediante `geopres.Projection.from_pretrained` / `geopres.GeoPres.from_pretrained` |

## Arquitectura y entrenamiento

El componente es una transformacion lineal `W` que mapea un vector de 640 dimensiones a uno de 128. Se entrena de forma supervisada para que las distancias euclideas por pares en el espacio reducido reproduzcan las del espacio original de 640 dimensiones. No hay capas no lineales, ni atencion, ni parametros entrenables adicionales: la inferencia es literalmente una multiplicacion de matrices.

El proceso de entrenamiento utiliza embeddings de `microsoft/harrier-oss-v1-270m` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento, tal como advierte la model card. La version publicada emplea 1 millon de puntos frente a los 10 millones del articulo, una diferencia que conviene tener en cuenta al evaluar la fidelidad geometrica alcanzada. El backbone esta congelado y no se descarga cuando se usa solo la clase `Projection`, lo que permite proyectar embeddings ya existentes (generados por TEI, una base de datos vectorial o un proceso batch) sin coste de codificacion adicional.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto de 640 a 128 dimensiones preservando distancias euclideas por pares.
- Proyeccion de lotes de embeddings ya calculados (`Projection.project`, de `(n, 640)` a `(n, 128)`) sin descargar ni ejecutar el backbone.
- Codificacion y reduccion en una sola llamada mediante `GeoPres.embed`, que orquesta el backbone (descargado aparte) y la proyeccion.
- Compatibilidad con pipelines de embeddings existentes: TEI, bases de datos vectoriales y trabajos batch, siempre que los vectores de entrada provengan de `microsoft/harrier-oss-v1-270m` con el mismo preprocesado.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de pensamiento: es exclusivamente una transformacion de vectores.

## Casos de uso

- Compresion de indices vectoriales en produccion: proyectar embeddings ya almacenados de 640 a 128 dimensiones reduce el consumo de memoria en torno a un 80% y acelera las busquedas de similitud, manteniendo la geometria de distancias por construccion.
- Busqueda semantica y RAG a gran escala: aplicar `Projection.project` sobre un indice existente generado con `harrier-oss-v1-270m` para desplegar un indice compacto sin reindexar desde cero, siempre que los vectores consulta se proyecten con la misma matriz.
- Sistemas con presupuesto de memoria limitado en el borde: integrar el vector de 128 dimensiones en aplicaciones cliente o dispositivos con poca RAM donde almacenar 640 flotantes por documento resulta inviable.
- Reclasificacion y deduplicacion de corpus: comparar pares de documentos mediante distancias en el espacio reducido, aprovechando que el entrenamiento minimiza la distorsion de distancias por pares.
- Clustering y visualizacion de embeddings: usar la representacion de 128 dimensiones como entrada a algoritmos de agrupacion (k-means, HDBSCAN) o a reducciones posteriores como UMAP, con coste computacional menor que trabajar sobre 640 dimensiones.
- Evaluacion comparativa de backbones de embeddings: aplicar la misma metodologia de proyeccion a distintos modelos y medir la degradacion por pares para decidir que encoder conviene en un sistema existente.
- Actualizacion incremental de indices: al ser la proyeccion una matriz fija, los nuevos documentos se proyectan a coste despreciable durante la ingesta sin volver a ejecutar el backbone si los embeddings ya se generaron en otro sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de fidelidad geometrica de la proyeccion estimada con 1 millon de puntos, ni comparaciones con otros metodos de reduccion de dimensionalidad (PCA, reduccion aleatoria o MetaEmbeddings).

## Requisitos de hardware

- VRAM estimada para inferencia: la proyeccion en si ocupa 81.920 valores, es decir, aproximadamente 328 KB en float32 o 164 KB en float16; puede ejecutarse en CPU sin GPU.
- GPU recomendadas: innecesaria para el componente de proyeccion. Si se usa `GeoPres.embed`, el coste lo determina el backbone `microsoft/harrier-oss-v1-270m` y su encoder correspondiente.
- Encaje en GPU de consumo: la matriz cabe en cualquier dispositivo, incluidos CPU y GPU integradas; la codificacion con el backbone de 270 millones de parametros depende del modelo base.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`) con `GeoPres.from_pretrained` o `Projection.from_pretrained`. Solo se documenta esa via; para el backbone asociado la model card no menciona vLLM, Ollama, llama.cpp ni TGI.
- Latencia y throughput: no se han publicado datos. Al tratarse de un unico producto matricial de 640 x 128, el coste es practicamente despreciable frente al coste de codificar texto.

## Comparativa con modelos similares

| Modelo | Naturaleza | Dimension de salida | Parametros del artefacto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `kkalyfo/geopres-1m-harrier-oss-v1-270m-128` | Proyeccion lineal post-hoc GeoPres | 128 | 81.920 valores | 1M puntos sobre `harrier-oss-v1-270m` | no disponible | Hugging Face, 0 descargas, 0 likes |
| Vista del autor | Proyeccion GeoPres del articulo | 128 | no disponible | 10M puntos | no disponible | descrita solo en el paper |
| PCA ajustado sobre los mismos embeddings | Reduccion lineal clasica | 128 configurable | no disponible | sin entrenamiento supervisado | dependiente del pipeline | generico |
| Proyeccion aleatoria (Johnson-Lindenstrauss) | Reduccion lineal sin entrenamiento | configurable | no disponible | no aplica | generica | generica |

No se han encontrado en la informacion proporcionada modelos comparables publicados por terceros con esta misma configuracion (backbone `harrier-oss-v1-270m` y dimension 128). La principal alternativa documentada por el propio autor es la version del paper entrenada con 10 millones de puntos en lugar de 1 millon.

## Limitaciones y advertencias

- Aviso de datos de entrenamiento: la proyeccion se entreno con 1M de puntos en lugar de los 10M del articulo; la fidelidad geometrica puede ser inferior a la reportada en el paper.
- Dependencia estricta del preprocesado: la entrada debe ser el resultado de `microsoft/harrier-oss-v1-270m` con el mismo pooling, normalizacion y prefijos usados durante el entrenamiento; vectores de otro backend o con otro preprocesado producen resultados sin garantia.
- No es un modelo de lenguaje: no genera texto ni atiende instrucciones; usarlo como tal no tiene sentido.
- Licencia no disponible: no se indica la licencia del artefacto. Antes de uso comercial o redistribucion conviene comprobarla explicitamente, junto con la del backbone `microsoft/harrier-oss-v1-270m`.
- Idiomas no documentados: al depender del encoder subyacente, el soporte linguistico no esta detallado en la ficha.
- Repositorio sin senales de uso: 0 descargas y 0 likes, creado y actualizado en la misma fecha, sin historial de mantenimiento.
- Riesgo de perdida de informacion geometrica: toda compresion de 640 a 128 dimensiones pierde detalles; conviene validar la tarea concreta (busqueda top-k, clustering) antes de sustituir el indice original.
- La model card no documenta el formato exacto de los pesos ni el tamano de la matriz en disco (el repositorio figura con 0.0 GB).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-harrier-oss-v1-270m-128
- Backbone base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027): https://arxiv.org/abs/2612.29450
- Codigo GeoPres: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
