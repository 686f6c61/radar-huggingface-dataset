# kkalyfo/geopres-all-mpnet-base-v2-32

## Resumen

GeoPres projection es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo, no un modelo de lenguaje generativo. Consiste en un mapa lineal `W` de 32 x 768 entrenado con la libreria GeoPres para proyectar embeddings de 768 dimensiones producidos por `sentence-transformers/all-mpnet-base-v2` a un espacio de 32 dimensiones, preservando las distancias euclideas por pares entre vectores. El backbone (all-mpnet-base-v2) no esta incluido en el repositorio y permanece congelado: la inferencia se reduce a una unica multiplicacion de matrices.

Su relevancia practica es el ahorro de almacenamiento y coste de busqueda en bases de datos vectoriales: reducir de 768 a 32 dimensiones implica un factor de 24 en el tamano del indice y en el coste computacional de la similitud. El repositorio tiene 0.0 GB, 51 descargas y ningun like en el momento de la consulta, y esta vinculado a un paper aceptado en EACL 2027 titulado "On Post-Hoc Dimensionality Reduction of Text Embeddings".

Conviene subrayar que no se trata de un modelo con parametros generativos, contexto ni capacidades de razonamiento: es una matriz de proyeccion post-hoc que debe aplicarse sobre embeddings previamente calculados con el backbone concreto para el que fue entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (matriz de proyeccion) de 32 x 768; backbone congelado sentence-transformers/all-mpnet-base-v2 (no incluido) |
| Parametros totales | 24.576 (32 x 768) en la matriz de proyeccion; el backbone no se distribuye en este repositorio |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no procesa texto directamente) |
| Tipos de cuantizacion | no disponible; al ser una matriz pequena, no se documentan variantes cuantizadas |
| Idiomas soportados | no disponibles (heredados del backbone all-mpnet-base-v2, no declarados en la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible en la model card; cargable mediante la libreria `geopres` (PyPI) |

## Arquitectura y entrenamiento

La arquitectura es una proyeccion lineal post-hoc: una matriz `W` de 32 x 768 que transforma embeddings de 768 dimensiones en vectores de 32 dimensiones. El backbone `sentence-transformers/all-mpnet-base-v2` se mantiene congelado y no forma parte del artefacto distribuido; el entrenamiento de GeoPres optimiza unicamente `W` con el objetivo de preservar las distancias euclideas por pares entre los embeddings originales y los proyectados. La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de alineacion como RLHF o DPO, algo esperable dado que no es un modelo generativo.

La innovacion tecnica es el propio metodo GeoPres: reduccion de dimensionalidad supervisada por preservacion de distancias, aplicable de forma desacoplada al calculo de embeddings. Esto permite dos flujos: codificar y reducir en un solo paso con `GeoPres.embed(...)`, o proyectar embeddings ya existentes con `Projection.project(...)` sin descargar el backbone. La model card advierte que la entrada debe haberse calculado con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento.

## Capacidades

- Proyeccion de embeddings de 768 a 32 dimensiones preservando distancias euclideas por pares.
- Encapsulamiento del backbone all-mpnet-base-v2 para codificar texto y reducir en una sola llamada (`GeoPres.embed`).
- Proyeccion de embeddings preexistentes sin reencodificar ni descargar el backbone (`Projection.project`).
- Integracion en pipelines de recuperacion o clustering que operen sobre espacios vectoriales de baja dimension.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni flujos de agentes.
- Capacidades multilingues: no declaradas en la model card; dependen exclusivamente del backbone subyacente.

## Casos de uso

- Compresion de indices vectoriales: proyectar a 32 dimensiones los embeddings almacenados en una base de datos (FAISS, Qdrant, pgvector) reduce el tamano del indice un factor de 24 y acelera la busqueda por similitud, a costa de cierta perdida de fidelidad en las distancias.
- Busqueda semantica de bajo coste en edge: desplegar recuperacion sobre dispositivos con memoria limitada, ya que la proyeccion es una unica multiplicacion de matrices y el vector resultante ocupa 32 floats.
- Deduplicacion y clustering de documentos a gran escala: agrupar millones de textos con k-means o HDBSCAN sobre vectores de 32 dimensiones, donde el coste de distancia domina el tiempo de ejecucion.
- Cache y transporte de embeddings: almacenar o transmitir representaciones compactas en lugar de los 768 floats originales, util en arquitecturas con ancho de banda restringido entre servicios.
- Prototipado rapido de sistemas RAG: sustituir el espacio completo por el proyectado durante fases de desarrollo para iterar sobre el pipeline sin reindexar a 768 dimensiones.
- Analisis de similitud en notebooks y entornos de memoria limitada: calcular matrices de distancia por pares sobre corpus medianos sin agotar RAM.
- Evaluacion de la perdida de calidad de la reduccion: comparar recuperacion sobre 768 frente a 32 dimensiones con el mismo backbone para decidir el compromiso adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: despreciable para la matriz de proyeccion (24.576 parametros); el consumo real lo determina el backbone all-mpnet-base-v2 si se usa `GeoPres.embed` (aproximadamente 0,5-1 GB en FP32 para un modelo de ~110M parametros, estimacion orientativa no confirmada en la model card).
- GPU recomendadas: cualquiera; la proyeccion es una multiplicacion de matrices que corre eficientemente en CPU. Para el backbone, una GPU consumer basta.
- Cabe en cualquier GPU consumer e incluso en CPU; el cuello de botella es el encoder, no la proyeccion.
- Opciones de despliegue: paquete `geopres` desde PyPI; para el backbone, las habituales de sentence-transformers (PyTorch, ONNX, TEI). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; al tratarse de una matriz 32 x 768, la proyeccion por vector es del orden de decenas de miles de operaciones, dominada por el coste de calculo del embedding original.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-all-mpnet-base-v2-32 | Proyeccion lineal post-hoc | 32 | all-mpnet-base-v2 | no disponible | Hugging Face, 51 descargas |
| PCA post-hoc sobre all-mpnet-base-v2 | Proyeccion lineal no supervisada | configurable (p. ej. 32) | all-mpnet-base-v2 | no aplica | Implementacion propia con scikit-learn |
| UMAP sobre all-mpnet-base-v2 | Reduccion no lineal | configurable | all-mpnet-base-v2 | licencia de UMAP (BSD) | Paquete umap-learn |
| sentence-transformers/all-MiniLM-L6-v2 | Encoder nativo de baja dimension | 384 | propio | Apache 2.0 | Hugging Face, ampliamente adoptado |

La diferencia clave frente a PCA o UMAP es que GeoPres optimiza explicitamente la preservacion de distancias euclideas por pares, mientras que PCA maximiza varianza y UMAP preserva estructura local de forma no lineal. Frente a un encoder nativo de menor dimension como MiniLM, GeoPres conserva el backbone original y anade solo una matriz, lo que permite alternar entre espacio completo y proyectado sin reentrenar.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no admite prompts; usarlo como sustituto de un LLM es un error de categoria.
- Dependencia estricta del backbone: la entrada debe ser all-mpnet-base-v2 con el mismo pooling, normalizacion y prefijos que en entrenamiento; embeddings de otro modelo o configuracion invalidan la proyeccion.
- Perdida de informacion inevitable al pasar de 768 a 32 dimensiones; la model card no cuantifica la degradacion en tareas downstream.
- Licencia no declarada: no puede asumirse uso comercial sin verificar los terminos del repositorio y del backbone subyacente.
- Idiomas no declarados: el comportamiento multilingue depende del backbone y no esta documentado para este artefacto.
- Riesgo de sobreajuste al dominio de entrenamiento si los datos de entrenamiento de `W` no representan la distribucion de uso real; la model card no detalla el dataset.
- Adopcion muy baja (51 descargas, 0 likes) y ausencia de benchmarks publicos: tratar como experimental en produccion.
- El paper asociado esta vinculado a EACL 2027; conviene consultar la version final para detalles metodologicos y resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-32
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Paper (OpenReview): https://openreview.net/forum?id=vAWo3CIzqp
- Repositorio de codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
