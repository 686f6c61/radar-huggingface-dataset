# LiteCalib/litecalib-vitl

## Resumen

LiteCalib-vitl es un modelo de visión por computador especializado en calibración de cámara de vista única (single-view camera calibration). Lo desarrollan Viktor Kocur, Lukáš Bujňák, Lukáš Gajdošech, Torsten Sattler y Zuzana Kukelova, y se publica junto al artículo "LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration". El modelo predice el campo de visión de la cámara en una rejilla de 5 x 5 puntos de la imagen, a partir de la cual se ajusta cualquier modelo de cámara con simetría radial (pinhole, Brown-Conrady, EUCM, etc.).

La relevancia del modelo está en su enfoque agnóstico al modelo de cámara: en lugar de predecir directamente los parámetros intrínsecos de un modelo concreto, estima rayos por píxel y delega el ajuste a un solver geométrico. Esto permite usar el mismo modelo entrenado con múltiples modelos de cámara sin reentrenar. Se construye sobre un backbone DINOv2 ViT-L/14 con 338 M de parámetros totales y un peso de repositorio de 1,4 GB en safetensors.

El modelo prioriza velocidad de inferencia: 10,5 ms por imagen en una NVIDIA A100 en fp16 (red + ajuste) y 79,3 ms en una Jetson Orin Nano de 8 GB con TensorRT fp16, lo que lo hace apto para despliegue en dispositivos de borde. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L/14 (transformer de visión) con cabeza de predicción de rayos y ajuste geométrico posterior |
| Parámetros totales | 338.131.054 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de unos 102.400 píxeles) |
| Tipos de cuantización | fp16 (PyTorch), TensorRT fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo usa un backbone DINOv2 ViT-L/14 preentrenado, sobre el que se añade una cabeza que predice el campo de visión de la cámara en una rejilla de 5 x 5 puntos de la imagen. A partir de esas predicciones se ajusta, mediante un solver geométrico, cualquier modelo de cámara con simetría radial. La entrada se procesa a una resolución de aproximadamente 102.400 píxeles con relaciones de aspecto entre 0,5 y 2, siguiendo la receta de AnyCalib.

El entrenamiento parte de los pesos de DINOv2 y se extiende durante 24 épocas con un schedule warmup-stable-decay, con 144.000 vistas por época (72.000 de vistas panorámicas y 72.000 de MegaScenes). Las vistas panorámicas se renderizan a 640 x 640 desde panoramas de OpenPano (versión extendida de AnyCalib) y CommonsPano, con tres modelos de cámara (pinhole, Brown-Conrady `radial:1` y EUCM, aproximadamente un tercio cada uno). MegaScenes aporta fotos de Wikimedia Commons con reconstrucciones COLMAP y cámara `radial:1` derivada de `SIMPLE_RADIAL`. Se aplican las aumentaciones fotométricas de AnyCalib. No se documenta RLHF ni DPO (no aplica a un modelo de visión).

## Capacidades

- Predicción de calibración de cámara de vista única: campo de visión y parámetros de distorsión radial a partir de una sola imagen.
- Soporte de múltiples modelos de cámara: pinhole, Brown-Conrady (`radial:1`) y EUCM, entre otros con simetría radial.
- Estimación de rayos por píxel mediante una rejilla de 5 x 5 puntos del campo de visión.
- Ajuste geométrico posterior con solver, independiente del modelo de cámara elegido.
- Inferencia rápida: 10,5 ms por imagen en A100 (fp16) y 79,3 ms en Jetson Orin Nano (TensorRT fp16).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la calibración de cámara.

## Casos de uso

- Calibración automática en pipelines de fotogrametría: el modelo estima los intrínsecos de cada imagen antes de pasarla a un pipeline de reconstrucción 3D (por ejemplo, COLMAP), reduciendo la necesidad de calibración manual o de patrones.
- Robótica y vehículos autónomos en dispositivos de borde: con 79,3 ms por imagen en una Jetson Orin Nano de 8 GB, puede ejecutarse a bordo para recalibrar cámaras en tiempo de ejecución.
- Realidad aumentada: estimar el campo de visión de la cámara del dispositivo para alinear contenido virtual con la escena real sin conocer los intrínsecos de antemano.
- Procesamiento de imágenes de fuentes heterogéneas: al ser agnóstico al modelo de cámara, permite calibrar lotes de fotos de orígenes distintos (Wikimedia, datasets públicos) con un único modelo.
- Corrección de distorsión en postproducción: obtener los parámetros de distorsión radial para aplicar undistortion a imágenes o vídeos.
- Investigación en visión por computador: servir de baseline reproducible para comparar métodos de calibración de vista única sobre los diez benchmarks del artículo (Stanford2D3D, TartanAir, MegaDepth, LaMAR, etc.).
- Despliegue en producción con requisitos de latencia estrictos: 10,5 ms por imagen en A100 permite procesar vídeo o lotes grandes con un coste computacional bajo.

## Benchmarks y rendimiento

Resultados promediados sobre los diez benchmarks del artículo (Stanford2D3D, TartanAir, MegaDepth, LaMAR, MegaDepth-radial, ScanNet++, Mono, Cathedral, InFlux e InFlux++), cada imagen ajustada con el modelo de cámara de su benchmark:

| Métrica | Valor |
|---|---|
| Error angular mediano | 1,15° |
| Error angular mAA@5° | 74,0 % |
| Error de vFoV mediano | 2,40° |
| Error de vFoV mAA@5° | 52,3 % |

Tiempo de ejecución por imagen, batch 1 (red + ajuste):

| Dispositivo | Red | Ajuste | Total |
|---|---|---|---|
| NVIDIA A100, PyTorch fp16 | 10,1 ms | 0,3 ms (CPU) | 10,5 ms |
| Jetson Orin Nano 8 GB (15 W), TensorRT fp16 | 69,8 ms | 9,5 ms (CPU) | 79,3 ms |

El error angular se define como el ángulo entre el rayo predicho y el real sobre los píxeles de la imagen; mAA@5° es el área bajo la curva de recall hasta 5°. No se proporcionan comparativas numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 338 M de parámetros en fp16 los pesos ocupan aproximadamente 0,7 GB, más activaciones y memoria del solver.
- GPU recomendadas: NVIDIA A100 (referencia de 10,5 ms por imagen en fp16); Jetson Orin Nano 8 GB para borde (79,3 ms con TensorRT fp16).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, etc.), aunque no se documentan cifras oficiales para estas tarjetas.
- Opciones de despliegue: PyTorch (fp16), TensorRT (fp16, exportado a engine); el paquete `litecalib` se instala con `pip install litecalib`.
- Latencia y throughput: 10,5 ms por imagen en A100 y 79,3 ms en Jetson Orin Nano 8 GB (15 W), en batch 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiteCalib-vitl | 338 M | imagen ~102.400 px | 1,15° error angular mediano; 10,5 ms en A100 | Apache 2.0 | Hugging Face, pip |
| AnyCalib | no disponible | no disponible | referencia metodológica (error angular de LiteCalib se define sobre la suya) | no disponible | no disponible |
| GeoCalib | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numéricos de benchmarks de AnyCalib ni GeoCalib en la información proporcionada para una comparación cuantitativa directa. Ambos se citan en la model card como trabajos relacionados (GeoCalib introduce OpenPano; AnyCalib extiende OpenPano y define la métrica de error angular).

## Limitaciones y advertencias

- Modelo específico de calibración de cámara: no genera texto, código ni realiza tareas de lenguaje; no debe evaluarse como un LLM.
- Solo soporta modelos de cámara con simetría radial (pinhole, Brown-Conrady, EUCM); no cubre modelos no radiales.
- El ajuste de cámara es un paso separado (solver geométrico) y su precisión depende de la calidad de las predicciones de rayos.
- Los datos de entrenamiento provienen de panoramas y fotos de Wikimedia Commons, con posible sesgo hacia escenas interiores y exteriores representadas en esos conjuntos; el rendimiento en dominios muy distintos no está documentado.
- Riesgo de error en imágenes con poca textura, distorsiones extremas o campos de visión muy amplios no evaluados en los benchmarks del artículo.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias por fuente (CC BY, CC BY-SA, dominio público); el autor agradece explícitamente a los autores del dataset Laval por permitir liberar los pesos bajo Apache 2.0.
- No se documentan cuantizaciones más allá de fp16 ni requisitos de VRAM oficiales para GPU de consumo.
- El engine TensorRT para Jetson no lo construye el paquete `litecalib`; hay que generarlo aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiteCalib/litecalib-vitl
- Paper: https://huggingface.co/papers/2611.36291
- Código: https://github.com/kocurvik/litecalib
- Página del proyecto: https://kocurvik.github.io/litecalib
- Dataset CommonsPano: https://huggingface.co/datasets/LiteCalib/CommonsPano
- MegaScenes: https://megascenes.github.io
- GeoCalib (OpenPano): https://github.com/cvg/GeoCalib
- AnyCalib (OpenPano extendido): https://github.com/javrtg/AnyCalib
- The Laval Photometric Indoor HDR Dataset: http://hdrdb.com/indoor-hdr-photometric/
