# anan19990108/regnety-006-pycls-int8

## Resumen

RegNetY-006-pycls INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes `timm/regnety_006.pycls_in1k`, publicado por el usuario anan19990108. Clasifica recortes RGB de 224x224 píxeles en 1.000 clases de ImageNet y se distribuye en tres formatos listos para despliegue: ONNX, TFLite y un contexto nativo QNN para el HTP de Qualcomm (SoC QCS8550). La cuantización es W8A8 (pesos y activaciones en 8 bits) e incorpora la normalización dentro del propio grafo, aceptando píxeles RGB en bruto como entrada.

El modelo está pensado para inferencia en el borde (edge) sobre hardware con aceleración NPU/HTP, con tamaños de artefacto de entre 6,15 y 6,84 MiB. La model card reporta una pérdida de precisión inferior a 1 punto porcentual frente al modelo FP32 en tres particiones de ImageNetV2 y reducciones de latencia p95 del 20-27 % frente a una referencia reconstruida con la configuración W8A8 por defecto de Qualcomm AI Hub. Es relevante para quienes necesitan clasificación de imágenes de baja latencia en dispositivos con recursos limitados y quieren artefactos ya empaquetados sin pasar por el proceso de conversión y calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional de la familia RegNet con bloques Squeeze-and-Excitation), variante 006 |
| Parametros totales | no disponible (el checkpoint base `regnety_006.pycls_in1k` corresponde a la variante de ~6 M de parámetros; cifra exacta no indicada en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8: pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (6,15 MiB), TFLite (6,36 MiB), QNN context (6,84 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es RegNetY-006, una red convolucional de la familia RegNet con bloques de atención Squeeze-and-Excitation, procedente del checkpoint `timm/regnety_006.pycls_in1k` (preentrenado en ImageNet-1k). Sobre ese checkpoint se ha aplicado una cuantización de 8 bits para pesos y activaciones. La model card indica que la normalización está integrada en el modelo: la entrada son píxeles RGB en bruto, con formato NCHW para ONNX y nativo, y NHWC con signo para TFLite.

No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino adicionales. La calibración de la cuantización se realizó, según la model card, con un conjunto de 400 imágenes, aunque no se especifica su composición. Tampoco se documenta el algoritmo de cuantización concreto más allá de la referencia a la configuración W8A8 por defecto de Qualcomm AI Hub usada para construir el modelo de referencia comparativo.

## Capacidades

- Clasificación de imágenes: asigna uno de 1.000 IDs de clase de ImageNet a un recorte RGB de 224x224.
- Salida Top-5: los ejemplos incluidos devuelven cinco IDs de clase, etiquetas y probabilidades cuantizadas.
- Inferencia en tres backends: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux) y ejecución nativa sobre QNN HTP.
- Preprocesamiento integrado: normalización incluida en el grafo, entrada de píxeles RGB en bruto.
- Ejecución en dispositivo: soporte para el HTP de QCS8550 en Linux aarch64 con QAIRT 2.47.0.260601114230.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en el borde sobre SoC Qualcomm: el contexto QNN permite ejecutar la inferencia en el HTP de un QCS8550 con latencia p95 de 2,28 ms (medición end-to-end sin E/S de fichero), adecuado para cámaras o dispositivos IoT con NPU.
- Filtrado y etiquetado automático de fotos en aplicaciones móviles: con artefactos de ~6 MiB y entrada RGB en bruto, el modelo cabe en aplicaciones ligeras y evita reimplementar la normalización en el cliente.
- Pipelines de visión en servidores CPU sin GPU: la versión ONNX (6,15 MiB) se ejecuta con ONNX Runtime en CPU, útil para clasificar lotes de recortes en servicios backend de bajo coste.
- Prototipado rápido de clasificadores: al estar ya cuantizado y con etiquetas incluidas (`assets/labels.json`), sirve como línea base para validar un pipeline de clasificación antes de entrenar un modelo propio.
- Detección en dos etapas (detector + clasificador): como clasificador de recortes de 224x224, encaja como segunda etapa tras un detector de objetos para refinar la categoría de cada región.
- Monitorización de flujos de vídeo en dispositivos embebidos: la latencia sub-milisegundo en ONNX/TFLite sobre QCS8550 (p95 de 1,046 ms y 0,962 ms respectivamente) permite procesar fotogramas en tiempo real en hardware de borde.
- Evaluación comparativa de cuantización: los artefactos y los scripts de evaluación incluidos permiten reproducir la comparación FP32 frente a INT8 en ImageNetV2.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, misma preprocesado para FP32 y las tres rutas INT8):

| Partición ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 61,72 % / 83,23 % | 61,37 % / 82,75 % | 61,37 % / 82,75 % | 61,37 % / 82,75 % |
| disjoint | 3.902 | 69,53 % / 90,93 % | 68,96 % / 90,47 % | 68,96 % / 90,47 % | 68,96 % / 90,47 % |
| topimages-confirm | 3.869 | 79,43 % / 95,27 % | 79,35 % / 95,12 % | 79,35 % / 95,12 % | 79,35 % / 95,12 % |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), medida end-to-end incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto (10 calentamientos y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro valores p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,435 | 1,046 | 27,1 % |
| tflite | 1,208 | 0,962 | 20,4 % |
| nativo | 2,918 | 2,280 | 21,9 % |

La referencia se reconstruyó desde el mismo checkpoint con la configuración W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La model card advierte de que el preprocesado difiere de los benchmarks del paper/publicador, que el solapamiento con el preentrenamiento es desconocido y que no se midió la validación completa de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los artefactos pesan entre 6,15 y 6,84 MiB y están pensados para CPU o NPU/HTP. No se proporcionan cifras de memoria en tiempo de ejecución.
- GPU recomendadas: no se indica ninguna GPU; el objetivo declarado es CPU (ONNX Runtime, LiteRT) y NPU Qualcomm HTP.
- Ejecución en GPU de consumo: no documentada en la información disponible.
- Hardware validado: QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230 para la ruta nativa; CPU con ONNX Runtime y CPU con LiteRT para los otros dos formatos.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y delegado QNN) y `qnn-net-run` con las librerías `libQnnHtp.so` y runtime/DSP del target (suministradas aparte).
- Latencia y throughput: p95 de 1,046 ms (ONNX), 0,962 ms (TFLite) y 2,280 ms (nativo) en QCS8550 HTP según la tabla anterior. No se reporta throughput agregado.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; el paquete debe conservar su estructura de directorios en el target Linux para la inferencia nativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetY-006-pycls INT8 (este) | ~6 M (variante 006; cifra exacta no indicada) | 224x224 RGB | ImageNetV2 mf: 61,37 % Top-1 INT8 vs 61,72 % FP32 | MIT | ONNX, TFLite, QNN |
| `timm/regnety_006.pycls_in1k` (FP32) | ~6 M (variante 006) | 224x224 RGB | ImageNetV2 mf: 61,72 % Top-1 | MIT (según el modelo base) | safetensors (checkpoint original) |
| Referencia W8A8 Qualcomm AI Hub (reconstruida) | ~6 M | 224x224 RGB | Verificada en 500 imágenes diagnósticas (sin cifra en la información) | no disponible | artefacto de comparación, no publicado |

No se han proporcionado datos de otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Precisión medida solo en ImageNetV2 (tres particiones); no se midió la validación completa de ImageNet-1k.
- El preprocesado usado en la evaluación difiere del de los benchmarks del paper/publicador, por lo que las cifras no son directamente comparables con las publicadas para el modelo base.
- El solapamiento entre los datos de evaluación y el preentrenamiento es desconocido.
- La cuantización introduce una pérdida de precisión de hasta ~0,6 puntos porcentuales en Top-1 respecto a FP32 en las particiones medidas.
- La ruta nativa QNN requiere runtime y librerías DSP específicas del target (no incluidas en el repositorio) y está validada únicamente en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230.
- El modelo está restringido a clasificación de 1.000 clases de ImageNet; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- No se documentan sesgos específicos del modelo ni del dataset de calibración.
- Licencia MIT: permite uso comercial, pero deben respetarse las atribuciones y licencias de ejemplos y etiquetas incluidas (`NOTICE`, `THIRD_PARTY_LICENSES.txt`).
- El repositorio declarado tiene un tamaño de 0,0 GB y las descargas son 51, con 0 likes; el ecosistema de uso es muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/regnety-006-pycls-int8
- Paquete de artefactos (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnety_006.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnety_006.pycls_in1k/resolve/19da2f91f8b56021ec9ea4060fc99cd4317e753a/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/regnety_006.pycls_in1k/blob/19da2f91f8b56021ec9ea4060fc99cd4317e753a/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/regnety-006-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
