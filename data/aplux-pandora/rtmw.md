# APLUX-Pandora/RTMW

## Resumen

RTMW (Cocktail14 WholeBody) es un modelo de estimación de pose 2D de cuerpo completo desarrollado por APLUX-Pandora sobre la base de OpenMMLab MMPose. Detecta 133 keypoints que cubren cuerpo, pies, rostro y ambas manos en una sola pasada, y se distribuye acompañado de detectores de persona RTMDet (variantes nano y medium) para construir un pipeline completo de detección y estimación de pose. El modelo está empaquetado en formato AIDEM y optimizado para ejecutarse en las NPU de Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490) mediante el SDK de Aidlux LMS, sin necesidad de instalar QNN por separado.

A diferencia de los checkpoints originales de MMPose, esta publicación ofrece pesos cuantizados en precisión w8a16 listos para desplegar en dispositivos edge con acelerador neuronal Qualcomm. El repositorio incluye seis variantes de pose (rtmw_s, rtmw_m, rtmw_l, rtmw_l_384x288, rtmw_x y rtmw_x_384x288) y dos detectores de persona, lo que permite ajustar el equilibrio entre precisión y coste computacional según el hardware objetivo.

La relevancia de esta ficha radica en que cubre un nicho concreto: estimación de pose whole-body de 133 puntos en NPU de gama edge, un escenario poco frecuentado por los modelos de visión publicados en Hugging Face. No obstante, la información pública es muy limitada (cero descargas y likes en el momento de la consulta, sin model card con métricas ni idiomas declarados), por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMW (Real-Time Multi-person Whole-body), basada en OpenMMLab MMPose; backbone y cabeza de keypoints no detallados en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | w8a16 (unica precision publicada); fp16 no disponible en QCS6490 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | AIDEM (cargado por el SDK pandora_rtmw); no se distribuyen safetensors ni GGUF |
| Keypoints | 133 (cuerpo, pies, rostro y ambas manos) |
| Variantes de pose | rtmw_s, rtmw_m, rtmw_l, rtmw_l_384x288, rtmw_x, rtmw_x_384x288 |
| Detectores companion | rtmdet_nano_person, rtmdet_m_person |
| Dispositivos soportados | QCS8550, QCS9075, QCS8625, QCS8275, QCS6490 |
| Tamano del repo | 2.0 GB |
| Modelo base | open-mmlab/mmpose |

## Arquitectura y entrenamiento

RTMW es un estimador de pose 2D de cuerpo completo derivado del proyecto RTMPose de OpenMMLab MMPose. La arquitectura sigue el esquema de detector de persona más estimador top-down: primero se localizan las personas con RTMDet y después se predicen los 133 keypoints sobre cada recorte. El modelo cubre cuerpo, pies, rostro y manos, lo que lo convierte en un estimador whole-body en lugar de un estimador de pose corporal restringido. Las variantes con sufijo 384x288 indican una resolución de entrada distinta, presumiblemente mayor, para mejorar la precisión a costa de más cómputo.

No se dispone de información sobre el número de parámetros por variante, la composición del dataset de entrenamiento (Cocktail14 se menciona en el título, pero no se detalla su contenido), el número de tokens o imágenes de entrenamiento, ni si hubo fases de refinamiento. Tampoco se documentan innovaciones técnicas específicas más allá de la cuantización w8a16 para NPU Qualcomm y el empaquetado AIDEM. Cualquier dato sobre entrenamiento debe considerarse no disponible.

## Capacidades

- Estimación de pose 2D de cuerpo completo con 133 keypoints: cuerpo, pies, rostro y ambas manos.
- Detección de personas multi-persona mediante los detectores RTMDet nano o medium incluidos.
- Pipeline end-to-end: detección y estimación de pose en una sola llamada al SDK.
- Ejecución en NPU Qualcomm con cuantización w8a16 para las cinco plataformas declaradas.
- API Python (`PoseEstimationModel.from_pretrained`) con umbral de confianza configurable (`score_threshold`).
- Salida estructurada con keypoints, forma del tensor y tiempo de inferencia en milisegundos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es un modelo puramente visual.
- No se declaran capacidades multilingües (no aplica).

## Casos de uso

- Análisis de movimiento deportivo en dispositivos edge: el modelo puede ejecutarse en una NPU QCS8550 integrada en una cámara o wearable para estimar la pose de un atleta en tiempo real, con 133 keypoints que permiten analizar tanto la postura corporal como la posición de manos y pies.
- Control por gestos en interfaces sin contacto: al detectar keypoints de ambas manos, el modelo permite construir interfaces de gestos para quioscos, paneles industriales o sistemas de accesibilidad ejecutados localmente sin enviar vídeo a la nube.
- Monitorización de ergonomía en puestos de trabajo: desplegado en una cámara IP con NPU Qualcomm, el pipeline detector+pose puede estimar posturas de operarios y generar alertas cuando se detectan posiciones de riesgo, con la ventaja de que el procesamiento es local.
- Seguridad y prevención en entornos industriales: la detección de personas y la estimación de pose permiten identificar caídas, intrusiones en zonas restringidas o posturas anómalas en tiempo real sobre hardware de bajo consumo.
- Telepresencia y avatares: los 133 keypoints, incluyendo rostro y manos, son suficientes para animar avatares o controlar personajes virtuales en aplicaciones de videollamada o realidad aumentada ejecutadas en el propio dispositivo.
- Análisis de vídeo retrospectivo en edge: el modelo puede procesar grabaciones almacenadas localmente en un dispositivo con QCS6490 para extraer esqueletos y métricas de movimiento sin depender de infraestructura cloud.
- Investigación en visión por computador: sirve como referencia de despliegue de RTMW cuantizado en NPU Qualcomm, útil para comparar precisión y latencia frente a los checkpoints originales de MMPose en CPU/GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (AP, PCK, OKS) ni comparativas con los checkpoints originales de MMPose, y tampoco se documentan latencias o throughput medidos en las NPU Qualcomm soportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo está pensado para NPU Qualcomm, no para GPU NVIDIA.
- GPU recomendadas: no disponible. El despliegue documentado se realiza sobre NPU Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275, QCS6490).
- ¿Cabe en GPU de consumo? No se documenta soporte para GPU de consumo; el formato AIDEM y el SDK pandora_rtmw están orientados a NPU Qualcomm.
- Opciones de despliegue: SDK `pandora_rtmw` sobre Aidlux LMS (`sudo lms check` debe devolver true); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Precisión de ejecución: w8a16 en todas las plataformas; fp16 no disponible en QCS6490.
- Latencia y throughput: no disponibles; el SDK expone `inference_ms` por llamada, pero no se publican cifras de referencia.

## Comparativa con modelos similares

| Modelo | Keypoints | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|
| RTMW (APLUX-Pandora) | 133 (whole-body) | AIDEM, NPU Qualcomm | Apache-2.0 | Hugging Face (repo 2.0 GB) |
| RTMW original (OpenMMLab MMPose) | 133 (whole-body) | PyTorch (checkpoints MMPose) | Apache-2.0 | GitHub OpenMMLab |
| RTMPose (OpenMMLab) | Variable (body/hand/face) | PyTorch (checkpoints MMPose) | Apache-2.0 | GitHub OpenMMLab |
| MediaPipe Pose (Google) | 33 (body) | TFLite / MediaPipe | Apache-2.0 | Google MediaPipe |

La comparativa se limita a la categoría y licencia, ya que no se dispone de métricas de precisión publicadas para la versión de APLUX-Pandora que permitan una comparación cuantitativa con los checkpoints originales. La principal diferencia frente a RTMW/RTMPose originales es el empaquetado AIDEM y la cuantización w8a16 para NPU Qualcomm; frente a MediaPipe Pose, el modelo cubre 133 keypoints (incluye manos y rostro) frente a 33.

## Limitaciones y advertencias

- Información pública muy escasa: cero descargas y likes en el momento de la consulta, sin métricas de precisión ni detalles de entrenamiento.
- No se documentan sesgos conocidos, pero al ser un modelo de visión entrenado sobre un dataset no detallado (Cocktail14), puede heredar sesgos de representación demográfica y de condiciones de iluminación del mismo.
- Riesgo de fallo en poses oclusionadas, recortes parciales o resoluciones muy bajas, especialmente en las variantes small y nano.
- Limitación de idioma: no aplica, pero tampoco se declaran idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los checkpoints originales de MMPose y MMDetection conservan sus derechos; debe revisarse el NOTICE y la carpeta LICENSES del repositorio de demo.
- Dependencia de hardware: el despliegue está atado a NPU Qualcomm y al SDK Aidlux LMS; no hay ruta documentada para GPU NVIDIA, CPU genérica ni otros aceleradores.
- Formato propietario: los pesos en formato AIDEM requieren el SDK `pandora_rtmw`; no se distribuyen safetensors ni GGUF, lo que dificulta la integración con ecosistemas estándar de PyTorch.
- Sin demo grabada: la model card indica que la grabación de demo está reservada para después del lanzamiento.
- Para producción: verificar latencia real en el dispositivo objetivo, ya que no se publican cifras de `inference_ms` de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/RTMW
- Repositorio de demo en GitHub: https://github.com/APLUX-Pandora/rtmw-demo
- Instalación: https://github.com/APLUX-Pandora/rtmw-demo#1-install
- Ejecución de la demo web: https://github.com/APLUX-Pandora/rtmw-demo#3-run-the-web-demo
- API Python: https://github.com/APLUX-Pandora/rtmw-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/rtmw-demo/blob/main/examples/README.md
- NOTICE: https://github.com/APLUX-Pandora/rtmw-demo/blob/main/NOTICE
- LICENSES: https://github.com/APLUX-Pandora/rtmw-demo/tree/main/LICENSES
- Licencia Apache-2.0: https://github.com/APLUX-Pandora/rtmw-demo/blob/main/LICENSES/Apache-2.0.txt
- OpenMMLab MMPose (proyecto RTMPose): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- OpenMMLab MMDetection: https://github.com/open-mmlab/mmdetection
