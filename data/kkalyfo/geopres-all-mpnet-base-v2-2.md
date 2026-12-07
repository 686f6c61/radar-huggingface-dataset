# kkalyfo/geopres-all-mpnet-base-v2-2

## Resumen

GeoPres projection es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo (Konstantinos Kalyfommatos) bajo el identificador `kkalyfo/geopres-all-mpnet-base-v2-2`. No es un modelo de lenguaje en sentido estricto, sino un mapa lineal `W` de dimensiones 2 x 768 entrenado con la libreria GeoPres para proyectar embeddings del modelo `sentence-transformers/all-mpnet-base-v2` a un espacio bidimensional preservando las distancias euclideas por pares. El backbone original esta congelado y no se incluye en el repositorio, que ocupa 0.0 GB y contiene unicamente los pesos de la proyeccion.

El problema que resuelve es la visualizacion y el analisis exploratorio de espacios de embeddings de 768 dimensiones, donde tecnicas como t-SNE o UMAP requieren recalcular la proyeccion para cada nuevo lote de datos. Al tratarse de una transformacion lineal fija, la inferencia se reduce a una unica multiplicacion de matrices, lo que permite proyectar embeddings ya calculados sin volver a ejecutar el encoder.

El artefacto se asocia al paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y esta pensado para flujos de trabajo donde los embeddings se generan en un servicio externo (TEI, una base de datos vectorial, un job por lotes) y solo se necesita la proyeccion posterior. Su relevancia es acotada: es un caso extremo de reduccion (2 dimensiones) que el propio autor documenta como perdida severa de calidad semantica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (matriz de proyeccion 2 x 768) sobre embeddings congelados de all-mpnet-base-v2 |
| Parametros totales | 1.536 (matriz W de 2 x 768); backbone no incluido en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la del backbone all-mpnet-base-v2, 384 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (limitado por el backbone all-mpnet-base-v2, predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (empaquetado para la libreria `geopres`) |

## Arquitectura y entrenamiento

La pieza entrenada es una matriz `W` de 2 x 768 que actua como proyeccion lineal post-hoc sobre los embeddings de 768 dimensiones producidos por `sentence-transformers/all-mpnet-base-v2`. El backbone es un transformer MPNet de 12 capas y 109 millones de parametros, pero permanece congelado y no forma parte del repositorio: solo se distribuye la matriz de proyeccion.

El criterio de entrenamiento es la preservacion de distancias euclideas por pares entre los embeddings originales y los proyectados, segun la metodologia GeoPres descrita en el paper asociado (EACL 2027). No se documentan en la model card el numero de pares de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de regularizacion o validacion cruzada. Tampoco se especifica el proceso de optimizacion (funcion de perdida exacta, optimizador, epochs). El requisito critico es que los embeddings de entrada se calculen con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento.

## Capacidades

- Proyeccion de embeddings de 768 a 2 dimensiones mediante una unica multiplicacion de matrices.
- Preservacion aproximada de distancias euclideas por pares en el espacio reducido.
- Proyeccion de embeddings preexistentes sin necesidad de descargar ni ejecutar el backbone (`Projection.project`).
- Codificacion de texto y reduccion en un solo paso cuando se usa la clase `GeoPres` (descarga el backbone).
- Integracion con la libreria `geopres` (PyPI) y con embeddings generados por TEI, bases de datos vectoriales o jobs por lotes.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- Visualizacion de clusters semanticos: proyectar un corpus de embeddings de 768 dimensiones a 2D para inspeccionar la separacion entre temas en un scatter plot, con la ventaja de que la proyeccion es fija y no requiere reajustar t-SNE o UMAP para cada nuevo lote.
- Dashboard interactivo de similitud: calcular embeddings en un servicio TEI y aplicar `Projection.project` en el frontend o en un endpoint ligero para mostrar mapas 2D actualizados en tiempo real.
- Deteccion de duplicados aproximados: usar la distancia euclidea en el espacio 2D como filtro rapido de candidatos antes de una comparacion mas costosa en 768 dimensiones.
- Analisis exploratorio de bases de datos vectoriales: exportar embeddings almacenados y proyectarlos sin volver a ejecutar el encoder, aprovechando que el backbone no se descarga.
- Docencia y divulgacion: ilustrar como se estructura un espacio de embeddings de sentence-transformers en dos dimensiones para explicar conceptos de similitud semantica.
- Preprocesado para clustering ligero: reducir dimensionalidad antes de aplicar k-means o DBSCAN en entornos con recursos limitados, aceptando la perdida de calidad documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente cuantifica la retencion en MTEB: en 2 dimensiones la retencion cae al 35-38 % del modelo completo (seccion 6 del paper). No se aportan cifras de MMLU, HumanEval, GSM8K ni de tareas de recuperacion o clasificacion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para la matriz de proyeccion; si se usa la clase `GeoPres` con codificacion, se suma la del backbone all-mpnet-base-v2 (aproximadamente 0.5 GB en FP32, 0.25 GB en FP16).
- GPU recomendadas: ninguna en particular; la proyeccion es una multiplicacion de matrices que se ejecuta en CPU sin penalizacion apreciable.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: libreria `geopres` (PyPI), integracion en pipelines Python, servicio HTTP propio; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial; al ser una multiplicacion 768 x 2, el coste dominante es el acceso a memoria y el transporte de los embeddings.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-all-mpnet-base-v2-2 | Proyeccion lineal post-hoc | 2 | no disponible | no disponible | Hugging Face |
| PCA sobre all-mpnet-base-v2 | Proyeccion lineal estadistica | configurable | no aplica | no aplica | scikit-learn |
| UMAP sobre all-mpnet-base-v2 | Reduccion no lineal | configurable | no aplica | BSD-3 | umap-learn |
| t-SNE sobre all-mpnet-base-v2 | Reduccion no lineal | configurable | no aplica | BSD-3 | scikit-learn |

La diferencia principal frente a PCA, UMAP y t-SNE es que GeoPres fija la proyeccion en el momento del entrenamiento: no requiere reajustar el algoritmo para datos nuevos y se aplica con una sola multiplicacion. Como contrapartida, PCA, UMAP y t-SNE permiten elegir el numero de dimensiones de salida, mientras que este artefacto esta fijado a 2.

## Limitaciones y advertencias

- La retencion en MTEB cae al 35-38 % del modelo completo, segun el propio autor; no es adecuada para tareas de recuperacion, clasificacion o similitud de produccion.
- Solo acepta embeddings de `sentence-transformers/all-mpnet-base-v2` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier otra configuracion invalida la proyeccion.
- La licencia no esta declarada en la model card, lo que impide confirmar si el uso comercial esta permitido.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion porque el artefacto no genera texto; los sesgos heredados del backbone no se abordan en la documentacion.
- El repositorio no incluye el backbone, por lo que la clase `GeoPres` requiere descargar `all-mpnet-base-v2` por separado.
- El numero de descargas (62) y la ausencia de likes indican una validacion comunitaria muy limitada.
- No hay informacion sobre cuantizacion ni formatos alternativos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-2
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
