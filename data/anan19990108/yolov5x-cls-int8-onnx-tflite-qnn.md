# anan19990108/yolov5x-cls-int8-onnx-tflite-qnn

## Resumen

YOLOv5x-cls-int8-onnx-tflite-qnn es un paquete de inferencia en precision INT8 del checkpoint oficial YOLOv5x de clasificacion de imagenes, derivado del modelo Ultralytics YOLOv5x-cls entrenado sobre ImageNet (1.000 clases, entrada 224×224 RGB). Lo publica el usuario anan19990108 y su interes no esta en el modelo base, sino en el formato: ofrece tres artefactos listos para ejecutar en hardware Qualcomm (ONNX con QNN EP, TFLite con QNN delegate y un contexto HTP nativo compilado para Linux AArch64, SoC ID 603, QAIRT 2.47.0).

El paquete esta orientado a despliegue en el borde (edge) sobre SoCs Qualcomm con Hexagon Tensor Processor, con pesos cuantizados a INT8 de aproximadamente 46 MiB por artefacto. La model card reporta evaluaciones propias sobre subconjuntos de ImageNetV2 con una perdida inferior a un punto porcentual respecto a FP32, y latencias p95 de entre 2,3 y 5,4 ms desde JPEG hasta top-5 en el hardware de referencia.

Es relevante para desarrolladores que necesitan llevar un clasificador de imagenes a dispositivos con NPU Qualcomm sin recompilar el grafo ni calibrar manualmente, ya que el repositorio incluye la receta de calibracion determinista y las transformaciones de grafo en `examples/rebuild/`. La licencia AGPL-3.0 heredada de Ultralytics condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5x de clasificacion (variante `yolov5x-cls` de Ultralytics) |
| Parametros totales | no disponible (pesos INT8 de 46,48 MiB en ONNX, 46,58 MiB en TFLite, 46,37 MiB en contexto QNN) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224×224 RGB) |
| Tipos de cuantizacion | INT8 (PTQ con receta de calibracion determinista; la referencia compara con el flujo PTQ train400 de Qualcomm) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite (LiteRT), contexto QNN HTP (`context.bin`) |
| Entrada | ONNX/nativo: uint8 RGB NCHW; TFLite: int8 RGB NHWC; normalizacion ImageNet dentro del grafo INT8 |
| Salida | 1.000 clases ImageNet con probabilidades |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es el checkpoint oficial `yolov5x-cls.pt` de la release v7.0 de Ultralytics, una red convolucional de la familia YOLOv5 en su variante extra-large adaptada a clasificacion de imagen completa (no deteccion). La entrada es un recorte RGB de 224×224 y la salida son 1.000 clases de ImageNet. El paquete no reentrena el modelo: aplica transformaciones de grafo y cuantizacion post-entrenamiento (PTQ) a INT8, con una receta de calibracion determinista documentada en `examples/rebuild/README.md`, y compila un contexto HTP para el backend QNN de Qualcomm.

La normalizacion de ImageNet se integra dentro del grafo INT8, de modo que el llamante entrega pixeles uint8 o int8 segun el runtime. El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV usado en el entrenamiento original, lo que la model card senala como fuente de variacion. Los hashes del checkpoint estan en `config.json`, junto con etiquetas, preprocesado, layouts de tensores y codificaciones de probabilidad. No se documentan datos de entrenamiento adicionales, numero de tokens (no aplica), ni fases de RLHF/DPO.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de recortes RGB de 224×224.
- Inferencia cuantizada a INT8 con precision cercana a FP32 (menos de un punto porcentual de diferencia en top-1 y top-5 segun las mediciones del autor).
- Ejecucion en tres runtimes: ONNX Runtime con QNN Execution Provider, LiteRT/TFLite con QNN delegate y QNN nativo sobre HTP.
- Preprocesado de imagen (decodificacion JPEG, resize, crop, empaquetado) en el host; aritmetica neuronal en el HTP.
- Ejemplos de Python 3.12 incluidos (`examples/classify.py`) que imprimen las cinco etiquetas y probabilidades mas altas.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Clasificacion en el borde sobre smartphones o modulos con SoC Qualcomm: el contexto HTP compilado permite ejecutar la inferencia en la NPU con latencias p95 de 2,3 a 5,4 ms desde JPEG, adecuado para pipelines de camara en tiempo real.
- Etiquetado automatico de grandes volumenes de imagenes en servidor: el ONNX INT8 de 46 MiB se ejecuta con ONNX Runtime y permite preclasificar lotes antes de una revision humana.
- Filtrado previo en sistemas de vision industrial: usar la salida top-5 como etapa de descarte rapido antes de un modelo mayor o de un detector, reduciendo coste computacional.
- Clasificacion de contenido en dispositivos sin conectividad: el paquete TFLite con delegate QNN funciona en local, util para aplicaciones de galeria o moderacion offline.
- Benchmarking de cuantizacion y portabilidad: el repositorio incluye la receta de reconstruccion y las comprobaciones de precision, por lo que sirve como referencia para validar flujos PTQ de Qualcomm frente a FP32.
- Prototipado de aplicaciones de accesibilidad: descripcion basica de escenas mediante las etiquetas top-5 en dispositivos de bajo consumo, combinable con un modelo de lenguaje en el mismo SoC.
- Evaluacion de latencia en hardware movil: los scripts de ejemplo y las mediciones ABBABAAB con 500 imagenes permiten reproducir comparativas entre ONNX QNN EP, TFLite QNN delegate y QNN nativo.

## Benchmarks y rendimiento

Precision top-1 / top-5 sobre recortes RGB identicos, segun la model card (medido el 2026-12-10):

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 66,90% / 86,76% | 66,80% / 86,51% | 66,87% / 86,39% | 66,80% / 86,51% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 74,30% / 92,95% | 74,24% / 92,52% | 74,35% / 92,57% | 74,24% / 92,52% |
| ImageNetV2 TopImages, confirmacion final disjunta | 3869 | 83,33% / 96,48% | 83,10% / 96,33% | 83,07% / 96,43% | 83,10% / 96,33% |

Latencia Linux (JPEG a top-5, p95, 224×224, misma placa y afinidad de CPU, orden ABBABAAB, 10 calentamientos y 500 imagenes por ejecucion, medido el 2026-12-03):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 3,270 ms | 3,317 ms | 1,44% |
| TFLite QNN delegate | 2,314 ms | 2,484 ms | 6,86% |
| QNN nativo | 5,366 ms | 5,683 ms | 5,58% |

La referencia es el mismo checkpoint cuantizado con el flujo PTQ train400 por defecto de Qualcomm, reconstruido para la comparativa. El autor advierte que estas mediciones no sustituyen el benchmark oficial de validacion de ImageNet y que el solapamiento con el conjunto de entrenamiento es desconocido. No se midieron consumo, temperatura ni memoria.

## Requisitos de hardware

- VRAM/tamano en dispositivo: cada artefacto ocupa aproximadamente 46 MiB, por lo que cabe holgadamente en memoria de cualquier SoC movil o GPU consumer.
- Hardware objetivo declarado: Qualcomm SoC ID 603 con Hexagon Tensor Processor, Linux AArch64, QAIRT 2.47.0.
- GPU recomendadas: no disponibles para el modelo; el diseno apunta a NPU Qualcomm, no a GPU de escritorio. El ejemplo ONNX puede ejecutarse en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU con soporte ONNX Runtime, aunque no es el escenario previsto y no hay cifras de rendimiento para ese caso.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate, QNN nativo (`run-native.sh` con el runtime QNN). No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador de vision).
- Latencia estimada: p95 de 2,314 ms (TFLite QNN delegate), 3,270 ms (ONNX QNN EP) y 5,366 ms (QNN nativo) desde JPEG hasta top-5 en el hardware de referencia. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| YOLOv5x-cls INT8 (este paquete) | no disponible (46 MiB INT8) | 224×224 RGB | INT8, ONNX/TFLite/QNN | AGPL-3.0 | Contexto HTP precompilado para Qualcomm |
| YOLOv5x-cls FP32 oficial (Ultralytics v7.0) | no disponible | 224×224 RGB | FP32 | AGPL-3.0 | Checkpoint de origen, sin cuantizar |
| ResNet-50 INT8 (referencia generica) | ~25 M | 224×224 RGB | INT8 | variable segun implementacion | Alternativa clasica de clasificacion en el borde; no hay datos comparativos en la informacion disponible |
| EfficientNet-B0/B4 INT8 | 5,3 M / 19 M | 224×224 / 380×380 | INT8 | variable | Alternativas de eficiencia; no hay datos comparativos en la informacion disponible |

No se han publicado en la informacion disponible comparativas directas frente a otros clasificadores en el mismo hardware.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics: el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente; revisar la licencia de Ultralytics antes de desplegar.
- El modelo solo clasifica en las 1.000 clases de ImageNet; no detecta objetos, no segmenta y no genera texto.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de clasificacion erronea: la precision top-1 en ImageNetV2 MatchedFrequency es del 66,8%, insuficiente para decisiones criticas sin umbral de confianza.
- El recorte con Pillow difiere del recorte legacy con OpenCV del entrenamiento, lo que puede introducir variacion respecto a evaluaciones publicadas de Ultralytics.
- Las metricas reportadas proceden de subconjuntos de ImageNetV2 elegidos por el autor y no del conjunto de validacion oficial; el solapamiento con entrenamiento es desconocido.
- El contexto QNN nativo esta compilado para un SoC y version de QAIRT concretos (SoC ID 603, QAIRT 2.47.0, Linux AArch64); no es portable a otro hardware sin recompilar.
- No se han medido consumo energetico, temperatura ni uso de memoria, datos relevantes para despliegue en movil.
- El repositorio tiene muy poca traccion (36 descargas, 0 likes) y no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5x-cls-int8-onnx-tflite-qnn
- Checkpoint oficial de origen: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5x-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Descarga ONNX: https://huggingface.co/anan19990108/yolov5x-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- Descarga TFLite: https://huggingface.co/anan19990108/yolov5x-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov5x-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
- Receta de reconstruccion: https://huggingface.co/anan19990108/yolov5x-cls-int8-onnx-tflite-qnn/blob/main/examples/rebuild/README.md
- Resultados de evaluacion: https://huggingface.co/anan19990108/yolov5x-cls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
