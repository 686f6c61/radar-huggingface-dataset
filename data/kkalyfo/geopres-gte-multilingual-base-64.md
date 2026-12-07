# kkalyfo/geopres-gte-multilingual-base-64

## Resumen

GeoPres projection: Alibaba-NLP/gte-multilingual-base -> 64 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo. No es un modelo de lenguaje ni un encoder independiente: consiste en una matriz lineal `W` de 64 x 768 entrenada con la herramienta GeoPres para proyectar los embeddings de 768 dimensiones producidos por `Alibaba-NLP/gte-multilingual-base` a un espacio de 64 dimensiones, preservando las distancias euclideas por pares del espacio original.

El problema que aborda es el coste de almacenamiento y busqueda en sistemas de recuperacion vectorial: reducir un embedding de 768 a 64 dimensiones rebaja el espacio ocupado y el coste computacional de la busqueda por similitud en un orden de magnitud, manteniendo la geometria relativa de los vectores. El artefacto se apoya en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y en el paquete `geopres` disponible en PyPI.

La relevancia es practica y acotada: el backbone original (gte-multilingual-base, un transformer encoder de aproximadamente 305 millones de parametros con ventana de 8192 tokens, propiedad de Alibaba-NLP) no se incluye en este repositorio y permanece congelado. El repositorio tiene un tamano de 0.0 GB, coherente con una unica matriz de proyeccion de 49 152 parametros (64 x 768).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal post-hoc (matriz W de 64 x 768) sobre embeddings de un transformer encoder congelado |
| Parametros totales | 49 152 (solo la matriz de proyeccion; el backbone no se incluye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en este repositorio (heredada del backbone gte-multilingual-base: 8192 tokens) |
| Tipos de cuantizacion | No disponible (la matriz se usa en el formato original; la cuantizacion afectaria al backbone) |
| Idiomas soportados | No disponible en la ficha del repositorio; el backbone gte-multilingual-base es multilingue |
| Licencia | No disponible |
| Formato de pesos | No disponible explicitamente; se carga mediante `GeoPres.from_pretrained` y `Projection.from_pretrained` del paquete `geopres` |

## Arquitectura y entrenamiento

El artefacto es una transformacion lineal `W` de 64 x 768 entrenada con GeoPres para preservar las distancias euclideas por pares entre los embeddings de `Alibaba-NLP/gte-multilingual-base`. El backbone esta congelado y no forma parte del repositorio: la inferencia consiste en una unica multiplicacion de matrices sobre embeddings precalculados o calculados al vuelo por el encoder original.

El entrenamiento se realizo sobre embeddings de gte-multilingual-base calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; el autor advierte explicitamente que la entrada debe respetar esa configuracion. No se detalla en la model card el numero de tokens, la composicion del dataset ni si hubo ajuste adicional mas alla del objetivo de preservacion de distancias. El metodo esta descrito en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

## Capacidades

- Reduccion de dimensionalidad de embeddings: transforma vectores de 768 a 64 dimensiones mediante una multiplicacion matricial.
- Preservacion de distancias euclideas por pares, lo que mantiene la utilidad de los embeddings para busqueda por similitud y clustering.
- Dos modos de uso: codificacion completa (`GeoPres.from_pretrained` + `embed`) o proyeccion de embeddings ya existentes (`Projection.from_pretrained` + `project`), sin descargar el backbone en el segundo caso.
- Integracion con embeddings generados por TEI, bases de datos vectoriales o trabajos por lotes, segun indica la model card.
- No realiza generacion de texto, razonamiento, codigo ni tool calling: no es un modelo generativo.
- No se documentan capacidades multilingues propias; estas dependen integramente del backbone gte-multilingual-base.

## Casos de uso

- Indexacion vectorial a gran escala: proyectar embeddings de 768 a 64 dimensiones reduce el almacenamiento por vector en un factor de 12 y acelera la busqueda por similitud en bases de datos vectoriales, manteniendo la geometria relativa gracias al objetivo de preservacion de distancias.
- Busqueda semantica en produccion con latencia ajustada: al sustituir la comparacion de vectores de 768 dimensiones por 64, el coste de la distancia coseno o euclidea por par disminuye de forma proporcional a la dimensionalidad.
- Deduplicacion y clustering de documentos: la preservacion de distancias euclideas hace que los algoritmos de clustering (k-means, HDBSCAN) operen sobre un espacio mas compacto con resultados comparables al espacio original.
- Sistemas RAG con presupuesto de memoria limitado: permite almacenar mas vectores por nodo en una base vectorial sin reentrenar el encoder, aplicando la proyeccion como paso posterior a la codificacion.
- Proyeccion de embeddings ya existentes en pipelines batch: usando `Projection.from_pretrained` se pueden reducir lotes de embeddings precalculados sin volver a ejecutar el backbone, lo que abarata reprocesamientos masivos.
- Prototipado y evaluacion rapida de recuperacion: al ser una unica multiplicacion matricial, permite comparar configuraciones de recuperacion con un coste computacional minimo antes de fijar el pipeline definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La proyeccion en si requiere unicamente memoria para una matriz de 64 x 768 (49 152 parametros, menos de 1 MB en precision completa) y puede ejecutarse en CPU.
- El coste real de inferencia recae en el backbone gte-multilingual-base (aproximadamente 305 millones de parametros), que no se incluye en este repositorio y debe obtenerse por separado.
- Para el backbone, una GPU consumer como una RTX 4090 (24 GB) es suficiente en FP16; tambien cabe en GPUs de 8-12 GB con cuantizacion o en CPU con latencia mayor.
- Para despliegue del backbone se puede usar TEI (Text Embeddings Inference), vLLM con soporte de embeddings, o el propio pipeline de `sentence-transformers`; la proyeccion se aplica despues con el paquete `geopres`.
- No se dispone de datos de latencia ni throughput medidos para la proyeccion ni para el pipeline completo.
- Si solo se proyectan embeddings ya calculados, no se requiere GPU: la operacion es una multiplicacion de matrices de coste despreciable.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| geopres-gte-multilingual-base-64 (este) | Proyeccion lineal post-hoc | 64 | 49 152 (matriz) | Heredado del backbone | No disponible | Hugging Face, 51 descargas |
| Alibaba-NLP/gte-multilingual-base | Encoder de embeddings | 768 | ~305 M | 8192 tokens | No disponible en esta ficha | Hugging Face (backbone original) |
| PCA post-hoc sobre embeddings | Reduccion lineal clasica | Configurable | Ninguno (se ajusta por datos) | No aplica | No aplica | Implementacion propia |
| Matryoshka Representation Learning (adaptaciones) | Embeddings truncables entrenados | 64-768 | Depende del modelo base | Depende del modelo base | Depende del modelo base | Requiere reentrenamiento del encoder |

La diferencia clave frente a PCA es que GeoPres optimiza explicitamente la preservacion de distancias euclideas por pares en lugar de la varianza explicada. Frente a Matryoshka, la ventaja es que no requiere reentrenar el encoder: se aplica a posteriori sobre embeddings existentes.

## Limitaciones y advertencias

- El artefacto solo es valido para embeddings de `Alibaba-NLP/gte-multilingual-base` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion invalida la proyeccion.
- No es un modelo autonomo: sin el backbone no puede codificar texto desde cero.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del backbone original por separado.
- La reduccion a 64 dimensiones implica una perdida de informacion inevitable; no se documentan metricas de recuperacion (recall@k, nDCG) que cuantifiquen esa perdida.
- El repositorio tiene 51 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de validacion independiente ni de uso en produccion.
- No se documentan sesgos especificos del artefacto; los sesgos heredados del backbone gte-multilingual-base no se corrigen con la proyeccion.
- El riesgo de alucinacion no aplica directamente al no ser un modelo generativo, pero la proyeccion puede degradar la calidad de recuperacion si los embeddings de entrada no siguen la configuracion esperada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-64
- Backbone original: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Paper (EACL 2027): https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
