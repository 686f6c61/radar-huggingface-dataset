# kkalyfo/geopres-qwen3-embedding-0.6b-128

## Resumen

GeoPres projection: Qwen3-Embedding-0.6B -> 128 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo. No es un modelo de lenguaje ni un modelo de embeddings completo, sino una matriz lineal `W` de 128 x 1024 entrenada con la herramienta GeoPres para proyectar embeddings de 1024 dimensiones generados por Qwen/Qwen3-Embedding-0.6B a un espacio de 128 dimensiones, preservando las distancias euclideas por pares entre vectores.

El problema que resuelve es el coste de almacenamiento y computo asociado a embeddings de alta dimension en bases de datos vectoriales: reducir de 1024 a 128 dimensiones disminuye el espacio ocupado y acelera la busqueda por similitud, manteniendo la estructura geometrica del espacio original. El backbone Qwen3-Embedding-0.6B permanece congelado y no se incluye en el repositorio; la inferencia consiste en una unica multiplicacion matricial.

El artefacto esta vinculado a un articulo academico (EACL 2027) sobre reduccion post-hoc de dimensionalidad de embeddings de texto, y se distribuye como paquete de Python (`geopres`). Su relevancia es practica para pipelines de recuperacion aumentada (RAG) y busqueda semantica que ya usan Qwen3-Embedding-0.6B y necesitan optimizar costes de indexacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 128 x 1024) sobre embeddings congelados de Qwen3-Embedding-0.6B |
| Parametros totales | 131.072 (matriz 128 x 1024); el backbone Qwen3-Embedding-0.6B (0,6 mil millones) no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen3-Embedding-0.6B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga mediante la libreria `geopres`; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura es una transformacion lineal unica: una matriz `W` de 128 filas por 1024 columnas que mapea embeddings de Qwen3-Embedding-0.6B (1024 dimensiones) a un espacio reducido de 128 dimensiones. El backbone esta congelado y no forma parte del repositorio, por lo que el artefacto solo contiene la proyeccion. La inferencia es una multiplicacion matricial, sin capas adicionales ni no linealidades.

El entrenamiento se realizo con la herramienta GeoPres, cuyo objetivo es preservar las distancias euclideas por pares entre los embeddings originales tras la reduccion. La model card indica que los embeddings de entrada deben calcularse con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento. El metodo se describe en el articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a una proyeccion lineal).

## Capacidades

- Reduccion de dimensionalidad de embeddings: transforma vectores de 1024 a 128 dimensiones preservando distancias euclideas por pares.
- Codificacion y reduccion en un solo paso: el metodo `embed` codifica texto con el backbone y aplica la proyeccion.
- Proyeccion de embeddings preexistentes: el metodo `project` reduce matrices de embeddings ya calculados (por ejemplo, desde TEI o una base de datos vectorial) sin descargar el backbone.
- Integracion en pipelines de busqueda vectorial para disminuir el espacio de almacenamiento y el coste de comparacion.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un componente de post-procesado de embeddings.
- Capacidades multilingues: no disponibles de forma explicita; dependen del backbone Qwen3-Embedding-0.6B, no documentadas en esta model card.

## Casos de uso

- Indexacion vectorial a escala: reducir embeddings de 1024 a 128 dimensiones antes de insertarlos en una base de datos vectorial disminuye el espacio de almacenamiento aproximadamente en un factor de 8 y acelera las busquedas por similitud.
- RAG con Qwen3-Embedding-0.6B: en un pipeline de recuperacion aumentada que ya use este backbone, la proyeccion permite mantener la calidad geometrica del espacio mientras se reduce el coste de memoria del indice.
- Busqueda semantica en dispositivos con recursos limitados: vectores de 128 dimensiones caben en memoria y se comparan mas rapido, lo que facilita despliegues en entornos con poca RAM o CPU.
- Re-procesado de embeddings existentes: si los embeddings ya estan calculados (por ejemplo, en un job por lotes o en un servicio TEI), `Projection.project` los reduce sin necesidad de volver a codificar texto ni descargar el backbone.
- Deduplicacion y clustering de documentos: con vectores mas compactos, el calculo de distancias por pares para agrupar o deduplicar corpus grandes resulta mas barato computacionalmente.
- Experimentacion academica: sirve como referencia reproducible para evaluar la perdida de calidad de la reduccion post-hoc de dimensionalidad en tareas de recuperacion, tal como se describe en el articulo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la proyeccion es una matriz de 128 x 1024 (aproximadamente 131.072 parametros); en precision de 32 bits ocupa unos 0,5 MB, por lo que cabe en cualquier GPU o incluso en CPU.
- Si se usa el metodo `embed`, se requiere ademas cargar el backbone Qwen3-Embedding-0.6B (0,6 mil millones de parametros), con un requisito de VRAM no especificado en la informacion disponible.
- GPU recomendadas: no disponibles para el backbone; la proyeccion en si no requiere GPU dedicada.
- Cabe en GPU de consumo: si, la proyeccion sola cabe en cualquier GPU de consumo e incluso en CPU; el backbone depende de su propio tamano.
- Opciones de despliegue: paquete Python `geopres` (`pip install geopres`), con carga mediante `GeoPres.from_pretrained` o `Projection.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una multiplicacion matricial, el coste es despreciable frente a la codificacion con el backbone.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye artefactos comparables de reduccion de dimensionalidad de embeddings ni datos de rendimiento frente a alternativas como PCA, UMAP o autoencoders.

## Limitaciones y advertencias

- Solo funciona con embeddings de Qwen/Qwen3-Embedding-0.6B calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; otros backbones o configuraciones produciran proyecciones incorrectas.
- No es un modelo autonomo: sin el backbone no puede codificar texto; solo reduce embeddings existentes.
- La reduccion de 1024 a 128 dimensiones puede degradar la calidad en tareas que dependan de matices finos del espacio original; no se publican metricas de perdida en la informacion disponible.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas soportados no disponibles: dependen del backbone y no se documentan en esta model card.
- El repositorio tiene un tamano de 0.0 GB y 52 descargas, lo que sugiere un artefacto pequeno y poco validado por la comunidad; no hay likes ni pipeline declarado.
- Riesgo de alucinacion no aplicable (no genera texto); el riesgo principal es la perdida de fidelidad geometrica tras la proyeccion.
- No se documentan sesgos conocidos; al ser una transformacion lineal entrenada sobre embeddings, podria heredar sesgos del backbone Qwen3-Embedding-0.6B.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-qwen3-embedding-0.6b-128
- Backbone: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
