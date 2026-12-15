# anan19990108/yolov8s-1024-int8-tflite

## Resumen

YOLOv8s 1024 INT8 TFLite es una exportación cuantizada del detector de objetos YOLOv8s de Ultralytics, publicada por el usuario anan19990108 en Hugging Face. El modelo está exportado en formato TensorFlow Lite con cuantización completa de enteros (INT8) tanto en la entrada como en la salida, a una resolución de 1024×1024 píxeles, y se distribuye como un único archivo `.tflite` de 11,10 MiB.

El modelo resuelve la tarea de detección de objetos sobre las 80 clases del dataset COCO, y su interés principal radica en el despliegue en dispositivos con recursos limitados: al estar en TFLite con INT8, está pensado para inferencia en móviles, SoCs con aceleradores NPU (como el QNN HTP de Qualcomm en Android) o entornos embebidos donde no es viable ejecutar el checkpoint original de PyTorch.

La licencia es AGPL-3.0, heredada de Ultralytics, lo que condiciona su uso comercial. El modelo se basa en el checkpoint `yolov8s.pt` v8.3.0 de Ultralytics, con 56 tensores de pesos convolucionales coincidentes dentro de la tolerancia de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (red convolucional de detección de objetos, single-stage) |
| Parametros totales | no disponible (el checkpoint de origen `yolov8s.pt` ronda los 11,2 M, pero no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (post-training quantization de enteros completos, entrada y salida INT8) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase son en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TFLite (`.tflite`, 11,10 MiB) |

## Arquitectura y entrenamiento

Se trata de una red YOLOv8s (variante "small" de la familia YOLOv8 de Ultralytics), una arquitectura de detección de objetos de una sola etapa basada en convoluciones, con cabeza de predicción tipo anchor-free. El modelo se exporta a TensorFlow Lite con cuantización completa de enteros (INT8) mediante cuantización post-entrenamiento, calibrada con 128 imágenes procedentes del split de evaluación.

La interfaz del modelo es: entrada `[1, 1024, 1024, 3]` en formato INT8 NHWC, con letterbox RGB, padding de valor 114, normalización a `[0,1]` y cuantización con la escala y el punto cero del tensor; salida `[1, 84, 21504]` en INT8, donde los canales 0–3 son el centro normalizado `xywh` relativo a la entrada y los canales 4–83 son las puntuaciones de las 80 clases COCO. La restauración de coordenadas, el recorte, el filtrado por confianza y el NMS se realizan en el host. La exportación coincide con 56 tensores de pesos convolucionales de `yolov8s.pt` v8.3.0 dentro de la tolerancia de cuantización, y el archivo coincide con el tamaño de checkpoint de 22.588.772 bytes del inventario de exportación original. No se documenta el proceso de entrenamiento original más allá de la procedencia del checkpoint Ultralytics y del dataset COCO.

## Capacidades

- Detección de objetos en imágenes sobre las 80 clases del dataset COCO.
- Salida con cajas en formato `xyxy` en píxeles de la imagen original orientada según EXIF, además de IDs de clase, etiquetas y puntuaciones (según el script de ejemplo `examples/infer.py`).
- Umbral de confianza por defecto de 0,25 y NMS por clase con IoU 0,70 en el script de ejemplo.
- Inferencia en dispositivos móviles y embebidos mediante TFLite, con soporte de delegados de aceleración (por ejemplo, QNN HTP en Android).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es exclusivamente un detector de objetos.

## Casos de uso

- Detección de objetos en aplicaciones móviles Android: el modelo en TFLite INT8 se integra con el delegado QNN HTP; en el dispositivo de prueba (Android 13) la invocación promedió 6,285 ms por imagen (p95 6,440 ms), lo que permite procesamiento en tiempo real de vídeo en el dispositivo.
- Sistemas de videovigilancia en el borde: al ser un archivo de 11,10 MiB con entrada 1024×1024, puede desplegarse en cámaras IP o gateways embebidos para detectar personas y vehículos sin enviar vídeo a la nube.
- Automatización industrial y control de calidad: detección de piezas o defectos en cadenas de producción usando las clases COCO como base o como punto de partida para fine-tuning posterior.
- Análisis de imágenes en aplicaciones de escritorio o servidor con CPU: el ejemplo incluido está pensado para inferencia de una sola imagen en CPU, útil para procesamiento por lotes de archivos.
- Aplicaciones de accesibilidad: descripción de escenas mediante la localización de objetos (personas, sillas, vehículos, semáforos) en la imagen capturada por la cámara del dispositivo.
- Prototipado de pipelines de visión en entornos sin GPU: el formato TFLite y el script de ejemplo con salida JSON facilitan la integración rápida en aplicaciones Python existentes.
- Monitorización de aforo y conteo de objetos: combinando la detección con lógica de conteo en el host, aprovechando la resolución de 1024×1024 para objetos pequeños o lejanos.

## Benchmarks y rendimiento

| COCO val2017 (5.000 imágenes) | AP50 | AP50–95 |
|---|---:|---:|
| INT8 (este modelo) | 57,18% | 37,07% |
| Baseline FP16 | 59,30% | 41,12% |

Rendimiento medido en Android 13 con el delegado QNN HTP: la invocación del modelo INT8 promedió 6,285 ms por imagen (p95 6,440 ms). La medición excluye la decodificación de la imagen de origen, el preprocesado y el postprocesado en el host. La calibración se realizó con 128 imágenes del split de evaluación. El informe de evaluación (`evaluation/results.json`) recoge los ajustes, versiones de runtime y métricas del archivo exacto del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo está orientado a CPU, móvil y NPU; el archivo pesa 11,10 MiB en INT8).
- GPU recomendadas: no se especifican; el modelo está exportado para TFLite y su uso previsto es en dispositivos móviles/embebidos y CPU.
- Cabe en GPU de consumo: sí, por tamaño (11,10 MiB), aunque el formato TFLite no es el habitual para GPUs de escritorio; requeriría el runtime de TensorFlow Lite con delegado GPU o conversión a otro formato.
- Opciones de despliegue: TensorFlow Lite (runtime principal), delegado QNN HTP en Android, inferencia en CPU con el ejemplo `examples/infer.py` (Python 3.11 probado).
- Latencia y throughput estimados: 6,285 ms por imagen de media (p95 6,440 ms) en Android 13 con QNN HTP, sin contar decodificación, preprocesado ni postprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8s 1024 INT8 TFLite (este) | no disponible | 1024×1024 | AP50 57,18%; AP50–95 37,07% (INT8) | AGPL-3.0 | Hugging Face |
| YOLOv8s FP16 (baseline de la model card) | no disponible | 1024×1024 | AP50 59,30%; AP50–95 41,12% | AGPL-3.0 | Referencia en la model card |
| YOLOv8s original (`yolov8s.pt` v8.3.0) | no disponible en la información | no disponible | no disponible en la información | AGPL-3.0 | GitHub de Ultralytics |

No se dispone de datos comparativos con otros modelos de la misma categoría (por ejemplo, otras variantes de YOLO o detectores TFLite de terceros) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT8 introduce una pérdida de precisión respecto al baseline FP16: AP50 baja de 59,30% a 57,18% y AP50–95 de 41,12% a 37,07%.
- Licencia AGPL-3.0: impone obligaciones de código abierto en caso de distribución o uso en red; es necesario revisar las condiciones de Ultralytics antes de un uso comercial.
- Modelo limitado a las 80 clases de COCO; no detecta categorías fuera de ese conjunto sin reentrenamiento.
- El postprocesado (restauración de coordenadas, recorte, filtrado por confianza y NMS) debe implementarse en el host; el modelo no lo incluye.
- Las mediciones de latencia corresponden a un dispositivo concreto (Android 13 con QNN HTP) y excluyen decodificación, preprocesado y postprocesado, por lo que el rendimiento real de extremo a extremo será mayor.
- El hash del checkpoint original no quedó registrado, según la model card; la trazabilidad se apoya en la coincidencia de 56 tensores y en el tamaño del archivo.
- No se documentan sesgos específicos ni riesgos de alucinación (no es un modelo generativo), pero como detector entrenado en COCO hereda los sesgos de anotación del dataset.
- El repositorio indica un tamaño de 0.0 GB en los metadatos de Hugging Face, aunque el archivo del modelo pesa 11,10 MiB; conviene verificar la descarga completa y los checksums SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite
- Descarga directa del modelo: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/resolve/main/yolov8s_1024_int8.tflite?download=true
- Checksums SHA-256: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/blob/main/SHA256SUMS
- Script de ejemplo: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/blob/main/examples/infer.py
- Requisitos: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/blob/main/requirements.txt
- Informe de evaluación: https://huggingface.co/anan19990108/yolov8s-1024-int8-tflite/blob/main/evaluation/results.json
- Checkpoint base YOLOv8s v8.3.0: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8s.pt
- Checkpoint base YOLOv8s v8.1.0: https://github.com/ultralytics/assets/releases/download/v8.1.0/yolov8s.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
