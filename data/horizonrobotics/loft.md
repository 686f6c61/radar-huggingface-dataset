# HorizonRobotics/LoFT

## Resumen

LoFT (Looped Foundation Transformer for Video Geometry) es un modelo de reconstruccion 3D a partir de video RGB ordenado, publicado por HorizonRobotics. Su pipeline es `image-to-3d` y estima, a partir de una secuencia de fotogramas, la geometria de la escena: profundidad, poses de camara y estructura 3D subyacente. La model card lo describe como un transformer fundacional con arquitectura "looped", una familia poco habitual en vision por computador que reutiliza bloques de atencion en iteraciones sucesivas en lugar de apilar capas independientes.

Es relevante para desarrolladores e investigadores en vision 3D, robotica y reconstruccion de escenas, porque un unico modelo cubre tres tareas que tradicionalmente se abordan con pipelines separados (estimacion de profundidad, estimacion de pose de camara y reconstruccion densa). El repo ocupa 2,1 GB en formato PyTorch y se distribuye bajo Apache 2.0.

La informacion disponible es escasa: la model card es muy breve y no documenta parametros, contexto, cuantizaciones ni benchmarks. Todo dato no presente en el material facilitado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con diseno "looped" (bloques reutilizados iterativamente); detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto de forma principal) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint.pt (PyTorch) + config.json; tamano del repo 2,1 GB |

## Arquitectura y entrenamiento

LoFT se presenta como un "Looped Foundation Transformer for Video Geometry". La idea de un transformer "looped" consiste en ejecutar un mismo bloque (o conjunto reducido de bloques) varias veces sobre la misma representacion, en lugar de costear una pila profunda de capas con parametros independientes. Esto suele reducir parametros manteniendo profundidad efectiva, algo coherente con un checkpoint de 2,1 GB.

La model card no indica el numero de parametros, el numero de iteraciones del bucle, la dimension del modelo, el presupuesto de dato de entrenamiento (tokens o fotogramas), la composicion del dataset ni si hubo post-entrenamiento con RLHF, DPO o ajuste supervisado adicional. Tampoco describe la estrategia de codificacion de fotogramas, los objetivos de perdida (depth, pose, reprojection, etc.) ni si la atencion es global o hibrida con atencion lineal. Toda esa informacion figura como no disponible en el material proporcionado.

## Capacidades

- Reconstruccion de geometria 3D a partir de video RGB ordenado.
- Estimacion de profundidad a partir de secuencias de video (tags: `depth-estimation`).
- Estimacion de pose de camara (tags: `pose-estimation`).
- Reconstruccion de escenas a partir de imagen/fotograma de entrada (pipeline `image-to-3d`).
- Procesamiento de video como entrada, no solo imagen estatica (tag `video`).
- Salida consumible desde PyTorch mediante el checkpoint `checkpoint.pt` y su `config.json`.
- No disponible: soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades de chat o generacion de texto.

## Casos de uso

- Reconstruccion de escenas para robotica: el modelo puede estimar profundidad y poses de camara a partir del video de una camara a bordo, proporcionando una representacion 3D consistente para navegacion, evitacion de obstaculos y planificacion de manipulacion.
- Escaneo 3D con un movil: grabando un video ordenado de un objeto o habitacion, LoFT reconstruye su geometria, evitando pipelines separados de estructura a partir del movimiento (SfM) y estimacion de profundidad monocular.
- Digitalizacion de interiores y gemelos digitales: a partir de recorridos de video, se obtiene una malla o nube de puntos preliminar que luego se refina en un software de modelado, reduciendo el coste de captura con escaneres dedicados.
- Generacion de contenido para RA/RV: el modelo produce profundidad y pose de camara para convertir video ordinario en activos con percepcion de profundidad, utiles en visores de realidad virtual y aumentada.
- Control de calidad industrial y medicion: sobre videos de piezas en movimiento, la estimacion de profundidad y geometria permite detectar deformaciones o medir dimensiones sin escaner laser.
- Simulacion y entrenamiento de politicas: en entornos de simulacion basados en video, la reconstruccion de geometria alimenta la generacion de escenarios sinteticos para entrenar agentes con datos mas realistas.
- Investigacion en vision 3D: como modelo fundacional preentrenado, sirve de inicializacion o linea base para tareas de fotogrametria, odometria visual y reconstruccion densa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los datos de Hugging Face facilitados incluyen metricas (por ejemplo de profundidad como AbsRel o RMSE, de pose como error de rotacion/traslacion, ni de reconstruccion como chamfer distance), ni comparaciones con alternativas.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion; el checkpoint pesa 2,1 GB en PyTorch, por lo que la inferencia precisa al menos esa cifra en memoria de GPU, mas el estado de activaciones y el coste de procesar lipid frames de video (no cuantificado).
- GPU recomendadas: no disponible; por tamano de checkpoint, GPUs con 8-12 GB de VRAM pueden ser suficientes para inferencia en precision reducida, pero no hay confirmacion del autor.
- Compatibilidad con GPU de consumo: plausible en tarjetas NVIDIA de gama media/alta (RTX 3060 12 GB, RTX 4070 en adelante), sin datos confirmados.
- Opciones de despliegue: PyTorch mediante el codigo del repositorio `HorizonRobotics/LoFT`; no se documentan soportes para vLLM, lama.cpp, Ollama ni TGI (no aplican a modelos de vision 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoFT (HorizonRobotics) | Transformer looped para geometria de video | no disponible | no disponible | Apache 2.0 | Hugging Face, repo 2,1 GB |
| Alternativas de reconstruccion 3D por video (DUSt3R, VGGT y similares) | Transformers de vision 3D | no disponible en esta busqueda | no disponible | no disponible | no disponible |

No se dispone de datos de los modelos comparables en la informacion facilitada (ni parametros, ni contexto, ni benchmarks), por lo que la comparativa tecnica queda marcada como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un modelo de vision entrenado sobre datos no descritos, no se puede evaluar el sesgo respecto a escenas, iluminacion, arquitectura o poblaciones.
- Riesgo de alucinacion geometrica: sin datos de evaluacion no se puede cuantificar el error de profundidad ni la deriva de pose en secuencias largas; conviene validar sobre un conjunto propio antes de produccion.
- Limitaciones de entrada: el modelo requiere video RGB ordenado; no hay informacion sobre el numero maximo de fotogramas, la resolucion soportada ni el comportamiento con video desordenado o con movimiento rapido.
- Idiomas: no aplica, es un modelo de vision sin interfaz de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y con la clausula de patentes; conviene revisar las obligaciones de aviso de licencia en el repositorio.
- Estado del proyecto: el repo tiene 0 descargas y 2 likes en el momento de la consulta, con actualizacion el 30 de diciembre de 2026; es un lanzamiento reciente sin comunidades de uso que permitan contrastar el comportamiento.
- Caveat de produccion: no hay documentacion de cuantizacion, de latencia ni de requisitos de VRAM confirmados; el despliegue debe asumirse como experimental en PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/LoFT
- Paper (arXiv): https://arxiv.org/abs/2612.12494
- Codigo: https://github.com/HorizonRobotics/LoFT
- Pagina del proyecto: https://horizonrobotics.github.io/robot_lab/loft/
- Descarga del checkpoint segun la model card: `hf download Svithjod/LoFT checkpoint.pt config.json --local-dir .`
