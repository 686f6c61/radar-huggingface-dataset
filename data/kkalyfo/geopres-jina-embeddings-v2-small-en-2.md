# kkalyfo/geopres-jina-embeddings-v2-small-en-2

## Resumen

GeoPres projection para jina-embeddings-v2-small-en es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo (Konstantinos Kalyfommatos) bajo la libreria `geopres`. No se trata de un modelo de lenguaje ni de un encoder de texto completo, sino de un mapa lineal `W` de dimensiones 2 x 512 entrenado para proyectar los embeddings de 512 dimensiones producidos por `jinaai/jina-embeddings-v2-small-en` a un espacio bidimensional, preservando las distancias euclideas por pares entre vectores.

El objetivo es permitir visualizacion y exploracion de espacios de embeddings de texto en 2D con una transformacion lineal barata (una unica multiplicacion de matrices en inferencia), manteniendo la mayor fidelidad posible a la geometria original. El backbone Jina queda congelado y no se incluye en el repositorio: el artefacto publicado es unicamente la matriz de proyeccion, por lo que el tamano del repo es practicamente nulo.

Es relevante como ejemplo de tecnica post-hoc de reduccion de dimensionalidad aplicada a embeddings de texto, con paper asociado en EACL 2027. Conviene subrayar que la model card advierte explicitamente de que 2 dimensiones es un caso extremo pensado para visualizacion y que la retencion en MTEB cae al 35-38% respecto al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyeccion) de 2 x 512 sobre embeddings de jina-embeddings-v2-small-en |
| Parametros totales | 1024 (matriz W de 2 x 512); el backbone no se incluye |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone Jina, no especificado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el backbone Jina es de tipo `-en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (distribuido via `geopres`, presumiblemente matriz serializada; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto consiste en una matriz `W` de 2 filas por 512 columnas entrenada con la herramienta GeoPres para preservar distancias euclideas por pares entre los embeddings de `jinaai/jina-embeddings-v2-small-en`. El backbone Jina se mantiene congelado y no forma parte del repositorio; la inferencia se reduce a una multiplicacion matricial sobre embeddings ya calculados.

El entrenamiento se realiza sobre embeddings producidos con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion en ese preprocesado invalida la proyeccion. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales de regularizacion o fine-tuning. El metodo esta descrito en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

## Capacidades

- Proyeccion de embeddings de 512 dimensiones a 2 dimensiones mediante una unica multiplicacion de matrices.
- Preservacion de distancias euclideas por pares en el espacio reducido, segun el criterio de entrenamiento de GeoPres.
- Dos modos de uso: encoding completo (`GeoPres.from_pretrained(...).embed([...])`) o proyeccion de embeddings ya calculados (`Projection.from_pretrained(...).project(embeddings)`).
- El modo `Projection` no descarga el backbone, solo la matriz.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el backbone subyacente es de tipo `-en`.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Visualizacion de espacios de embeddings: proyectar un corpus de embeddings Jina a 2D y representarlo en un scatter plot para inspeccionar agrupamientos, outliers y estructura semantica. Es el caso de uso principal segun la model card.
- Analisis exploratorio de datos textuales: reducir embeddings de resenas, tickets o documentos a 2D para detectar clusters tematicos antes de aplicar clustering formal en el espacio completo.
- Diagnostico de pipelines de embeddings: comparar visualmente como se distribuyen los embeddings de distintos lotes o versiones de preprocesado para detectar desviaciones.
- Prototipado rapido de interfaces de exploracion: incorporar una vista 2D de un corpus en una herramienta interna sin coste de entrenamiento adicional, reutilizando embeddings ya almacenados en una base vectorial.
- Auditoria de calidad del preprocesado: verificar que pooling, normalizacion y prefijos coinciden con los del entrenamiento observando la coherencia geometrica de la proyeccion.
- Docencia y divulgacion: ilustrar conceptos de geometria de embeddings y reduccion de dimensionalidad con un caso real y reproducible mediante `pip install geopres`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que, a 2 dimensiones, la retencion en MTEB cae al 35-38% respecto al modelo completo (seccion 6 del paper).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la matriz W ocupa 1024 valores y la operacion es una multiplicacion de matrices.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles de forma explicita; al ser una multiplicacion matricial de 512 a 2, el coste es despreciable frente al encoding del backbone.
- Nota: si se usa el modo `embed`, el coste real lo determina el backbone Jina, que debe descargarse aparte.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-jina-embeddings-v2-small-en-2 | Proyeccion lineal post-hoc | 2 | no aplica | no disponible | Hugging Face, 123 descargas |
| PCA / UMAP sobre embeddings Jina | Reduccion post-hoc generica | configurable | no aplica | segun implementacion | ampliamente disponible |
| jinaai/jina-embeddings-v2-small-en (backbone) | Encoder de texto | 512 | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que 2 dimensiones es un caso extremo pensado para visualizacion y que la retencion en MTEB cae al 35-38% respecto al modelo completo; no es adecuado para recuperacion, similitud semantica fina ni ranking en produccion.
- La entrada debe ser exactamente embeddings de `jinaai/jina-embeddings-v2-small-en` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion invalida la proyeccion.
- El backbone no se incluye en el repositorio y debe obtenerse por separado para el modo `embed`.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio del autor.
- Idiomas no disponibles; el backbone es de tipo `-en`, por lo que la utilidad en castellano no esta garantizada.
- Riesgo de interpretacion erronea: la estructura visual en 2D no refleja necesariamente la geometria completa de 512 dimensiones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio tiene 0.0 GB y 0 likes, lo que sugiere un artefacto experimental de baja adopcion; conviene validar su comportamiento en el caso de uso concreto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-2
- Backbone: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete: https://pypi.org/project/geopres/
