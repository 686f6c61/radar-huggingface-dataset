# fastforks/rtmpose

## Resumen

RTMPose es un modelo de estimación de pose humana 2D en tiempo real desarrollado originalmente por Jiang et al. (2023) en el marco de OpenMMLab. El repositorio `fastforks/rtmpose` no aloja pesos propios, sino que actúa como model card y punto de distribución: descarga los pesos de los autores originales desde OpenMMLab y los verifica contra hashes SHA-256. La arquitectura combina un backbone CNN CSPNeXt con una cabeza SimCC que clasifica las coordenadas x e y como bins unidimensionales a resolución de medio píxel, evitando el uso de mapas de calor (heatmaps).

El modelo sigue un paradigma top-down: recibe una imagen RGB y una caja delimitadora por persona, recorta cada instancia a 256×192 (o 384×288) y devuelve los keypoints con sus puntuaciones de confianza. Existen variantes para 17 keypoints COCO (body7), 133 keypoints COCO-WholeBody (DWPose y RTMW), 26 keypoints Halpe (cuerpo y pies), 21 keypoints de mano, 106 landmarks faciales y 17 keypoints de animales (AP-10K).

Su relevancia actual radica en que ofrece estimación de pose de alta precisión con latencia muy baja, licencia Apache-2.0 y sin dependencia de mmpose ni mmcv, lo que facilita su integración en pipelines de producción. La familia DWPose es además la base de los preprocesadores openpose de ControlNet, lo que la vincula directamente a flujos de generación de imagen condicionada por pose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN CSPNeXt (backbone) + cabeza SimCC (clasificación 1D por keypoint); RTMW añade cuello PAFPN y cabeza a dos escalas |
| Parametros totales | no disponible (variantes t, s, m, l; cifras exactas no publicadas en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch); el repo no aloja pesos, solo referencias y hashes SHA-256 |

## Arquitectura y entrenamiento

El backbone es una CSPNeXt CNN que extrae características del recorte de persona. La cabeza SimCC proyecta esas características mediante una unidad de atención con compuerta sobre un token por keypoint y, a continuación, clasifica las coordenadas x e y como bins 1D a resolución de medio píxel, en lugar de regresar mapas de calor. Las variantes RTMW incorporan un cuello PAFPN y una cabeza a dos escalas sobre el mismo backbone para mejorar la precisión en los 133 keypoints de COCO-WholeBody.

Los checkpoints body7 se entrenan sobre siete datasets públicos de pose y devuelven los 17 keypoints COCO. Los DWPose (Yang et al. 2023) se destilan sobre COCO-WholeBody y UBody y devuelven los 133 keypoints (cuerpo, pies, cara y ambas manos). Los RTMW (Jiang et al. 2024) se entrenan sobre 14 datasets. Los checkpoints `-halpe26`, `-hand5`, `-face6` y `-ap10k` cubren dominios específicos (cuerpo y pies, mano, cara y animales). El código está vendorizado desde mmpose en el commit `5408bc76f5b8`, sin dependencia de mmpose ni mmcv, y la función portable `module()` mapea recortes a logits SimCC.

## Capacidades

- Estimación de pose humana 2D top-down en tiempo real a partir de una imagen y una caja por persona.
- Detección de 17 keypoints COCO (variantes body7) y 133 keypoints COCO-WholeBody (DWPose y RTMW: cuerpo, pies, cara y manos).
- Variantes especializadas: 26 keypoints Halpe (cuerpo y pies), 21 keypoints de mano, 106 landmarks faciales y 17 keypoints de animal (AP-10K).
- Salida de keypoints con puntuaciones de confianza por persona, además de cajas y scores.
- Dos backends de ejecución: `portable` y `kernels` (kernels CUDA publicados en `fastforks/kernels`).
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Análisis deportivo: estimar la posición de articulaciones en vídeo de entrenamiento para calcular ángulos y detectar errores de técnica, usando las variantes body7 o halpe26 con recortes a 256×192 para mantener latencia baja.
- Motion capture y animación: extraer esqueletos de 133 keypoints (incluidas manos y cara) con DWPose o RTMW para retargeting en motores de animación o avatares.
- Generación de imagen condicionada por pose: usar DWPose como extractor de pose para los preprocesadores openpose de ControlNet, ya que es la familia empleada por esos flujos.
- Vigilancia y seguridad: detección de caídas o posturas anómalas en streams de cámara, combinando el detector de personas (`fastforks.detection`) con el modelo de pose por recortes.
- Ergonomía y análisis postural en entornos industriales: medir ángulos de tronco y extremidades sobre imágenes de cámara fija para evaluar riesgos posturales.
- Rehabilitación y fisioterapia: seguimiento de ejercicios con landmarks de mano y cuerpo para verificar la ejecución correcta de movimientos.
- Análisis de gestos e interacción: usar la variante `-hand5` (21 keypoints) para reconocimiento de gestos en interfaces hombre-máquina.
- Bienestar animal: estimar pose de animales con la variante `-ap10k` (17 keypoints) en estudios de comportamiento o monitorización de ganado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de los recortes (256×192 o 384×288) y la naturaleza CNN del modelo, la huella de memoria es reducida, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible. El modelo declara backend CUDA, por lo que requiere GPU NVIDIA para ejecución acelerada; el backend `portable` permite ejecución alternativa.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: librería `fastforks` (backends `portable` y `kernels`); el código original es mmpose en el commit `5408bc76f5b8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles; la model card describe el modelo como "real-time", pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Keypoints | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RTMPose (este repo) | variantes t/s/m/l, cifras no disponibles | 17 (body7), 133 (DWPose/RTMW), 26, 21, 106, 17 | Top-down, CSPNeXt + SimCC | Apache-2.0 | Pesos en OpenMMLab, card en Hugging Face |
| DWPose | variantes t/s/m/l | 133 COCO-WholeBody | Destilación sobre RTMPose | Apache-2.0 | Incluido como variante en este repo |
| RTMW | variantes, cifras no disponibles | 133 COCO-WholeBody | PAFPN + cabeza a dos escalas sobre CSPNeXt | Apache-2.0 | Incluido como variante en este repo |

No se dispone de datos de benchmarks para comparar el rendimiento numérico frente a alternativas como ViTPose, HRNet o MediaPipe Pose en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo la model card y las referencias de descarga; la disponibilidad depende de los servidores de OpenMMLab.
- Es un modelo top-down: requiere cajas de persona como entrada, por lo que la calidad depende del detector previo y no detecta personas por sí mismo.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento; las filas de contexto e idiomas no aplican.
- Riesgo de fallo en poses muy ocluidas, recortes parciales o personas de muy pequeño tamaño en la imagen, inherente al enfoque top-down.
- Los keypoints faciales (106) y de mano (21) solo están disponibles en las variantes específicas; las variantes body7 no los cubren.
- No se han publicado métricas de sesgo ni evaluaciones de robustez demográfica en la información disponible.
- Licencia Apache-2.0 permite uso comercial según la tabla de variantes de la model card, pero conviene verificar la licencia de cada peso original en OpenMMLab antes de desplegar.
- No se documentan requisitos de hardware ni latencias, lo que dificulta dimensionar infraestructura sin pruebas propias.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/rtmpose
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original mmpose (commit `5408bc76f5b8`): https://github.com/open-mmlab/mmpose
- Pesos DWPose-L 256×192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-l_simcc-ucoco_dw-ucoco_270e-256x192-4d6dfc62_20230728.pth
- Pesos DWPose-L 384×288: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-l_simcc-ucoco_dw-ucoco_270e-384x288-2438fd99_20230728.pth
- Pesos DWPose-M 256×192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-ucoco_dw-ucoco_270e-256x192-c8b76419_20230728.pth
- Pesos DWPose-S 256×192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-s_simcc-ucoco_dw-ucoco_270e-256x192-3fd922c8_20230728.pth
- Pesos DWPose-T 256×192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-t_simcc-ucoco_dw-ucoco_270e-256x192-dcf277bf_20230728.pth
- Pesos RTMPose-L body7 256×192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-l_simcc-body7_pt-body7_420e-256x192-4dba18fc_20230504.pth
- Pesos RTMPose-L body7 384×288: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-l_simcc-body7_pt-body7_420e-384x288-3f5a1437_20230504.pth
- Pesos RTMPose-M body7 256×192: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-body7_pt-body7_420e-256x192-e48f03d0_20230504.pth
- Pesos RTMPose-M body7 384×288: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-body7_pt-body7_420e-384x288-65e718c4_20230504.pth
- Pesos RTMPose-M AP-10K 256×256: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-ap10k_pt-aic-coco_210e-256x256-7a041aa1_20230206.pth
- Pesos RTMPose-M face6 256×256: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-face6_pt-in1k_120e-256x256-72a37400_20230529.pth
- Pesos RTMPose-M hand5 256×256: https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/rtmpose-m_simcc-hand5_pt-aic-coco_210e-256x256-74fb594_20230320.pth
- Hashes completos (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/rtmpose/card.toml
