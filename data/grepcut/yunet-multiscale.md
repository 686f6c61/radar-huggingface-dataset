# grepcut/yunet-multiscale

## Resumen

YuNet-Multiscale es un detector de rostros ligero para ONNX Runtime desarrollado por Adam Ziółko (GrepCut). Se construye sobre los pesos originales de YuNet de OpenCV Zoo (Wu, Peng y Yu), sin reentrenamiento: la mejora proviene exclusivamente de la fusión multiescala en tiempo de inferencia dentro de un único grafo ONNX. El modelo ejecuta YuNet a tres escalas (384, 960 y 1536 px) sobre un lienzo RGB uint8 con letterbox, y combina las detecciones mediante una fusión por acuerdo entre vistas y una calibración de puntuaciones alineada con SCRFD-10G.

Con 0,23 MB de pesos (0,4 MB de archivo ONNX), el modelo alcanza 81,36 AP en el conjunto hard de WIDER FACE, lo que supone +6,3 AP respecto a la configuración estándar de YuNet en OpenCV Zoo. Se distribuye bajo licencia MIT y está pensado para despliegues en tiempo real en CPU y GPU, con soporte para proveedores de ejecución DirectML y CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YuNet (detector de rostros con 36 cabezas de salida en tres vistas) |
| Parametros totales | 0,23 MB de pesos (aproximadamente 0,4 MB de archivo ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (GPU) y fp32 (CPU) |
| Idiomas soportados | No aplica (detección de rostros, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de los pesos `face_detection_yunet_2026may` de OpenCV Zoo, que se mantienen bit a bit sin reentrenamiento. Sobre esos pesos se añade un grafo ONNX fusionado que recibe una imagen RGB uint8 con letterbox a 1536 px y genera internamente tres vistas: 384 px (pooling promedio 4×4 exacto), 960 px (redimensionado lineal 5/8 con espejo horizontal) y 1536 px (tamaño completo). Cada vista se procesa con su propia copia de YuNet, produciendo 36 cabezas de salida en una sola llamada. La conversión de color, el escalado y el espejado se ejecutan en el dispositivo.

La fusión entre vistas agrupa las detecciones por acuerdo (IoU líder > 0,4, como máximo un miembro por vista con IoU ≥ 0,5). La caja fusionada es la media ponderada por el cuadrado de la puntuación, y la puntuación fusionada combina 0,65 del líder con 0,35 de la mejor vista secundaria. Las detecciones encontradas por una sola vista se penalizan, lo que reduce los falsos positivos típicos del multiescala ingenuo. Además, las puntuaciones se calibran de forma lineal a trozos para que los umbrales 0,5 / 0,6 / 0,7 / 0,8 ofrezcan la misma precisión que SCRFD-10G en esos umbrales sobre un holdout de WIDER FACE.

## Capacidades

- Detección de rostros en imágenes y fotogramas de vídeo con salida de caja, cinco puntos faciales (ojos, nariz, comisuras de la boca) y puntuación de confianza.
- Inferencia multiescala fusionada en un único grafo ONNX, con conversión de color, escalado y espejado en el dispositivo.
- Ejecución en CPU (grafos fp32) y GPU (grafos fp16) mediante ONNX Runtime, con proveedores DirectML y CUDA.
- Umbral de puntuación calibrado (0,5 por defecto; 0,7 prioriza precisión sobre exhaustividad).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje.

## Casos de uso

- Recorte inteligente de vídeo: el detector se usa en el motor de smart-crop de Open Clipper, donde sustituyó a SCRFD-10G, para seguir rostros en fotogramas 1080p con 3,8 ms por fotograma en GPU.
- Sistemas de videovigilancia en tiempo real: con 41,9 ms por fotograma 1080p en CPU, puede procesar flujos de vídeo en equipos sin GPU dedicada.
- Aplicaciones de escritorio con aceleración DirectML: al soportar el proveedor DirectML, se integra en aplicaciones Windows que aprovechan GPUs integradas o dedicadas sin CUDA.
- Preprocesado para pipelines de reconocimiento facial: la salida incluye cinco puntos faciales que sirven para alinear rostros antes de pasarlos a un modelo de identificación.
- Edición fotográfica automática: detección de rostros para enfoque, recorte o etiquetado en lotes de imágenes, con un archivo ONNX de 0,4 MB fácil de empaquetar.
- Sustitución directa de SCRFD sin reajustar umbrales: la calibración de puntuaciones permite migrar pipelines existentes ajustados a SCRFD-10G manteniendo la precisión en los mismos umbrales.

## Benchmarks y rendimiento

Resultados declarados por el autor en WIDER FACE (validación, 3226 imágenes), con evaluador propio que reproduce el protocolo oficial (IoU 0,5, conjuntos ignore, 1000 umbrales, VOC AP):

| Detector | Easy | Medium | Hard |
|---|---:|---:|---:|
| YuNet 2026may, ajustes OpenCV Zoo (conf 0,3, NMS 0,45) | 88,44 | 86,57 | 75,04 |
| YuNet 2026may, conf 0,05 | 88,75 | 87,22 | 77,32 |
| YuNet-Multiscale (fp16 y fp32) | 90,50 | 89,07 | 81,36 |
| Δ frente a ajustes OpenCV Zoo | +2,06 | +2,50 | +6,32 |

Precisión en WIDER FACE hard a distinto recall:

| Recall | Precisión YuNet-Multiscale | Precisión YuNet | Falsos positivos |
|---:|---:|---:|---|
| 60% | 97,3% | 94,5% | 2,7% vs 5,5% |
| 70% | 91,6% | 84,2% | 8,4% vs 15,8% |
| 75% | 84,5% | 70,7% | 15,5% vs 29,3% |

Con el umbral calibrado por defecto de 0,5, la precisión es del 97,1% y el recall del 60,8%. A 95% de precisión detecta el 65,8% de los rostros, frente al 59,1% de YuNet.

## Requisitos de hardware

- VRAM estimada: mínima; los pesos ocupan 0,23 MB y el archivo ONNX 0,4 MB, por lo que cabe en cualquier GPU con unos pocos cientos de MB libres para buffers de inferencia.
- GPU recomendadas: RTX 3070 Laptop (DirectML) medida por el autor con 3,8 ms por fotograma 1080p; cualquier GPU compatible con DirectML o CUDA es suficiente.
- CPU: 41,9 ms por fotograma 1080p en Ryzen 7 5800H.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, integrada o dedicada.
- Opciones de despliegue: ONNX Runtime con proveedores CPU, DirectML y CUDA; paquete Python `yunet_multiscale` con ejemplo `examples/detect.py`.
- Latencia y throughput: 3,8 ms (GPU, DirectML) y 41,9 ms (CPU) por fotograma 1080p, medidos solo en la red.

## Comparativa con modelos similares

| Modelo | Easy | Medium | Hard | GPU ms | CPU ms | ONNX | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| YuNet-Multiscale | 90,50 | 89,07 | 81,36 | 3,8 | 41,9 | 0,4 MB | MIT |
| YuNet (OpenCV Zoo) | 88,44 | 86,57 | 75,04 | 2,9 | 9,6 | 0,2 MB | MIT |
| SCRFD-10G | 95,16 | 93,87 | 83,05 | 5,3 | 74,7 | 16,1 MB | no comercial |
| CenterFace | 92,2 | 91,1 | 78,2 | 7,5 | 116,4 | 7,2 MB | MIT |

Los tiempos son de la red sola sobre un fotograma 1080p en RTX 3070 Laptop (DirectML) y Ryzen 7 5800H. Las filas de YuNet se midieron en el mismo entorno; SCRFD (VGA) y CenterFace (una sola escala) son valores publicados.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- Los pesos no se reentrenan: las limitaciones del YuNet original en rostros muy pequeños, ocluidos o con ángulos extremos se heredan, aunque el multiescala mitiga parcialmente el caso de rostros pequeños.
- La fusión multiescala aumenta la latencia en CPU respecto a YuNet de una sola escala (41,9 ms frente a 9,6 ms por fotograma 1080p).
- La calibración de puntuaciones está ajustada a un holdout de WIDER FACE; en dominios muy distintos (iluminación, resolución, cámaras) la relación precisión-recall puede desviarse.
- El modelo solo detecta rostros y puntos faciales; no realiza reconocimiento de identidad, estimación de edad ni análisis de emociones.
- Licencia MIT: uso comercial permitido, sin las restricciones de SCRFD-10G.

## Enlaces

- Hugging Face: https://huggingface.co/grepcut/yunet-multiscale
- YuNet original (OpenCV Zoo): https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- Open Clipper (GrepCut): https://github.com/GrepCut/OpenClipper
- Sitio del autor: https://grepcut.com/en
- LinkedIn del autor: https://www.linkedin.com/in/adam-zi%C3%B3%C5%82ko-9b6603351/
