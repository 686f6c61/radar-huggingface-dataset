# anan19990108/yolov8s-1024-int8-tflite

## Resumen

YOLOv8s 1024 INT8 TFLite es una exportación del detector de objetos YOLOv8s de Ultralytics, preparada por Andrew Chiao y publicada bajo el identificador `anan19990108/yolov8s-1024-int8-tflite`. El modelo parte de los pesos `yolov8s.pt` v8.3.0 de Ultralytics y se ha convertido a TensorFlow Lite con cuantización entera completa (INT8) tanto en entrada como en salida, con una resolución de entrada de 1024×1024 píxeles. El resultado es un fichero de 11,10 MiB pensado para inferencia en CPU y en aceleradores móviles, no para entrenamiento ni para ajuste fino.

La relevancia de esta ficha no está en la arquitectura (que es la conocida YOLOv8 en su variante small), sino en el artefacto de despliegue: un `.tflite` cuantizado a INT8 con métricas de validación publicadas sobre COCO val2017 y una medición de latencia real en Android 13 con el delegado QNN HTP. Eso lo convierte en un punto de partida útil para quien necesite detección de objetos en dispositivos con recursos limitados y quiera una referencia de precisión frente al baseline FP16.

El modelo resuelve el problema de llevar un detector COCO de 80 clases a producción en entornos sin GPU dedicada, aceptando una pérdida de precisión medible (AP50–95 de 37,07 % frente a 41,12 % del FP16). No es un modelo de lenguaje ni un modelo multimodal: es exclusivamente un detector de objetos con pipeline `object-detection`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (CNN, detector de una etapa, anchor-free) exportado a TensorFlow Lite |
| Parametros totales | no disponible (el checkpoint base `yolov8s.pt` v8.3.0 ocupa 22.588.772 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija `[1,1024,1024,3]` INT8 NHWC) |
| Tipos de cuantizacion | INT8 full-integer post-training quantization (entrada y salida INT8); baseline de comparación en FP16 |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TensorFlow Lite (`.tflite`), 11,10 MiB |

Especificaciones adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Entrada | `[1,1024,1024,3]` INT8, NHWC, letterbox RGB con padding 114, normalización a `[0,1]` y cuantización con scale/zero point del tensor |
| Salida | `[1,84,21504]` INT8; canales 0–3 `xywh` normalizado relativo a la entrada, canales 4–83 puntuaciones de las 80 clases COCO |
| Post-proceso en host | restauración de coordenadas, clipping, filtrado por confianza y NMS class-aware a IoU 0,70; umbral de confianza por defecto 0,25 |
| Dataset de referencia | `detection-datasets/coco` (COCO val2017, 5.000 imágenes para evaluación) |
| Calibración | 128 imágenes procedentes del split de evaluación |
| Descargas / likes | 146 descargas, 1 like |
| Tamaño del repo | 0,0 GB (según Hugging Face) |
| Creado / actualizado | 2026-09-03 / 2026-11-26 |

## Arquitectura y entrenamiento

La arquitectura es la de YOLOv8s de Ultralytics: una red convolucional de una etapa, sin anchors, con cabeza de detección que predice directamente distribuciones de cajas y puntuaciones de clase. Esta exportación no introduce cambios arquitectónicos; lo que cambia es el grafo resultante tras la conversión a TensorFlow Lite con cuantización entera completa de post-entrenamiento. Según la model card, el export coincide con 56 tensores de peso convolucionales de `yolov8s.pt` v8.3.0 dentro de la tolerancia de cuantización, y el fichero también coincide con el tamaño de checkpoint de 22.588.772 bytes del inventario de exportación original. Se señala además que el asset `yolov8s.pt` v8.1.0 coincide en las mismas muestras de tensores pero con un tamaño de fichero distinto, y que el hash original del checkpoint no quedó registrado.

No hay información sobre el entrenamiento original del modelo base más allá de que se trata de los pesos oficiales de Ultralytics y de que el dataset de referencia es COCO. No se documentan número de tokens (no aplica), composición del dataset de preentrenamiento, ni etapas de RLHF/DPO (no aplica a un detector). La innovación técnica relevante es la propia cuantización INT8: entrada y salida en INT8, calibración con 128 imágenes del split de evaluación, y un proceso de post-proceso desplazado al host (restauración de coordenadas, clipping, filtrado y NMS) para mantener el grafo TFLite lo más simple posible.

## Capacidades

- Detección de objetos en imágenes con 80 clases COCO, con cajas en formato `xyxy` en píxeles de la imagen original ya orientada por EXIF.
- Inferencia en CPU mediante el ejemplo `examples/infer.py` (probado con Python 3.11), que devuelve JSON con IDs de clase basados en cero, etiquetas, puntuaciones y cajas.
- Inferencia acelerada en dispositivos móviles Android mediante el delegado QNN HTP de TensorFlow Lite.
- Entrada de alta resolución (1024×1024), adecuada para objetos pequeños en escenas con mucho detalle.
- Salida con umbral de confianza configurable (0,25 por defecto) y NMS class-aware a IoU 0,70.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, visión generativa, audio ni modo thinking: es exclusivamente un detector.
- Capacidades multilingües: no aplica.

## Casos de uso

- Detección de objetos en dispositivos Android: el modelo se ejecuta con el delegado QNN HTP y un invoke medio de 6,285 ms por imagen (p95 6,440 ms) en Android 13, lo que permite procesamiento en tiempo real de flujos de cámara sin depender de la nube.
- Aplicaciones móviles de inventario o conteo: al detectar las 80 clases COCO con entrada de 1024×1024, sirve para contar y localizar productos, vehículos o personas en capturas de móvil, con el post-proceso ejecutado en el host.
- Sistemas de vigilancia y análisis de vídeo en edge: al ser un `.tflite` de 11,10 MiB, cabe en dispositivos con poca memoria y permite desplegar detección continua en Raspberry Pi, cámaras IP con SoC ARM o gateways industriales.
- Preprocesado de pipelines de visión en CPU: el ejemplo en Python devuelve JSON con cajas y etiquetas, lo que facilita encadenarlo con etapas posteriores de OCR, seguimiento o clasificación en servidores sin GPU.
- Prototipado rápido de aplicaciones de detección: la disponibilidad del `.tflite`, del script de inferencia y de los requisitos en el repositorio permite validar una idea en minutos con `python examples/infer.py image.jpg --model yolov8s_1024_int8.tflite`.
- Automatización de análisis de imágenes en entornos con requisitos de licencia copyleft: al estar bajo AGPL-3.0, encaja en proyectos que ya aceptan esa licencia y necesitan un detector COCO con métricas de validación publicadas.
- Evaluación comparativa de cuantización: sirve como referencia para medir la pérdida de precisión de INT8 frente a FP16 en un detector YOLOv8s concreto, con informe de evaluación en `evaluation/results.json`.

## Benchmarks y rendimiento

Datos publicados en la model card para COCO val2017 (5.000 imágenes):

| Modelo | AP50 | AP50–95 |
|---|---:|---:|
| YOLOv8s 1024 INT8 (este modelo) | 57,18 % | 37,07 % |
| YOLOv8s 1024 FP16 (baseline) | 59,30 % | 41,12 % |

Latencia publicada:

| Entorno | Medición |
|---|---|
| Android 13, delegado QNN HTP, INT8 | 6,285 ms por imagen de media; p95 6,440 ms |

La medición de latencia excluye decodificación de la imagen de origen, preprocesado y post-proceso en el host. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el artefacto está pensado para CPU y aceleradores móviles. El fichero pesa 11,10 MiB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se documentan; el modelo es un `.tflite` INT8 orientado a CPU y a delegados móviles. Para GPU habría que recurrir a otros formatos de exportación (por ejemplo, TensorRT u ONNX Runtime) no incluidos en este repositorio.
- Consumer GPU: no es el objetivo del artefacto; no se proporcionan datos de VRAM ni de compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: TensorFlow Lite (intérprete estándar en CPU) y TensorFlow Lite con delegado QNN HTP en Android. El repositorio incluye `examples/infer.py` y `requirements.txt` para inferencia en CPU con Python 3.11. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 6,285 ms por imagen de media y p95 de 6,440 ms en Android 13 con QNN HTP, excluyendo decodificación, preprocesado y post-proceso. No se publican cifras de throughput en CPU de escritorio ni en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP50–95 (COCO val2017) | Licencia | Formato |
|---|---|---|---|---|---|
| YOLOv8s 1024 INT8 (este modelo) | no disponible (checkpoint de 22.588.772 bytes) | 1024×1024 | 37,07 % | AGPL-3.0 | TFLite INT8 |
| YOLOv8s 1024 FP16 (baseline del autor) | no disponible | 1024×1024 | 41,12 % | AGPL-3.0 | FP16 |
| YOLOv8s original (Ultralytics) | no disponible en la información proporcionada | variable | no disponible en la información proporcionada | AGPL-3.0 | PyTorch (`.pt`) |

No se dispone en la información proporcionada de datos de otros detectores comparables (por ejemplo, YOLOv9, YOLOv10, RT-DETR o SSD MobileNet) que permitan una comparación rigurosa de parámetros, contexto y rendimiento. Cualquier cifra adicional sería inventada, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; no reconoce categorías fuera de ese conjunto sin reentrenamiento.
- Pérdida de precisión medible por la cuantización INT8: AP50–95 cae de 41,12 % (FP16) a 37,07 %, y AP50 de 59,30 % a 57,18 %.
- El post-proceso (restauración de coordenadas, clipping, filtrado por confianza y NMS) se ejecuta en el host, no dentro del grafo TFLite; un despliegue que omita ese paso obtendrá salidas no utilizables.
- La calibración se hizo con 128 imágenes del split de evaluación, lo que puede introducir un sesgo optimista en las métricas publicadas y no garantiza el mismo comportamiento en dominios distintos de COCO.
- El hash original del checkpoint no quedó registrado; la model card indica que la correspondencia con `yolov8s.pt` v8.3.0 se verificó por muestreo de 56 tensores convolucionales, no por hash completo.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; conviene revisar el impacto antes de integrarlo en productos propietarios o servicios SaaS.
- No hay información sobre sesgos demográficos o de otro tipo; al entrenarse sobre COCO, hereda los sesgos de ese dataset en cuanto a representación de personas, objetos y contextos.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural; cualquier expectativa de ese tipo es un error de uso.
- El repositorio figura con tamaño de 0,0 GB en Hugging Face, lo que puede indicar que los ficheros grandes no están contabilizados o que el artefacto se sirve por enlace directo; conviene verificar la descarga y el checksum `SHA256SUMS` antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite
- Descarga directa del `.tflite`: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/resolve/main/yolov8s_1024_int8.tflite
- Checksums SHA-256: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/blob/main/SHA256SUMS
- Informe de evaluación: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/blob/main/evaluation/results.json
- Script de inferencia de ejemplo: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/blob/main/examples/infer.py
- Requisitos: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/blob/main/requirements.txt
- Pesos base `yolov8s.pt` v8.3.0: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8s.pt
- Pesos base `yolov8s.pt` v8.1.0: https://github.com/ultralytics/assets/releases/download/v8.1.0/yolov8s.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
