# kkalyfo/geopres-1m-harrier-oss-v1-0.6b-256

## Resumen

GeoPres es una matriz de proyección lineal de 256 x 1024 entrenada con el metodo GeoPres para reducir la dimensionalidad de los embeddings producidos por `microsoft/harrier-oss-v1-0.6b` (1024 dimensiones) a 256 dimensiones, preservando las distancias euclideas por pares entre embeddings. No es un modelo generativo ni un encoder de texto: es un artefacto de post-procesado que se aplica sobre embeddings ya calculados o se encadena al backbone congelado mediante la libreria `geopres`.

Lo publica el usuario kkalyfo y esta asociado al articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027, arXiv:2612.29450). Su relevancia practica esta en reducir el coste de almacenamiento y de busqueda vectorial (4x menos dimensiones) manteniendo la geometria del espacio de embeddings, sin necesidad de reentrenar ni modificar el backbone.

Esta version concreta se entreno con 1 millon de puntos de datos, frente a los 10 millones empleados en el articulo original, por lo que sus metricas de preservacion de distancias pueden diferir de las reportadas en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 256 x 1024) sobre embeddings de `microsoft/harrier-oss-v1-0.6b` |
| Parametros totales | 262.144 valores en la matriz W (el backbone no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; la ventana depende del backbone `microsoft/harrier-oss-v1-0.6b`, no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del backbone, no especificados) |
| Licencia | No disponible |
| Formato de pesos | No disponible (distribuido via libreria `geopres`; el tamano del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

El artefacto es un mapa lineal `W` de 256 x 1024 entrenado con GeoPres para preservar las distancias euclideas por pares entre los embeddings de `microsoft/harrier-oss-v1-0.6b`. En inferencia, la operacion es una unica multiplicacion de matrices: `(n, 1024) -> (n, 256)`. El backbone esta congelado y no se incluye en el repositorio; se descarga por separado solo si se usa la ruta de codificacion completa.

El entrenamiento se realizo sobre 1 millon de puntos de datos, en lugar de los 10 millones del articulo de referencia. Los datos de entrenamiento deben haberse generado con el mismo pooling, normalizacion y prefijos que exige la entrada del proyector: la model card advierte que los embeddings de entrada deben ser de `microsoft/harrier-oss-v1-0.6b` y calcularse con el mismo esquema que los datos de entrenamiento. No se proporciona informacion sobre composicion del dataset, hiperparametros ni procedimiento de optimizacion.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto de 1024 a 256 dimensiones mediante una operacion lineal.
- Preservacion de distancias euclideas por pares, orientada a mantener la calidad de busqueda por similitud y clustering.
- Encapsulado completo: la clase `GeoPres` codifica texto con el backbone y proyecta el resultado en una sola llamada.
- Proyeccion independiente: la clase `Projection` aplica la matriz a embeddings ya calculados (por ejemplo, desde TEI o una base de datos vectorial) sin descargar ni ejecutar el backbone.
- No es un modelo generativo: no genera texto, no razona, no ejecuta tool calling, no soporta agentes ni tiene modo thinking, vision o audio.

## Casos de uso

- Reduccion del coste de almacenamiento en bases de datos vectoriales: proyectar embeddings de 1024 a 256 dimensiones reduce a la cuarta parte el espacio por documento en Indices como FAISS, Qdrant o Milvus, manteniendo la geometria del espacio para busqueda por similitud.
- Aceleracion de la busqueda vectorial: el calculo de distancias sobre vectores de 256 dimensiones es mas rapido que sobre 1024, lo que reduce la latencia en recuperacion a gran escala (RAG, motores de busqueda semantica).
- Post-procesado de embeddings existentes: si ya se dispone de un corpus indexado con `microsoft/harrier-oss-v1-0.6b`, `Projection.project()` reemplaza las dimensiones sin reencodificar, reindexando mas rapido que un re-embedding completo.
- Pipeline de RAG con presupuesto de memoria: permite indexar mas documentos por nodo al reducir el tamano de los vectores, util en despliegues con memoria limitada o en edge.
- Clasificacion y clustering sobre embeddings: la preservacion de distancias por pares hace viable aplicar k-means o clasificadores sobre caracteristicas proyectadas de 256 dimensiones con menor coste computacional.
- Integracion en servicios de embeddings (por ejemplo, TEI): la matriz puede aplicarse como paso final del servicio de embeddings para servir directamente vectores de 256 dimensiones a los consumidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas de preservacion de distancias (como correlacion de distancias por pares o recall@k tras la proyeccion) para esta version de 1 millon de puntos.

## Requisitos de hardware

- El proyector en si ocupa 262.144 valores (del orden de 1 MB en fp32), por lo que su inferencia cabe en cualquier CPU o GPU sin requisitos relevantes.
- Si se usa la ruta completa `GeoPres.embed()`, el coste dominante es ejecutar el backbone `microsoft/harrier-oss-v1-0.6b` (0,6B parametros); los requisitos de VRAM dependen de ese backbone, no disponibles en la informacion proporcionada.
- Si se usa `Projection` sobre embeddings ya calculados, no se necesita GPU: es una multiplicacion de matrices de `(n, 1024)` por `(1024, 256)`.
- Opciones de despliegue: la libreria `geopres` (`pip install geopres`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un proyector lineal.
- Latencia y throughput estimados: no disponibles; al ser una unica multiplicacion de matrices, el coste es despreciable frente a la codificacion del backbone.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables (por ejemplo, otros proyectores post-hoc como PCA o reduccion aleatoria sobre el mismo backbone) con datos de rendimiento.

## Limitaciones y advertencias

- La entrada debe ser exactamente embeddings de `microsoft/harrier-oss-v1-0.6b` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion invalida la proyeccion.
- Esta instancia se entreno con 1 millon de puntos frente a los 10 millones del articulo, por lo que la preservacion de distancias puede ser inferior a la reportada en el paper.
- La licencia no esta especificada en la informacion disponible: es necesario verificarla antes de cualquier uso comercial.
- El repositorio figura con 0.0 GB de tamano, coherente con un artefacto de matriz pequena; no incluye el backbone ni los pesos del modelo base.
- Es una proyeccion lineal: no puede recuperar informacion eliminada al reducir dimensiones, y la perdida de calidad en tareas dependientes de distancias finas no esta cuantificada para esta version.
- No se especifican idiomas soportados ni sesgos conocidos; dependen del backbone y de los datos de entrenamiento de la proyeccion, no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-harrier-oss-v1-0.6b-256
- Backbone: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Articulo: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
