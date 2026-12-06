# APLUX-Pandora/RTMO

## Resumen

RTMO es un modelo de estimación de pose multi-persona de una sola etapa, desarrollado originalmente por OpenMMLab dentro del proyecto MMPose y empaquetado en este repositorio por APLUX-Pandora para su ejecución sobre la NPU Hexagon de Qualcomm. Detecta 17 keypoints del esqueleto humano en formato COCO sobre imágenes con múltiples personas, resolviendo el problema clásico de la estimación de pose *bottom-up* (asociación de keypoints a instancias) mediante una arquitectura de una sola etapa que evita el post-procesado costoso de los enfoques *top-down*.

La contribución de este repositorio no es el modelo en sí, sino su conversión y cuantización a formato AIDEM para el backend QNN HTP de Qualcomm con precisión `w8a16` (pesos de 8 bits, activaciones de 16 bits), lo que permite inferencia acelerada en hardware embebido como los SoC QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490. Se ofrecen cuatro variantes de tamaño (rtmo_t, rtmo_s, rtmo_m, rtmo_l) con resoluciones de entrada de 416x416 y 640x640.

Es relevante para desarrolladores que despliegan visión por computador en dispositivos de borde (edge) con NPU Qualcomm, ya que elimina la necesidad de instalar el SDK QNN por separado y se integra mediante el runtime Aidlux LMS y un SDK Python específico (`pandora_rtmo`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMO (estimador de pose multi-persona de una sola etapa, basado en MMPose) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits) sobre QNN HTP |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | AIDEM (model.json + ficheros .aidem), empaquetado para QNN HTP |
| Variantes | rtmo_t (416x416), rtmo_s (640x640, por defecto), rtmo_m (640x640), rtmo_l (640x640) |
| Keypoints | 17 (formato COCO) |
| Dispositivos soportados | QCS8550, QCS9075, QCS8625, QCS8275, QCS6490 |
| Tamano del repo | 0.5 GB |

## Arquitectura y entrenamiento

RTMO es un estimador de pose multi-persona de una sola etapa que combina detección y estimación de keypoints en un único paso de red. A diferencia de los enfoques *top-down* (detectar personas y luego estimar keypoints por recorte), RTMO procesa la imagen completa y asocia directamente los keypoints a cada instancia, lo que reduce la latencia y evita el coste proporcional al número de personas. El modelo original se entrena sobre datasets de pose COCO con 17 keypoints.

En este repositorio, los pesos originales de MMPose se han convertido y cuantizado a `w8a16` para el backend QNN HTP de Qualcomm, generando artefactos en formato AIDEM. El pipeline incluye además un componente de decodificación de keypoints ejecutado en CPU (`<pose>_dcc.bin.aidem`), que complementa la parte acelerada en NPU. No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento original ni detalles de RLHF/DPO, ya que se trata de un modelo de visión y la model card no los detalla.

## Capacidades

- Estimación de pose multi-persona de una sola etapa sobre imágenes RGB.
- Detección de 17 keypoints corporales en formato COCO por persona.
- Salida con puntuación de detección (`det_score`), caja delimitadora (`box`), keypoints y puntuaciones por keypoint.
- Umbral de confianza configurable (`score_threshold`) y número máximo de detecciones (`max_detections`).
- Ejecución acelerada en NPU Hexagon de Qualcomm mediante QNN HTP.
- Integración vía SDK Python (`pandora_rtmo.PoseEstimationModel`) y demo web.
- Medición de latencia de inferencia expuesta en la API (`inference_ms`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Análisis de afluencia y ocupación en espacios públicos: el modelo detecta y cuenta personas y sus poses en una sola pasada, adecuado para cámaras fijas en entornos con NPU Qualcomm.
- Monitorización de seguridad laboral en planta: detectar posturas de riesgo o caídas analizando los 17 keypoints por trabajador en tiempo real sobre dispositivos de borde.
- Fitness y rehabilitación: evaluar la forma de ejecución de ejercicios comparando keypoints contra plantillas de postura, ejecutando en hardware embebido sin enviar vídeo a la nube.
- Robótica e interacción humano-máquina: proporcionar al robot la posición y orientación de las personas del entorno para planificación de movimiento, con baja latencia en NPU.
- Videovigilancia con privacidad: procesar el vídeo localmente en el dispositivo (QCS8550 y similares) sin transmitir imágenes crudas, reduciendo exposición de datos personales.
- Análisis deportivo automatizado: extraer esqueletos de jugadores en secuencias de vídeo para métricas de movimiento, aprovechando la variante rtmo_l de 640x640 para mayor precisión.
- Señalización y accesibilidad: interpretar gestos y posturas corporales para interfaces sin contacto en quioscos o paneles interactivos con SoC Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm en los SoC QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490.
- Requiere el runtime Aidlux LMS instalado en el dispositivo (`sudo lms check` debe devolver true); no requiere instalación separada de QNN.
- VRAM estimada: no disponible (modelo orientado a NPU embebida, no a GPU de escritorio).
- GPU recomendadas: no aplica; el despliegue está pensado para NPU Qualcomm, no para A100/H100/RTX.
- ¿Cabe en GPU consumer? No está soportado en este empaquetado; los artefactos son específicos de QNN HTP.
- Opciones de despliegue: SDK Python `pandora_rtmo` y demo web del repositorio de demo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: la API expone `inference_ms` por inferencia, pero no se publican cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Entrada | Licencia | Despliegue |
|---|---|---|---|---|---|
| RTMO (este repo) | Una etapa, multi-persona | 17 (COCO) | 416x416 / 640x640 | Apache-2.0 | NPU Qualcomm (QNN HTP, w8a16) |
| RTMPose (MMPose) | Top-down | 17 (COCO) | variable | Apache-2.0 | CPU/GPU/NPU |
| YOLO-Pose | Una etapa | 17 (COCO) | 640x640 | AGPL-3.0 (Ultralytics) | CPU/GPU/NPU |
| MediaPipe Pose | Una etapa, una persona | 33 | variable | Apache-2.0 | CPU/GPU/móvil |

La comparativa se basa en características generales de la familia; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto ni mantiene conversaciones; no aplica razonamiento, tool calling ni capacidades multilingües.
- Los artefactos están cuantizados a `w8a16` y empaquetados para QNN HTP; pueden presentar una ligera pérdida de precisión frente a los pesos originales en FP32.
- Solo funciona en los SoC Qualcomm listados; no es portable a GPU de escritorio ni a otros aceleradores sin reconversión.
- Requiere el runtime Aidlux LMS en el dispositivo; sin él, los modelos no se cargan.
- No se publican métricas de precisión (AP/AR) ni de latencia en la model card, lo que dificulta evaluar el impacto de la cuantización.
- Riesgo de fallos en escenas con oclusiones severas, multitudes densas o personas de muy pequeño tamaño, inherente a los estimadores de una etapa.
- Sesgos potenciales heredados del dataset de entrenamiento original de MMPose (COCO), no documentados en este repositorio.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar los términos de los pesos originales de MMPose y del runtime Aidlux LMS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/RTMO
- Repositorio de demo: https://github.com/APLUX-Pandora/rtmo-demo
- API Python: https://github.com/APLUX-Pandora/rtmo-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/rtmo-demo/blob/main/examples/README.md
- MMPose RTMO (original): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmo
