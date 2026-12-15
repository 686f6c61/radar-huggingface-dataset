# anan19990108/yolov5n-cls-int8-onnx-tflite-qnn

## Resumen

El repositorio `anan19990108/yolov5n-cls-int8-onnx-tflite-qnn` es un paquete de artefactos de inferencia para el modelo de clasificacion de imagenes YOLOv5n-cls, derivado del checkpoint oficial `yolov5n-cls.pt` de Ultralytics v7.0. El modelo original clasifica recortes RGB de 224 x 224 en las 1.000 clases de ImageNet y aqui se distribuye ya cuantizado a INT8 en tres formatos: ONNX, TFLite y un contexto nativo compilado para el backend HTP de Qualcomm (QNN).

El paquete esta pensado para despliegue en dispositivos con acelerador neural de Qualcomm (SoC ID 603, Linux AArch64, QAIRT 2.47.0), con ejemplos de ejecucion en CPU mediante ONNX Runtime y LiteRT/TFLite, y una ruta nativa sobre HTP. Incluye un `config.json` que define etiquetas, preprocesado, layouts de tensores y codificacion de probabilidades, ademas de un ejemplo para reconstruir las transformaciones del grafo y la receta de calibracion determinista.

Su relevancia actual es practica: ofrece un clasificador de imagenes de muy bajo coste (artefactos de en torno a 2,5 MiB) con cuantizacion INT8 verificada frente a FP32 en ImageNetV2, con latencias sub-2 ms en el backend QNN y sin perdida apreciable de precision (menos de un punto porcentual en Top-1 y Top-5). Es un ejemplo de empaquetado reproducible de un modelo de vision para edge computing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5n en tarea de clasificacion (YOLOv5n-cls), entrada 224 x 224 RGB |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | INT8 (unica precision distribuida en los artefactos) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite y contexto QNN nativo (`context.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv5n-cls, una red neuronal convolucional ligera de la familia YOLOv5n adaptada a clasificacion de imagenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224. El paquete no entrena un modelo nuevo: parte del checkpoint oficial de Ultralytics v7.0 y aplica transformaciones de grafo y cuantizacion INT8 post-entrenamiento (PTQ) con una receta de calibracion determinista, documentada en el ejemplo `examples/rebuild/README.md`. Los hashes del checkpoint estan en `config.json`.

Los artefactos distribuidos son tres: `model.onnx` (2,55 MiB), `model.tflite` (2,52 MiB) y `context.bin` (2,54 MiB) para el HTP de Qualcomm. La normalizacion de ImageNet se ejecuta dentro del grafo INT8. Los layouts de entrada difieren segun runtime: ONNX y la ruta nativa usan RGB uint8 en formato NCHW, mientras que TFLite usa RGB int8 en formato NHWC. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado en el entrenamiento original. No se indica el numero de tokens ni datos de entrenamiento adicionales, ni si hubo RLHF o DPO (no aplica a un modelo de vision).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto nativo QNN HTP.
- Ejecucion en CPU (ejemplo Python con ONNX/TFLite) y en acelerador HTP de Qualcomm en Linux AArch64.
- Preprocesado integrado en el grafo INT8 (normalizacion ImageNet).
- Salida de las cinco etiquetas con mayor probabilidad en el ejemplo de referencia.
- No dispone de tool calling, razonamiento multi-paso, capacidades agenticas, modo thinking ni procesamiento de audio o texto.

## Casos de uso

- Clasificacion de fotos en dispositivos edge con SoC de Qualcomm: el modelo se ejecuta sobre el HTP con latencias p95 de 0,7 a 2,4 ms por imagen, adecuado para pipelines de camara en tiempo real en movil o IoT.
- Etiquetado automatico masivo de datasets: con artefactos de 2,5 MiB y ejecucion en CPU via ONNX o TFLite, se pueden clasificar lotes grandes de recortes de 224 x 224 en servidores sin GPU.
- Filtrado previo en sistemas de vision: usar la clasificacion ImageNet como etapa de descarte o enrutado antes de un detector o un modelo mayor, reduciendo el coste computacional en el dispositivo.
- Prototipado de aplicaciones de reconocimiento de objetos cotidianos en movil: el paquete incluye ejemplos listos para ejecutar (`examples/classify.py`) con salida de top-5, lo que acelera la integracion en apps Android/Linux con aceleracion QNN.
- Benchmarking de cuantizacion y runtimes: el repositorio incluye tablas de precision FP32 frente a INT8 y latencias por runtime, util para evaluar el impacto de PTQ y comparar ONNX frente a TFLite frente a nativo en un mismo hardware.
- Clasificacion offline en entornos industriales o de campo: al no requerir conexion ni modelos grandes, se puede desplegar en equipos Linux AArch64 con acelerador Qualcomm para inspeccion visual sencilla.
- Base para fine-tuning o distillation: al estar bajo AGPL-3.0 y con la receta de reconstruccion incluida, sirve como punto de partida reproducible para experimentos de cuantizacion en otros dominios.

## Benchmarks y rendimiento

Precision Top-1 / Top-5 sobre recortes RGB identicos, medidos el 2026-12-10:

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 50,54% / 74,16% | 50,21% / 73,71% | 50,27% / 73,75% | 50,21% / 73,71% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 59,76% / 83,06% | 59,23% / 82,37% | 59,25% / 82,34% | 59,23% / 82,37% |
| ImageNetV2 TopImages, confirmacion final disjunta | 3869 | 71,44% / 91,26% | 70,66% / 90,70% | 70,79% / 90,93% | 70,66% / 90,70% |

Latencia Linux de JPEG a top-5, p95 (mediciones del 2026-12-03, mismo checkpoint, misma placa, entrada 224 x 224, orden ABBABAAB, diez calentamientos y 500 imagenes por ejecucion):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 1,166 ms | 1,210 ms | 3,57% |
| TFLite QNN delegate | 0,725 ms | 0,916 ms | 20,86% |
| QNN nativo | 2,423 ms | 2,645 ms | 8,41% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ por defecto de Qualcomm (train400), reconstruido para la comparacion. Los tiempos incluyen decodificacion JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluyen lectura de ficheros e inicializacion. La aritmetica neuronal corre en HTP y el preprocesado JPEG y el ranking en el host. El consumo energetico, termico y de memoria no se midio.

## Requisitos de hardware

- VRAM: no disponible; los artefactos son de 2,5 MiB y estan orientados a inferencia en CPU o en acelerador HTP, no a GPU.
- GPU recomendadas: no aplica; el paquete esta probado en CPU (ONNX Runtime, LiteRT/TFLite) y en HTP de Qualcomm (SoC ID 603, Linux AArch64, QAIRT 2.47.0).
- Cabe en hardware muy limitado: al ser un modelo de ~2,5 MiB en INT8, es apto para dispositivos moviles y edge con Qualcomm; no se documentan requisitos de memoria en el repositorio.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, y runtime QNN nativo sobre HTP; el ejemplo Python requiere Python 3.12 y las dependencias de `requirements.txt`.
- Latencia y throughput: p95 de 0,725 ms (TFLite QNN), 1,166 ms (ONNX QNN EP) y 2,423 ms (QNN nativo) por imagen de 224 x 224 en el hardware de referencia; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision reportada | Licencia | Formatos |
|---|---|---|---|---|---|
| yolov5n-cls-int8 (este paquete) | no disponible | 224 x 224 RGB | Top-1 50,21% / Top-5 73,71% en ImageNetV2 MatchedFrequency (INT8 ONNX) | AGPL-3.0 | ONNX, TFLite, QNN nativo |
| YOLOv5n-cls FP32 (checkpoint oficial Ultralytics) | no disponible | 224 x 224 RGB | Top-1 50,54% / Top-5 74,16% en ImageNetV2 MatchedFrequency | AGPL-3.0 | PyTorch (.pt) |
| Referencia PTQ Qualcomm (train400) | no disponible | 224 x 224 RGB | no disponible en la informacion proporcionada | no disponible | contexto QNN |

La comparativa se limita al propio checkpoint FP32 y a la referencia PTQ de Qualcomm citada en el repositorio; no se proporcionan datos de otros clasificadores comparables.

## Limitaciones y advertencias

- Las metricas de precision se han medido sobre subconjuntos de ImageNetV2 y no sustituyen el benchmark oficial de validacion de ImageNet; el solapamiento con el conjunto de entrenamiento es desconocido.
- El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado en el entrenamiento original, lo que puede introducir pequenas variaciones de precision frente a pipelines upstream.
- La ruta nativa QNN esta compilada para un target concreto (Linux AArch64, SoC ID 603, QAIRT 2.47.0); no es portable a otros SoC o versiones de runtime sin recompilacion.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red y redistribucion; para uso comercial conviene revisar la licencia de Ultralytics y las condiciones de AGPL-3.0.
- No se han medido consumo energetico, comportamiento termico ni uso de memoria, por lo que no hay garantias de sostenibilidad en despliegues prolongados.
- El modelo solo clasifica en las 1.000 clases de ImageNet; no detecta objetos, no segmenta y no genera texto. No soporta tool calling ni razonamiento multi-paso.
- Al ser un modelo de vision no tiene sesgos linguisticos documentados, pero hereda los sesgos del dataset ImageNet y del checkpoint original de Ultralytics, no evaluados en el repositorio.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en clases fuera de la distribucion de entrenamiento; no se documentan estudios de calibracion ni de deteccion de out-of-distribution.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5n-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLOv5n-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Descarga ONNX: https://huggingface.co/anan19990108/yolov5n-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- Descarga TFLite: https://huggingface.co/anan19990108/yolov5n-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov5n-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
