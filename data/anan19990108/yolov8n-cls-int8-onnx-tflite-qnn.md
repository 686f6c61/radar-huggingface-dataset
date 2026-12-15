# anan19990108/yolov8n-cls-int8-onnx-tflite-qnn

## Resumen

Este repositorio contiene una versión cuantizada a INT8 del clasificador YOLOv8n de Ultralytics, distribuida en tres formatos de despliegue: ONNX, TFLite y un contexto nativo compilado para el acelerador HTP de Qualcomm. El modelo clasifica recortes RGB de 224 × 224 píxeles en las 1.000 clases de ImageNet y está orientado a inferencia en dispositivos con NPU Qualcomm (por ejemplo, QCS8550 con Linux AArch64), donde se han medido latencias de extremo a extremo por debajo de 1 ms en el percentil 95 con los delegados QNN.

El autor, anan19990108, publica los pesos derivados del checkpoint oficial `yolov8n-cls.pt` de Ultralytics bajo licencia AGPL-3.0, junto con los scripts de evaluación, calibración y reconstrucción. La relevancia de esta ficha radica en que ofrece una comparativa reproducible entre tres runtimes cuantizados (ONNX Runtime con QNN EP, LiteRT con delegado QNN y QNN nativo) frente a una línea base FP32 y frente al flujo W8A8 por defecto de Qualcomm AI Hub, con métricas medidas sobre un conjunto de validación de Imagenette.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv8n de clasificación (variante clasificadora de Ultralytics) |
| Parametros totales | No disponible (tamaño de los artefactos: 2,68 MiB ONNX, 2,73 MiB TFLite, 2,76 MiB contexto QNN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones), exportación FP32 de referencia |
| Idiomas soportados | No disponible (clasificación de imágenes, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto nativo QNN (`context.bin`) |

## Arquitectura y entrenamiento

El modelo es la variante de clasificación de YOLOv8n, una red convolucional ligera de la familia Ultralytics que en esta tarea actúa como clasificador de imagen completa (no detector). La entrada es un recorte RGB de 224 × 224 píxeles y la salida es una distribución de probabilidad sobre las 1.000 clases de ImageNet. El repositorio no documenta el proceso de entrenamiento original del checkpoint, que procede del release oficial de Ultralytics (`yolov8n-cls.pt`, versión 8.4.0).

La aportación técnica del repositorio es la cadena de cuantización y compilación: se parte de los pesos FP32, se calibra con 400 imágenes de entrenamiento y se generan tres artefactos INT8 equivalentes funcionalmente. El ONNX acepta entradas de bytes sin signo; el TFLite es INT8 con signo; el contexto QNN está compilado para QCS8550 sobre Linux AArch64 con QAIRT 2.47.0. El repositorio incluye `config.json` con el orden de clases, reglas de redimensionado y recorte, layouts de tensores y codificación de probabilidades, además de un ejemplo de reconstrucción con las huellas de los checkpoints y los programas de compilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 × 224.
- Inferencia cuantizada INT8 en tres runtimes: ONNX Runtime (con QNN EP), LiteRT (con delegado QNN) y QNN nativo sobre HTP.
- Ejecución en CPU (ejemplo ONNX) y en NPU Qualcomm HTP (delegados QNN y contexto nativo).
- Salida de las cinco etiquetas con mayor puntuación en el ejemplo de referencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde con NPU Qualcomm: el contexto nativo QNN permite ejecutar la inferencia sobre el HTP de un QCS8550 con latencias p95 de 1,921 ms (JPEG a Top-5), adecuado para cámaras industriales o dispositivos IoT con presupuesto de latencia estricto.
- Filtrado previo en pipelines de visión: usar el clasificador como etapa rápida de descarte de recortes antes de un detector o un modelo mayor, aprovechando su tamaño de 2,7 MiB y su coste de inferencia sub-milisegundo con delegados QNN.
- Clasificación en dispositivos Linux AArch64 con LiteRT: el artefacto TFLite con delegado QNN alcanza 0,664 ms p95 en el conjunto de comparación, útil para aplicaciones Android/Linux embebido que ya usan LiteRT.
- Validación de cadenas de cuantización: el repositorio incluye scripts de calibración, evaluación y reconstrucción que sirven como referencia reproducible para comparar flujos W8A8 frente al flujo por defecto de Qualcomm AI Hub.
- Prototipado en CPU con ONNX Runtime: el ejemplo `examples/classify.py` ejecuta el modelo en CPU y devuelve las cinco etiquetas principales, útil para pruebas locales sin hardware Qualcomm.
- Benchmarking de runtimes en borde: los datos de latencia y precisión publicados permiten comparar ONNX QNN EP, TFLite QNN delegate y QNN nativo en la misma placa y con la misma afinidad de CPU.

## Benchmarks y rendimiento

Mediciones sobre 500 JPEG de validación de Imagenette (50 por clase, 10 clases):

| Modelo / runtime | Top-1 | Top-5 |
|---|---:|---:|
| FP32 (exportación de referencia) | 66,4 % | 87,4 % |
| ONNX INT8 | 67,8 % | 87,0 % |
| TFLite INT8 | 67,8 % | 87,0 % |
| QNN nativo INT8 | 67,8 % | 87,0 % |

Mediciones de extremo a extremo sobre el conjunto original de 500 imágenes:

| Modelo / runtime | Top-1 | Top-5 |
|---|---:|---:|
| FP32 | 63,0 % | 87,8 % |
| Cada runtime cuantizado | 66,2 % | 86,8 % |

Latencias p95 de JPEG a Top-5 (misma placa Linux, mismo orden de imágenes y afinidad de CPU; el grafo neuronal en HTP, decodificación JPEG, recorte y ranking en host; excluye lectura de ficheros e inicialización del modelo):

| Runtime | JPEG a Top-5 p95 | Baseline Qualcomm por defecto p95 |
|---|---:|---:|
| TFLite QNN delegate | 0,664 ms | 0,748 ms |
| ONNX QNN EP | 0,693 ms | 0,854 ms |
| QNN nativo | 1,921 ms | 2,250 ms |

La línea base es una reconstrucción del flujo W8A8 por defecto de Qualcomm AI Hub a partir de los mismos pesos y 400 imágenes de entrenamiento. Las métricas de precisión cubren las diez clases de Imagenette, aunque las predicciones abarcan las 1.000 etiquetas de ImageNet.

## Requisitos de hardware

- VRAM/RAM: los artefactos ocupan entre 2,68 y 2,76 MiB, por lo que la huella de memoria del modelo es mínima; el consumo real depende del runtime y del búfer de entrada (224 × 224 × 3).
- GPU/NPU recomendadas: Qualcomm QCS8550 con HTP para el contexto nativo QNN (QAIRT 2.47.0, Linux AArch64); cualquier CPU para el ejemplo ONNX; dispositivos con delegado QNN para LiteRT y ONNX Runtime.
- Cabe en GPU de consumo y en dispositivos embebidos sin problema por tamaño; no se han publicado requisitos específicos de GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (CPU o QNN EP), LiteRT (`ai-edge-litert`) con delegado QNN, y QNN nativo con `qnn-net-run`.
- Latencia y throughput: p95 de 0,664 ms (TFLite QNN delegate), 0,693 ms (ONNX QNN EP) y 1,921 ms (QNN nativo) en el conjunto de comparación; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n-cls INT8 (este repo) | No disponible (artefactos de ~2,7 MiB) | Imagen 224 × 224 RGB, 1.000 clases | 67,8 % Top-1 / 87,0 % Top-5 en Imagenette (INT8) | AGPL-3.0 | Hugging Face, ONNX/TFLite/QNN |
| YOLOv8n-cls FP32 (Ultralytics) | No disponible | Imagen 224 × 224 RGB | 66,4 % Top-1 / 87,4 % Top-5 en Imagenette (FP32, según este repo) | AGPL-3.0 | GitHub Ultralytics |
| Flujo W8A8 Qualcomm AI Hub (línea base) | No disponible | Imagen 224 × 224 RGB | Latencia p95 de 0,748 ms (TFLite) y 0,854 ms (ONNX) según este repo | No disponible | Qualcomm AI Hub |

No se han publicado comparativas con otros clasificadores de la misma categoría (por ejemplo, MobileNet o ResNet cuantizados) en la información disponible.

## Limitaciones y advertencias

- Las métricas de precisión publicadas cubren únicamente las diez clases de Imagenette, no las 1.000 clases de ImageNet; el rendimiento fuera de esas clases no está medido en el repositorio.
- El conjunto de evaluación es pequeño (500 imágenes) y no se reportan intervalos de confianza ni varianza entre ejecuciones.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red y redistribución; para uso comercial conviene revisar la licencia de Ultralytics y la compatibilidad con el producto.
- El contexto nativo QNN está compilado específicamente para QCS8550, Linux AArch64 y QAIRT 2.47.0; no es portable a otras plataformas sin recompilación.
- El modelo es un clasificador de imagen puro: no tiene capacidades de lenguaje, tool calling ni agentes, por lo que no debe evaluarse con criterios de modelos generativos.
- No se documentan sesgos del checkpoint original de Ultralytics ni riesgos de alucinación (no aplica a clasificación), pero tampoco se analiza el comportamiento ante dominios fuera de ImageNet.
- El repositorio tiene un tamaño declarado de 0,0 GB y muy pocas descargas (32) y likes (0); la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov8n-cls-int8-onnx-tflite-qnn
- Checkpoint origen Ultralytics: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Descarga ONNX: https://huggingface.co/anan19990108/yolov8n-cls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/yolov8n-cls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov8n-cls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
