# APLUX-Pandora/RTMPose_WholeBody

## Resumen

RTMPose WholeBody es un modelo de estimación de pose 2D de cuerpo completo con 133 puntos clave (keypoints) que cubre cuerpo, pies, rostro y ambas manos. Lo publica APLUX-Pandora como un empaquetado optimizado para NPUs de Qualcomm, partiendo de los checkpoints originales de RTMPose del proyecto MMPose de OpenMMLab. No es un modelo de lenguaje: es un modelo de visión por computador para detección de keypoints, por lo que su relevancia no está en generación de texto sino en despliegue eficiente de pose estimation en dispositivos edge con aceleración hardware.

El paquete incluye los pesos convertidos al formato AIDEM, que se cargan mediante un SDK propio desde el repositorio de demostración, y va acompañado de detectores de persona RTMDet (nano y medium) para construir un pipeline completo de detección y estimación de pose. Está pensado para ejecutarse sobre plataformas Qualcomm QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490, con cuantización w8a16 (y sin fp16 en el caso del QCS6490). El requisito de dispositivo es Aidlux LMS, sin necesidad de instalar QNN por separado.

El modelo se distribuye bajo licencia Apache-2.0, manteniendo los derechos originales de MMPose y MMDetection, y el repositorio ocupa aproximadamente 1,1 GB. La información disponible no detalla el número de parámetros ni la longitud de contexto (concepto no aplicable a este tipo de modelo), por lo que esos campos se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RTMPose (estimación de pose 2D por keypoints), empaquetado en formato AIDEM para NPU Qualcomm |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | w8a16 en todas las plataformas; fp16 no disponible en QCS6490 |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | AIDEM (model.json + carpetas por dispositivo y precisión); no se distribuyen safetensors ni GGUF |
| Pipeline | keypoint-detection |
| Modelo base | open-mmlab/mmpose |
| Variantes de pose | rtmpose_t_wb270e, rtmpose_s_wb270e, rtmpose_m_wb270e, rtmpose_l_wb270e, rtmpose_l_wb270e_384x288 |
| Detectores de persona | rtmdet_m_person, rtmdet_nano_person |
| Plataformas soportadas | QCS8550, QCS9075, QCS8625, QCS8275, QCS6490 |
| Keypoints | 133 (cuerpo, pies, rostro y ambas manos) |
| Tamaño del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en RTMPose, una familia de estimadores de pose 2D de OpenMMLab diseñada para obtener un buen compromiso entre precisión y latencia. RTMPose emplea una arquitectura de tipo CNN con un esquema de entrenamiento por destilación y aumentación de datos orientado a la estimación de keypoints. En esta variante WholeBody el objetivo se extiende a 133 keypoints que incluyen cuerpo, pies, rostro y manos, lo que permite un análisis detallado de la postura y de la interacción manual.

APLUX-Pandora no entrena el modelo desde cero: parte de los checkpoints y configuraciones originales de MMPose y los convierte al formato AIDEM para su ejecución en NPUs Qualcomm, con cuantización w8a16. La información disponible no detalla el número de tokens de entrenamiento (no aplica), la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales por parte del publicador. Tampoco se documentan innovaciones técnicas específicas del empaquetado más allá de la conversión a AIDEM y la integración con el SDK de demostración.

## Capacidades

- Estimación de pose 2D de cuerpo completo con 133 keypoints (cuerpo, pies, rostro y ambas manos).
- Detección de personas previa mediante los detectores RTMDet nano y medium incluidos como companion models.
- Ejecución end-to-end en NPUs Qualcomm con cuantización w8a16.
- Varias resoluciones y tamaños de backbone (t, s, m, l, y una variante l a 384x288) para ajustar latencia y precisión.
- API Python (`PoseEstimationModel`) con umbral de confianza configurable y retorno de keypoints y tiempo de inferencia en milisegundos.
- Demo web incluida en el repositorio de GitHub para prueba rápida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Análisis de postura y ergonomía en entornos industriales: el modelo detecta 133 keypoints del cuerpo y las manos, lo que permite evaluar posturas de trabajadores en tiempo real sobre dispositivos con NPU Qualcomm sin depender de la nube.
- Control por gestos y seguimiento de manos: al incluir keypoints de ambas manos, es adecuado para interfaces gestuales en quioscos o paneles interactivos desplegados en hardware edge.
- Rehabilitación y seguimiento motor: la captura de keypoints de cuerpo y pies facilita el análisis de movilidad en aplicaciones clínicas o de fisioterapia ejecutadas localmente.
- Deporte y análisis de movimiento: la variante de mayor resolución (384x288) permite capturar detalles finos de la pose para evaluar técnica deportiva en vídeo.
- Sistemas de vigilancia y seguridad: combinado con RTMDet para detección de personas, permite analizar la pose de múltiples individuos en escenas controladas con baja latencia en el dispositivo.
- Robótica e interacción humano-máquina: la estimación de pose en tiempo real sobre NPU permite que un robot o brazo colaborativo adapte su comportamiento a la postura de la persona.
- Realidad aumentada y avatares: el seguimiento de cuerpo completo con manos y rostro sirve para animar avatares o superponer elementos virtuales en aplicaciones móviles con aceleración Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (AP, PCK) ni de latencia para las distintas variantes y plataformas, más allá de que la API devuelve `inference_ms` en tiempo de ejecución.

## Requisitos de hardware

- Plataformas objetivo: Qualcomm QCS8550, QCS9075, QCS8625, QCS8275 y QCS6490 (SoCs orientados a edge, no GPUs de escritorio).
- Requiere Aidlux LMS en el dispositivo (`sudo lms check` debe devolver true); no es necesaria una instalación separada de QNN.
- Cuantización disponible: w8a16 en todas las plataformas; en QCS6490 no hay soporte fp16.
- No está pensado para ejecutarse en GPUs de consumo (RTX 4090, etc.) ni en A100/H100 con los formatos distribuidos; el paquete es específico para NPU Qualcomm.
- Opciones de despliegue: SDK Python del repositorio de demostración y demo web incluida; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma publicada; la API expone `inference_ms` por inferencia en el dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMPose WholeBody (APLUX-Pandora) | RTMPose empaquetado AIDEM | 133 | NPU Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275, QCS6490) | Apache-2.0 | Hugging Face + GitHub demo |
| RTMPose (OpenMMLab MMPose) | RTMPose original | 133 (WholeBody) | GPU/CPU genérica | Apache-2.0 | GitHub MMPose |
| RTMDet (OpenMMLab MMDetection) | Detector de personas | no aplica | GPU/CPU genérica | Apache-2.0 | GitHub MMDetection |

La comparativa se limita a la familia de origen, ya que la información disponible no incluye otros modelos de pose estimation comparables con datos de rendimiento. No se dispone de métricas para contrastar precisión ni latencia frente a alternativas.

## Limitaciones y advertencias

- Modelo de visión: no procesa lenguaje, por lo que no admite prompts de texto, tool calling ni razonamiento.
- Dependencia de hardware específico: los pesos en formato AIDEM solo se cargan en plataformas Qualcomm soportadas con Aidlux LMS; no son portables a GPU convencional sin conversión.
- Sin datos de benchmarks: no se han publicado métricas de precisión ni latencia, lo que dificulta evaluar su idoneidad frente a alternativas.
- Riesgo de fallo en escenas complejas: como todo estimador de pose 2D, puede degradarse con oclusiones, poses extremas, poca iluminación o multitud de personas, aunque la información disponible no cuantifica estos límites.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse los avisos NOTICE y LICENSES de MMPose y MMDetection incluidos en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema limitado y poca validación comunitaria.
- La demo en vídeo está reservada para una grabación posterior al lanzamiento según la model card, por lo que no hay evidencia visual publicada.
- Fecha de creación y actualización del repositorio (2026) posterior a la fecha habitual de consulta; conviene verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/RTMPose_WholeBody
- Repositorio de demostración (GitHub): https://github.com/APLUX-Pandora/rtmpose-wholebody-demo
- API Python: https://github.com/APLUX-Pandora/rtmpose-wholebody-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/rtmpose-wholebody-demo/blob/main/examples/README.md
- NOTICE: https://github.com/APLUX-Pandora/rtmpose-wholebody-demo/blob/main/NOTICE
- LICENSES: https://github.com/APLUX-Pandora/rtmpose-wholebody-demo/tree/main/LICENSES
- Licencia Apache-2.0 (texto): https://github.com/APLUX-Pandora/rtmpose-wholebody-demo/blob/main/LICENSES/Apache-2.0.txt
- MMPose RTMPose (OpenMMLab): https://github.com/open-mmlab/mmpose/tree/main/projects/rtmpose
- MMDetection (OpenMMLab): https://github.com/open-mmlab/mmdetection
