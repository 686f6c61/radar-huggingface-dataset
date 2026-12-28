# eneserkan/yolo11s-drone-uav-v1

## Resumen

YOLO11s Drone & Fixed-Wing UAV Detector (v1) es un detector de objetos de una sola clase (`0: drone`) publicado por Enes Erkan Temur ([eneserkan](https://huggingface.co/eneserkan)) sobre la arquitectura YOLO11s de Ultralytics. Detecta tanto cuadricópteros como UAV de ala fija, incluidos casos de aeronaves lejanas, pequeñas y en escenas con niebla sobre cielo o terreno. El modelo tiene 9,4 millones de parámetros, 181 capas y 21,7 GFLOPs a una entrada de 640x640.

Se distribuye en dos formatos: un checkpoint de PyTorch/Ultralytics (`best.pt`, 19,2 MB) y una exportación ONNX (`best.onnx`, opset 12, 37,9 MB) verificada con paridad de IoU de 1,0000 frente a PyTorch en modo `rect=False` y una diferencia máxima de confianza de 0,0000. Está pensado para inferencia en CPU y NPU de borde mediante recortes ROI de 640x640, lo que lo hace utilizable en ONNX Runtime sobre x86/ARM, en la NPU Rockchip RK3588 con RKNN Toolkit2 en INT8 o en NVIDIA Jetson con exportación a TensorRT.

La relevancia inmediata es práctica: es un detector especializado de UAV de tamaño pequeño, entrenado en una NVIDIA L4 (24 GB) con AdamW, `amp=True`, `imgsz=640` y `batch=64`, acompañado de un conjunto de datos público limpio (10.242 imágenes en `val_all`) y de métricas de validación publicadas por separado para tres subconjuntos abiertos y un subconjunto interno de escenas con niebla y aeronaves lejanas. El repositorio ocupa 0,1 GB y la licencia es AGPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), 181 capas, CNN de detección de objetos |
| Parámetros totales | 9,4 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640 RGB) |
| Tipos de cuantización | PyTorch FP32 (`best.pt`); ONNX FP32 (`best.onnx`); conversión INT8 soportada vía RKNN Toolkit2 para la NPU RK3588 |
| Idiomas soportados | no aplica (no es un modelo de texto ni multimodal) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, 19.181.338 B) y ONNX (`best.onnx`, opset 12, 37.928.086 B) |
| Clases detectadas | 1 clase: `0: drone` (cuadricópteros y UAV de ala fija) |
| Entrada | 640x640 RGB, letterbox con preservación de relación de aspecto (`cv2.INTER_LINEAR`) |
| Librería | ultralytics |
| Pipeline | object-detection |
| Modelo base | sapoepsilon/yolov11s-drone-detector (Apache-2.0) |
| Cómputo | 21,7 GFLOPs a 640x640 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es YOLO11s de Ultralytics, una red convolucional de detección de objetos en una sola etapa con 181 capas, 9,4 M de parámetros y 21,7 GFLOPs a 640x640. El modelo parte de los pesos de `sapoepsilon/yolov11s-drone-detector` (Apache-2.0) y se ha afinado para una única clase que agrupa cuadricópteros y UAV de ala fija. El preprocesamiento es un letterbox con preservación de relación de aspecto usando `cv2.INTER_LINEAR`, y la salida ONNX se ha verificado contra PyTorch con paridad de IoU de 1,0000 y delta de confianza máximo de 0,0000 en modo `rect=False`.

El entrenamiento se realizó en una NVIDIA L4 (24 GB) con AdamW, `amp=True`, `imgsz=640` y `batch=64`. La nota del autor indica que el entrenamiento inicial se ejecutó sobre el conjunto interno completo antes de excluir del conjunto público un subconjunto sin licencia (`Foggy-Drone-Dataset`, 6.679 imágenes sin procesar). Por esa razón, las métricas se publican separadas para tres subconjuntos abiertos (`val_seraphim`, `val_fixed_wing`, `val_datasetlab`) y para el conjunto interno de niebla/aeronaves lejanas (`val_uzak`). No se documenta en la información disponible el número total de tokens ni de imágenes del conjunto de entrenamiento, ni el uso de RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Detección de objetos de una sola clase `0: drone` sobre imágenes de 640x640.
- Detección conjunta de cuadricópteros y de UAV de ala fija en un mismo detector.
- Detección de aeronaves lejanas y pequeñas, con soporte declarado para escenas con niebla sobre cielo y terreno.
- Exportación a ONNX (opset 12) para inferencia en CPU/NPU de borde.
- Compatibilidad con Ultralytics para inferencia y fine-tuning sobre conjuntos propios.
- No es un modelo multimodal: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades de razonamiento conversacional.
- No dispone de soporte de audio, vídeo con temporización ni thinking mode.

## Casos de uso

- Vigilancia perimetral de instalaciones críticas con detección de UAV en recortes ROI de 640x640: el modelo está entrenado para aeronaves pequeñas y lejanas, lo que encaja con cámara fija de gran angular y cielo abierto.
- Contramedida y alerta temprana en infraestructuras con escenas de niebla: el subconjunto `val_uzak` muestra un mAP50 del 90,87%, lo que avala su uso en condiciones meteorológicas degradadas frente a otros modelos genéricos.
- Sistemas aeroportuarios de seguridad: detección de cuadricópteros y de UAV de ala fija en los alrededores de pistas, con el fin de alimentar un sistema de notificación posterior al operador.
- Inspección industrial y agrícola con dron propio: el modelo puede ejecutarse en el borde, sobre Jetson o RK3588, para comprobar la presencia y posición de otras aeronaves en el mismo espacio aéreo o para validar la propia aeronave en pruebas de banco.
- Procesamiento por lotes de archivo aéreo: el formato ONNX permite encadenar pipelines de detección sobre miles de imágenes con ONNX Runtime en CPU, usando el lote `val_all` de 10.242 imágenes con precisión del 99,46% y recall del 95,92% (conf=0,45).
- Investigación y desarrollo de sistemas de defensa anti-dron: el modelo sirve de línea base reproducible sobre tres subconjuntos públicos con métricas documentadas, útil para comparar futuras iteraciones.
- Integración en robots o embarcaciones con presupuesto de cómputo restringido: 9,4 M de parámetros y 21,7 GFLOPs entran en dispositivos embebidos con NPU de bajo consumo.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor con `imgsz=640` (fichero `eval/eval_4splits_summary.json`):

| Split de validación | mAP50 | mAP50-95 | Precisión | Recall |
|---|---:|---:|---:|---:|
| `val_seraphim` (abierto, CC BY 4.0) | 98,18% | 75,51% | 97,74% | 97,07% |
| `val_fixed_wing` (abierto, BSD-3 / CC0) | 97,50% | 81,47% | 98,28% | 96,09% |
| `val_datasetlab` (abierto, MIT) | 98,64% | 64,43% | 95,74% | 97,40% |
| `val_uzak` (interno, niebla y distancia) | 90,87% | 62,02% | 95,92% | 86,61% |
| Media de los 4 splits | 96,30% | 70,86% | — | — |

Métricas adicionales:

| Métrica | Valor |
|---|---|
| Conjunto `val_all` limpio (10.242 imágenes, conf=0,45, ONNX en CPU) | Precision 99,46%, Recall 95,92%, F1 97,66% |
| Paridad ONNX frente a PyTorch (`rect=False`) | IoU 1,0000; delta de confianza máximo 0,0000 |

No se han publicado resultados comparativos frente a otros modelos de detección de UAV en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: considerablemente inferior a 1 GB en FP32 con entrada 640x640, dado que el modelo ocupa 21,7 GFLOPs; la memoria se domina por el búfer de activaciones de la imagen, no por el peso de 19,2 MB. No se han publicado medidas exactas de VRAM.
- GPU recomendadas: el autor entrenó en NVIDIA L4 (24 GB), pero la inferencia cabe en GTX 1650, RTX 3050 o cualquier GPU consumer reciente. En entornos profesionales, T4, L4, A10G o superiores ofrecen throughput alto a 640x640.
- GPU consumer: cabe en cualquier GPU consumer con al menos 4 GB de VRAM; no se requiere memoria adicional para el checkpoint PyTorch.
- Despliegue en borde: ONNX Runtime sobre CPU x86/ARM, conversión a INT8 con RKNN Toolkit2 para la NPU Rockchip RK3588, y exportación a TensorRT en NVIDIA Jetson (también Jetson Nano con limitaciones de throughput).
- Opciones de despliegue: `ultralytics` (PyTorch), ONNX Runtime con `GraphOptimizationLevel.ORT_ENABLE_ALL`, RKNN Toolkit2 y TensorRT. No se documenta soporte de vLLM (no aplica), llama.cpp ni TGI.
- Latencia y throughput: no se han publicado medidas de latencia ni de throughput en la información disponible, más allá de indicar que la validación sobre 10.242 imágenes en CPU con ONNX Runtime completa sin problemas con `conf=0,45`.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Clases | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| eneserkan/yolo11s-drone-uav-v1 | 9,4 M | 640x640 | 1 (`drone`) | AGPL-3.0 | PyTorch y ONNX |
| sapoepsilon/yolov11s-drone-detector (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| YOLO11s estándar de Ultralytics (clase genérica) | 9,4 M | 640x640 | 80 clases COCO | AGPL-3.0 | Ultralytics |

No se han publicado comparativas cuantitativas de este detector frente a otros detectores específicos de UAV en la información disponible. La comparación directa con el modelo base es la más relevante, ya que este modelo es un afinado del mismo.

## Limitaciones y advertencias

- El modelo detecta una única clase `drone`; no distingue entre cuadricóptero y ala fija, ni identifica modelo o matrícula de la aeronave.
- La licencia AGPL-3.0 es copyleft: cualquier redistribución del modelo o de productos derivados debe mantenerse bajo la misma licencia y ofrecer el código fuente correspondiente. Si el modelo base era Apache-2.0, el autor del afinado ha relicenciado los derivados a AGPL-3.0, lo cual impone obligaciones más estrictas para uso comercial.
- El conjunto público excluyó tras el entrenamiento un subconjunto (“Foggy-Drone-Dataset”, 6.679 imágenes) por restricciones de licencia. Las métricas en `val_uzak` se basan en datos internos no verificables de forma independiente.
- El modelo puede producir falsos positivos en escenas con objetos visualmente parecidos a drones (pájaros, cometas, farolas, drones de juguete en interiores) y falsos negativos en condiciones de baja visibilidad o drones muy lejanos. El recall cae al 86,61% en el subconjunto de niebla/distanciado.
- No soporta idiomas ni texto: es un modelo puramente de visión. Tampoco tiene modo conversacional, tool calling ni razonamiento multi-paso.
- En despliegues de seguridad (antidron) conviene usar el modelo como señal de alerta, no como decisión automática, dado que el umbral de confianza fijo puede requerir ajuste por escena.
- La cuantización a INT8 para RK3588 no está verificada en la información disponible con métricas de degradación de precisión; debe validarse en el conjunto propio antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eneserkan/yolo11s-drone-uav-v1
- Modelo base: https://huggingface.co/sapoepsilon/yolov11s-drone-detector
- Dataset público: https://huggingface.co/datasets/eneserkan/drone-uav-detection-cleaned-v1
- Resumen de validación: `eval/eval_4splits_summary.json` (en el repositorio)
- Matriz de confusión normalizada: `eval/confusion_matrix_normalized.svg`
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Perfil del autor: https://huggingface.co/eneserkan
