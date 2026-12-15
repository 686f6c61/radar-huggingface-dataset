# anan19990108/resnet26d-bt-int8-onnx-tflite-qnn

## Resumen

ResNet26d-bt INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes `timm/resnet26d.bt_in1k`, publicada por el usuario anan19990108. Se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm. El modelo clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet, con pesos y activaciones de 8 bits.

La relevancia de esta ficha radica en su orientación a despliegue en el borde: los tres artefactos pesan en torno a 15,5 MiB, incluyen la normalización dentro del propio modelo y aceptan píxeles RGB en bruto como entrada, lo que simplifica la integración en pipelines de inferencia en dispositivos con recursos limitados. El autor proporciona mediciones de precisión y latencia sobre el HTP de un QCS8550, comparando frente a FP32 y frente a una referencia reconstruida con la cuantización por defecto de Qualcomm AI Hub.

La arquitectura subyacente es una ResNet de 26 capas con cuello de botella y entrenamiento con receta "bt" (bag of tricks) sobre ImageNet-1k. No es un modelo generativo ni multimodal: es un clasificador de imágenes puro, por lo que su utilidad se limita a tareas de visión por computador clásicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-26d (red neuronal convolucional con bloques bottleneck) |
| Parametros totales | no disponible (peso de cada artefacto cuantizado: ~15,5 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (context.bin) |

## Arquitectura y entrenamiento

El modelo base es `timm/resnet26d.bt_in1k`, una ResNet de 26 capas con cuello de botella entrenada con la receta "bag of tricks" de la librería `timm` sobre ImageNet-1k. El checkpoint original se encuentra en formato safetensors y el autor lo ha cuantizado de forma independiente a INT8 para tres runtimes distintos.

La cuantización es W8A8 (8 bits en pesos y activaciones) y se ha aplicado con la herramienta de Qualcomm AI Hub usando un conjunto de calibración de 400 imágenes, según se detalla en la model card. A diferencia de la referencia por defecto de AI Hub, esta versión mantiene E/S de tipo byte en lugar de E/S en coma flotante, y el autor indica que la comparación de latencia mide artefactos desplegables con presupuestos de optimización distintos, no algoritmos de cuantización aislados. No se dispone de información sobre el número de tokens de entrenamiento (no aplica) ni sobre si hubo etapas de ajuste adicionales tras la cuantización.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 píxeles.
- Devuelve los cinco identificadores de clase principales, sus etiquetas y probabilidades cuantizadas.
- Normalización integrada en el modelo: la entrada son píxeles RGB en bruto (NCHW para ONNX/nativo, NHWC con signo para TFLite).
- Ejecución en CPU mediante ONNX Runtime y LiteRT, y en acelerador HTP de Qualcomm mediante QNN.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el artefacto TFLite de 15,70 MiB se integra en aplicaciones Android o Linux embebido con LiteRT y clasifica recortes de 224x224 sin necesidad de preprocesado de normalización externo.
- Inferencia acelerada en hardware Qualcomm: el contexto QNN para HTP (QCS8550) permite ejecutar el clasificador con latencias p95 en torno a 1-2,3 ms por imagen, adecuado para cámaras industriales o robótica con requisitos de tiempo real.
- Filtrado y etiquetado automático de catálogos de imágenes: en pipelines de ingesta se puede usar ONNX en CPU para asignar una clase ImageNet a cada imagen y alimentar sistemas de búsqueda o moderación básica.
- Detección de contenido en el borde sin conexión: al caber en memoria y no requerir red, sirve para preclasificar capturas en dispositivos con conectividad intermitente antes de subirlas a un servidor.
- Prototipado de pipelines de visión con cuantización: los tres formatos permiten comparar precisión y latencia entre ONNX, TFLite y QNN sobre el mismo checkpoint antes de comprometerse con un runtime.
- Módulo de clasificación dentro de sistemas mayores: al aceptar píxeles en bruto y devolver probabilidades cuantizadas, se puede encadenar detrás de un detector de objetos para clasificar cada recorte detectado en una aplicación de videovigilancia o control de calidad.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (recorte bilineal de 224 píxeles, comparando FP32 con los tres caminos HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 63,50% / 84,85% | 63,68% / 84,68% | 63,68% / 84,68% | 63,68% / 84,68% |
| disjoint | 3.902 | 72,73% / 91,82% | 72,76% / 91,44% | 72,76% / 91,44% | 72,76% / 91,44% |
| topimages-confirm | 3.869 | 80,98% / 96,23% | 81,08% / 96,28% | 81,08% / 96,28% | 81,08% / 96,28% |

El autor indica que la pérdida relativa de cada camino cuantizado está dentro de 1 punto porcentual respecto a FP32, que el preprocesado difiere de los benchmarks del publicador/paper y que no se midió la validación completa de ImageNet-1k.

Latencia en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), p95 en milisegundos, extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5 (excluye E/S de fichero, carga y creación de contexto):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,495 | 1,095 | 26,8% |
| tflite | 1,237 | 0,955 | 22,8% |
| nativo | 2,996 | 2,347 | 21,7% |

La referencia se reconstruyó desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm.

## Requisitos de hardware

- VRAM/RAM de inferencia: cada artefacto ocupa en torno a 15,5 MiB, por lo que la huella de memoria es mínima y cabe en cualquier dispositivo con unos pocos cientos de MiB libres.
- GPU recomendadas: no aplica GPU de escritorio; el diseño apunta a CPU (ONNX Runtime, LiteRT) y al HTP de Qualcomm (QCS8550 con QAIRT 2.47.0.260601114230).
- Cabe en GPU de consumo: no se han publicado pruebas en GPU de consumo; el modelo está pensado para CPU y aceleradores de borde.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT (CPU y delegado QNN en Linux), y ejecución nativa con `qnn-net-run` y `libQnnHtp.so` en Linux aarch64.
- Latencia y throughput estimados: p95 de 0,955 ms (TFLite), 1,095 ms (ONNX) y 2,347 ms (nativo) en QCS8550 HTP, según las mediciones del autor; no se publican cifras de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ResNet26d-bt INT8) | no disponible (~15,5 MiB cuantizado) | 224x224 RGB | ImageNetV2 mf Top-1 63,68% | Apache-2.0 | ONNX, TFLite, QNN |
| `timm/resnet26d.bt_in1k` (FP32) | no disponible | 224x224 RGB | ImageNetV2 mf Top-1 63,50% | Apache-2.0 | PyTorch safetensors |
| Referencia AI Hub W8A8 (mismo checkpoint) | no disponible | 224x224 RGB | no disponible (comprobada en 500 imágenes de diagnóstico) | no disponible | QNN |

No se dispone de comparativas con otros clasificadores cuantizados de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes exclusivamente: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica como tal, pero sí de clasificación errónea fuera de la distribución de ImageNet-1k; las probabilidades cuantizadas pueden ser engañosas en imágenes ambiguas.
- El preprocesado usado en las mediciones difiere de los benchmarks del publicador/paper y el solapamiento con el conjunto de pretraining es desconocido.
- No se midió la validación completa de ImageNet-1k; las cifras de precisión provienen de subconjuntos de ImageNetV2.
- La comparación de latencia se hace contra una referencia reconstruida por el autor, no contra un modelo publicado por Qualcomm, y mide artefactos con presupuestos de optimización distintos.
- El camino nativo QNN requiere el runtime de Qualcomm (`qnn-net-run`, `libQnnHtp.so` y librerías de DSP) suministrado aparte, y está probado solo en QCS8550 HTP con QAIRT 2.47.0.260601114230.
- Las etiquetas de ImageNet están sujetas a la licencia de WordNet, incluida en `THIRD_PARTY_LICENSES.txt`.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución indicada en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet26d.bt_in1k
- Checkpoint original: https://huggingface.co/timm/resnet26d.bt_in1k/resolve/56e8d0a94adb195dfff8525f3eac6b5f415d4444/model.safetensors
- ONNX: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx
- TFLite: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite
- QNN context: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin
- Detalles de evaluación: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet26d-bt-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
