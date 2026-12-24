# kkalyfo/geopres-qwen3-embedding-0.6b-128

## Resumen

`geopres-qwen3-embedding-0.6b-128` es un artefacto de reduccion de dimensionalidad publicado por el usuario `kkalyfo` (Konstantinos Kalyfommatos) dentro del proyecto GeoPres. No es un modelo de lenguaje completo, sino un mapa lineal `W` de 128 x 1024 entrenado para proyectar embeddings de 1024 dimensiones generados por `Qwen/Qwen3-Embedding-0.6B` a un espacio de 128 dimensiones, preservando las distancias euclideas por pares del espacio original.

El problema que resuelve es el coste de almacenar e indexar embeddings densos de 1024 dimensiones: la proyeccion reduce el vector un 87,5 % (de 1024 a 128 componentes) y, segun el autor, conserva la geometria de distancias, lo que permite usar bases vectoriales e indices mas pequenos y rapidos con una sola multiplicacion matricial en inferencia.

Es relevante porque el backbone subyacente, `Qwen/Qwen3-Embedding-0.6B`, es uno de los modelos de embedding mas usados de su tamano, y este tipo de reduccion post-hoc permite reutilizar embeddings ya calculados sin volver a codificar texto. El artefacto esta vinculado a un paper aceptado en EACL 2027 y a un paquete de Python (`geopres`) publicado en PyPI. El repositorio ocupa 0,0 GB porque solo contiene la matriz de proyeccion: el modelo base congelado no se distribuye aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyeccion matricial) de 128 x 1024 sobre embeddings de un transformer backbone congelado |
| Parametros totales | 131.072 pesos en la matriz de proyeccion (128 x 1024); el backbone Qwen3-Embedding-0.6B no se incluye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone Qwen3-Embedding-0.6B, no del artefacto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del backbone, no declarados en la ficha) |
| Licencia | No disponible |
| Formato de pesos | No disponible explicitamente; se carga mediante la libreria `geopres` |

## Arquitectura y entrenamiento

El artefacto es una proyeccion lineal `W` de dimensiones 128 x 1024 entrenada con el metodo GeoPres para preservar distancias euclideas por pares entre embeddings de `Qwen/Qwen3-Embedding-0.6B`. El backbone se mantiene congelado y no forma parte del repositorio: la inferencia consiste en una unica multiplicacion matricial sobre el embedding de entrada.

La ficha indica que la proyeccion se entreno sobre embeddings calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion en ese preprocesado degrada la correspondencia geometrica. El trabajo se describe en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027, arXiv:2612.29450). No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo fases de ajuste adicionales.

## Capacidades

- Reduccion de dimensionalidad de embeddings de 1024 a 128 dimensiones mediante una sola multiplicacion matricial.
- Preservacion de distancias euclideas por pares, segun el autor, para mantener la utilidad de busqueda por similitud tras la proyeccion.
- Proyeccion de embeddings ya calculados sin descargar ni ejecutar el backbone (`Projection.project`).
- Codificacion de texto y reduccion en un solo paso (`GeoPres.embed`) si se dispone del backbone.
- Integracion con la libreria `geopres` (`pip install geopres`).
- No ofrece generacion de texto, razonamiento, codigo ni capacidades multimodales: es exclusivamente un componente de embeddings.

## Casos de uso

- Indexacion vectorial a gran escala: proyectar embeddings de 1024 a 128 dimensiones reduce aproximadamente un 87,5 % el almacenamiento por vector y acelera la busqueda en bases como FAISS, Qdrant o Milvus, manteniendo la geometria de distancias que necesita la recuperacion.
- Reutilizacion de un corpus ya embebido: si se dispone de embeddings de `Qwen/Qwen3-Embedding-0.6B` calculados en un batch job o servidos por TEI, `Projection.project` aplica la matriz sin volver a codificar el texto ni descargar el backbone.
- Recuperacion aumentada (RAG) con presupuesto de memoria limitado: en despliegues con millones de fragmentos, un indice de 128 dimensiones cabe en RAM o en GPU consumer donde uno de 1024 no lo haria.
- Deduplicacion y agrupamiento de documentos: las distancias por pares preservadas permiten usar clustering y busqueda de vecinos cercanos sobre la representacion reducida con menor coste de computo.
- Filtrado previo en pipelines de recuperacion en dos etapas: usar los vectores de 128 dimensiones para un primer recorte rapido y recuperar los vectores originales de 1024 solo para los candidatos finales.
- Evaluacion experimental de metodos de reduccion post-hoc: el artefacto sirve como punto de comparacion reproducible frente a PCA, UMAP u otras proyecciones sobre el mismo backbone y los mismos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye metricas de retencion de distancias, recall en tareas de recuperacion ni comparaciones numericas con otras tecnicas de reduccion.

## Requisitos de hardware

- VRAM para el artefacto: la matriz ocupa 131.072 pesos; en coma flotante de 32 bits son aproximadamente 0,5 MB, por lo que cabe en CPU y en cualquier GPU.
- VRAM para el pipeline completo: depende de `Qwen/Qwen3-Embedding-0.6B`, con unos 0,6.000 millones de parametros; en precision de 16 bits se estiman del orden de 1,2 GB de pesos mas memoria para activaciones, aunque la ficha no aporta cifras oficiales.
- GPU recomendadas: cualquiera para la proyeccion; para el backbone, GPU consumer como RTX 4090 o tarjetas de datacenter como A100 y H100 son suficientes con holgura.
- Cabe en GPU consumer: si, tanto la proyeccion como el backbone de 0,6B.
- Opciones de despliegue: libreria `geopres` via PyPI (`pip install geopres`) para la proyeccion; el backbone puede servirse con TEI, vLLM o llama.cpp y despues aplicar la matriz sobre los embeddings resultantes.
- Latencia y throughput: no disponibles. La proyeccion es una unica multiplicacion matricial de 1024 x 128 por vector, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geopres-qwen3-embedding-0.6b-128 | Proyeccion lineal post-hoc | 128 | 131.072 (matriz) + backbone congelado | No disponible | Hugging Face, 36 descargas |
| Qwen/Qwen3-Embedding-0.6B | Modelo de embedding | 1024 | 0,6.000 millones | No disponible en esta ficha | Hugging Face (backbone requerido) |
| PCA sobre embeddings Qwen3-0.6B | Reduccion post-hoc clasica | Configurable (128) | Ninguno (estadistico) | No aplica | Implementacion propia |

La comparacion con tecnicas alternativas de reduccion (PCA, UMAP, truncado de dimensiones) no puede cuantificarse porque la informacion disponible no incluye resultados de evaluacion. La ventaja declarada frente a PCA es la preservacion explicita de distancias euclideas por pares, pero no hay cifras que lo respalden en la ficha.

## Limitaciones y advertencias

- La proyeccion solo es valida para embeddings de `Qwen/Qwen3-Embedding-0.6B` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; embeddings de otro modelo o con otro preprocesado produciran resultados incorrectos.
- No es un modelo autonomo: sin el backbone no puede codificar texto, solo proyectar vectores existentes.
- La licencia no esta declarada en la ficha, lo que impide confirmar si el uso comercial esta permitido; hay que consultar el repositorio de GitHub o el paper antes de usarlo en produccion.
- No se publican benchmarks de recall ni de retencion de distancias, por lo que el impacto real de la reduccion a 128 dimensiones sobre la calidad de recuperacion es desconocido.
- No se declaran idiomas soportados; la cobertura linguistica depende integramente del backbone.
- El numero de descargas (36) y de likes (0) indica un artefacto muy reciente y poco validado por la comunidad.
- Riesgo de alucinacion: no aplica directamente, al no ser un modelo generativo, pero la perdida de informacion geometrica puede producir falsos vecinos en busquedas por similitud.
- El paquete `geopres` es una dependencia externa necesaria para cargar los pesos; conviene verificar su version y su mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-qwen3-embedding-0.6b-128
- Backbone: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
