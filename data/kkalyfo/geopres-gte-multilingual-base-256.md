# kkalyfo/geopres-gte-multilingual-base-256

## Resumen

GeoPres projection: Alibaba-NLP/gte-multilingual-base -> 256 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo. No es un modelo de lenguaje ni un encoder completo, sino un mapa lineal `W` de 256 x 768 entrenado con la libreria GeoPres para proyectar los embeddings de 768 dimensiones del modelo Alibaba-NLP/gte-multilingual-base a un espacio de 256 dimensiones, preservando las distancias euclideas por pares entre vectores.

El artefacto resuelve un problema operativo concreto: reducir el coste de almacenamiento y de computo en busquedas vectoriales sin reentrenar el encoder original. El backbone (gte-multilingual-base) permanece congelado y no se incluye en el repositorio; la inferencia consiste en una unica multiplicacion de matrices sobre embeddings ya calculados. Esto permite aplicarlo tanto en pipelines que generan embeddings como sobre vectores almacenados previamente en una base de datos vectorial.

El trabajo se asocia al articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y a la implementacion open source geopres. El repositorio tiene un tamano de 0.0 GB (coherente con almacenar solo la matriz de proyeccion) y registra 55 descargas. La relevancia actual radica en la presion creciente sobre costes de indexacion vectorial a gran escala y en la posibilidad de aplicar la reduccion de forma retroactiva sobre indices existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyeccion matricial) sobre embeddings de un transformer encoder congelado; no es un modelo neuronal entrenado de extremo a extremo |
| Parametros totales | 196.608 (matriz W de 256 x 768); el backbone no esta incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone gte-multilingual-base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (depende del backbone gte-multilingual-base) |
| Licencia | no disponible |
| Formato de pesos | no disponible (empaquetado para la libreria geopres; no se declara safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto consiste en una matriz de proyeccion lineal `W` de dimensiones 256 x 768, entrenada con GeoPres para minimizar la distorsion de las distancias euclideas por pares entre los embeddings originales de 768 dimensiones y sus proyecciones de 256 dimensiones. El objetivo de entrenamiento es, por tanto, la preservacion de la geometria del espacio de embeddings (distancias por pares) y no una tarea supervisada de NLP. El backbone Alibaba-NLP/gte-multilingual-base se mantiene congelado y no forma parte del repositorio.

El pipeline de inferencia es una unica multiplicacion de matrices: dado un lote de embeddings de 768 dimensiones, se obtiene su version de 256 dimensiones. La model card exige que la entrada se haya calculado con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento del backbone original; de lo contrario, la proyeccion deja de ser valida. No se declaran en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO, algo esperable dado que no es un modelo generativo.

## Capacidades

- Reduccion de dimensionalidad de embeddings de 768 a 256 dimensiones mediante una proyeccion lineal entrenada.
- Preservacion de distancias euclideas por pares en el espacio proyectado, segun el objetivo declarado de GeoPres.
- Proyeccion de embeddings ya calculados sin necesidad de descargar ni ejecutar el backbone (`Projection.project`).
- Codificacion y reduccion en un solo paso cuando se usa la clase `GeoPres` (`model.embed`), que orquesta backbone y proyeccion.
- Aplicable a cualquier embedding derivado de Alibaba-NLP/gte-multilingual-base con el preprocesado correcto.
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: no es un modelo generativo.
- Cobertura multilingue no declarada en la model card; queda supeditada a las capacidades del backbone gte-multilingual-base.

## Casos de uso

- Reduccion de costes de almacenamiento en bases de datos vectoriales: proyectar embeddings de 768 a 256 dimensiones reduce el espacio de cada vector a un tercio, lo que en indices de millones de documentos supone un ahorro proporcional directo en disco y en memoria.
- Aceleracion de busqueda por similitud: con vectores de menor dimension, el calculo de distancias en busquedas k-NN y el recorrido de indices HNSW o IVF son mas rapidos, manteniendo segun el paper la estructura de distancias del espacio original.
- Reindexacion retroactiva sin reencodificar: usando `Projection.project` sobre embeddings ya almacenados se puede migrar un indice existente a 256 dimensiones sin volver a pasar los documentos por el encoder, lo que evita costes de inferencia masivos.
- Sistemas RAG con restricciones de latencia: en pipelines de recuperacion aumentada, reducir la dimension de los vectores acelera la fase de retrieval y libera presupuesto de latencia para el modelo generativo.
- Deduplicacion y clustering de documentos a gran escala: la preservacion de distancias euclideas permite agrupar textos por similitud semantica sobre proyecciones de bajo coste, util en curaduria de corpus y analisis de duplicados.
- Despliegue en entornos con memoria limitada: indices que no caben en RAM con 768 dimensiones pueden residir en memoria tras la proyeccion, habilitando busqueda en servidores modestos o en el borde.
- Evaluacion comparativa de tecnicas de reduccion post-hoc: el artefacto sirve como referencia reproducible para medir la perdida de calidad de retrieval frente al espacio completo de 768 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (Recall@k, nDCG, MRR) ni comparaciones cuantitativas de distorsion de distancias entre el espacio de 768 y el de 256 dimensiones.

## Requisitos de hardware

- VRAM para la proyeccion: despreciable; la matriz W ocupa aproximadamente 196.608 parametros, menos de 1 MB en float32.
- VRAM para el pipeline completo: la determina el backbone gte-multilingual-base, no incluido en este repositorio; no se dispone de cifras declaradas en la informacion disponible.
- GPU recomendadas: cualquier GPU capaz de ejecutar el backbone; para la proyeccion aislada basta CPU.
- Compatibilidad con GPU de consumo: la proyeccion por si sola cabe en cualquier equipo; el backbone requiere evaluacion aparte.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`) con las clases `GeoPres` y `Projection`; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al tratarse de una multiplicacion de matrices 768 x 256, el coste por lote es minimo en comparacion con el encoding.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-gte-multilingual-base-256 | Proyeccion lineal post-hoc | 256 | Alibaba-NLP/gte-multilingual-base (congelado) | no disponible | Hugging Face, 55 descargas |
| Alibaba-NLP/gte-multilingual-base | Encoder de embeddings | 768 | Propio | no disponible en esta ficha | Hugging Face |
| Reduccion PCA post-hoc | Proyeccion lineal no supervisada | configurable | cualquiera | no aplica | implementaciones multiples |
| Matryoshka Representation Learning (MRL) | Entrenamiento con dimensiones anidadas | multiples | requiere reentrenamiento | no aplica | integrado en algunos encoders |

La diferencia principal frente a PCA es que GeoPres optimiza explicitamente la preservacion de distancias por pares, y frente a MRL no requiere reentrenar el encoder, lo que permite aplicarlo sobre indices ya construidos.

## Limitaciones y advertencias

- Solo es valido para embeddings generados por Alibaba-NLP/gte-multilingual-base con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; entradas con otro preprocesado producen proyecciones incorrectas.
- La reduccion de 768 a 256 dimensiones implica perdida de informacion; no se publican en la informacion disponible metricas que cuantifiquen esa perdida en tareas de retrieval.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; es un bloqueo potencial para produccion.
- No se declaran idiomas soportados; la cobertura multilingue depende del backbone y no esta verificada para este artefacto.
- No es un modelo generativo: no debe esperarse generacion de texto, razonamiento ni tool calling.
- El repositorio no incluye el backbone, por lo que el usuario debe gestionar por separado la descarga y el versionado de gte-multilingual-base.
- El proyecto tiene adopcion muy baja (55 descargas, 0 likes) y la fecha de creacion indicada es 2026-11-23, lo que exige verificar la procedencia y la reproducibilidad del artefacto antes de usarlo en produccion.
- No se declaran sesgos conocidos; al heredar la geometria del backbone, cualquier sesgo presente en gte-multilingual-base se mantiene en el espacio proyectado.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-256
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Paper (OpenReview, EACL 2027): https://openreview.net/forum?id=vAWo3CIzqp
- Repositorio de codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
