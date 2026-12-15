# anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn

## Resumen

El repositorio `anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn` contiene una version cuantizada a int8 del clasificador de imagenes SE-ResNet50 con receta de entrenamiento RA2, originalmente publicado en `timm` como `seresnet50.ra2_in1k`. El autor, `anan19990108`, distribuye tres artefactos de despliegue equivalentes: un modelo ONNX, un modelo TFLite y un contexto nativo QNN para el HTP de Qualcomm, todos con pesos y activaciones de 8 bits.

El modelo clasifica un recorte RGB de 224x224 en las 1.000 clases de ImageNet-1k. Su relevancia practica radica en que permite ejecutar inferencia de clasificacion de imagenes en dispositivos edge con aceleracion NPU (Qualcomm QCS8550 HTP) manteniendo una perdida de precision inferior a 1 punto porcentual respecto al modelo FP32 de referencia, segun las mediciones del propio autor.

El repositorio ocupa aproximadamente 0,1 GB y los tres artefactos pesan entre 27,26 MiB y 27,93 MiB. La licencia es Apache-2.0 y el pipeline declarado es `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet50 (ResNet con Squeeze-and-Excitation) con receta RA2 |
| Parametros totales | no disponible (el checkpoint base `timm/seresnet50.ra2_in1k` ronda los 28 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | int8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (clasificacion de imagenes, etiquetas en ingles via WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (context.bin) |

## Arquitectura y entrenamiento

El modelo es una SE-ResNet50, es decir, una ResNet-50 con bloques Squeeze-and-Excitation que recalibran canales mediante atencion. El checkpoint base `timm/seresnet50.ra2_in1k` fue entrenado con la receta RA2 (RandAugment mas regularizacion) sobre ImageNet-1k. La informacion disponible no detalla el numero exacto de tokens, epocas, composicion del dataset ni si se aplico RLHF o DPO, que no aplican en un clasificador de vision supervisado.

La innovacion tecnica del repositorio es la cuantizacion W8A8 (8 bits en pesos y activaciones) con tres formatos de despliegue: ONNX para CPU y QNN EP en Linux, TFLite para LiteRT y delegado QNN, y un contexto QNN nativo para el HTP de QCS8550 con QAIRT 2.47.0.260601114230. El modelo incorpora la normalizacion en su interior, de modo que la entrada son pixeles RGB en bruto: NCHW para ONNX y nativo, y NHWC con signo para TFLite. El autor indica que la calibracion se hizo con un conjunto de 400 imagenes y que la referencia de comparacion es un rebuild con W8A8 por defecto de Qualcomm AI Hub, no un modelo publicado por Qualcomm.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k a partir de un recorte RGB de 224x224.
- Inferencia cuantizada int8 con pesos y activaciones de 8 bits.
- Ejecucion en CPU mediante ONNX Runtime y LiteRT, y en NPU mediante el HTP de Qualcomm (QCS8550).
- Tres formatos de despliegue intercambiables: ONNX, TFLite y contexto QNN nativo.
- Preprocesado de normalizacion integrado en el grafo: la entrada son bytes RGB en bruto.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking ni capacidades de vision generativa: es un clasificador, no un modelo generativo.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge con NPU Qualcomm: el contexto QNN nativo se ejecuta en el HTP de QCS8550 con una latencia p95 de 3,173 ms por imagen (incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5), lo que lo hace adecuado para pipelines de camara en tiempo real.
- Filtrado y etiquetado masivo de catalogos de imagenes en servidor CPU: el artefacto ONNX de 27,49 MiB se ejecuta con ONNX Runtime en CPU Linux sin necesidad de GPU, con una perdida de precision inferior a 1 punto porcentual frente a FP32.
- Aplicaciones moviles Android con LiteRT: el artefacto TFLite de 27,93 MiB con entrada NHWC con signo se integra en apps moviles mediante LiteRT y el delegado QNN en Linux.
- Sistemas de vision embebidos en robots o camaras industriales: la ventana de latencia p95 de 1,433 ms en TFLite y 1,896 ms en ONNX permite procesar decenas de imagenes por segundo en el dispositivo.
- Clasificacion previa en pipelines de moderacion de contenido: el modelo sirve como primera etapa de filtrado por clase ImageNet antes de modelos mas costosos, reduciendo el coste computacional.
- Prototipado rapido de clasificadores: al estar cuantizado y con normalizacion integrada, permite validar un pipeline de inferencia completo con los scripts `examples/infer.py` sin reentrenar ni recalibrar.
- Benchmarking de despliegue en NPU: el repositorio incluye mediciones ABBABAAB con 500 imagenes por ejecucion, util para comparar latencias entre ONNX, TFLite y QNN nativo en el mismo hardware.

## Benchmarks y rendimiento

Precision del autor sobre ImageNetV2 (recorte bilineal de 224 pixeles, misma preprocesado para FP32 y las tres rutas HTP):

| Split ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 68,27% / 88,46% | 68,16% / 88,11% | 68,16% / 88,11% | 68,16% / 88,11% |
| disjoint | 3.902 | 76,55% / 94,64% | 76,73% / 94,49% | 76,73% / 94,49% | 76,73% / 94,49% |
| topimages-confirm | 3.869 | 84,65% / 97,52% | 84,67% / 97,57% | 84,67% / 97,57% | 84,67% / 97,57% |

Latencia medida en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 (p95, mediana de 4 valores p95 por brazo, 10 calentamientos y 500 imagenes por ejecucion, orden ABBABAAB):

| Runtime | p95 referencia por defecto (ms) | p95 este modelo (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 2,288 | 1,896 | 17,1% |
| tflite | 1,704 | 1,433 | 15,9% |
| nativo | 4,966 | 3,173 | 36,1% |

El autor advierte de que la referencia es un rebuild con W8A8 por defecto de Qualcomm AI Hub sobre el mismo checkpoint y el mismo conjunto de calibracion de 400 imagenes, no un modelo publicado por Qualcomm; la comparacion mide artefactos desplegables con distintos presupuestos de optimizacion local, no algoritmos de cuantizacion aislados. No se midio la validacion completa de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explicito; los artefactos pesan entre 27,26 MiB y 27,93 MiB, por lo que la huella en memoria es muy reducida (del orden de decenas de MiB).
- GPU recomendadas: no disponible; el modelo esta orientado a CPU (ONNX Runtime, LiteRT) y a NPU Qualcomm (HTP de QCS8550), no a GPU de escritorio.
- Cabe en GPU consumer: no disponible como dato explicito; por tamano cabe en cualquier GPU consumer, aunque no es el objetivo del despliegue.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT con delegado QNN, y QNN nativo con `qnn-net-run`, `libQnnHtp.so` y librerias de runtime/DSP del target (QAIRT 2.47.0.260601114230). Los scripts de ejemplo requieren Python 3.12 en Linux.
- Latencia y throughput estimados: p95 de 1,896 ms (ONNX), 1,433 ms (TFLite) y 3,173 ms (nativo) en QCS8550 HTP, incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creacion de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn` | no disponible (base ~28 M) | no aplica (224x224 RGB) | 68,16% Top-1 en ImageNetV2 mf | Apache-2.0 | Hugging Face, 61 descargas |
| `timm/seresnet50.ra2_in1k` (FP32) | no disponible (base ~28 M) | no aplica | 68,27% Top-1 en ImageNetV2 mf | Apache-2.0 | Hugging Face |
| Rebuild W8A8 por defecto de Qualcomm AI Hub | no disponible | no aplica | no disponible (solo 500 imagenes de diagnostico) | no disponible | no disponible |

No se han publicado en la informacion disponible comparativas con otros clasificadores cuantizados (por ejemplo, MobileNetV3 int8 o EfficientNet-Lite) ni datos de MMLU, HumanEval o GSM8K, que no aplican a un clasificador de vision.

## Limitaciones y advertencias

- Solo clasifica imagenes en las 1.000 clases de ImageNet-1k; no genera texto ni soporta otras tareas.
- La precision se midio sobre splits de ImageNetV2, no sobre la validacion completa de ImageNet-1k; el solapamiento con el preentrenamiento es desconocido, segun el autor.
- El preprocesado difiere de los benchmarks del publicador y del paper, por lo que los numeros no son directamente comparables con la model card original.
- La cuantizacion int8 introduce una perdida de precision de hasta 1 punto porcentual frente a FP32 en los splits medidos.
- El contexto QNN nativo depende de QAIRT 2.47.0.260601114230, Linux aarch64 y el HTP de QCS8550; no es portable a otros SoC sin reconstruccion.
- Las librerias de runtime y DSP del target (`qnn-net-run`, `libQnnHtp.so`, runtime/DSP) se suministran por separado y no forman parte del repositorio.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas WordNet tienen su propia licencia, documentada en `THIRD_PARTY_LICENSES.txt`.
- No se han documentado sesgos especificos del modelo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en clases ambiguas o fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/seresnet50.ra2_in1k
- Checkpoint original: https://huggingface.co/timm/seresnet50.ra2_in1k/resolve/8118272381463a53463a4f6e34af166bffc83555/model.safetensors
- README del modelo base (pin): https://huggingface.co/timm/seresnet50.ra2_in1k/blob/8118272381463a53463a4f6e34af166bffc83555/README.md
- ONNX: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN context: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensores: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Detalles de evaluacion: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/seresnet50-ra2-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
