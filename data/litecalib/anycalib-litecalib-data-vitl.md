# LiteCalib/anycalib-litecalib-data-vitl

## Resumen

anycalib-litecalib-data-vitl es un modelo de calibración de cámara a partir de una sola vista, desarrollado por el equipo de LiteCalib (Viktor Kocur, Lukáš Bujňák, Lukáš Gajdošech, Torsten Sattler y Zuzana Kukelova) en el marco del trabajo "LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration". No es un modelo de lenguaje: es una red de visión por computador que estima los parámetros intrínsecos de una cámara (matriz K y coeficientes de distorsión) y un campo denso de rayos a partir de una única imagen, sin necesidad de patrones de calibración ni de múltiples vistas.

El modelo reutiliza la arquitectura de AnyCalib, basada en un backbone DINOv2 ViT-L/14 que predice un campo denso de rayos, pero se ha reentrenado sobre los datos de entrenamiento de LiteCalib y se calibra con el calibrador de AnyCalib aplicado sobre ese campo denso. Cuenta con 320.259.777 parámetros y un tamaño de repositorio de 1,3 GB en formato safetensors.

Su relevancia actual radica en que combina precisión (1,14° de error angular mediano en diez benchmarks) con una latencia muy baja (15 ms por imagen en una A100 en fp16, 100,6 ms en una Jetson Orin Nano de 8 GB a 15 W), lo que lo hace apto para despliegue en robótica, dispositivos embebidos y pipelines de visión a gran escala. Se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L/14 con cabeza de campo denso de rayos (predicción de rayos por píxel) y calibrador posterior de AnyCalib |
| Parámetros totales | 320.259.777 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de aproximadamente 102.400 píxeles, relación de aspecto entre 0,5 y 2) |
| Tipos de cuantización | fp16 (PyTorch y TensorRT); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,3 GB) |

## Arquitectura y entrenamiento

La arquitectura parte de los pesos de DINOv2 ViT-L/14 y añade una cabeza que produce un campo denso de rayos, es decir, una dirección de rayo por píxel. La calibración final se obtiene aplicando el calibrador de AnyCalib sobre ese campo denso, lo que permite ajustar distintos modelos de cámara (pinhole, Brown-Conrady con un término radial, EUCM) de forma independiente de la red. Esta separación entre red y ajuste de cámara es la que da el carácter "model-agnostic" al método.

El entrenamiento se realizó durante 24 épocas con un schedule warmup-stable-decay, con 144.000 vistas por época: 72.000 procedentes de vistas de panoramas y 72.000 de MegaScenes. Los datos de panoramas provienen de OpenPano (versión extendida de AnyCalib, 3.651 panoramas de entrenamiento y 202 de validación) y de CommonsPano (9.336 y 555 panoramas), de los que se renderizan vistas perspectivas y distorsionadas de 640 x 640 con el muestreo de cámaras `OP_g` de AnyCalib, punto principal centrado y píxeles cuadrados. MegaScenes aporta 14.382 escenas de entrenamiento y 160 de validación, con fotos de Wikimedia Commons y reconstrucciones COLMAP, recortadas a 1:1, 4:3 o 3:2 con lado corto de 600 px. Se aplican las resoluciones y aumentaciones fotométricas de AnyCalib.

## Capacidades

- Calibración de cámara a partir de una sola imagen, sin patrón ni múltiples vistas.
- Estimación de la matriz intrínseca K y de los coeficientes de distorsión.
- Soporte de varios modelos de cámara: pinhole, Brown-Conrady con un término radial (`radial:1`) y EUCM.
- Predicción de un campo denso de rayos por píxel, útil para tareas posteriores de geometría.
- Funciona con imágenes de relaciones de aspecto entre 0,5 y 2 y resolución de aproximadamente 102.400 píxeles.
- Exportable a TensorRT para despliegue embebido (validado en Jetson Orin Nano).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Robótica móvil y drones: estimar en línea los intrínsecos de la cámara a bordo cuando la calibración de fábrica se degrada por vibraciones o cambios de temperatura, con 100,6 ms por imagen en una Jetson Orin Nano de 8 GB a 15 W.
- Reconstrucción 3D y fotogrametría: obtener una calibración inicial razonable antes de un pipeline COLMAP o de estructura desde movimiento, reduciendo el número de iteraciones de auto-calibración.
- Procesado de archivos fotográficos históricos o de fuentes heterogéneas: calibrar imágenes de Wikimedia Commons o de colecciones sin metadatos EXIF fiables, ya que el modelo se entrenó precisamente con ese tipo de datos (MegaScenes).
- Realidad aumentada en móvil: estimar intrínsecos por fotograma o por sesión para alinear contenido virtual con la escena sin depender solo de los datos del fabricante.
- Inspección industrial y metrología visual: calibrar cámaras montadas en celdas fijas tras cambios de óptica o de enfoque, con un coste de 15 ms por imagen en A100.
- Preprocesado en pipelines de visión a gran escala: calibrar lotes masivos de imágenes antes de tareas de detección o segmentación, aprovechando el bajo coste por imagen.
- Investigación en calibración de cámaras: servir como baseline reproducible con pesos públicos y código Apache 2.0 para comparar métodos de calibración de una sola vista.

## Benchmarks y rendimiento

Resultados promediados sobre los diez benchmarks del paper (Stanford2D3D, TartanAir, MegaDepth, LaMAR, MegaDepth-radial, ScanNet++, Mono, Cathedral, InFlux e InFlux++), cada imagen ajustada con el modelo de cámara de su benchmark:

| Métrica | Valor |
|---|---|
| Error angular mediano | 1,14° |
| Error angular mAA@5° | 74,6 % |
| Error de vFoV mediano | 2,41° |
| Error de vFoV mAA@5° | 52,4 % |

Tiempos por imagen con batch 1 (red + ajuste de cámara):

| Dispositivo | Red | Ajuste | Total |
|---|---|---|---|
| NVIDIA A100, PyTorch fp16 | 13,4 ms | 1,7 ms (GPU) | 15,0 ms |
| Jetson Orin Nano 8 GB (15 W), TensorRT fp16 | 79,0 ms | 21,6 ms (GPU) | 100,6 ms |

No se han publicado resultados desglosados por benchmark individual en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 320 M parámetros en fp16 los pesos ocupan aproximadamente 0,64 GB, por lo que la inferencia cabe holgadamente en GPUs con 4 GB o más.
- GPU recomendadas: NVIDIA A100 para máximo rendimiento (15 ms por imagen); Jetson Orin Nano de 8 GB validada para despliegue embebido (100,6 ms por imagen).
- Cabe en GPUs de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en fp16 (no se documentan pruebas específicas en RTX 4090 ni similares).
- Opciones de despliegue: paquete `litecalib` (PyTorch), exportación a TensorRT para producción embebida. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 15,0 ms por imagen en A100 fp16 y 100,6 ms por imagen en Jetson Orin Nano 8 GB a 15 W, en ambos casos con batch 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Error angular mediano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anycalib-litecalib-data-vitl | 320 M | DINOv2 ViT-L/14 + campo denso de rayos + calibrador | 1,14° (media de 10 benchmarks) | Apache 2.0 | Pesos en Hugging Face, código en GitHub |
| AnyCalib | no disponible | Campo denso de rayos con calibrador | no disponible en la información proporcionada | no disponible | Código en GitHub |
| GeoCalib | no disponible | Calibración de una sola vista | no disponible en la información proporcionada | no disponible | Código en GitHub |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas más allá de las referencias al ecosistema AnyCalib y GeoCalib.

## Limitaciones y advertencias

- Es un modelo de visión, no de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- El error angular mediano de 1,14° es una media sobre diez benchmarks; el rendimiento puede degradarse en dominios alejados de los datos de entrenamiento (panoramas HDR y fotos de Wikimedia Commons).
- El ajuste de cámara está limitado a los modelos soportados (pinhole, Brown-Conrady con un término radial, EUCM); no cubre modelos de distorsión más complejos.
- Los pesos se entrenaron con datos con licencias mixtas (CC BY-SA, CC BY, dominio público, CC0); aunque los pesos se liberan bajo Apache 2.0, conviene revisar las atribuciones de CommonsPano y MegaScenes si se redistribuyen datos derivados.
- El motor TensorRT mencionado en las mediciones de Jetson no lo construye el paquete `litecalib`; hay que generarlo por separado.
- No se documentan sesgos demográficos ni geográficos específicos, pero la composición del dataset (panoramas HDR y fotos de Wikimedia Commons) puede introducir sesgos de dominio en escenas poco representadas.
- Riesgo de calibraciones erróneas en imágenes con poca textura, simetrías o campos de visión extremos; se recomienda validar con métricas de reproyección antes de usar la salida en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiteCalib/anycalib-litecalib-data-vitl
- Paper: https://huggingface.co/papers/2611.36291
- Código: https://github.com/kocurvik/litecalib
- Página del proyecto: https://kocurvik.github.io/litecalib
- AnyCalib (código): https://github.com/javrtg/AnyCalib
- Dataset CommonsPano: https://huggingface.co/datasets/LiteCalib/CommonsPano
- MegaScenes: https://megascenes.github.io
- GeoCalib y OpenPano: https://github.com/cvg/GeoCalib
- The Laval Photometric Indoor HDR Dataset: http://hdrdb.com/indoor-hdr-photometric/
