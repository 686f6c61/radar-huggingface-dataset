# LiteCalib/litecalib-vitb

## Resumen

LiteCalib es un modelo de visión por computador especializado en calibración de cámara de vista única (single-view camera calibration). Lo desarrollan Viktor Kocur, Lukáš Bujňák, Lukáš Gajdošech, Torsten Sattler y Zuzana Kukelova, y se publica junto al artículo "LiteCalib: Fast, Model-Agnostic Single-View Camera Calibration". El modelo predice el campo de visión de la cámara en una rejilla de 5 x 5 puntos de la imagen, a partir de la cual se ajusta cualquier modelo de cámara radialmente simétrico. No es un modelo de lenguaje: es un estimador geométrico que devuelve parámetros intrínsecos y de distorsión.

La pieza `litecalib-vitb` usa un backbone DINOv2 ViT-B/14 con 105.610.862 parámetros (unos 106 M) y un peso de repositorio de 0,4 GB en formato safetensors. Su propuesta de valor es ser "model-agnostic": en lugar de predecir directamente los parámetros de un modelo de cámara concreto, produce una representación intermedia (el FoV en la rejilla) que permite ajustar después pinhole, Brown-Conrady, EUCM u otros modelos radialmente simétricos sin reentrenar.

Es relevante por su perfil de latencia: 6,6 ms por imagen en una A100 en fp16 (red más ajuste) y 27,1 ms en una Jetson Orin Nano de 8 GB a 15 W con TensorRT, lo que lo hace apto para robótica, drones y despliegue en el borde. La licencia es Apache 2.0 y el paquete se instala con `pip install litecalib`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv2 ViT-B/14 como backbone) con cabeza de prediccion de FoV sobre rejilla 5 x 5 |
| Parametros totales | 105.610.862 (aproximadamente 106 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de aproximadamente 102.400 pixeles, relacion de aspecto 0,5 a 2) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (se menciona fp16 en PyTorch y TensorRT) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos de DINOv2 ViT-B/14 y se entrena durante 24 épocas con un schedule warmup-stable-decay. Cada época consta de 144.000 vistas: 72.000 procedentes de vistas de panoramas y 72.000 de MegaScenes. La salida es el campo de visión de la cámara en una rejilla de 5 x 5 puntos de la imagen; sobre esa predicción se ajusta a posteriori cualquier modelo de cámara radialmente simétrico (pinhole, Brown-Conrady con `radial:1`, EUCM, etc.). Este diseño desacopla la red del modelo de cámara y es la base de su carácter "model-agnostic".

Los datos de entrenamiento combinan tres fuentes. OpenPano (versión extendida de AnyCalib) aporta 3.651 panoramas de entrenamiento y 202 de validación, con 51.719 y 2.872 vistas respectivamente, y cámaras pinhole, Brown-Conrady y EUCM en proporciones de aproximadamente un tercio cada una. CommonsPano (`by` y `by-sa`) aporta 9.336 panoramas de entrenamiento y 555 de validación, con 148.626 y 8.851 vistas. MegaScenes aporta 14.382 escenas de entrenamiento y 160 de validación, con 1.211.520 y 10.779 vistas, y cámaras `radial:1` derivadas de `SIMPLE_RADIAL` de COLMAP. Las vistas de panorama son imágenes perspectivas y distorsionadas de 640 x 640 renderizadas con el muestreo de cámara de AnyCalib (receta `OP_g`), con punto principal centrado y píxeles cuadrados. Se aplican las mismas resoluciones (aproximadamente 102.400 píxeles) y aumentaciones fotométricas que AnyCalib.

## Capacidades

- Predicción de calibración de cámara de vista única a partir de una sola imagen.
- Estimación del campo de visión en una rejilla de 5 x 5 puntos de la imagen.
- Ajuste a modelos de cámara radialmente simétricos arbitrarios (pinhole, Brown-Conrady `radial:1`, EUCM y otros).
- Salida de matriz intrínseca `K` y parámetros de distorsión mediante la API `calibrate`.
- Independencia del modelo de cámara: la misma red sirve para distintos modelos sin reentrenar.
- Ejecución en tiempo casi real: 6,6 ms por imagen en A100 fp16 y 27,1 ms en Jetson Orin Nano 8 GB a 15 W con TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Robótica móvil y drones: calibración en línea de la cámara a bordo con latencias de decenas de milisegundos en hardware embebido (Jetson Orin Nano), útil para recalibrar tras vibraciones o cambios de óptica.
- Reconstrucción 3D y fotogrametría: obtener intrínsecos y distorsión iniciales para pipelines de Structure-from-Motion o SLAM cuando no se dispone de datos EXIF fiables, gracias al ajuste a modelos tipo COLMAP (`radial:1`).
- Procesamiento de imágenes de terceros: calibrar fotos de Wikimedia Commons o de archivos históricos sin metadatos, escenario directamente cubierto por el entrenamiento con MegaScenes.
- Realidad aumentada y visión por computador en el borde: estimar el FoV en dispositivos de consumo para superponer contenido virtual con la geometría correcta de la cámara.
- Control de calidad en pipelines de captura: detectar imágenes con distorsión o FoV anómalos comparando la calibración predicha con la esperada por el modelo de cámara del dispositivo.
- Preprocesado para modelos dependientes de intrínsecos: alimentar etapas posteriores (rectificación, estimación de profundidad monocular, detección) que requieren parámetros de cámara normalizados.
- Investigación en calibración: banco de comparación frente a GeoCalib o AnyCalib usando los diez benchmarks del artículo (Stanford2D3D, TartanAir, MegaDepth, LaMAR, MegaDepth-radial, ScanNet++, Mono, Cathedral, InFlux e InFlux++).

## Benchmarks y rendimiento

Resultados promediados sobre los diez benchmarks del artículo, con cada imagen ajustada a su modelo de cámara de referencia:

| Metrica | Valor |
|---|---|
| Error angular mediano | 1,50° |
| Error angular mAA@5° | 66,6 % |
| Error mediano de vFoV | 3,20° |
| Error de vFoV mAA@5° | 43,7 % |

El error angular es el de AnyCalib: el ángulo entre el rayo predicho y el real sobre los píxeles de la imagen; mAA@5° es el área bajo la curva de recall hasta 5°.

Tiempo de ejecución por imagen, batch 1 (red más ajuste de cámara):

| Dispositivo | Red | Ajuste | Total |
|---|---|---|---|
| NVIDIA A100, PyTorch fp16 | 6,3 ms | 0,3 ms (CPU) | 6,6 ms |
| Jetson Orin Nano 8 GB (15 W), TensorRT fp16 | 22,9 ms | 4,2 ms (CPU) | 27,1 ms |

El ajuste es la media sobre los modelos de cámara; el motor TensorRT del Jetson se construye a partir del modelo exportado y no lo genera el paquete.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 106 M parámetros en fp16 el peso ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA A100 para máxima velocidad (6,6 ms por imagen); Jetson Orin Nano 8 GB a 15 W validada con TensorRT fp16 (27,1 ms).
- GPU de consumo: sí cabe en cualquier GPU con al menos unos pocos GB de VRAM; no se han publicado cifras para RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: PyTorch (fp16) y TensorRT (fp16); el paquete `litecalib` gestiona la carga con `litecalib.load("litecalib_vitb")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia: 6,6 ms por imagen en A100 y 27,1 ms en Jetson Orin Nano, ambos en batch 1. No se publica throughput para batches mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiteCalib (litecalib-vitb) | 105,6 M | Prediccion de FoV en rejilla 5 x 5, ajuste a cualquier modelo radialmente simetrico | Apache 2.0 | Hugging Face y paquete pip |
| AnyCalib | no disponible | Calibracion de vista unica; referencia de metrica (error angular) en el articulo | no disponible | no disponible |
| GeoCalib | no disponible | Calibracion geometrica; origen del dataset OpenPano | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni rendimiento detallados de AnyCalib y GeoCalib en la informacion proporcionada; solo se citan como referencias metodologicas y de datos.

## Limitaciones y advertencias

- Modelo de vision: no procesa texto, no soporta tool calling, agentes ni razonamiento multi-paso; no debe evaluarse como un LLM.
- Solo cubre modelos de cámara radialmente simétricos; no modela distorsiones no radiales ni cámaras con descentrado del punto principal fuera de lo previsto por el ajuste.
- El error angular mediano de 1,50° y el error de vFoV de 3,20° implican que la calibración no es exacta; en aplicaciones de alta precisión puede requerir refinamiento posterior.
- El ajuste asume punto principal centrado y píxeles cuadrados en el entrenamiento; imágenes con punto principal muy descentrado pueden degradar la precisión.
- Riesgo de generalización limitado a dominios similares a los datos de entrenamiento (panoramas HDR, fotos de Wikimedia Commons, escenas de MegaScenes); no se han publicado evaluaciones en dominios muy distintos.
- Sesgos de los datos: CommonsPano y MegaScenes provienen de Wikimedia Commons, con predominio de CC BY-SA (74 % en MegaScenes) y posible sesgo geográfico y de contenido.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento tienen licencias por fuente (CC BY-SA, CC BY, dominio público); conviene revisar las obligaciones de atribución si se redistribuyen derivados.
- El paquete no construye el motor TensorRT del Jetson; es necesario generarlo por separado.
- No se han publicado resultados de benchmarks de terceros independientes en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiteCalib/litecalib-vitb
- Articulo: https://huggingface.co/papers/2611.36291
- Codigo: https://github.com/kocurvik/litecalib
- Pagina del proyecto: https://kocurvik.github.io/litecalib
- Dataset CommonsPano: https://huggingface.co/datasets/LiteCalib/CommonsPano
- MegaScenes: https://megascenes.github.io
- OpenPano (GeoCalib): https://github.com/cvg/GeoCalib?tab=readme-ov-file#openpano-dataset
- OpenPano extendido (AnyCalib): https://github.com/javrtg/AnyCalib?tab=readme-ov-file#extended-openpano-dataset
- The Laval Photometric Indoor HDR Dataset: http://hdrdb.com/indoor-hdr-photometric/
