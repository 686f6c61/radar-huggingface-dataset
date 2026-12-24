# kkalyfo/geopres-gte-multilingual-base-64

## Resumen
GeoPres projection es un artefacto de reduccion de dimensionalidad para los embeddings del modelo Alibaba-NLP/gte-multilingual-base. Consiste en una matriz lineal W de 64 x 768 entrenada por kkalyfo con la libreria GeoPres para proyectar embeddings de 768 dimensiones a 64 preservando las distancias euclideas por pares.

No es un modelo de lenguaje ni un encoder autonomo: el backbone GTE multilingual base esta congelado y no se incluye en el repositorio. Su utilidad practica es reducir 12 veces el coste de almacenamiento y de busqueda vectorial en bases de datos de embeddings (FAISS, pgvector, Qdrant, etc.) manteniendo la estructura geometrica del espacio original.

Es relevante porque permite aprovechar la calidad de un encoder multilingue ya entrenado sin reentrenar el backbone, aplicando una unica multiplicacion de matrices en inferencia. El paper asociado (EACL 2027) documenta el metodo de entrenamiento GeoPres.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | proyeccion lineal (matriz W 64 x 768) sobre backbone congelado Alibaba-NLP/gte-multilingual-base |
| Parametros totales | matriz de 49.152 parametros (sin backbone); el backbone no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone GTE multilingual base, no documentada aqui) |
| Tipos de cuantizacion | no disponible (los pesos de la matriz se almacenan en float) |
| Idiomas soportados | no disponible (herencia del backbone, no especificada en la ficha) |
| Licencia | no disponible |
| Formato de pesos | pesos propios de la libreria geopres (no safetensors ni GGUF; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento
El componente entrenado es una transformacion lineal W de dimensiones 64 x 768 que actua sobre embeddings de 768 dimensiones producidos por Alibaba-NLP/gte-multilingual-base. El objetivo de entrenamiento de GeoPres es preservar las distancias euclideas por pares entre los embeddings originales y proyectados, es decir, una incrustacion casi isometrica al espacio reducido. No se especifican el numero de tokens, la composicion del dataset ni si hubo pasos de refinamiento adicionales en la informacion disponible.

La inferencia es una simple multiplicacion de matrices; no se ejecuta el backbone si el usuario ya dispone de los embeddings, lo que permite aplicar la proyeccion en pipelines externos (TEI, jobs por lotes, bases vectoriales). Es crucial que los embeddings de entrada se hayan calculado con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento de la proyeccion.

## Capacidades
- Reduccion de dimensionalidad de embeddings de 768 a 64 dimensiones.
- Preservacion de distancias euclideas por pares, util para busqueda por similitud, clustering y visualizacion.
- Modo doble: encodificar texto y reducir en un paso con la clase GeoPres, o proyectar embeddings ya calculados con la clase Projection.
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni comportamiento de agente.
- Capacidad multilingue potencialmente heredada del backbone GTE multilingual base, no documentada en esta ficha.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso
- Busqueda semantica a escala: proyectar embeddings de 768 a 64 dimensiones reduce 12 veces el almacenamiento en un indice vectorial y acelera la distancia coseno o euclidea en la busqueda.
- Deduplicacion de documentos: comparar documentos mediante embeddings proyectados para detectar duplicados o cuasi duplicados con menor coste de memoria.
- RAG en produccion: sustituir el embedding completo de GTE multilingual por su version de 64 dimensiones en la rama de recuperacion, manteniendo la recuperacion de fragmentos relevantes con menor huella.
- Clustering y topic modeling: agrupar corpus grandes con KMeans o HDBSCAN sobre embeddings de 64 dimensiones, con tiempos y memoria reducidos.
- Pipelines offline de reevaluacion: recibir embeddings ya generados por otro servicio (TEI, base vectorial) y reposicionarlos al vuelo sin descargar el backbone.
- Recomendacion por similitud de contenido: indexar articulos o items en un motor vectorial con vectores compactos para recomendaciones en tiempo real.
- Visualizacion exploratoria: usar la proyeccion como paso previo a UMAP o t-SNE para analizar colecciones de texto en dashboards.
- Evaluacion de calidad de embeddings: medir la perdida de rendimiento introducida por la reduccion en tareas de recuperacion o clasificacion antes de adoptar la version de 64 dimensiones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: despreciable; la matriz ocupa unos 49.152 parametros (menos de 0,2 MB en float32) y la proyeccion es una multiplicacion de matrices.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Para lotes grandes conviene usar GPU, y cualquier tarjeta consumer (RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier consumer GPU y en CPU.
- Opciones de despliegue: la libreria geopres (`pip install geopres`), integrable en servicios que usen embeddings de GTE multilingual base como TEI o bases vectoriales. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; dependen del volumen de embeddings y del hardware.

## Comparativa con modelos similares
| Modelo | Tipo | Dimension de salida | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| kkalyfo/geopres-gte-multilingual-base-64 | proyeccion lineal sobre GTE multilingual base | 64 | no disponible | no disponible | reduccion 768 -> 64 preservando distancias |
| Alibaba-NLP/gte-multilingual-base (backbone) | encoder de texto | 768 | no disponible | no disponible | modelo original que genera los embeddings |
| PCA o reduccion lineal generica | reduccion estadistica | configurable | no aplica | segun implementacion | no optimiza explicitamente distancias por pares |
| Otros modelos de embeddings compactos (p. ej. MiniLM o paraphrase-multilingual-minilm) | encoder entrenado desde cero | 384 | no disponible | no disponible | entrenamiento completo, no posproyeccion |

## Limitaciones y advertencias
- No es un modelo autonomo: requiere embeddings de Alibaba-NLP/gte-multilingual-base generados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento.
- La licencia no esta declarada en la informacion disponible; no asumir uso comercial sin verificarla.
- Los idiomas soportados no estan documentados; dependen del backbone y de lo evaluado en el paper.
- La cuantizacion de la matriz no se especifica; conviene mantener los pesos en float para no degradar la preservacion de distancias.
- Riesgo de alucinacion no aplica (no genera texto).
- La preservacion de distancias es aproximada; pueden producirse perdidas en tareas de recuperacion de precision alta, por lo que se recomienda evaluar con el corpus propio.
- El repositorio tiene muy poca adopcion (34 descargas, 0 likes) y creado recientemente; conviene revisar el codigo y el paper antes de adoptarlo en produccion.
- El paper asociado es de EACL 2027; su disponibilidad en el repositorio arXiv debe complementarse con el enlace en la ficha.

## Enlaces
- Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-64
- Paper: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete: https://pypi.org/project/geopres/
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
