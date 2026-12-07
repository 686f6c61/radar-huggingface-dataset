# kkalyfo/geopres-gte-multilingual-base-2

## Resumen

GeoPres projection: Alibaba-NLP/gte-multilingual-base -> 2 dimensions es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo (Konstantinos Kalyfommatos, autor del paquete GeoPres). No es un modelo de lenguaje ni un encoder autonomo: es un mapa lineal `W` de forma 2 x 768 entrenado para proyectar embeddings de 768 dimensiones generados por el backbone congelado Alibaba-NLP/gte-multilingual-base a un espacio bidimensional, preservando las distancias euclideas por pares entre los embeddings originales.

El problema que resuelve es el de la visualizacion y el analisis exploratorio de espacios de embeddings multilingues: permite llevar representaciones densas de 768 dimensiones a un plano 2D manteniendo, en la medida de lo posible, la estructura de similitud del espacio original. El metodo subyacente se describe en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027), y el codigo y el paquete se distribuyen en GitHub y PyPI bajo el nombre `geopres`.

La relevancia de esta ficha es acotada y conviene subrayarla: el repositorio tiene un tamano de 0.0 GB, 55 descargas y ningun "like", y la propia model card advierte de que 2 dimensiones es un caso extremo incluido por su utilidad para visualizacion, en el que la retencion de rendimiento en MTEB cae al 35-38 % del modelo completo. No debe confundirse con un modelo listo para produccion en tareas de recuperacion o clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyeccion) de 2 x 768 sobre embeddings congelados de un transformer encoder (backbone no incluido) |
| Parametros totales | 1536 (matriz 2 x 768); el backbone no forma parte del repositorio |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del backbone, no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el backbone es multilingue, pero la model card no detalla la cobertura) |
| Licencia | no disponible |
| Formato de pesos | no disponible (se carga mediante la libreria `geopres`; el repositorio ocupa 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un unico producto matricial: una transformacion lineal `W` de 768 dimensiones de entrada a 2 dimensiones de salida. El backbone Alibaba-NLP/gte-multilingual-base permanece congelado y no se incluye en el repositorio; en inferencia solo se ejecuta una multiplicacion de matrices sobre embeddings ya calculados. El entrenamiento se realizo con la herramienta GeoPres, cuyo objetivo declarado es preservar las distancias euclideas por pares entre los embeddings del backbone en el espacio reducido.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens utilizados ni sobre si se aplicaron tecnicas de alineacion adicionales. La model card unicamente especifica una condicion operativa relevante: los embeddings de entrada deben proceder de Alibaba-NLP/gte-multilingual-base y haberse calculado con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento, de lo contrario la proyeccion no es valida.

## Capacidades

- Proyeccion de embeddings de 768 dimensiones a 2 dimensiones preservando distancias euclideas por pares.
- Encapsulamiento del pipeline completo (codificacion de texto mas reduccion) mediante `GeoPres.from_pretrained`, que devuelve directamente representaciones de forma (n, 2).
- Proyeccion de embeddings preexistentes sin descargar el backbone mediante `Projection.from_pretrained`, pensado para embeddings obtenidos de TEI, una base de datos vectorial o un proceso batch.
- Inferencia de coste minimo: una sola multiplicacion de matrices.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-paso.
- El multilingusimo depende exclusivamente del backbone externo, no del mapa lineal.

## Casos de uso

- Visualizacion de espacios de embeddings: proyectar un corpus multilingue a 2D para inspeccionar clusters, solapamientos entre idiomas o dominios y outliers mediante un scatter plot, aprovechando que el mapa esta entrenado para conservar distancias relativas.
- Analisis exploratorio de datos de texto: reducir embeddings de un conjunto de documentos a coordenadas 2D para colorearlas por tematica, fuente o idioma y detectar agrupaciones inesperadas antes de disenar un pipeline de recuperacion.
- Diagnostico de calidad de un corpus: comparar la proyeccion de embeddings de entrenamiento frente a los de produccion para identificar deriva de dominio, ya que las distancias en el plano reflejan las del espacio completo.
- Demostraciones y material docente: ilustrar de forma grafica como se organizan las representaciones de un encoder multilingue, con un coste computacional despreciable tras calcular los embeddings.
- Previsualizacion ligera en herramientas de anotacion: generar coordenadas 2D para incrustar en un visor interactivo sin necesidad de ejecutar UMAP o t-SNE sobre el conjunto completo, usando la matriz ya entrenada.
- Reduccion de dimensionalidad en pipelines con embeddings ya materializados: aplicar `Projection.project` sobre lotes almacenados en una base vectorial para obtener una vista 2D barata sin volver a codificar texto ni descargar el backbone.
- No es adecuado para recuperacion de informacion, clasificacion, clustering fino ni similitud semantica en produccion, dado el bajo porcentaje de retencion de MTEB indicado por los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por la model card es que, con 2 dimensiones, la retencion de rendimiento en MTEB cae aproximadamente al 35-38 % del modelo completo, segun la seccion 6 del paper asociado. No se detallan tareas concretas, idiomas ni valores absolutos.

## Requisitos de hardware

- VRAM estimada para la proyeccion: inferior a 1 MB para la matriz de 2 x 768; despreciable en cualquier GPU.
- La VRAM real depende del backbone Alibaba-NLP/gte-multilingual-base, que no se incluye en este repositorio y debe cargarse por separado si se usa la ruta `GeoPres.from_pretrained`.
- GPU recomendadas para el backbone: cualquier GPU con al menos unos pocos GB de VRAM; el mapa lineal en si puede ejecutarse en CPU sin coste apreciable.
- Cabe en cualquier GPU de consumo, e incluso en CPU, para la fase de proyeccion.
- Opciones de despliegue: libreria `geopres` (instalable con `pip install geopres`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles de forma explicita; al tratarse de una multiplicacion de matrices sobre embeddings precalculados, el coste es de microsegundos a milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kkalyfo/geopres-gte-multilingual-base-2 | Proyeccion lineal post-hoc | 2 | 1536 (matriz) | no disponible | no disponible | Hugging Face, 55 descargas |
| Alibaba-NLP/gte-multilingual-base | Encoder de embeddings | 768 | no disponible en la informacion proporcionada | no disponible | no disponible | Hugging Face |
| UMAP / t-SNE | Reduccion no parametrica | configurable (2 habitual) | no aplica (algoritmo) | no aplica | permisivas (segun implementacion) | Amplia, librerias estandar |
| PCA | Proyeccion lineal | configurable | no aplica (algoritmo) | no aplica | no aplica | Amplia, librerias estandar |

La diferencia frente a UMAP o t-SNE es que GeoPres aprende una proyeccion lineal fija y reutilizable, lo que permite aplicar la misma transformacion a nuevos embeddings sin reajustar el algoritmo, a costa de una menor flexibilidad para preservar estructuras no lineales.

## Limitaciones y advertencias

- La retencion de rendimiento en MTEB cae al 35-38 % del modelo completo con solo 2 dimensiones, segun los propios autores; el artefacto esta pensado para visualizacion, no para tareas de recuperacion o clasificacion.
- La proyeccion solo es valida para embeddings generados por Alibaba-NLP/gte-multilingual-base con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion invalida el resultado.
- El backbone no esta incluido en el repositorio; la ruta `GeoPres.from_pretrained` requiere descargarlo aparte.
- Licencia no especificada en la informacion disponible: no puede confirmarse el uso comercial sin consultar el repositorio.
- Idiomas soportados no documentados en la model card.
- Riesgo de interpretacion erronea: dos puntos cercanos en el plano 2D no garantizan similitud semantica fina, ya que la proyeccion preserva distancias de forma aproximada y con perdida de informacion.
- Repositorio con 0 "likes" y 55 descargas: ecosistema de validacion muy limitado, sin evidencia de uso en produccion.
- No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-2
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
