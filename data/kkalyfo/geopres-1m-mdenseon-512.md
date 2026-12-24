# kkalyfo/geopres-1m-mdenseon-512

## Resumen

`kkalyfo/geopres-1m-mdenseon-512` es un artefacto de proyeccion lineal (no un modelo de lenguaje) publicado por el usuario kkalyfo. Consiste en una matriz `W` de 512 x 768 entrenada con la libreria GeoPres para reducir las embeddings del modelo backbone `lightonai/mDenseOn` de 768 a 512 dimensiones preservando las distancias euclideas por pares. El backbone permanece congelado y no se distribuye en este repositorio: la inferencia es una unica multiplicacion de matrices.

El interes practico es economico y de despliegue: reducir la dimensionalidad de las embeddings en un 33 % (de 768 a 512) sin reentrenar el encoder permite bajar el coste de almacenamiento en bases de datos vectoriales, acelerar la busqueda por similitud y disminuir la memoria necesaria en memoria RAM o VRAM. La proyeccion esta asociada al articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

Se trata de una variante concreta entrenada con 1 millon de puntos en lugar de los 10 millones empleados en el articulo original, lo que conviene tener en cuenta al comparar su calidad con los resultados reportados en el paper. El repositorio esta vacio (tamano 0.0 GB segun Hugging Face) y no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | proyeccion lineal post-hoc (matriz W de 512 x 768 sobre embeddings congeladas) |
| Parametros totales | 393.216 (512 x 768 en la matriz de proyeccion; backbone no incluido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo generativo); heredada del backbone `lightonai/mDenseOn`, no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (cargado mediante `geopres.Projection.from_pretrained`, tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

La proyeccion es un mapa lineal `W` de 512 x 768 entrenado con GeoPres para preservar las distancias euclideas por pares entre las embeddings producidas por `lightonai/mDenseOn`, un encoder de la familia LightOn (Lineo, en la nomenclatura de modelos del usuari ko). El backbone se mantiene congelado y no forma parte del repositorio: cuando se usa la clase `Projection` no se descarga ni se ejecuta el encoder, solo se aplica la matriz.

El modelo se entreno con 1 millon de puntos de datos, frente a los 10 millones usados en el articulo de referencia "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). No se documentan en la informacion disponible la composicion del dataset, el procedimiento de optimizacion, ni si hubo fases de ajuste supervisado adicionales. La libreria `geopres` se instala con `pip install geopres` y se distribuye desde PyPI.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto: transforma vectores de 768 a 512 dimensiones.
- Preservacion de distancias euclideas por pares, orientada a mantener la calidad de la busqueda por similitud tras la compresion.
- Modo de proyeccion pura (`Projection.project`) sobre embeddings ya calculadas, sin cargar el backbone.
- Modo de extremo a extremo (`GeoPres.embed`) que codifica texto y reduce en un solo paso.
- No es un modelo generativo: no produce texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling, modo agente, thinking mode ni capacidades multilingues propias.
- Interoperacion con embeddings generadas por TEI, bases de datos vectoriales o trabajos por lotes, siempre que provengan de `lightonai/mDenseOn`.

## Casos de uso

- Compresion de un indice vectorial en produccion: al pasar de 768 a 512 dimensiones se reduce el espacio en disco y RAM de la base de datos vectorial alrededor de un 33 %, con una unica multiplicacion de matrices entre la codificacion y la insercion.
- Reindexado de un corpus existente sin reencoder: si ya se dispone de un volcado de embeddings de 768 dimensiones generadas con `lightonai/mDenseOn`, `Projection.project` las transforma en bloque sin volver a ejecutar el backbone ni descargarlo.
- Servicios de busqueda semantica con presupuesto de memoria ajustado: en despliegues donde el indice debe caber en RAM o en una GPU pequena, la reduccion de dimensiones permite alojar mas vectores por nodo manteniendo la metrica de similitud.
- Deduplicacion y agrupacion de documentos a gran escala: la preservacion de distancias por pares permite aplicar clustering o umbrales de similitud sobre los vectores reducidos con un coste de comparacion menor.
- Optimizacion de latencia en pipelines de recuperacion (RAG): al reducir el numero de operaciones por comparacion en la busqueda por similitud, la fase de recuperacion se acelera sin cambiar el modelo de embeddings.
- Integracion en un pipeline de embeddings asincrono: si las embeddings se generan con TEI o un job por lotes, basta aplicar la proyeccion en la etapa de posprocesado antes de escribir en el almacen vectorial.
- Evaluacion comparativa de metodos de reduccion post-hoc: el repositorio sirve como referencia reproducible (proyeccion de 1M puntos) frente a la configuracion de 10M puntos del articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de retencion de vecinos, correlacion de distancias ni comparaciones cuantitativas con otras tecnicas de reduccion (PCA, truncamiento de dimensiones o proyecciones aprendidas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La proyeccion en si ocupa unos 393.216 parametros (aproximadamente 1,5 MB en float32), por lo que el cuello de botella, si lo hay, es el encoder `lightonai/mDenseOn`, que no forma parte de este repositorio.
- GPU recomendadas: no disponible. En el modo `Projection.project` la operacion es una multiplicacion de matrices y puede ejecutarse en CPU sin problemas para lotes moderados.
- Ejecucion en GPU de consumo: la proyeccion cabe holgadamente en cualquier GPU, incluida CPU; no se dispone de requisitos especificos documentados para el backbone.
- Opciones de despliegue: paquete `geopres` (instalable con `pip install geopres`), usando `GeoPres.from_pretrained` o `Projection.from_pretrained`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son servidores para modelos generativos y no aplican a esta proyeccion).
- Latencia y throughput estimados: no disponibles. En la model card solo se indica que la inferencia es una multiplicacion de matrices con el backbone congelado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables publicados en la informacion proporcionada. La comparativa cualitativa con alternativas conocidas se resume a continuacion; los datos de rendimiento y licencia de las alternativas no estan en la informacion disponible y se marcan como tales.

| Alternativa | Tipo de reduccion | Parametros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `kkalyfo/geopres-1m-mdenseon-512` | proyeccion lineal aprendida (GeoPres, 1M puntos) | 512 x 768 | no aplica | no disponible | no disponible | Hugging Face, repo vacio, 0 descargas |
| PCA / SVD post-hoc | proyeccion lineal no supervisada | 512 x 768 | no aplica | no disponible | no aplica | disponible en scikit-learn |
| Truncamiento directo de dimensiones | seleccion de coordenadas | no aplica | no aplica | no disponible | no disponible | implementacion trivial |
| GeoPres del articulo (10M puntos) | proyeccion lineal aprendida | 512 x 768 | no aplica | no disponible | no disponible | descrita en el paper EACL 2027 |

## Limitaciones y advertencias

- Solo es valida para embeddings de `lightonai/mDenseOn`: la model card exige que la entrada se haya calculado con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento. Embeddings de otro encoder produciran resultados sin garantia.
- Entrenada con 1 millon de puntos en lugar de los 10 millones del articulo, por lo que la calidad esperada puede diferir de la reportada en el paper; no se aportan metricas para cuantificar esa diferencia.
- Licencia no disponible: no se puede garantizar el uso comercial sin consultar al autor del repositorio ni al proyecto GeoPres.
- Backbone no incluido: el repositorio pesa 0.0 GB y descargarlo no proporciona el encoder; hay que obtener `lightonai/mDenseOn` de forma independiente si se quiere usar `GeoPres.embed`.
- Repositorio sin descargas ni likes y pipeline no definido en Hugging Face: no hay evidencia de uso comunitario ni soporte.
- No es un modelo de lenguaje: no debe emplearse para generacion, razonamiento, codigo, etc.
- No se documentan sesgos, riesgos de alucinacion, cuantizaciones ni soporte multilingue especifico de la proyeccion; los sesgos y limitaciones linguisticas heredados son los del backbone `lightonai/mDenseOn`, no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-mdenseon-512
- Backbone: https://huggingface.co/lightonai/mDenseOn
- Articulo: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete en PyPI: https://pypi.org/project/geopres/
