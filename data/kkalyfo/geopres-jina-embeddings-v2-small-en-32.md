# kkalyfo/geopres-jina-embeddings-v2-small-en-32

## Resumen

GeoPres projection: jina-embeddings-v2-small-en -> 32 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo. No es un modelo de lenguaje ni un encoder de texto independiente: es una matriz lineal `W` de 32 x 512 entrenada con la libreria GeoPres para proyectar embeddings del modelo `jinaai/jina-embeddings-v2-small-en` (512 dimensiones) a un espacio de 32 dimensiones preservando las distancias euclideas por pares.

El problema que resuelve es el coste de almacenamiento y computo asociado a los embeddings de alta dimensionalidad en bases de datos vectoriales. Al reducir de 512 a 32 dimensiones, el espacio ocupado por vector se reduce en un factor de 16, lo que abarata el almacenamiento y acelera la busqueda por similitud, a cambio de una perdida de informacion que el autor intenta minimizar mediante una proyeccion supervisada por preservacion de distancias.

Es relevante en el contexto de sistemas de recuperacion (RAG) y busqueda semantica a gran escala, donde el coste del indice vectorial es un cuello de botella. El artefacto se apoya en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y en el paquete `geopres` de PyPI. El backbone esta congelado y no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 32 x 512) sobre embeddings congelados de jina-embeddings-v2-small-en |
| Parametros totales | 16.384 (32 x 512) en la matriz de proyeccion; el backbone no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el backbone es `-en`, orientado a ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0.0 GB; se carga via `geopres`) |

## Arquitectura y entrenamiento

La arquitectura es una unica transformacion lineal que mapea un vector de 512 dimensiones a 32 dimensiones. El entrenamiento se realiza con GeoPres, cuyo objetivo es preservar las distancias euclideas por pares entre los embeddings originales del backbone. El backbone `jinaai/jina-embeddings-v2-small-en` permanece congelado y no forma parte del repositorio: solo se distribuye la matriz de proyeccion.

El artefacto se apoya en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). Se trata de una reduccion post-hoc: no se reentrena el encoder, sino que se aprende una proyeccion sobre embeddings ya calculados. La inferencia consiste en una unica multiplicacion de matrices. El autor advierte que la entrada debe ser embeddings de `jinaai/jina-embeddings-v2-small-en` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento.

## Capacidades

- Reduccion de dimensionalidad de embeddings de 512 a 32 dimensiones.
- Proyeccion de embeddings ya calculados sin necesidad de descargar el backbone (clase `Projection`).
- Codificacion y reduccion en un solo paso si se dispone del backbone (clase `GeoPres`).
- Preservacion de distancias euclideas por pares como criterio de entrenamiento.
- No genera texto, no razona, no ejecuta codigo ni soporta tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles: el backbone es de ingles (`-en`).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Compresion de indices vectoriales en RAG: proyectar embeddings de 512 a 32 dimensiones reduce el almacenamiento por vector en un factor de 16, lo que permite mantener indices mas grandes en memoria o en disco.
- Busqueda semantica de bajo coste: al ser una unica multiplicacion de matrices, la proyeccion anade latencia minima a pipelines que ya calculan embeddings con el backbone.
- Reutilizacion de embeddings existentes: la clase `Projection` permite reducir embeddings ya almacenados en una base de datos vectorial sin volver a codificar el texto ni descargar el backbone.
- Precomputo por lotes: en trabajos batch que generan embeddings con TEI u otro servidor, se puede aplicar la proyeccion a posteriori para poblar un indice compacto.
- Prototipado de sistemas de recuperacion: permite comparar rapidamente el comportamiento de un indice de 32 dimensiones frente al de 512 antes de comprometerse con una infraestructura.
- Filtrado previo en pipelines de dos etapas: usar el espacio de 32 dimensiones para un primer cribado barato y reordenar los candidatos con el embedding completo de 512 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; la matriz de proyeccion ocupa 16.384 parametros (decenas de KB en precision estandar).
- GPU recomendadas: no se requiere GPU para la proyeccion; cualquier CPU sirve para una multiplicacion de matrices de 512 x 32.
- Cabe en cualquier GPU consumer e incluso en CPU; el coste real lo determina el backbone si se usa la clase `GeoPres`.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; al ser una unica multiplicacion de matrices, el coste dominante sera el del backbone si se codifica texto.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geopres-jina-embeddings-v2-small-en-32 | Proyeccion lineal post-hoc | 32 | no disponible | no disponible | Hugging Face (130 descargas) |
| jinaai/jina-embeddings-v2-small-en | Encoder de texto | 512 | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Alternativas de reduccion (PCA, UMAP) | Reduccion no supervisada | configurable | no aplica | segun implementacion | Amplia |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo es valido para embeddings generados por `jinaai/jina-embeddings-v2-small-en` con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; otra entrada invalida la proyeccion.
- La reduccion de 512 a 32 dimensiones implica perdida de informacion; no se han publicado metricas de recuperacion en la informacion disponible.
- El backbone es de ingles (`-en`), por lo que el uso multilingue no esta soportado de forma nativa.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio.
- El repositorio tiene 0.0 GB y no incluye el backbone; es necesario descargarlo por separado si se usa la clase `GeoPres`.
- Riesgo de sesgos y alucinacion: no aplica directamente al ser una proyeccion, pero hereda los sesgos del backbone en el espacio reducido.
- Sin datos de benchmarks ni de latencia publicados; conviene evaluar en el dominio concreto antes de produccion.
- Popularidad muy baja (130 descargas, 0 likes): soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-32
- Backbone: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
