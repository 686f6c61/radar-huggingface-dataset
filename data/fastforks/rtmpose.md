# fastforks/rtmpose

## Resumen

RTMPose es un modelo de estimación de pose humana 2D en tiempo real desarrollado por el grupo OpenMMLab (Jiang et al., 2023). Combina un backbone CNN CSPNeXt con una cabeza SimCC que clasifica las coordenadas x e y como bins 1D a resolución de medio píxel, sin mapas de calor, lo que reduce la latencia frente a enfoques basados en heatmaps. El repositorio `fastforks/rtmpose` actúa como tarjeta de modelo e integración: no aloja pesos, sino que descarga los checkpoints originales de OpenMMLab y los verifica mediante SHA-256.

La familia cubre múltiples variantes según el conjunto de keypoints: los checkpoints `body7` devuelven los 17 keypoints de COCO; los `DWPose` (destilados sobre COCO-WholeBody y UBody) devuelven 133 keypoints (cuerpo, pies, cara y ambas manos) y son el modelo de pose de los preprocesadores openpose de ControlNet; los `RTMW` añaden un cuello PAFPN y una cabeza de dos escalas para mayor precisión. Existen además variantes para Halpe26, mano (21 keypoints), cara (106 landmarks) y animales (AP-10K).

El modelo opera en modo top-down: recibe una imagen RGB y una caja por persona, recorta cada persona a 256x192 (o 384x288) y devuelve keypoints con puntuaciones de confianza. Es relevante para pipelines de visión por computador en producción que necesitan estimación de pose con baja latencia y sin dependencias de mmpose o mmcv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN CSPNeXt + cabeza SimCC (clasificación 1D de bins a medio píxel) |
| Parametros totales | No disponible (varía por variante: t, s, m, l) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch), descargados de OpenMMLab; verificación SHA-256 |

## Arquitectura y entrenamiento

RTMPose emplea un backbone CSPNeXt seguido de una cabeza SimCC. En lugar de predecir mapas de calor 2D, la cabeza aplica una unidad de atención con compuerta sobre un token por keypoint y clasifica las coordenadas x e y como bins 1D a resolución de medio píxel. Los checkpoints `body7` se entrenaron sobre siete conjuntos públicos de pose durante 420 épocas (700 en las variantes Halpe26). Los `DWPose` se destilaron sobre COCO-WholeBody y UBody en 270 épocas. Los `RTMW` (Jiang et al., 2024) añaden un cuello PAFPN y una cabeza de dos escalas sobre el mismo backbone, entrenados sobre 14 conjuntos de datos.

La integración `fastforks` no depende de mmpose ni mmcv: el código está vendorizado y la función `module()` mapea recortes a logits SimCC. El repositorio solo contiene la tarjeta de modelo; los pesos se descargan de los enlaces del autor y se validan contra el SHA-256 indicado en `card.toml`.

## Capacidades

- Estimación de pose humana 2D top-down en tiempo real.
- Variante `body7`: 17 keypoints COCO.
- Variante `DWPose`: 133 keypoints COCO-WholeBody (cuerpo, pies, cara y ambas manos).
- Variante `RTMW`: 133 keypoints con mayor precisión (PAFPN + cabeza de dos escalas).
- Variante `halpe26`: 26 keypoints (cuerpo + pies).
- Variante `hand5`: 21 keypoints de una caja de mano.
- Variante `face6`: 106 landmarks faciales de una caja de cara.
- Variante `ap10k`: 17 keypoints de una caja de animal.
- Salidas: `keypoints`, `keypoint_scores`, `boxes`, `scores`.
- Backends: `portable` y `kernels`.
- Integración con modelos de malla corporal (`sam-3d-body-dinov3-h`, `gem-x-body`) para colocación en cámara mediante `intrinsics=K`.
- No dispone de generación de texto, tool calling ni capacidades multilingües (es un modelo de visión).

## Casos de uso

- Análisis de movimiento deportivo: el modelo recibe cajas de persona de un detector y devuelve 17 o 133 keypoints con confianza, suficiente para calcular ángulos articulares y métricas de biomecánica en vídeo a tiempo real.
- Control de calidad en líneas de montaje: con la variante `hand5` (21 keypoints) se puede verificar la posición de las manos del operario respecto a una zona segura, usando recortes de 256x256.
- Preprocesado para ControlNet: la variante `DWPose` genera los 133 keypoints que alimentan los preprocesadores openpose de ControlNet para condicionar la generación de imágenes.
- Seguimiento de landmarks faciales: la variante `face6` devuelve 106 landmarks de una caja de cara, útil para animación facial o análisis de expresiones.
- Estimación de pose animal: la variante `ap10k` devuelve 17 keypoints de una caja de animal, aplicable a monitorización de ganado o estudio de comportamiento.
- Reconstrucción 3D de personas en cámara: combinando RTMPose con `sam-3d-body-dinov3-h` o `gem-x-body` y pasando `intrinsics=K` se obtiene la colocación de la persona en el espacio de la cámara.
- Detección de caídas en entornos asistenciales: la variante `body7` a 256x192 permite inferencia de baja latencia sobre cajas de persona para clasificar posturas anómalas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Al ser un modelo CNN de tamaño t/s/m/l con entradas de 256x192 o 384x288, la huella es reducida, pero no se especifican cifras.
- GPU recomendadas: no disponible. El modelo declara soporte CUDA y PyTorch.
- Cabe en GPU consumer: no disponible (no se indican requisitos mínimos).
- Opciones de despliegue: backends `portable` y `kernels` de fastforks; kernels adicionales en `fastforks/kernel-libs`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de modelos comparables en la información disponible. Como referencia estructural, la familia RTMPose compite con otros estimadores top-down de OpenMMLab (p. ej. HRNet, basado en heatmaps) y con enfoques bottom-up, pero no se dispone de cifras comparativas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMPose (fastforks) | No disponible (t/s/m/l) | No aplica | No disponible | Apache-2.0 | Pesos en OpenMMLab; tarjeta en HF |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no aloja pesos: requiere descargar los checkpoints de OpenMMLab y verificar el SHA-256.
- Es un modelo top-down: necesita cajas de persona previas (por ejemplo, de `fastforks.detection`); errores en la detección degradan la pose.
- Los recortes tienen tamaños fijos (256x192, 384x288 o 256x256 según variante); personas muy pequeñas o muy grandes en la imagen pueden perder precisión.
- No se dispone de información sobre sesgos del modelo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir keypoints con confianza baja en oclusiones; conviene filtrar por `keypoint_scores`.
- Licencia Apache-2.0 en todas las variantes listadas, con uso comercial permitido según la tarjeta.
- No se especifican limitaciones de idioma (no aplica) ni restricciones adicionales de producción más allá de las dependencias de descarga y verificación de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rtmpose
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Código original mmpose: https://github.com/open-mmlab/mmpose (commit `5408bc76f5b8`)
- Pesos DWPose-L 256x192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-l_simcc-ucoco_dw-ucoco_270e-256x192-4d6dfc62_20230728.pth
- Pesos DWPose-L 384x288: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-l_simcc-ucoco_dw-ucoco_270e-384x288-2438fd99_20230728.pth
- Pesos DWPose-M 256x192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-ucoco_dw-ucoco_270e-256x192-c8b76419_20230728.pth
- Pesos DWPose-S 256x192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-s_simcc-ucoco_dw-ucoco_270e-256x192-3fd922c8_20230728.pth
- Pesos DWPose-T 256x192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-t_simcc-ucoco_dw-ucoco_270e-256x192-dcf277bf_20230728.pth
- Pesos RTMPose-L body7 256x192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-l_simcc-body7_pt-body7_420e-256x192-4dba18fc_20230504.pth
- Pesos RTMPose-L body7 384x288: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-l_simcc-body7_pt-body7_420e-384x288-3f5a1437_20230504.pth
- Pesos RTMPose-M body7 256x192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-body7_pt-body7_420e-256x192-e48f03d0_20230504.pth
- Pesos RTMPose-M body7 384x288: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-body7_pt-body7_420e-384x288-65e718c4_20230504.pth
- Pesos RTMPose-M AP-10K 256x256: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-ap10k_pt-aic-coco_210e-256x256-7a041aa1_20230206.pth
- Pesos RTMPose-M face6 256x256: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-face6_pt-in1k_120e-256x256-72a37400_20230529.pth
- Pesos RTMPose-M Halpe26 256x192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-body7_pt-body7-halpe26_700e-256x192-4d3e73dd_20230605.pth
- Pesos RTMPose-M Halpe26 384x288: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-body7_pt-body7-halpe26_700e-384x288-89e6428b_20230605.pth
