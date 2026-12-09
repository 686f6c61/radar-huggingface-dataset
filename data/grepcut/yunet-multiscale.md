# grepcut/yunet-multiscale

## Resumen

YuNet-Multiscale es un detector de rostros ligero empaquetado como un único grafo ONNX que ejecuta la red YuNet a tres escalas dentro de la misma inferencia. Lo desarrolla Adam Ziółko (GrepCut) y se publica bajo licencia MIT. El modelo no reentrena los pesos originales de YuNet de OpenCV Zoo: la mejora de precisión proviene exclusivamente de la fusión multiescala en tiempo de test y de una calibración de scores.

El problema que resuelve es el de la detección de rostros en tiempo real con requisitos muy estrictos de tamaño y latencia. Con solo 0,23 MB de pesos (0,4 MB de fichero ONNX) alcanza 81,36 AP en el subconjunto hard de WIDER FACE, frente a los 75,04 AP de YuNet en su configuración estándar, y se sitúa cerca de SCRFD-10G (83,05 AP hard) con una fracción del tamaño y con licencia permisiva.

Es relevante ahora porque sustituye a SCRFD-10G en el motor de smart-crop de Open Clipper, y porque la calibración de scores permite migrar pipelines ya ajustados sobre SCRFD sin recalibrar umbrales. Está pensado para ONNX Runtime con ejecución en CPU (fp32) o GPU (fp16 vía DirectML o CUDA).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YuNet (CNN de detección de rostros) con grafo multiescala fusionado (3 vistas: 384, 960 y 1536 px) |
| Parametros totales | no disponible (pesos: 0,23 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (GPU) y fp32 (CPU); entrada uint8 RGB |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (0,4 MB de fichero) |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales `face_detection_yunet_2026may` de OpenCV Zoo, idénticos bit a bit, sin reentrenamiento. Sobre esos pesos se añade un grafo ONNX fusionado: recibe un canvas RGB uint8 con el fotograma letterboxed a 1536 px y genera internamente tres vistas procesadas por tres copias de YuNet. La vista de 384 px usa un average pool 4×4 exacto, la de 960 px aplica un resize lineal 5/8 con espejado horizontal y la de 1536 px trabaja a tamaño completo. Las 36 cabezas de detección salen de una sola llamada, y la conversión de color, el escalado y el espejado se ejecutan en el dispositivo.

La innovación principal está en la fusión entre vistas: cada vista se decodifica y filtra con NMS voraz (IoU 0,4), las detecciones se agrupan entre vistas (líder con IoU > 0,4, como máximo un miembro por vista con IoU ≥ 0,5) y la caja fusionada es la media ponderada por score² del clúster, con score fusionado `0,65 · líder + 0,35 · mejor otra vista`. Las detecciones encontradas por una sola vista se penalizan, lo que reduce los falsos positivos típicos del test multiescala. Además, los scores fusionados se remapean de forma lineal a trozos para que los umbrales 0,5 / 0,6 / 0,7 / 0,8 ofrezcan la misma precisión que SCRFD-10G en esos mismos umbrales; el mapeo es estrictamente creciente y no altera el AP.

## Capacidades

- Detección de rostros con 5 puntos faciales (ojo derecho, ojo izquierdo, nariz, comisuras derecha e izquierda de la boca) y score de confianza.
- Salida con el mismo layout (N, 15) float32 que `cv2.FaceDetectorYN`, lo que facilita la sustitución directa en código existente.
- Ejecución multiescala en un solo grafo ONNX, con conversión de color, escalado y espejado en el dispositivo.
- Fusión entre vistas con NMS y agrupación por IoU para suprimir falsos positivos.
- Calibración de scores alineada con la escala de precisión de SCRFD-10G.
- Inferencia en CPU (fp32) y GPU (fp16) mediante ONNX Runtime, con proveedores DirectML y CUDA.
- Umbral de score configurable (`score_threshold`, por defecto 0,5; 0,7 prioriza precisión sobre recall).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector de objetos puro.

## Casos de uso

- Smart-crop y encuadre automático de vídeo: el detector localiza rostros por fotograma para recortar y centrar planos, como hace Open Clipper, donde ya sustituyó a SCRFD-10G. Su latencia de 3,8 ms por fotograma 1080p en GPU lo hace viable en tiempo real.
- Preprocesado de pipelines de reconocimiento facial: los 5 puntos faciales permiten alinear rostros antes de pasarlos a un modelo de embeddings, con la ventaja de que la salida es compatible con `cv2.FaceDetectorYN`.
- Moderación y censura automática de contenido: detección de caras para desenfocar o difuminar en herramientas de edición y plataformas de publicación, con licencia MIT que permite uso comercial.
- Analítica de audiencia en retail: conteo y localización de rostros en flujos de cámara con hardware modesto, gracias a que el modelo corre en CPU a 41,9 ms por fotograma 1080p sin GPU dedicada.
- Videoconferencia y efectos en tiempo real: seguimiento de rostro para filtros, encuadre dinámico o desenfoque de fondo en aplicaciones de escritorio, con despliegue vía ONNX Runtime y DirectML en GPUs de consumo.
- Automatización de catalogación de fotos: indexado y agrupación por presencia de personas en bibliotecas de imágenes, procesando lotes en CPU con fp32 y sin dependencias de frameworks pesados.
- Migración desde SCRFD: pipelines ya calibrados sobre SCRFD-10G pueden cambiar al modelo sin reajustar umbrales, gracias al remapeo de scores, y ganar licencia MIT y un fichero ONNX de 0,4 MB.

## Benchmarks y rendimiento

WIDER FACE validation (3226 imágenes), AP con IoU 0,5 y protocolo oficial (evaluador propio que reproduce la tabla de OpenCV Zoo con desviación ≤ 0,01 AP):

| Detector | Easy | Medium | Hard |
|---|---:|---:|---:|
| YuNet 2026may, ajustes OpenCV Zoo (conf 0,3, NMS 0,45) | 88,44 | 86,57 | 75,04 |
| YuNet 2026may, conf 0,05 | 88,75 | 87,22 | 77,32 |
| YuNet-Multiscale (fp16 y fp32) | 90,50 | 89,07 | 81,36 |
| Δ frente a ajustes OpenCV Zoo | +2,06 | +2,50 | +6,32 |

Comparativa con otros detectores de rostros (datos del autor; tiempos de red sola sobre fotograma 1080p, RTX 3070 Laptop con DirectML y Ryzen 7 5800H):

| Detector | Licencia | Tamaño | Easy | Medium | Hard | GPU ms | CPU ms |
|---|---|---:|---:|---:|---:|---:|---:|
| YuNet-Multiscale | MIT | 0,4 MB ONNX | 90,50 | 89,07 | 81,36 | 3,8 | 41,9 |
| YuNet (OpenCV Zoo) | MIT | 0,2 MB ONNX | 88,44 | 86,57 | 75,04 | 2,9 | 9,6 |
| SCRFD-10G | no comercial | 16,1 MB ONNX | 95,16 | 93,87 | 83,05 | 5,3 | 74,7 |
| CenterFace | MIT | 7,2 MB ONNX | 92,2 | 91,1 | 78,2 | 7,5 | 116,4 |

Los resultados del model-index están declarados por el autor y no verificados de forma independiente. Las filas de SCRFD (VGA) y CenterFace corresponden a valores publicados; las de YuNet fueron medidas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el fichero ONNX ocupa 0,4 MB y los pesos 0,23 MB, por lo que cualquier GPU con unos pocos cientos de MB libres es suficiente.
- GPU recomendadas: cualquiera compatible con DirectML o CUDA. El autor midió 3,8 ms por fotograma 1080p en una RTX 3070 Laptop; en A100 o H100 la latencia sería menor, aunque el cuello de botella suele ser el preprocesado.
- Cabe en cualquier GPU de consumo, incluidas integradas, y funciona en CPU sin GPU a 41,9 ms por fotograma 1080p (Ryzen 7 5800H, fp32).
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`, `DmlExecutionProvider` (DirectML) o `CUDAExecutionProvider`; el paquete `yunet_multiscale` envuelve la carga y la inferencia. También es integrable en cualquier runtime compatible con ONNX.
- Latencia y throughput: 3,8 ms/fotograma en GPU y 41,9 ms/fotograma en CPU para 1080p, solo red. El grafo se sirve en fp16 para GPU y fp32 para CPU, con el mismo AP en ambos casos.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Entrada | Hard AP (WIDER FACE) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| YuNet-Multiscale | 0,23 MB pesos / 0,4 MB ONNX | 1536 px multiescala | 81,36 | MIT | ONNX en Hugging Face |
| YuNet (OpenCV Zoo) | 0,2 MB ONNX | escala única | 75,04 | MIT | OpenCV Zoo |
| SCRFD-10G | 9,8 M params / 16,1 MB ONNX | VGA | 83,05 | no comercial | InsightFace |
| CenterFace | 7,3 MB | multiescala + flip | 87,5 (publicado) | MIT | GitHub |

Frente a YuNet estándar, YuNet-Multiscale gana 6,32 AP en hard a costa de un fichero algo mayor y más latencia. Frente a SCRFD-10G, queda 1,69 AP por debajo en hard pero ofrece licencia MIT, un fichero 40 veces menor y menor latencia en CPU. Frente a CenterFace, es más pequeño y rápido, aunque con menor AP hard según los valores publicados por cada autor.

## Limitaciones y advertencias

- Los pesos no se han reentrenado: todas las ganancias proceden de la fusión multiescala y la calibración, por lo que los sesgos del YuNet original se heredan sin corregir.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; las comparaciones con SCRFD y CenterFace mezclan mediciones propias y valores publicados con configuraciones de test distintas.
- La calibración de scores se ajustó sobre un holdout de WIDER FACE para igualar la precisión de SCRFD-10G en umbrales concretos; en dominios muy distintos (iluminación, oclusión, resoluciones atípicas) esa equivalencia puede no mantenerse.
- El detector está especializado en rostros: no detecta otras clases de objetos ni ofrece segmentación.
- La resolución de entrada está fijada por el letterbox a 1536 px; rostros muy pequeños en imágenes de altísima resolución pueden quedar por debajo del umbral de detección.
- No hay información sobre sesgos demográficos ni sobre rendimiento desagregado por género, edad o tono de piel.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las licencias de los pesos base de OpenCV Zoo.
- El paquete Python y el repositorio tienen 0 descargas y 0 likes en el momento de la consulta; la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grepcut/yunet-multiscale
- Web del autor (GrepCut): https://grepcut.com/en
- LinkedIn de Adam Ziółko: https://www.linkedin.com/in/adam-zi%C3%B3%C5%82ko-9b6603351/
- Open Clipper (proyecto donde se usa): https://github.com/GrepCut/OpenClipper
- YuNet en OpenCV Zoo: https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
- SCRFD (InsightFace): https://github.com/deepinsight/insightface/tree/master/detection/scrfd
- CenterFace: https://github.com/Star-Clouds/CenterFace
- TinaFace (VedADet): https://github.com/Media-Smart/vedadet
- Pytorch_Retinaface: https://github.com/biubug6/Pytorch_Retinaface
