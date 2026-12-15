# anan19990108/yolov8m-cls-int8-onnx-tflite-qnn

## Resumen

Este repositorio contiene el modelo de clasificación de imágenes YOLOv8m de Ultralytics, convertido y cuantizado a INT8 en tres formatos: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QNN). El modelo predice entre las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles. Lo publica el usuario anan19990108 como paquete listo para desplegar en dispositivos con aceleración Qualcomm, con scripts de ejemplo para ejecutar la inferencia en CPU, en runtime ONNX y en el HTP nativo.

La relevancia de este paquete es práctica: ofrece una versión cuantizada de un clasificador ya conocido, con pesos de unos 16,5 MiB por artefacto, métricas de precisión medidas frente a FP32 y latencias publicadas en milisegundos sobre un SoC Qualcomm concreto. Es un artefacto de despliegue, no un modelo nuevo: no hay entrenamiento propio, sino transformación del grafo y calibración determinista.

El modelo está licenciado bajo AGPL-3.0, lo que condiciona su uso en productos comerciales cerrados. El repositorio ocupa aproximadamente 0,1 GB e incluye los tres artefactos de inferencia, un `config.json` con etiquetas y preprocesado, y ejemplos de reconstrucción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv8m en modo clasificación (Ultralytics) |
| Parametros totales | no disponible (pesos INT8 de 16,56 MiB por artefacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ con receta de calibración determinista) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT) y contexto QNN HTP compilado (`context.bin`) |

## Arquitectura y entrenamiento

El modelo base es YOLOv8m en su variante de clasificación, una red convolucional que produce logits sobre las 1.000 clases de ImageNet a partir de un recorte de 224 × 224. Este repositorio no entrena el modelo: parte del checkpoint oficial `yolov8m-cls.pt` de Ultralytics y aplica transformaciones de grafo más una cuantización post-entrenamiento (PTQ) a INT8, con una receta de calibración determinista documentada en `examples/rebuild/README.md`.

Los tres artefactos son equivalentes funcionalmente y se han validado contra el modelo FP32 de referencia. El contexto nativo está compilado para Linux AArch64 sobre el HTP de Qualcomm, con SoC ID 603 y QAIRT 2.47.0. La model card indica que el solapamiento con el conjunto de entrenamiento de ImageNet es desconocido, por lo que las cifras de precisión deben interpretarse con cautela.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de entradas RGB de 224 × 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Preprocesado y postprocesado documentados en `config.json` (etiquetas, layouts de tensor y codificación de probabilidades).
- Ejemplos de Python para ejecutar en CPU y en TFLite, y scripts para volcado y lectura de tensores nativos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generativa ni capacidades multilingües: es un clasificador puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde con aceleración Qualcomm: el paquete incluye un `context.bin` compilado para HTP que permite ejecutar la inferencia en el NPU del SoC con latencias de 1-3 ms p95, adecuado para cámaras o dispositivos IoT con Snapdragon.
- Filtrado previo en pipelines de visión: usar el clasificador como etapa rápida para descartar o etiquetar recortes antes de un modelo más pesado, aprovechando el tamaño reducido (16,5 MiB) y la latencia baja.
- Moderación o etiquetado automático de contenido en servidores: con ONNX Runtime y QNN EP se puede procesar un flujo de imágenes a milisegundos por imagen, suficiente para ingesta masiva.
- Aplicaciones móviles con LiteRT: el `model.tflite` de 16,57 MiB se integra en apps Android con el delegado QNN, sin necesidad de servidor.
- Prototipado y validación de cuantización: el repositorio incluye la receta de reconstrucción y las métricas frente a FP32, útil como referencia para evaluar el impacto de INT8 en un clasificador conocido.
- Benchmarking de hardware: las latencias publicadas (JPEG a top-5 p95) permiten comparar el rendimiento de distintos SoC o runtimes con un modelo fijo y reproducible.

## Benchmarks y rendimiento

Precisión top-1 / top-5 sobre recortes RGB idénticos, medida el 2026-12-10:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65,05% / 85,68% | 64,62% / 84,85% | 64,80% / 84,87% | 64,62% / 84,85% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 73,65% / 92,62% | 73,35% / 91,82% | 73,53% / 91,98% | 73,35% / 91,82% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 82,32% / 97,05% | 82,27% / 96,77% | 82,32% / 96,77% | 82,27% / 96,77% |

Latencia en Linux (JPEG a top-5 p95, mismo checkpoint, placa, entrada 224 × 224 y afinidad de CPU; orden ABBABAAB, 10 warmups y 500 imágenes por ejecución; mediana de cuatro mediciones p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 1,305 ms | 1,468 ms | 11,10% |
| TFLite QNN delegate | 1,117 ms | 1,174 ms | 4,78% |
| QNN nativo | 2,612 ms | 2,972 ms | 12,14% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400) y reconstruido para la comparación. La medición incluye decodificación JPEG en memoria, resize/crop, empaquetado, inferencia en HTP y ranking; excluye lectura de ficheros e inicialización. La aritmética neuronal corre en HTP y el preprocesado/ranking en el host. Potencia, térmica y memoria no se han medido. Estas cifras no sustituyen al benchmark oficial de validación de ImageNet.

## Requisitos de hardware

- VRAM/RAM: cada artefacto pesa unos 16,5 MiB en INT8; la huella de memoria en inferencia es pequeña y no se ha medido explícitamente.
- GPU/SoC recomendados: Qualcomm con HTP compatible (SoC ID 603, QAIRT 2.47.0, Linux AArch64) para el contexto nativo; el ONNX y el TFLite pueden ejecutarse en CPU o con delegado QNN.
- Cabe en hardware de consumo: sí, en cualquier dispositivo con 16,5 MiB libres; en CPU de escritorio o móvil sin problema.
- Opciones de despliegue: ONNX Runtime (con QNN EP), LiteRT/TFLite (con delegado QNN), QNN nativo; el repositorio incluye scripts de ejemplo para los tres.
- Latencia: 1,1-2,6 ms p95 por imagen según runtime en el hardware Qualcomm probado; no se reporta throughput agregado.
- Python 3.12 requerido para los ejemplos; dependencias en `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| YOLOv8m-cls INT8 (este) | no disponible (16,56 MiB INT8) | 224 × 224 RGB | AGPL-3.0 | ONNX, TFLite, QNN | Cuantizado, con métricas frente a FP32 y latencias QNN |
| YOLOv8m-cls oficial (FP32) | no disponible | 224 × 224 RGB | AGPL-3.0 | PyTorch `.pt` | Checkpoint de origen, sin cuantizar |
| Otros clasificadores ImageNet (ResNet, EfficientNet) | no disponible | 224 × 224 | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se han publicado en la información disponible comparativas directas con otros clasificadores cuantizados para el mismo hardware.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de liberación de código fuente en productos derivados; revisar la licencia de Ultralytics antes de uso comercial.
- El solapamiento del conjunto de evaluación con el entrenamiento de ImageNet es desconocido; las cifras de precisión no equivalen al benchmark oficial de validación.
- Las métricas de latencia corresponden a un SoC Qualcomm concreto (ID 603) y a un runtime específico; no son extrapolables a otros dispositivos.
- No se han medido consumo, temperatura ni memoria; no hay datos de comportamiento térmico en producción.
- El modelo solo clasifica entre 1.000 clases de ImageNet; no detecta objetos, no segmenta y no genera texto.
- Riesgo de sesgo heredado del dataset ImageNet y del checkpoint base de Ultralytics; no se documenta análisis de sesgos.
- El contexto nativo está compilado para una plataforma concreta (Linux AArch64, QAIRT 2.47.0); requiere reconstrucción para otras versiones o SoC.
- La cuantización INT8 introduce una degradación de hasta un punto porcentual en top-1/top-5 respecto a FP32 según la distribución evaluada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/yolov8m-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLOv8m-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8m-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluación (en el repo): evaluation/results.json
- Receta de reconstrucción (en el repo): examples/rebuild/README.md
