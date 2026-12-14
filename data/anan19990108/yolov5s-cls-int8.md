# anan19990108/yolov5s-cls-int8

## Resumen

YOLOv5s-cls-int8 es un paquete de inferencia cuantizada en INT8 del checkpoint oficial de clasificación de YOLOv5s (Ultralytics v7.0), publicado por el usuario anan19990108. El modelo resuelve clasificación de imágenes sobre las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles. No es un modelo de lenguaje ni un transformer: es una red convolucional de clasificación derivada de la arquitectura YOLOv5s, empaquetada para ejecución en aceleradores Qualcomm Hexagon (HTP) mediante QAIRT 2.47.0.

El interés del paquete es su distribución en tres formatos INT8 equivalentes (ONNX, TFLite y contexto QNN nativo compilado para Linux AArch64), con un objetivo explícito de baja latencia en hardware Qualcomm. Según la model card, la inferencia completa JPEG a top-5 tiene una latencia p95 de 0,874 ms con el delegado QNN de TFLite, 1,265 ms con ONNX QNN EP y 2,546 ms con QNN nativo, medidas sobre un SoC Qualcomm ID 603.

El modelo es de tamaño muy reducido (los artefactos pesan unos 5,4 MiB cada uno) y está pensado para despliegue en el borde (edge), no para servidores de GPU. La licencia es AGPL-3.0, heredada del checkpoint Ultralytics original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (YOLOv5s, rama de clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-training quantization) |
| Idiomas soportados | no aplica (clasificación de imágenes, etiquetas ImageNet en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN compilado (context.bin) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv5s en su variante de clasificación, una red convolucional que predice las 1.000 clases de ImageNet. El paquete no reentrena el modelo: parte del checkpoint oficial `yolov5s-cls.pt` (release v7.0 de Ultralytics) y aplica transformaciones de grafo y un proceso determinista de calibración para producir los tres artefactos INT8. La model card documenta que las transformaciones y la receta de calibración están disponibles en el directorio `examples/rebuild/`, y que los hashes del checkpoint están en `config.json`.

La normalización de ImageNet se ejecuta dentro del grafo INT8. Los layouts de tensor difieren entre runtimes: ONNX y el contexto nativo toman RGB uint8 en NCHW, mientras que TFLite toma RGB int8 en NHWC. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado en el pipeline original. No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si hubo ajuste fino adicional; el modelo hereda el entrenamiento del checkpoint oficial de Ultralytics.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia INT8 en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Salida de las cinco etiquetas con mayor puntuación y sus probabilidades mediante el script de ejemplo.
- Exportación de entrada nativa (`--write-native-input`) y lectura de puntuaciones nativas (`--read-native-scores`) para pipelines propios.
- Ejecución en CPU mediante el ejemplo Python (runtime por defecto) y en HTP con el ejemplo nativo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Clasificación en el borde sobre dispositivos Qualcomm: el paquete incluye un contexto QNN compilado para Linux AArch64 y SoC ID 603, lo que permite ejecutar la inferencia en el HTP con latencias p95 por debajo de 1 ms en el delegado TFLite.
- Preetiquetado de datasets de imágenes: con 13 descargas y un tamaño de 5,4 MiB, el modelo sirve para generar etiquetas top-5 rápidas sobre lotes de recortes antes de una revisión humana.
- Filtrado previo en pipelines de visión: usar la clasificación ImageNet como etapa de descarte o enrutamiento antes de un modelo mayor, aprovechando la latencia sub-milisegundo del delegado QNN.
- Prototipado en Python en CPU: el ejemplo `examples/classify.py` funciona sin acelerador y permite validar el pipeline de preprocesado (recorte Pillow, normalización interna) antes de pasar a HTP.
- Despliegue embebido con TFLite/LiteRT: el artefacto `model.tflite` de 5,40 MiB encaja en dispositivos con memoria muy limitada y se integra con el delegado QNN en Linux.
- Verificación de cuantización: el paquete incluye auditorías de precisión y checksums en `evaluation/results.json`, útil para comparar la degradación INT8 frente a FP32 en una distribución propia.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, según la model card (medido el 2026-12-10):

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 58,22% / 80,12% | 57,82% / 79,80% | 57,92% / 79,83% | 57,82% / 79,80% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 66,74% / 88,36% | 66,53% / 87,70% | 66,27% / 87,78% | 66,53% / 87,70% |
| ImageNetV2 TopImages (confirmación final disjunta) | 3869 | 76,74% / 94,11% | 76,51% / 93,95% | 76,43% / 93,85% | 76,51% / 93,95% |

Latencia Linux de JPEG a top-5 (p95, medidas el 2026-12-03, mismas condiciones de placa y afinidad de CPU, 10 calentamientos y 500 imágenes por ejecución, mediana de cuatro mediciones p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,265 ms | 1,315 ms | 3,79% |
| TFLite QNN delegate | 0,874 ms | 1,036 ms | 15,65% |
| QNN nativo | 2,546 ms | 2,752 ms | 7,47% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400), reconstruido para la comparación. Los tiempos incluyen decodificación JPEG en memoria, redimensionado y recorte, empaquetado, inferencia en HTP y ranking; excluyen lecturas de fichero e inicialización. No se han medido consumo, temperatura ni memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está orientado a CPU y aceleradores Qualcomm, no a GPU.
- GPU recomendadas: no disponible; la model card no reporta ejecución en GPU.
- ¿Cabe en GPU de consumo? No se documenta; los artefactos de 5,4 MiB caben en cualquier dispositivo con unos pocos MiB de memoria libre, pero la ruta soportada es HTP/CPU.
- Despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo (QAIRT 2.47.0) y el ejemplo Python en CPU con Pillow.
- Hardware objetivo del contexto nativo: QTI Linux AArch64, SoC Qualcomm ID 603.
- Latencia: p95 de 0,874 ms (TFLite QNN), 1,265 ms (ONNX QNN EP) y 2,546 ms (QNN nativo) en las condiciones descritas.
- Throughput: no disponible de forma explícita; a partir de las latencias p95 se puede estimar el orden de magnitud, pero la model card no publica una cifra de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| YOLOv5s-cls-int8 (este) | CNN clasificación | 224 × 224 RGB | INT8 (ONNX/TFLite/QNN) | AGPL-3.0 | Paquete con contexto QNN para Qualcomm |
| YOLOv5s-cls (Ultralytics v7.0) | CNN clasificación | 224 × 224 RGB | FP32 | AGPL-3.0 | Checkpoint de origen; referencia FP32 del paquete |
| MobileNetV2 / MobileNetV3 (INT8) | CNN clasificación | 224 × 224 RGB | INT8 | varía (Apache-2.0 en muchos casos) | Alternativas ligeras de clasificación ImageNet; no se dispone de comparación numérica en la información proporcionada |

No se han publicado en la información disponible comparaciones directas con MobileNet, EfficientNet u otras alternativas en las mismas condiciones de hardware.

## Limitaciones y advertencias

- Solo clasifica imágenes: no genera texto, no razona, no soporta tool calling ni agentes.
- El paquete no incluye el benchmark oficial de validación de ImageNet; las cifras reportadas usan ImageNetV2 y subconjuntos disjuntos, y la model card advierte que no sustituyen la validación oficial.
- El solapamiento con el conjunto de entrenamiento es desconocido, lo que impide descartar contaminación en las métricas.
- La latencia reportada corresponde a un SoC Qualcomm ID 603 concreto con QAIRT 2.47.0; no es extrapolable a otro hardware.
- El contexto nativo está compilado para Linux AArch64 y ese SoC específico; no es portable a otras plataformas sin recompilar.
- El preprocesado con Pillow difiere del recorte legacy con OpenCV, lo que puede introducir pequeñas variaciones frente al pipeline original.
- Licencia AGPL-3.0: impone obligaciones de liberación de código fuente para servicios en red; revisar las condiciones de Ultralytics antes de uso comercial.
- No se han medido consumo energético, temperatura ni memoria, datos relevantes para despliegues en el borde.
- Riesgo de sesgo heredado del dataset ImageNet y de las 1.000 clases fijas; clases fuera de ese vocabulario no se representan correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov5s-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolov5s-cls-int8/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov5s-cls-int8/resolve/main/tflite/model.tflite?download=true
- Contexto QNN nativo: https://huggingface.co/anan19990108/yolov5s-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint oficial de origen: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5s-cls.pt
- Repositorio Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación: https://huggingface.co/anan19990108/yolov5s-cls-int8/blob/main/evaluation/results.json
- Receta de reconstrucción: https://huggingface.co/anan19990108/yolov5s-cls-int8/blob/main/examples/rebuild/README.md
