# fastforks/yunet

## Resumen

YuNet es un detector de caras anchor-free de aproximadamente 75.000 parámetros que incluye cinco puntos faciales (ojos, nariz y comisuras de la boca). Fue publicado por Wu et al. en *Machine Intelligence Research* (2023) y es la red que hay detrás de libfacedetection y de la clase `FaceDetectorYN` de OpenCV (OpenCV Zoo `face_detection_yunet`). El repositorio `fastforks/yunet` no aloja pesos: es una model card que describe la integración del modelo original en el framework fastforks, con verificación de los pesos de los autores mediante SHA-256.

La arquitectura combina un backbone depthwise-separable, una FPN top-down muy pequeña y cabezas por celda de clasificación, objectness, caja y landmarks sobre los mapas de stride 8, 16 y 32. El modelo procesa la imagen completa a su tamaño nativo, con padding a múltiplos de 32, tal como hace la evaluación original sobre WIDER FACE.

Aunque la model card está etiquetada como tarea de pose (`keypoint-detection`), el modelo es en realidad un detector facial con landmarks: recibe una imagen RGB y devuelve cajas, puntuaciones y cinco keypoints faciales con sus confidencias. Es relevante por su extrema ligereza, su licencia BSD-3-Clause permisiva y su velocidad en GPU consumer, lo que lo hace útil para pipelines de visión en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN anchor-free con backbone depthwise-separable, FPN top-down ligera y cabezas por celda (clase, objectness, caja, landmarks) sobre mapas de stride 8/16/32 |
| Parametros totales | ~75.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp32, fp16; exportación a ONNX y TensorRT (fp16 por defecto) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | BSD-3-Clause (código y pesos) |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT |
| Variantes | `yunet-n@1`, `yunet-s@1` |
| Entrada | imagen RGB de cualquier tamaño H x W >= 32, con padding a múltiplo de 32 |
| Salidas | `keypoints`, `keypoint_scores`, `boxes`, `scores` |
| Backends | `portable`, `kernels` |
| Tarea declarada | pose / keypoint-detection (en la práctica, detección facial con 5 landmarks) |

## Arquitectura y entrenamiento

YuNet es una red convolucional completamente anchor-free pensada para detección de caras en tiempo real. El backbone usa convoluciones depthwise-separables para reducir el coste computacional, y sobre él se monta una FPN top-down muy pequeña que produce mapas a tres escalas (stride 8, 16 y 32). En cada celda de esos mapas se predicen simultáneamente la clase, la objectness, la caja delimitadora y los cinco landmarks faciales. El modelo procesa la imagen entera a su resolución nativa, con padding a múltiplos de 32, en lugar de usar pirámides de imágenes o ventanas deslizantes.

El entrenamiento se realizó desde cero sobre WIDER FACE (32.000 imágenes, 394.000 caras etiquetadas), usando las anotaciones de cinco landmarks de SCRFD (labelv2). No se reporta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un detector visual. La innovación técnica principal es la relación precisión/parámetros: con solo 75.000 parámetros alcanza un AP competitivo en WIDER FACE, lo que permite su uso en dispositivos de borde y en OpenCV sin dependencias pesadas.

## Capacidades

- Detección de caras en imágenes RGB de cualquier tamaño a partir de 32x32 píxeles.
- Predicción de cinco landmarks faciales por cara (ojos, nariz y comisuras de la boca) con puntuaciones de confianza.
- Salida de cajas delimitadoras con scores de detección.
- Procesamiento de imagen completa a resolución nativa, sin redimensionado obligatorio.
- Exportación a ONNX y TensorRT para despliegue optimizado.
- Backend `portable` (PyTorch puro) y backend `kernels` (kernels optimizados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No incluye confianza por landmark individual (solo `keypoint_score` agregado, según la model card).

## Casos de uso

- **Detección facial en tiempo real en vídeo**: con 2-3 ms por fotograma a 1080x1920 en una RTX 5060 Ti, el modelo puede procesar streams de vídeo a 30-60 fps sin cuello de botella, integrándose en pipelines de videovigilancia o análisis de audiencia.
- **Preprocesado para reconocimiento facial**: las cajas y los cinco landmarks sirven para alinear rostros antes de pasarlos a un modelo de embeddings faciales (ArcFace, FaceNet), mejorando la precisión del reconocimiento.
- **Aplicaciones móviles y de borde**: con 75.000 parámetros y licencia BSD-3-Clause, es viable en dispositivos con recursos limitados o en despliegues embebidos donde no cabe un detector más pesado.
- **Análisis de atención y expresión**: los landmarks permiten estimar orientación de la cabeza y gestos faciales básicos en estudios de usabilidad o marketing, sin necesidad de modelos de mayor tamaño.
- **Integración con OpenCV**: al ser la red detrás de `FaceDetectorYN`, se puede usar directamente desde OpenCV en aplicaciones de escritorio o servidores sin dependencias de deep learning adicionales.
- **Moderación de contenido y censura automática**: detección rápida de caras para anonimizar imágenes o vídeos (desenfoque, pixelado) en pipelines de publicación de contenido.
- **Control de acceso y autenticación**: detección y alineación de rostros en sistemas de verificación de identidad en tiempo real, combinada con un modelo de comparación posterior.

## Benchmarks y rendimiento

A continuación se presentan los datos de precisión y velocidad reportados en la model card. La precisión se mide como AP a IoU 0.5 sobre WIDER FACE val (cada cuarta imagen, 807 imágenes), con umbral de score 0.02 y NMS IoU 0.45.

| Variante | Dataset | Original fp32 (easy / medium / hard) | Portable (easy / medium / hard) | Kernels (easy / medium / hard) |
|---|---|---|---|---|
| `yunet-n` | WIDER FACE val (807 imgs) | 0.894 / 0.883 / 0.810 | 0.893 / 0.883 / 0.810 | 0.894 / 0.883 / 0.810 |
| `yunet-s` | WIDER FACE val (807 imgs) | 0.885 / 0.868 / 0.764 | 0.885 / 0.868 / 0.764 | 0.885 / 0.868 / 0.764 |

Velocidad y memoria (sintético, 1080x1920, RTX 5060 Ti 16 GB):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB alloc/reserved) |
|---|---|---|---|---|---|
| `yunet-n` | 6.04 | 2.95 | 2.22 | 2.7x | 96 / 124 |
| `yunet-s` | 5.55 | 2.67 | 2.00 | 2.8x | 96 / 124 |

Con `torch.compile` y TensorRT (fp16) sobre 1080x1920:

| Modelo | Portable (ms) | Compile (ms) | TensorRT red (ms) | Kernels (ms) |
|---|---|---|---|---|
| `yunet-n` | 2.95 | 1.79 | 0.794 | 2.22 |
| `yunet-s` | 2.67 | 1.65 | 0.680 | 2.00 |

Paridad con el código original: en CPU float32, la diferencia máxima absoluta es <= 0.001; en GPU float16, la diferencia media es <= 0.1 y el p99 <= 0.3 sobre los keypoints de salida.

## Requisitos de hardware

- **VRAM estimada**: muy baja. El modelo completo ocupa del orden de decenas de MiB en fp16; la memoria pico medida es de 96 MiB asignados / 124 MiB reservados (portable) y 84 / 104 MiB (kernels) para entradas 1080x1920. Con entradas de 3000x4000 el pico es de 0.5 GiB asignados / 0.6 GiB reservados.
- **GPU recomendadas**: cualquier GPU moderna sirve. Los benchmarks se hicieron en una RTX 5060 Ti 16 GB (sm_120). También funciona en CPU (float32) con paridad numérica frente al original.
- **Cabe en GPU consumer**: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, incluidas GTX 1050, RTX 3050, RTX 4090, etc.
- **Opciones de despliegue**: PyTorch nativo (backend `portable`), kernels optimizados (`kernels`), `torch.compile`, exportación a ONNX y TensorRT. También está disponible a través de OpenCV (`FaceDetectorYN`).
- **Latencia y throughput**: 2-3 ms por imagen 1080x1920 en RTX 5060 Ti con backend portable; 2.0-2.2 ms con kernels; 0.68-0.79 ms con TensorRT (solo red). En CPU la latencia es mayor pero no se reporta en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión (WIDER FACE easy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuNet (`yunet-n`) | ~75k | Imagen completa, padding a múltiplo de 32 | 0.894 (AP IoU 0.5) | BSD-3-Clause | Hugging Face (card), libfacedetection, OpenCV Zoo |
| SCRFD | no disponible en la información | Imagen completa | no disponible en la información | no disponible | Repositorio oficial |
| RetinaFace | no disponible en la información | Imagen completa, multi-escala | no disponible en la información | no disponible | Repositorio oficial |
| MTCNN | no disponible en la información | Pirámide de imágenes | no disponible en la información | no disponible | Repositorio oficial |

No se han publicado en la información disponible resultados comparativos directos con SCRFD, RetinaFace o MTCNN bajo el mismo protocolo, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card declara la tarea como "pose" y "keypoint-detection", pero el modelo es un detector facial con cinco landmarks, no un estimador de pose corporal completo. Conviene no confundir la etiqueta con la funcionalidad real.
- `module()` exporta los mapas de cabeza por nivel sin decodificar; el decoding y el NMS quedan fuera del grafo exportado, lo que obliga a implementarlos en el pipeline de despliegue.
- No hay confianza por landmark individual: solo se reporta un `keypoint_score` agregado, lo que limita el filtrado fino de landmarks poco fiables.
- El modelo está entrenado exclusivamente sobre WIDER FACE, con posible sesgo hacia rostros de ciertas demografías, poses frontales y condiciones de iluminación presentes en ese dataset.
- No se reportan evaluaciones de sesgo demográfico, robustez ante oclusiones severas ni rendimiento en dominios distintos al de entrenamiento.
- La licencia BSD-3-Clause permite uso comercial, pero la model card advierte que el paquete es de "research-use" y recomienda revisar las condiciones antes de otros usos.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües. Cualquier expectativa en ese sentido es incorrecta.
- El repositorio no aloja pesos; la descarga se hace desde los enlaces del autor y se verifica por SHA-256, lo que introduce una dependencia de disponibilidad de esos enlaces externos.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/yunet
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (libfacedetection.train): https://github.com/ShiqiYu/libfacedetection.train
- Commit fijado del código original: https://github.com/ShiqiYu/libfacedetection.train/tree/dca340aa082c71081a68d17db8e58b33a58a914b
- Pesos `yunet_n.pth`: https://github.com/ShiqiYu/libfacedetection.train/raw/dca340aa082c71081a68d17db8e58b33a58a914b/weights/yunet_n.pth
- Pesos `yunet_s.pth`: https://github.com/ShiqiYu/libfacedetection.train/raw/dca340aa082c71081a68d17db8e58b33a58a914b/weights/yunet_s.pth
- Licencia del código original: https://github.com/ShiqiYu/libfacedetection.train/blob/dca340aa082c71081a68d17db8e58b33a58a914b/LICENSE
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/yunet/card.toml
- OpenCV Zoo `face_detection_yunet`: https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- Paper (Wu et al., Machine Intelligence Research, 2023): no disponible en la información proporcionada.
