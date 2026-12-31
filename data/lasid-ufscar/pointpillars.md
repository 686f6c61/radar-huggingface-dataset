# LaSID-UFSCar/PointPillars

## Resumen
PointPillars es un modelo de deteccion 3D de objetos sobre nubes de puntos LiDAR, publicado en el repositorio de Hugging Face de LaSID-UFSCar (grupo de investigacion de la Universidad Federal de Sao Carlos). Convierte la nube de puntos en una representacion intermedia de "pilares" verticales que se procesan con una red convolucional 2D y, posteriormente, con una cabeza de deteccion que predice cajas 3D orientadas.

El modelo se presenta como material asociado a un articulo (arXiv 2612.45651) y a un repositorio de GitHub del autor, no como un modelo de lenguaje generativo: su salida son cajas 3D con clase y orientacion, no texto. El repositorio ocupa 0.0 GB y no declara pipeline ni idiomas, lo que indica que el peso o los artefactos de inferencia no estan publicados directamente en Hugging Face en el momento de la consulta.

Su relevancia actual es acotada: PointPillars es una arquitectura de referencia consolidada para deteccion 3D en conduccion autonoma y robotica, pero esta publicacion concreta no reporta resultados verificados (las metricas declaradas estan marcadas como no verificadas) y no incluye informacion de entrenamiento ni pesos descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointPillars (codificador de pilares con convolucion 2D y cabeza de deteccion 3D) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision 3D, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de deteccion, sin salida textual) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0.0 GB, sin pesos publicados) |

## Arquitectura y entrenamiento
PointPillars es una arquitectura de deteccion de objetos 3D en nubes de puntos LiDAR. Segmenta el espacio en rejilla sobre el plano XY y agrupa los puntos en pilares verticales; cada pilar se codifica como un vector de caracteristicas (pseudoimagen) y se procesa con una backbone convolucional 2D seguida de una red de deteccion con cabezas de clasificacion y regresion de cajas 3D con orientacion. Esta diseno permite inferencia en tiempo real en GPUs de consumo, a diferencia de metodos basados en voxeles 3D densos.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de puntos, la composicion del dataset ni si se aplico alguna tecnica de post-entrenamiento. La unica referencia a datos es la evaluacion declarada sobre nuScenes. El repositorio enlazado (github.com/UFSCar-LaSID/bg_gt_filter) y el articulo arXiv 2612.45651 corresponden a un trabajo de filtrado de ground truth en segundo plano, pero la model card no detalla la relacion exacta entre ese trabajo y las configuraciones de entrenamiento del modelo.

## Capacidades
- Deteccion 3D de objetos en nubes de puntos LiDAR: devuelve cajas 3D con clase, centro, dimensiones y orientacion.
- Procesamiento de nubes de puntos dispersas mediante representacion en pilares, adecuada para sensores LiDAR de 32, 64 o 128 haces.
- Operacion en tiempo casi real, por su naturaleza convolucional 2D y su bajo coste computacional.
- Evaluacion declarada sobre nuScenes, un benchmark de conduccion autonoma con 1000 escenas anotadas.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues.
- No dispone de modo de vision generalista ni de entrada de imagen RGB documentada.

## Casos de uso
- Conduccion autonoma en ciudad y carretera: el modelo detecta vehiculos, peatones, ciclistas y obstaculos a partir del LiDAR en el rango de los ~50 metros habituales de nuScenes, proporcionando cajas 3D directamente utilizables por el modulo de planificacion.
- Fusion sensorial en vehiculos: las cajas 3D generadas por PointPillars se proyectan sobre la imagen de camara para asociacion y seguimiento multi-objeto (tracking) en pipelines tipo perception-fusion.
- Robotica movil en interiores y exteriores: deteccion de personas y obstaculos con LiDAR 3D en robots de almacen o de reparto, donde el coste de inferencia debe mantenerse bajo en GPUs embebidas.
- Generacion de ground truth sintetico o filtrado de anotaciones: el repositorio enlazado (bg_gt_filter) sugiere uso en depuracion y filtrado de anotaciones de segundo plano, util para limpiar datasets de deteccion 3D antes de reentrenar.
- Control de infraestructuras viarias: monitorizacion de trafico mediante LiDAR instalado en postes, contando y clasificando vehiculos a partir de cajas 3D.
- Investigacion academica de referencia: linea base para comparar metodos de deteccion 3D mas recientes (CenterPoint, PointPillars mejorados, metodos basados en transformers) sobre nuScenes con una arquitectura simple y reproducible.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (todos marcados como no verificados):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| PointPillars | nuScenes | mAP | 0.391 |
| PointPillars | nuScenes | NDS | 0.527 |

No se han publicado en la informacion disponible otros resultados de benchmarks (KITTI, Waymo, etc.) ni comparativas directas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general de la familia PointPillars, el modelo es de tamano reducido y cabe en GPUs de consumo, pero no hay datos concretos publicados en esta ficha.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no confirmado con datos concretos; por arquitectura (backbone convolucional 2D ligera) es habitual que quepa en GPUs como RTX 3060 o RTX 4090, pero sin pesos publicados no es verificable.
- Opciones de despliegue: no disponible. El repositorio enlazado en GitHub es la unica via de uso documentada; no constan scripts de vLLM, llama.cpp, Ollama, TGI ni TensorRT para esta publicacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Dataset evaluado | mAP (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointPillars (LaSID-UFSCar) | Pilares + CNN 2D | nuScenes | 0.391 | MIT | Repo HF 0.0 GB, sin pesos |
| PointPillars (referencia original, Lang et al.) | Pilares + CNN 2D | KITTI | no disponible | MIT / BSD segun release | Repositorios publicos |
| CenterPoint | Voxeles + deteccion por centro | nuScenes | no disponible | MIT (implementacion) | MMDetection3D |
| PointRCNN | Segmentacion y propuesta sobre puntos | KITTI | no disponible | MIT | Repositorios publicos |

No se dispone de resultados comparativos publicados en la informacion proporcionada para realizar una comparativa con numeros.

## Limitaciones y advertencias
- Sesgos conocidos: no hay informacion sobre sesgos en la model card. En general, los modelos de deteccion 3D LiDAR estan sesgados por la distribucion geografica, climatica y de sensores del dataset de entrenamiento (nuScenes se recogio en Boston y Singapur).
- Riesgo de alucinacion: aqui se traduce en falsos positivos y falsos negativos de deteccion, especialmente en objetos ocluidos, a larga distancia o con lluvia, nieve o niebla. Las metricas declaradas (mAP 0.391) no estan verificadas.
- Limitaciones de contexto o idioma: no aplica, no es un modelo de lenguaje. La limitacion relevante es la geometria de sensores: el modelo asume un rango, resolucion y distribucion de LiDAR concreta.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion. No obstante, el uso de nuScenes para entrenar o evaluar puede estar sujeto a sus propios terminos de uso, no cubiertos por la licencia MIT del modelo.
- Caveat importante: el repositorio de Hugging Face no contiene pesos (tamano 0.0 GB) ni se declara pipeline; no hay confirmacion de que el modelo sea descargable ni inferible directamente desde HF. La unica via documentada de uso es el repositorio en GitHub.
- No hay informacion sobre datos de entrenamiento, portanto no se puede auditar el origen de las anotaciones ni el uso de licencias de datasets.
- Ambiguedad del identificador: el repositorio combina el nombre de la arquitectura (PointPillars) con un trabajo de filtrado de ground truth (bg_gt_filter, arXiv 2612.45651); la model card no aclara si los pesos corresponden a un PointPillars estandar o a una variante especifica del paper.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/LaSID-UFSCar/PointPillars
- Repositorio en GitHub: https://github.com/UFSCar-LaSID/bg_gt_filter
- Articulo: https://huggingface.co/papers/2612.45651
- Fuente del articulo (arXiv): https://arxiv.org/abs/2612.45651
