# LabyrinthAl/household_tasks_demo

## Resumen

`LabyrinthAl/household_tasks_demo` es un dataset de demostraciones humanas egocéntricas (no un modelo de lenguaje) publicado por LabyrinthAI en formato LeRobot v2.1. Contiene grabaciones de seis tareas domésticas realizadas por personas con una cámara montada en la cabeza, sincronizadas con el seguimiento de la pose de las manos y datos de IMU por mano. El objetivo es servir como corpus de entrenamiento para aprendizaje por imitación en robótica, especialmente para políticas visuomotoras que aprenden de demostraciones humanas en lugar de teleoperación con robots.

El conjunto liberado públicamente es una versión de demostración: incluye 2.216 episodios, 319.869 fotogramas y unas 2,96 horas de vídeo a 30 fps en resolución 640×480. La model card indica explícitamente que esta release no incluye anotaciones ni segmentación en subtareas; la versión completa, con anotaciones sincronizadas y segmentación a nivel de tarea, se distribuye a través de la plataforma Delphi del propio autor.

Es relevante ahora porque el ecosistema LeRobot de Hugging Face se ha convertido en el estándar de facto para compartir datos de robótica en formato tabular Parquet + vídeo MP4, y porque los datasets egocéntricos con pose de manos permiten entrenar políticas de manipulación sin necesidad de un robot físico durante la recogida de datos. La licencia CC-BY-4.0 facilita su reutilización comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (dataset de demostraciones, no modelo neuronal) |
| Parametros totales | no disponible (no es un modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset no contiene texto multilingüe) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Parquet (datos tabulares por fotograma) + MP4 AV1 (vídeo) + JSONL (metadatos LeRobot v2.1) |

Especificaciones adicionales del dataset:

| Parametro | Valor |
|---|---|
| Tamaño del repositorio | 4,2 GB |
| Episodios | 2.216 |
| Fotogramas totales | 319.869 |
| Duración total | ~2,96 h (10.663,1 s) |
| Frecuencia de vídeo | 30 fps |
| Resolución de vídeo | 640×480 RGB, AV1, sin audio |
| Duración de episodio | mín. 0,4 s, media 4,812 s, mediana 3,4 s, máx. 45,8 s |
| Categoría de tamaño | 1K < n < 10K |
| Tareas | 6 (Fold Hand Towel, Organize Toiletries, Put Dry Good in Bag, Pair Roll Socks, Set Table, Stack Magazine Books) |
| Cámara | `observation.images.camera_1` (egocéntrica, montada en cabeza) |
| Pose | `observation.human_posture_1` (7 valores: posición x,y,z en metros + cuaternión qx,qy,qz,qw) |
| IMU | `observation.imu_1` (17 valores: ID de sensor, aceleración libre, cuaternión de orientación, aceleración, giroscopio, magnetómetro) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: este repositorio no contiene pesos de un modelo neuronal, sino un corpus de datos estructurado según el esquema LeRobot v2.1. La organización es la estándar del ecosistema: `data/chunk-XXX/episode_XXXXXX.parquet` para los datos tabulares por fotograma, `videos/chunk-XXX/observation.images.camera_1/episode_XXXXXX.mp4` para el vídeo por episodio y `meta/info.json`, `episodes.jsonl`, `episodes_stats.jsonl` y `tasks.jsonl` para los metadatos.

La particularidad técnica del dataset es la combinación de tres modalidades sincronizadas por fotograma: vídeo RGB egocéntrico, pose de mano relativa al marco de la cabeza (con la posición de la cabeza expresada en el marco mundial) y muestras de IMU por mano. Esta combinación permite entrenar políticas que infieran la trayectoria de la mano a partir del vídeo, o que fusionen visión e inercia para mejorar la estimación de pose. No se documenta en la información disponible el proceso de captura, el hardware de la cámara o de la IMU, ni el número de sujetos que participaron.

## Capacidades

- Almacenar y servir demostraciones humanas egocéntricas de tareas domésticas en formato LeRobot v2.1, listo para `lerobot` y herramientas compatibles.
- Proporcionar pares vídeo-pose por fotograma para aprendizaje por imitación visuomotora.
- Ofrecer datos de IMU por mano sincronizados con el vídeo para fusión sensorial y estimación de orientación.
- Permitir el entrenamiento de políticas de manipulación sin teleoperación de robot durante la recogida.
- Servir como base para segmentación de subtareas (aunque esta release no incluye dicha segmentación).
- Cubrir seis tareas domésticas distintas con distribución de episodios desigual (desde 10 en Pair Roll Socks hasta 31 en Set Table).

## Casos de uso

- Entrenamiento de políticas visuomotoras por imitación: usar los pares vídeo-pose para que un manipulador aprenda a reproducir trayectorias de mano en tareas como doblar una toalla o poner la mesa, sin necesidad de teleoperar un robot durante la captura.
- Investigación en estimación de pose de mano desde vídeo egocéntrico: el dataset ofrece ground truth de pose (posición y cuaternión) alineado fotograma a fotograma con el vídeo, útil para entrenar y evaluar modelos de hand tracking.
- Fusión visión-IMU: las 17 dimensiones de IMU por mano permiten estudiar cómo mejorar la estimación de orientación combinando inercia con vídeo, un problema clásico en wearables.
- Preentrenamiento de representaciones para robótica: el corpus puede usarse para preentrenar encoders visuales con datos egocéntricos humanos antes de ajustar con datos de robot real.
- Segmentación temporal de tareas: aunque esta release no incluye anotaciones, los episodios etiquetados por tarea permiten entrenar modelos de clasificación o segmentación de acciones domésticas.
- Benchmark de generalización entre tareas: las seis tareas con distinta duración y número de episodios permiten evaluar la transferencia de políticas entre manipulaciones de objetos distintos.
- Docencia y prototipado en robótica: al ser un dataset pequeño (4,2 GB) y con licencia permisiva, es adecuado para cursos y pruebas de concepto con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 4,2 GB para el repositorio completo; se recomienda SSD para lectura secuencial de Parquet y vídeo.
- VRAM para entrenamiento: depende de la política que se entrene, no del dataset. Para políticas visuomotoras pequeñas (tipo ACT o Diffusion Policy) con lotes moderados, una GPU consumer de 12-24 GB (RTX 3090, RTX 4090) suele ser suficiente; para lotes grandes o modelos de visión de mayor tamaño, se recomienda A100 o H100.
- VRAM para inferencia: no aplica al dataset en sí; depende del modelo entrenado con él.
- GPU recomendadas: RTX 4090 o A100 para entrenamiento de políticas; cualquier GPU con soporte CUDA para preprocesado.
- Despliegue: el formato LeRobot es compatible con la librería `lerobot` de Hugging Face; los Parquet se leen con `pandas`/`pyarrow` y los MP4 con `decord`, `PyAV` o `torchvision`.
- Latencia y throughput: no disponibles; dependen del pipeline de carga y del modelo entrenado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datasets comparables de demostraciones egocéntricas con pose de manos e IMU en formato LeRobot, por lo que no se puede establecer una comparación rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Esta release no incluye anotaciones ni segmentación en subtareas; la versión completa se distribuye a través de la plataforma Delphi del autor, lo que introduce una dependencia comercial para quien necesite etiquetas.
- El dataset es una demostración: 2.216 episodios y ~2,96 horas pueden ser insuficientes para entrenar políticas robustas sin datos adicionales.
- La distribución de episodios por tarea es desigual (de 10 a 31), lo que puede introducir desequilibrio de clases en el entrenamiento.
- Duración media de episodio de 4,812 s (mediana 3,4 s) y máxima de 45,8 s: los episodios son cortos, lo que limita el entrenamiento de tareas de horizonte largo.
- No se documentan el hardware de captura, el número de sujetos ni la demografía, por lo que se desconocen sesgos de captura (iluminación, entorno doméstico concreto, estilo de manipulación).
- El vídeo está codificado en AV1, códec que no todas las librerías de decodificación soportan de forma nativa; puede requerir FFmpeg reciente o `PyAV`.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar los términos de la versión enriquecida de Delphi antes de usarla en producción.
- Al ser datos de personas reales, deben considerarse las implicaciones de privacidad de las grabaciones egocéntricas, aunque no se documenta si los rostros u otros identificadores aparecen en el vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/LabyrinthAl/household_tasks_demo
- Plataforma Delphi (dataset completo): https://delphi.labyrinthai.co/plans
- Librería LeRobot: https://github.com/huggingface/lerobot
