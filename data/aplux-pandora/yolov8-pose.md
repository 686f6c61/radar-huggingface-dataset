# APLUX-Pandora/YOLOv8-Pose

## Resumen

YOLOv8-Pose de APLUX-Pandora es un paquete de modelos de estimacion de pose multi-persona de una sola etapa, con 17 keypoints COCO, precompilados y empaquetados en formato AIDEM para ejecutarse en la NPU Hexagon de Qualcomm mediante QNN HTP en precision `w8a8`. Deriva de los pesos de Ultralytics YOLOv8-Pose y se distribuye con la misma licencia AGPL-3.0.

El modelo resuelve la deteccion simultanea de personas y la localizacion de sus puntos clave corporales en imagenes de 640x640, ofreciendo variantes de distinto tamano (`yolov8n_pose`, `yolov8s_pose`, `yolov8m_pose`, `yolov8l_pose` y `yolov8x_pose`) y compilaciones especificas para los SoC QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490. Su relevancia radica en que elimina la necesidad de instalar QNN por separado: basta con el Aidlux LMS del dispositivo y el SDK del repositorio de demostracion.

El repositorio ocupa 0,6 GB y no registra descargas ni likes en el momento de la consulta. No es un modelo de lenguaje: no dispone de contexto, parametros de texto ni capacidades generativas, por lo que las filas correspondientes de la ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8-Pose (detector de una etapa con cabeza de keypoints, derivado de Ultralytics) |
| Parametros totales | no disponible (variantes n/s/m/l/x de YOLOv8-Pose) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | w8a8 (entero de 8 bits en pesos y activaciones) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (o licencia enterprise de Ultralytics) |
| Formato de pesos | AIDEM (model.json mas carpeta de dispositivo y precision), empaquetado para QNN HTP |

## Arquitectura y entrenamiento

Se trata de un detector de una sola etapa basado en la familia YOLOv8 de Ultralytics, con una cabeza especifica de estimacion de pose que predice 17 keypoints COCO por persona junto con la caja delimitadora y la puntuacion de deteccion. Las variantes cubren los cinco escalones habituales de la familia (n, s, m, l, x) y todas operan sobre entradas de 640x640.

Los pesos no se han entrenado desde cero en este repositorio: se convierten desde Ultralytics YOLOv8-Pose y se compilan para la NPU Hexagon de Qualcomm con QNN HTP en precision `w8a8`. No se proporcionan en la informacion disponible datos sobre el dataset de entrenamiento original, el numero de tokens o imagenes, ni sobre tecnicas de ajuste como RLHF o DPO, que no aplican a un modelo de vision de este tipo.

## Capacidades

- Estimacion de pose multi-persona en una sola pasada, con 17 keypoints COCO por deteccion.
- Deteccion de personas con caja delimitadora, puntuacion de deteccion y puntuaciones por keypoint.
- Parametros de inferencia configurables: `score_threshold` y `max_detections` (por ejemplo, 0,3 y 32 en el ejemplo de la model card).
- Medicion de latencia por inferencia mediante el atributo `inference_ms`.
- Ejecucion acelerada en NPU Hexagon (QNN HTP) en los SoC QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490.
- Integracion mediante SDK de Python (`pandora_yolov8_pose.PoseEstimationModel`) y demo web incluida en el repositorio de demostracion.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Analisis de aforo y ocupacion en espacios publicos: el modelo detecta multiples personas y sus keypoints en una sola pasada, lo que permite contar individuos y estimar su postura en tiempo real sobre dispositivos con NPU Qualcomm.
- Monitorizacion de seguridad laboral: la deteccion de keypoints permite comprobar posturas (por ejemplo, elevacion de brazos o inclinacion del torso) y generar alertas cuando se detectan posiciones de riesgo.
- Rehabilitacion y ejercicio fisico en dispositivos edge: al ejecutarse en la NPU de un SoC QCS, puede integrarse en aplicaciones de seguimiento de movimientos sin enviar video a la nube.
- Control gestual e interaccion hombre-maquina: los keypoints de brazos y manos (segun el esquema COCO) sirven para reconocer gestos en aplicaciones de realidad aumentada o paneles interactivos.
- Analisis deportivo automatizado: el modelo permite extraer esqueletos de jugadores en secuencias de video para calcular angulos articulares y trayectorias, con la latencia baja que ofrece la ejecucion en NPU.
- Robotica y conduccion asistida en edge: la estimacion de pose de peatones y operarios puede alimentar sistemas de percepcion embebidos en plataformas con QCS8550 o QCS9075, donde el consumo y la latencia son criticos.
- Anonimizacion de video: a partir de las cajas y keypoints detectados se pueden aplicar mascaras o desenfoques sobre las personas antes de almacenar o transmitir el video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU convencional: esta disenado para la NPU Hexagon de Qualcomm mediante QNN HTP en precision `w8a8`.
- SoC soportados: QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490, cada uno con su carpeta de dispositivo correspondiente.
- Requiere el Aidlux LMS en el dispositivo (`sudo lms check` debe devolver true); no hace falta instalar QNN por separado.
- No cabe en GPU consumer en el sentido habitual porque el paquete AIDEM esta pensado para el runtime de la NPU; no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- El repositorio ocupa 0,6 GB e incluye las cinco variantes y las compilaciones por dispositivo; la descarga selectiva se hace con `hf download` indicando la variante y el dispositivo.
- Latencia y throughput: no se proporcionan cifras concretas; el SDK expone `inference_ms` para medirla en el dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Keypoints | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora YOLOv8-Pose | YOLOv8-Pose empaquetado para QNN HTP | 640x640 | 17 COCO | AGPL-3.0 | Hugging Face (AIDEM) |
| Ultralytics YOLOv8-Pose | YOLOv8-Pose original | 640x640 | 17 COCO | AGPL-3.0 / Enterprise | GitHub Ultralytics |
| Otros estimadores de pose (p. ej. MediaPipe Pose, OpenPose) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al YOLOv8-Pose original de Ultralytics es el empaquetado AIDEM y la compilacion `w8a8` para NPU Hexagon, que anade soporte nativo en los SoC QCS listados a cambio de atarse al SDK de Pandora y al runtime de Qualcomm.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos cerrados exige cumplir la AGPL o adquirir una licencia enterprise de Ultralytics.
- El modelo esta restringido al runtime AIDEM y a la NPU Hexagon de los SoC QCS soportados; no se documenta ejecucion en CPU, GPU ni otros aceleradores.
- La precision `w8a8` puede degradar la exactitud de los keypoints en comparacion con los pesos en punto flotante originales; no se aportan metricas de esa perdida.
- No se publican resultados de benchmarks (AP, OKS, latencia) en la informacion disponible, por lo que no es posible comparar su rendimiento de forma cuantitativa.
- Es un modelo de vision sin capacidades de texto ni de razonamiento; no debe emplearse para tareas generativas.
- El repositorio no registra descargas ni likes, y la grabacion de demostracion esta reservada para una publicacion posterior, lo que limita la evidencia publica de su funcionamiento.
- Riesgo de sesgos y alucinacion propio de los detectores de vision: depende de la distribucion de COCO y puede fallar en poses atipicas, oclusiones severas o personas parcialmente visibles.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/YOLOv8-Pose
- Repositorio de demostracion: https://github.com/APLUX-Pandora/yolov8-pose-demo
- API de Python: https://github.com/APLUX-Pandora/yolov8-pose-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/yolov8-pose-demo/blob/main/examples/README.md
- Licencia AGPL-3.0: https://github.com/APLUX-Pandora/yolov8-pose-demo/blob/main/LICENSES/AGPL-3.0.txt
- Ultralytics (origen de los pesos): https://github.com/ultralytics/ultralytics
