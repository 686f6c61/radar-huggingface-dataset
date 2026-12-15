# anan19990108/resnet14t-c3-int8-onnx-tflite-qnn

## Resumen

`anan19990108/resnet14t-c3-int8-onnx-tflite-qnn` es una version cuantizada a INT8 (pesos y activaciones de 8 bits) del clasificador de imagenes `timm/resnet14t.c3_in1k`, un ResNet de 14 capas entrenado sobre ImageNet-1k. El modelo clasifica un recorte RGB de 224x224 pixeles en una de las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo de QNN para el DSP HTP de Qualcomm.

El autor (anan19990108) publica los artefactos ya empaquetados y verificados en Linux aarch64 sobre un SoC QCS8550, con el objetivo de facilitar la inferencia en el borde con aceleracion NPU. La ficha es relevante para desarrolladores que necesitan un clasificador de imagenes pequeno (en torno a 10 MiB por artefacto) con cuantizacion lista para produccion, sin tener que reproducir el pipeline de calibracion W8A8.

El repositorio incluye contrato de tensores (`config.json`), etiquetas (`assets/labels.json`), scripts de inferencia de ejemplo y resultados de evaluacion y latencia medidos. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (familia ResNet-T de timm, 14 capas, `resnet14t.c3_in1k`) |
| Parametros totales | no disponible (el checkpoint base es `timm/resnet14t.c3_in1k`; no se indica el recuento en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8: pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas de ImageNet en ingles via WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (9,78 MiB), TFLite (9,89 MiB), QNN context bin (9,81 MiB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional ResNet de 14 capas de la familia ResNet-T de la libreria `timm`, preentrenada en ImageNet-1k (`resnet14t.c3_in1k`). Sobre ese checkpoint original, el autor aplica una cuantizacion post-entrenamiento a INT8 con pesos y activaciones de 8 bits, y exporta tres artefactos equivalentes: ONNX, TFLite y un contexto QNN compilado para HTP (Hexagon Tensor Processor).

El pipeline de cuantizacion usa un conjunto de calibracion de 400 imagenes y el esquema W8A8 por defecto de Qualcomm AI Hub, segun la comparativa de latencia de la model card. El modelo incorpora internamente la normalizacion, por lo que la entrada es directamente RGB en bytes: NCHW para ONNX y nativo, y NHWC con signo para TFLite. Los tres caminos (ONNX, TFLite y nativo sobre HTP) se ejecutaron de forma independiente y producen resultados de precision identicos entre si. No se detallan datos de entrenamiento adicionales, uso de RLHF/DPO ni innovaciones de arquitectura mas alla de la cuantizacion y el empaquetado.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada INT8 en CPU (ONNX Runtime, LiteRT) y en NPU/DSP via QNN EP y QNN delegate.
- Salida de las cinco clases mas probables con IDs, etiquetas y probabilidades cuantizadas.
- Normalizacion integrada en el modelo (no requiere preprocesado externo de media/desviacion).
- Ejecucion nativa en Linux aarch64 sobre QCS8550 HTP con QAIRT 2.47.0.260601114230.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de vision.

## Casos de uso

- Clasificacion de imagenes en el borde: el modelo cabe en unos 10 MiB y se ejecuta en el HTP de un QCS8550 con latencia p95 inferior a 1 ms (0,882 ms en TFLite), lo que lo hace adecuado para camaras o dispositivos IoT con presupuesto de computo muy ajustado.
- Filtrado y etiquetado automatico de fotos: en un pipeline de gestion de bibliotecas de imagenes, el modelo asigna etiquetas ImageNet a cada recorte 224x224 para indexacion o moderacion basica.
- Preprocesado en pipelines de vision: como etapa previa a un modelo mayor (deteccion, segmentacion o VLM), clasificando recortes y descartando categorias irrelevantes antes de invocar el modelo pesado.
- Aplicaciones moviles con LiteRT: integracion en apps Android o Linux embebido usando el artefacto TFLite y el delegate QNN, sin dependencias de servidor.
- Prototipado rapido en CPU: el artefacto ONNX de 9,78 MiB se ejecuta en ONNX Runtime sobre CPU y sirve para validar pipelines de vision antes de portar a NPU.
- Benchmarking de cuantizacion: el repositorio incluye resultados de precision y latencia comparados con FP32 y con una referencia W8A8, util como caso de estudio de perdida de precision en cuantizacion INT8.

## Benchmarks y rendimiento

Precision en ImageNetV2 (recorte bilineal de 224 pixeles, mismo preprocesado para FP32 y los tres caminos INT8):

| Split | Imagenes | FP32 Top-1 / Top-5 | ONNX INT8 | TFLite INT8 | Nativo HTP |
|---|---:|---|---|---|---|
| mf | 10.000 | 57,89% / 79,74% | 57,63% / 79,56% | 57,63% / 79,56% | 57,63% / 79,56% |
| disjoint | 3.902 | 66,74% / 88,13% | 66,22% / 87,72% | 66,22% / 87,72% | 66,22% / 87,72% |
| topimages-confirm | 3.869 | 77,75% / 93,82% | 77,38% / 93,38% | 77,38% / 93,38% | 77,38% / 93,38% |

La perdida relativa de cada camino INT8 frente a FP32 es inferior a 1 punto porcentual. No se midio la validacion completa de ImageNet-1k.

Latencia end-to-end en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; incluye decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creacion de contexto; 10 calentamientos y 500 imagenes por ejecucion, mediana de cuatro p95):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,324 | 0,945 | 28,6% |
| tflite | 1,149 | 0,882 | 23,3% |
| native | 2,743 | 2,166 | 21,0% |

La referencia se reconstruyo desde el mismo checkpoint con el W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. La referencia mantiene E/S en float mientras este modelo usa E/S en bytes, por lo que la comparacion refleja artefactos desplegables con distintos presupuestos de optimizacion, no algoritmos de cuantizacion aislados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 10 MiB de pesos por artefacto; el consumo total de memoria es minimo y cabe en cualquier dispositivo con unos pocos cientos de MiB libres.
- GPU recomendadas: no requiere GPU; los caminos soportados son CPU (ONNX Runtime, LiteRT) y DSP/NPU Qualcomm HTP (QCS8550).
- Cabe en GPU consumer: si, aunque no es su objetivo; el modelo es lo bastante pequeno para ejecutarse en CPU en cualquier portatil.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y QNN delegate), y ejecucion nativa con `qnn-net-run` y `libQnnHtp.so` en Linux aarch64 (QAIRT 2.47.0.260601114230).
- Latencia y throughput: p95 de 0,945 ms (ONNX), 0,882 ms (TFLite) y 2,166 ms (nativo) en QCS8550 HTP con el pipeline end-to-end descrito; no se reporta throughput en imagenes por segundo.
- Entorno de referencia: Python 3.12 sobre Linux; para ejecucion nativa se requiere el layout del paquete y `RUNTIME_DIR` con las librerias de runtime y DSP de Qualcomm, suministradas aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet14t-c3 INT8 (este) | no disponible (base `timm/resnet14t.c3_in1k`) | 224x224 RGB | 57,63% Top-1 en ImageNetV2 mf (INT8) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| `timm/resnet14t.c3_in1k` (FP32) | no disponible | 224x224 RGB | 57,89% Top-1 en ImageNetV2 mf (FP32) | Apache-2.0 | Hugging Face, safetensors |
| Referencia W8A8 de Qualcomm AI Hub | no disponible | 224x224 RGB | no disponible en la informacion | no disponible | reconstruida por el autor, no publicada |

No se dispone de comparativas con otros clasificadores (por ejemplo, MobileNet o EfficientNet) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no detecta objetos, no genera texto ni soporta otras tareas de vision.
- La evaluacion se hizo sobre subconjuntos de ImageNetV2, no sobre la validacion completa de ImageNet-1k; el solapamiento con el preentrenamiento es desconocido y el preprocesado difiere del usado en los benchmarks del paper original.
- La precision absoluta es moderada (57,63% Top-1 en el split mf); no es adecuada para tareas que requieran alta exactitud sin un modelo mayor o fine-tuning.
- La cuantizacion INT8 introduce una perdida de hasta 1 punto porcentual frente a FP32 segun los splits medidos.
- El camino nativo QNN esta verificado unicamente en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras plataformas no estan validadas.
- La ejecucion nativa requiere runtime y librerias DSP de Qualcomm suministradas aparte, con el layout de paquete intacto.
- Las etiquetas de ImageNet proceden de WordNet y tienen su propia licencia (`THIRD_PARTY_LICENSES.txt`), distinta de la Apache-2.0 del modelo.
- No se reportan sesgos especificos ni riesgos de alucinacion (no es un modelo generativo), pero si los sesgos propios de ImageNet en la taxonomia de clases.
- El repositorio figura con 0,0 GB de tamano y 83 descargas en el momento de la consulta; la disponibilidad de los ficheros de runtime externos no esta garantizada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anan19990108/resnet14t-c3-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet14t.c3_in1k
- Checkpoint original: https://huggingface.co/timm/resnet14t.c3_in1k/resolve/15ea3e684c1f0556386e3164b03eb789d0e856f2/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/resnet14t.c3_in1k/blob/15ea3e684c1f0556386e3164b03eb789d0e856f2/README.md
- ONNX: https://huggingface.co/anan19990108/resnet14t-c3-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/resnet14t-c3-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN context: https://huggingface.co/anan19990108/resnet14t-c3-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
