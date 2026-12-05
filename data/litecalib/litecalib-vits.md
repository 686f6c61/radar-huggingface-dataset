# LiteCalib/litecalib-vits

## Resumen

LiteCalib es un modelo de visión por computador para calibración de cámara de vista única (single-view camera calibration). Desarrollado por Viktor Kocur, Lukáš Bujňák, Lukáš Gajdošech, Torsten Sattler y Zuzana Kukelova, el modelo predice el campo de visión de una cámara a partir de una sola imagen y ajusta cualquier modelo de cámara radialmente simétrico a esa predicción. La variante `litecalib-vits` emplea un backbone DINOv2 ViT-S/14 y cuenta con 26.853.230 parámetros.

El modelo resuelve el problema de estimar los parámetros intrínsecos de una cámara (matriz K y coeficientes de distorsión) sin necesidad de patrones de calibración ni de múltiples vistas. Predice el campo de visión en una rejilla de 5 x 5 puntos de la imagen, a partir de la cual se ajusta el modelo de cámara solicitado. Es relevante por su velocidad: 6,3 ms por imagen en una A100 en fp16 (red más ajuste) y 12,3 ms en una Jetson Orin Nano de 8 GB con TensorRT fp16, lo que lo hace apto para despliegue en dispositivos de borde.

La contribución principal es un enfoque agnóstico al modelo de cámara, rápido y ligero, entrenado sobre panoramas renderizados y fotografías de Wikimedia Commons con reconstrucciones COLMAP. Se distribuye con licencia Apache 2.0 y un paquete de Python (`litecalib`) que encapsula la carga del modelo y el ajuste de la cámara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-S/14 como backbone) con cabeza de predicción de campo de visión |
| Parametros totales | 26.853.230 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (PyTorch y TensorRT); no se documentan otras |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos de DINOv2 ViT-S/14 y añade una cabeza que predice el campo de visión de la cámara en una rejilla de 5 x 5 puntos de la imagen. A partir de esas predicciones se ajusta, mediante un paso de optimización en CPU, cualquier modelo de cámara radialmente simétrico (pinhole, Brown-Conrady `radial:1`, EUCM, entre otros). El ajuste es independiente del backbone, lo que confiere al método su carácter agnóstico al modelo de cámara.

El entrenamiento se realizó durante 24 épocas con un schedule warmup-stable-decay, con 144.000 vistas por época: 72.000 provenientes de vistas de panoramas (OpenPano extendido por AnyCalib y CommonsPano) y 72.000 de MegaScenes. Las vistas de panorama son renderizados perspectiva y distorsionados de 640 x 640 generados con el muestreo de cámaras `OP_g` de AnyCalib, con punto principal centrado y píxeles cuadrados. Se empleó la resolución de AnyCalib (unos 102.400 píxeles, relación de aspecto entre 0,5 y 2) y sus aumentos fotométricos. Los conjuntos cubren cámaras pinhole, Brown-Conrady y EUCM, aproximadamente un tercio cada una en los panoramas.

## Capacidades

- Predicción del campo de visión de una cámara a partir de una única imagen.
- Ajuste de modelos de cámara radialmente simétricos: pinhole, Brown-Conrady (`radial:1`), EUCM y otros.
- Estimación de la matriz intrínseca K y de los coeficientes de distorsión.
- Funcionamiento agnóstico al modelo de cámara: la red predice un campo de visión genérico y el ajuste se realiza a posteriori.
- Inferencia rápida en GPU y en dispositivos de borde (Jetson Orin Nano).
- Exportación a TensorRT para despliegue optimizado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Calibración automática en pipelines de fotogrametría: dado un conjunto de imágenes sin metadatos EXIF fiables, el modelo estima los intrínsecos por imagen en milisegundos, lo que permite inicializar reconstrucciones COLMAP o SfM sin calibración manual.
- Robótica y vehículos autónomos en el borde: con 12,3 ms por imagen en una Jetson Orin Nano de 8 GB, el modelo puede recalibrar la cámara en marcha cuando se detectan derivas por vibración o cambios de óptica.
- Procesamiento de imágenes de internet a gran escala: para datasets de fotografías de Wikimedia Commons o similares, permite filtrar y agrupar imágenes por cámara estimada, útil en la construcción de datasets de visión.
- Realidad aumentada en móvil: la estimación de intrínsecos a partir de un solo fotograma permite inicializar el tracking de AR sin fase de calibración previa del usuario.
- Restauración y corrección de distorsión: el modelo ajusta el modelo de distorsión y permite eliminar el efecto barril o de cojín de imágenes de cámaras desconocidas antes de tareas de detección o segmentación.
- Control de calidad en captura de imágenes: detectar imágenes con intrínsecos anómalos (campos de visión imposibles o distorsiones incoherentes) en pipelines de ingestión de datos.
- Investigación en calibración: servir como baseline ligero y rápido para comparar métodos de calibración de vista única en los diez benchmarks del paper.

## Benchmarks y rendimiento

Resultados promediados sobre los diez benchmarks del paper (Stanford2D3D, TartanAir, MegaDepth, LaMAR, MegaDepth-radial, ScanNet++, Mono, Cathedral, InFlux e InFlux++), cada imagen ajustada con el modelo de cámara de su benchmark:

| Metrica | Valor |
|---|---|
| Error angular mediano | 1,75° |
| Error angular mAA@5° | 62,2 % |
| Error de vFoV mediano | 3,75° |
| Error de vFoV mAA@5° | 39,1 % |

El error angular es el de AnyCalib: el ángulo entre el rayo predicho y el real sobre los píxeles de la imagen; mAA@5° es el área bajo la curva de recall hasta 5°.

Tiempo de ejecución por imagen, batch 1 (red más ajuste de cámara):

| Dispositivo | Red | Ajuste | Total |
|---|---|---|---|
| NVIDIA A100, PyTorch fp16 | 6,0 ms | 0,4 ms (CPU) | 6,3 ms |
| Jetson Orin Nano 8 GB (15 W), TensorRT fp16 | 10,0 ms | 2,3 ms (CPU) | 12,3 ms |

El ajuste es la media sobre los modelos de cámara. El motor TensorRT de la Jetson no lo construye el paquete `litecalib`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 26,85 M de parámetros; en fp16 ocupa aproximadamente 54 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA A100 para máximo throughput (6,3 ms por imagen); Jetson Orin Nano 8 GB para despliegue en el borde (12,3 ms por imagen con TensorRT fp16).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (RTX 4090, RTX 3060, etc.); el cuello de botella es el ajuste en CPU, no la memoria.
- Opciones de despliegue: paquete `litecalib` (PyTorch), exportación a TensorRT para producción en el borde. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión).
- Latencia y throughput: 6,3 ms por imagen en A100 fp16 y 12,3 ms en Jetson Orin Nano 8 GB (15 W) con TensorRT fp16, incluyendo el ajuste de cámara en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Error angular mediano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiteCalib ViT-S/14 | 26,85 M | DINOv2 ViT-S/14 + ajuste de cámara | 1,75° | Apache 2.0 | Hugging Face, pip |
| AnyCalib | no disponible | Predicción de rayos por píxel | no disponible (referencia de la métrica) | no disponible | no disponible |
| GeoCalib | no disponible | Optimización geométrica con red | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de AnyCalib y GeoCalib en la información proporcionada; se citan únicamente como referencias metodológicas del paper.

## Limitaciones y advertencias

- Solo maneja modelos de cámara radialmente simétricos; no cubre distorsiones anisótropas ni modelos no radiales.
- La precisión depende del ajuste en CPU, que añade latencia y puede ser sensible a la inicialización en modelos de cámara complejos.
- El error de vFoV mediano (3,75°) y su mAA@5° (39,1 %) indican que la estimación del campo de visión vertical es menos precisa que la angular.
- Entrenado principalmente con panoramas renderizados y fotos de Wikimedia Commons; puede degradarse en dominios muy distintos (imágenes médicas, microscopía, cámaras de ojo de pez extremas).
- Riesgo de alucinación de intrínsecos plausibles pero incorrectos en imágenes con poca textura, simetrías o escenas sintéticas.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias por fuente (CC BY-SA en un 74 % de MegaScenes, CC BY, CC0 y dominio público); conviene revisar las obligaciones de atribución si se redistribuyen derivados.
- El paquete no construye el motor TensorRT de la Jetson; ese paso corre a cargo del usuario.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/LiteCalib/litecalib-vits
- Paper: https://huggingface.co/papers/2611.36291
- Código: https://github.com/kocurvik/litecalib
- Página del proyecto: https://kocurvik.github.io/litecalib
- Dataset CommonsPano: https://huggingface.co/datasets/LiteCalib/CommonsPano
- MegaScenes: https://megascenes.github.io
- OpenPano (GeoCalib): https://github.com/cvg/GeoCalib?tab=readme-ov-file#openpano-dataset
- OpenPano extendido (AnyCalib): https://github.com/javrtg/AnyCalib?tab=readme-ov-file#extended-openpano-dataset
- The Laval Photometric Indoor HDR Dataset: http://hdrdb.com/indoor-hdr-photometric/
