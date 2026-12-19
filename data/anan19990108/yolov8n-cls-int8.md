# anan19990108/yolov8n-cls-int8

## Resumen

`anan19990108/yolov8n-cls-int8` es un export cuantizado a INT8 del checkpoint de clasificacion `yolov8n-cls` de Ultralytics, publicado por el usuario anan19990108. El paquete incluye tres artefactos equivalentes: un modelo ONNX con entradas de byte sin signo, un modelo TFLite INT8 con signo y un contexto nativo compilado para Qualcomm Linux (HTP de QCS8550). El modelo clasifica recortes RGB de 224 x 224 en las 1.000 clases de ImageNet.

El interes practico del paquete es que ofrece un clasificador de 2,7 MiB con cuantizacion INT8 lista para ejecutarse en aceleradores NPU de Qualcomm (QNN EP, delegate de LiteRT y contexto nativo), con mediciones publicadas de latencia extremo a extremo sobre placa Linux. La cuantizacion no degrada la precision frente al export FP32 en el conjunto evaluado: ambos alcanzan valores muy proximos en Top-1 y Top-5 sobre Imagenette.

Es relevante para desarrolladores que necesitan inferencia de clasificacion de imagenes en dispositivos con recursos limitados (edge, movil, IoT industrial) y quieren comparar rutas de despliegue ONNX/TFLite/QNN sin reentrenar ni recalibrar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv8n en tarea de clasificacion (YOLOv8n-cls) |
| Parametros totales | no disponible (pesos INT8 de 2,68-2,76 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | INT8 (ONNX con entrada uint8, TFLite INT8 con signo, contexto QNN) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN nativo (`context.bin`) |

Datos adicionales del paquete:

| Artefacto | Tamano | Runtime |
|---|---|---|
| `onnx/model.onnx` | 2,68 MiB | ONNX Runtime, probado con QNN EP en Linux |
| `tflite/model.tflite` | 2,73 MiB | LiteRT, probado con delegate QNN en Linux |
| `qnn/linux-aarch64-htp/context.bin` | 2,76 MiB | QNN nativo en QCS8550, QTI Linux AArch64, QAIRT 2.47.0 |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n configurado como clasificador (`yolov8n-cls`), derivado del checkpoint oficial de Ultralytics v8.4.0. La salida es un vector de 1.000 clases de ImageNet a partir de un recorte RGB de 224 x 224; el pipeline de preprocesado (redimensionado y recorte) y el orden de clases estan documentados en `config.json` del repositorio.

La cuantizacion a INT8 se realizo con 400 imagenes de calibracion, segun la model card. El autor indica que las modificaciones especificas del clasificador y los pesos se distribuyen bajo AGPL-3.0, y que las huellas de los checkpoints, las entradas de calibracion y los programas de compilacion correspondientes estan en `examples/rebuild/README.md`. No se detalla en la informacion disponible el numero de tokens ni el dataset de entrenamiento original (heredado de Ultralytics), ni si hubo tecnicas de ajuste posteriores.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224.
- Inferencia cuantizada INT8 con tres rutas de ejecucion: ONNX Runtime (CPU o QNN EP), LiteRT/TFLite (con delegate QNN) y QNN nativo sobre HTP de Qualcomm.
- Entrada ONNX de byte sin signo y TFLite INT8 con signo, con codificacion de probabilidades documentada en `config.json`.
- Ejecucion en dispositivos Linux AArch64 con NPU Qualcomm (QCS8550, QAIRT 2.47.0).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Clasificacion en el borde (edge) sobre dispositivos Qualcomm: el contexto QNN nativo permite ejecutar la inferencia en el HTP con latencias p95 de 1,921 ms (JPEG a Top-5) en la placa medida, adecuado para inspeccion visual en tiempo real sin GPU.
- Filtrado rapido de imagenes en pipelines de datos: con 2,7 MiB de pesos y latencias sub-2 ms, se puede etiquetar grandes lotes de recortes antes de un modelo mayor o de un revisor humano.
- Clasificacion en movil o IoT industrial: el modelo TFLite INT8 con delegate QNN encaja en dispositivos con memoria muy limitada y aceleracion NPU.
- Control de calidad en linea de produccion: clasificar piezas o productos en camaras industriales con latencia p95 inferior a 1 ms en la ruta TFLite QNN delegate.
- Prototipado y validacion de despliegue: el paquete incluye ejemplos (`examples/classify.py`, `examples/run-native.sh`) para comparar ONNX, TFLite y QNN nativo con el mismo conjunto de imagenes.
- Clasificacion previa en sistemas de vision compuestos: usar el clasificador como etapa barata para descartar o priorizar imagenes antes de un detector o un modelo generativo.
- Benchmark de cuantizacion en hardware Qualcomm: el repositorio publica resultados de evaluacion (`evaluation/results.json`) y un flujo de reconstruccion (`examples/rebuild/`) util para reproducir la comparativa FP32 frente a INT8.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 JPEG de validacion de Imagenette (50 por clase, 10 clases):

| Modelo / runtime | Top-1 | Top-5 |
|---|---:|---:|
| FP32 export | 66,4% | 87,4% |
| ONNX INT8 | 67,8% | 87,0% |
| TFLite INT8 | 67,8% | 87,0% |
| QNN nativo | 67,8% | 87,0% |

Evaluacion extremo a extremo sobre el conjunto original de 500 imagenes:

| Modelo / runtime | Top-1 | Top-5 |
|---|---:|---:|
| FP32 export | 63,0% | 87,8% |
| ONNX INT8 | 66,2% | 86,8% |
| TFLite INT8 | 66,2% | 86,8% |
| QNN nativo | 66,2% | 86,8% |

Latencias medidas en Linux (JPEG a Top-5, p95) frente a una linea base reconstruida del flujo W8A8 por defecto de Qualcomm AI Hub:

| Runtime | JPEG a Top-5 p95 | Baseline Qualcomm p95 |
|---|---:|---:|
| TFLite QNN delegate | 0,664 ms | 0,748 ms |
| ONNX QNN EP | 0,693 ms | 0,854 ms |
| QNN nativo | 1,921 ms | 2,250 ms |

Notas de la medicion: ambas ramas usaron la misma placa Linux, el mismo orden de imagenes y la misma afinidad de CPU; el grafo neuronal se ejecuto en HTP y la decodificacion JPEG, el recorte y el ranking en el host. Los tiempos excluyen lecturas de fichero e inicializacion del modelo. Las metricas de precision cubren solo las diez clases de Imagenette, aunque las predicciones cubren las 1.000 etiquetas de ImageNet. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: al tratarse de un modelo de 2,68-2,76 MiB, cabe en cualquier dispositivo; no requiere GPU dedicada.
- GPU recomendadas: no aplica; el modelo esta orientado a CPU y NPU Qualcomm (HTP de QCS8550). No se han publicado mediciones en GPU NVIDIA o AMD.
- Consumer GPU: no es el objetivo del paquete; puede ejecutarse en ONNX Runtime sobre CPU de cualquier portatil.
- Opciones de despliegue: ONNX Runtime (CPU o QNN EP), LiteRT/TFLite (con delegate QNN), QNN nativo con `qnn-net-run` y runtime QAIRT 2.47.0 en Linux AArch64.
- Latencia y throughput: p95 de 0,664 ms (TFLite QNN delegate), 0,693 ms (ONNX QNN EP) y 1,921 ms (QNN nativo) de JPEG a Top-5 en la placa medida; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `anan19990108/yolov8n-cls-int8` | no disponible (INT8 de 2,68-2,76 MiB) | 224 x 224 RGB | AGPL-3.0 | Hugging Face (ONNX, TFLite, QNN) |
| `yolov8n-cls.pt` (Ultralytics) | no disponible | 224 x 224 RGB | AGPL-3.0 | GitHub Ultralytics |
| Clasificadores ImageNet INT8 de Qualcomm AI Hub (linea base W8A8) | no disponible | no disponible | no disponible | Qualcomm AI Hub |

La comparativa se limita a las alternativas mencionadas en la informacion disponible: el checkpoint original de Ultralytics del que deriva y la linea base W8A8 de Qualcomm AI Hub reconstruida por el autor. No se dispone de datos de otros clasificadores comparables (por ejemplo, MobileNet o EfficientNet cuantizados) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de precision se realizo solo sobre las diez clases de Imagenette (500 imagenes); no hay medicion publicada sobre las 1.000 clases completas de ImageNet.
- El modelo clasifica recortes de 224 x 224; el preprocesado (redimensionado y recorte) debe replicarse exactamente segun `config.json` para obtener resultados comparables.
- Licencia AGPL-3.0: el uso comercial en productos distribuidos puede exigir cumplir obligaciones de copyleft; consultar la licencia de Ultralytics.
- El contexto QNN nativo esta compilado para QCS8550 con QAIRT 2.47.0 en Linux AArch64; no es portable a otras plataformas sin recompilar.
- Las latencias publicadas excluyen lectura de fichero e inicializacion del modelo y se midieron en una placa concreta; no son extrapolables a otros dispositivos.
- No hay informacion sobre sesgos del checkpoint original de Ultralytics ni sobre el dataset de entrenamiento en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en clases no representadas en la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8n-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolov8n-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov8n-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov8n-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint original Ultralytics: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
