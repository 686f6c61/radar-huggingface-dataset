# APLUX-Pandora/RTMW

## Resumen

RTMW (Cocktail14 WholeBody) es un modelo de estimacion de pose 2D de cuerpo completo con 133 puntos clave (cuerpo, pies, cara y ambas manos), distribuido por APLUX-Pandora como un paquete derivado de los checkpoints de OpenMMLab MMPose. El modelo combina un estimador de pose RTMW con un detector de personas RTMDet como componente complementario, formando un pipeline end-to-end de deteccion y keypoint detection.

La particularidad de esta publicacion es el formato de despliegue: los pesos se distribuyen en formato AIDEM, optimizados para aceleradores NPU de Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490) con cuantizacion w8a16. Se carga mediante el SDK `pandora_rtmw` del repositorio de demo y requiere Aidlux LMS en el dispositivo, sin instalacion separada de QNN.

Es relevante para desarrolladores que despliegan vision por computador en dispositivos edge con NPU Qualcomm, ya que ofrece variantes de escala (S, M, L, X, con resoluciones 256x192 y 384x288) bajo licencia Apache-2.0. El repositorio ocupa 2,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMW (estimador de pose top-down de MMPose) con detector RTMDet complementario |
| Parametros totales | no disponible (variantes rtmw_s, rtmw_m, rtmw_l, rtmw_l_384x288, rtmw_x, rtmw_x_384x288) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | w8a16 (precisions por dispositivo NPU) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | AIDEM (formato propietario cargado por el SDK `pandora_rtmw`) |
| Puntos clave | 133 (cuerpo, pies, cara y ambas manos) |
| Dispositivos objetivo | QCS8550, QCS9075, QCS8625, QCS8275, QCS6490 |
| Pipeline | keypoint-detection |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RTMW de OpenMMLab MMPose para estimacion de pose 2D top-down: un detector de personas (RTMDet en variantes nano y medium) localiza individuos y el estimador RTMW predice 133 keypoints por persona. Las variantes disponibles cubren distintos compromisos de precision y coste computacional (`rtmw_s`, `rtmw_m`, `rtmw_l`, `rtmw_l_384x288`, `rtmw_x`, `rtmw_x_384x288`), con resoluciones de entrada de 256x192 y 384x288.

Los pesos originales provienen de los checkpoints de MMPose y MMDetection (licencia Apache-2.0) y han sido convertidos y cuantizados a w8a16 para ejecucion en NPU Qualcomm mediante el formato AIDEM. No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre tecnicas de ajuste o destilacion empleadas en esta conversion. La model card tampoco detalla innovaciones tecnicas adicionales del pipeline de despliegue.

## Capacidades

- Estimacion de pose 2D de cuerpo completo con 133 puntos clave: cuerpo, pies, cara y ambas manos.
- Deteccion de personas integrada mediante RTMDet (`rtmdet_nano_person` y `rtmdet_m_person`).
- Inferencia end-to-end sobre imagenes individuales y por lotes (`estimate_batch`).
- Umbral de confianza configurable (`score_threshold`) y medicion de latencia por inferencia (`inference_ms`).
- Ejecucion en NPU Qualcomm con cuantizacion w8a16 en cinco plataformas (QCS8550, QCS9075, QCS8625, QCS8275, QCS6490).
- Integracion via SDK Python (`pandora_rtmw.PoseEstimationModel`) y demo web.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Analisis de movimiento deportivo en dispositivos edge: el modelo estima 133 keypoints incluyendo manos y pies, lo que permite calcular angulos articulares y trayectorias en tiempo real sobre NPU Qualcomm sin enviar video a la nube.
- Control por gestos en interfaces embebidas: los 21 keypoints por mano (incluidos en los 133) permiten reconocer gestos y posturas de mano en aplicaciones de kiosco o domotica.
- Seguridad y prevencion de riesgos laborales: deteccion de posturas ergonomicas incorrectas o caidas mediante el pipeline RTMDet + RTMW en camaras industriales conectadas a equipos QCS6490/QCS8550.
- Rehabilitacion y seguimiento clinico: medicion de rangos de movimiento articular con las variantes `rtmw_l_384x288` o `rtmw_x_384x288`, que ofrecen mayor resolucion de entrada para precision en articulaciones pequenas.
- Animacion y captura de movimiento: extraccion de esqueletos de cuerpo completo desde video para avatares o motores 3D, usando la variante `rtmw_x` cuando se prioriza precision sobre latencia.
- Analisis de aforo y comportamiento en retail: el detector RTMDet nano combinado con RTMW permite contar personas y clasificar su postura (de pie, sentada, brazos levantados) en dispositivos de bajo consumo.
- Robótica e interaccion humano-robot: estimacion de la pose de operarios para planificacion de trayectorias seguras en celdas colaborativas, ejecutada localmente en el controlador con NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490 (plataformas edge, no GPU de escritorio).
- Cuantizacion: w8a16 en todas las plataformas; QCS6490 no dispone de precision `fp16`.
- Requisito de software: Aidlux LMS activo en el dispositivo (`sudo lms check` debe devolver true); no requiere instalacion separada de QNN.
- VRAM estimada para inferencia: no disponible (el despliegue es sobre NPU, no GPU; el repo completo ocupa 2,3 GB e incluye todas las variantes y dispositivos).
- GPU recomendadas: no aplica; el formato AIDEM esta pensado para NPU Qualcomm. No se documenta soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Despliegue: SDK Python `pandora_rtmw` y demo web del repositorio `APLUX-Pandora/rtmw-demo`.
- Latencia y throughput: no disponibles de forma numerica; la API expone `inference_ms` por llamada para medirlos en el dispositivo.

## Comparativa con modelos similares

| Modelo | Puntos clave | Dispositivo objetivo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMW (APLUX-Pandora) | 133 (cuerpo, pies, cara, manos) | NPU Qualcomm (QCS8550/9075/8625/8275/6490) | w8a16 (AIDEM) | Apache-2.0 | Hugging Face + repo demo |
| MMPose RTMW (OpenMMLab) | 133 | GPU/CPU (PyTorch) | fp32/fp16 | Apache-2.0 | GitHub OpenMMLab |
| MediaPipe Pose | 33 (cuerpo) | CPU/GPU movil | no especificada | Apache-2.0 | Google |
| YOLOv8-pose | 17 (cuerpo) | GPU/CPU/NPU | fp16/int8 | AGPL-3.0 | Ultralytics |

La diferencia principal frente a MMPose RTMW es el formato de despliegue (AIDEM para NPU en lugar de PyTorch) y la inclusion del detector RTMDet empaquetado. Frente a MediaPipe Pose y YOLOv8-pose, RTMW cubre muchas mas keypoints (manos y cara) a cambio de un pipeline top-down con dos etapas. Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El formato de pesos AIDEM es propietario y solo se carga con el SDK `pandora_rtmw`; no es directamente utilizable en PyTorch, ONNX Runtime, TensorRT ni otros runtimes sin conversion.
- Dependencia obligatoria de Aidlux LMS en el dispositivo; sin el, el modelo no se ejecuta.
- La cuantizacion w8a16 puede degradar la precision en keypoints pequenos (manos y cara) respecto a los checkpoints originales en fp32; no se publican metricas de la perdida de precision.
- Modelo exclusivamente de vision: no procesa lenguaje, no tiene capacidades conversacionales ni multilingues.
- Al ser un pipeline top-down, el rendimiento depende del detector RTMDet; personas pequenas o muy ocluidas pueden no detectarse y, por tanto, no estimarse su pose.
- No se documentan sesgos del dataset de entrenamiento ni condiciones de iluminacion, oclusion o dominio recomendadas.
- Licencia Apache-2.0 permite uso comercial, pero los checkpoints originales de MMPose y MMDetection mantienen sus propios avisos (NOTICE y LICENSES del repositorio demo) que deben revisarse.
- El repositorio no registra descargas ni likes y la grabacion de demo esta pendiente de publicacion, lo que limita la validacion independiente del rendimiento real.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/RTMW
- Repositorio de demo: https://github.com/APLUX-Pandora/rtmw-demo
- API Python: https://github.com/APLUX-Pandora/rtmw-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/rtmw-demo/blob/main/examples/README.md
- OpenMMLab MMPose RTMPose/RTMW: https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- OpenMMLab MMDetection: https://github.com/open-mmlab/mmdetection
- Licencia Apache-2.0 (copia en el repo): https://github.com/APLUX-Pandora/rtmw-demo/blob/main/LICENSES/Apache-2.0.txt
- NOTICE: https://github.com/APLUX-Pandora/rtmw-demo/blob/main/NOTICE
