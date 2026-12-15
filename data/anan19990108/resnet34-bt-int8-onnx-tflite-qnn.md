# anan19990108/resnet34-bt-int8-onnx-tflite-qnn

## Resumen

`anan19990108/resnet34-bt-int8-onnx-tflite-qnn` es una versión cuantizada a INT8 del modelo de clasificación de imágenes `timm/resnet34.bt_in1k`, una ResNet-34 preentrenada sobre ImageNet-1k con receta de entrenamiento "bt" (Bag of Tricks) de la librería timm. El autor, anan19990108, publica tres artefactos de despliegue equivalentes: ONNX, TFLite y un contexto QNN nativo para aceleración HTP en SoCs Qualcomm, todos con pesos y activaciones de 8 bits y un tamaño de repositorio de aproximadamente 0,1 GB.

El modelo clasifica un recorte RGB de 224x224 píxeles en 1.000 clases de ImageNet. Su relevancia radica en que ofrece artefactos listos para producción en edge computing, con cuantización W8A8 y entrada/salida en bytes (la normalización está embebida en el grafo), lo que elimina capas de preprocesado en el dispositivo. Incluye mediciones de precisión frente a FP32 y de latencia en un QCS8550, lo que facilita la evaluación antes de desplegar.

No es un modelo generativo ni multimodal: es un clasificador de imagen puro, pensado para integrarse en pipelines de visión por computador en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN residual, variante "bt" de timm) |
| Parametros totales | no disponible (checkpoint base ResNet-34, del orden de 21,8 M en FP32; no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes en 1.000 clases ImageNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (20,95 MiB), TFLite (21,05 MiB), QNN context bin (20,95 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet-34, una red convolucional residual con bloques bottleneck estándar, entrenada con la receta "bt" (Bag of Tricks) de timm sobre ImageNet-1k. El modelo base `timm/resnet34.bt_in1k` se distribuye en safetensors en FP32; esta versión lo convierte a INT8 con cuantización de pesos y activaciones (W8A8) para tres runtimes distintos.

La cuantización se ha realizado de forma independiente para cada formato, con entrada y salida en bytes y normalización integrada en el grafo (el input es RGB crudo, en formato NCHW para ONNX/nativo y NHWC con signo para TFLite). Según la model card, los tres caminos de ejecución en Linux HTP pierden menos de 1 punto porcentual de precisión Top-1/Top-5 respecto a FP32. No se detalla el número de tokens de entrenamiento (no aplica), la composición del dataset ni si hubo ajuste fino posterior; se desconoce también el solapamiento con los conjuntos de evaluación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada INT8 con normalización embebida: la entrada es directamente RGB en bytes.
- Tres formatos de despliegue: ONNX (CPU ONNX Runtime, Linux QNN EP), TFLite (CPU LiteRT, Linux QNN delegate) y contexto QNN nativo para HTP de Qualcomm.
- Ejecución en edge: probado en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230.
- No soporta tool calling, agentes, generación de texto, visión general ni capacidades multilingües; es un clasificador puro.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles o embebidos: el artefacto TFLite de 21 MiB se integra en apps Android o Linux embebido con LiteRT, clasificando fotos de cámara en local sin conexión a la nube.
- Procesamiento en cámaras inteligentes con SoC Qualcomm: el contexto QNN nativo aprovecha el HTP del QCS8550 con latencias p95 de 1,1-2,4 ms por imagen, adecuado para inspección en tiempo real a decenas o cientos de FPS.
- Moderación y etiquetado automático de contenido: en un pipeline de backend, el ONNX se ejecuta en CPU con ONNX Runtime para etiquetar lotes de imágenes antes de almacenarlas o publicarlas.
- Sistemas de visión en robótica y automatización industrial: clasificación rápida de piezas o productos en cinta transportadora usando el runtime nativo QNN en hardware Qualcomm.
- Prototipado de pipelines de visión: al ser un modelo pequeño y con licencia permisiva, sirve como baseline de clasificación en experimentos de investigación o como componente de un sistema mayor (detección + clasificación).
- Clasificación offline en entornos sin conectividad: aplicaciones de campo (agricultura, ganadería, inventario) donde el modelo cabe en 21 MiB y se ejecuta en CPU sin GPU.

## Benchmarks y rendimiento

Precisión frente a FP32 en tres particiones de ImageNetV2 (mismo recorte bilineal de 224 píxeles):

| Partición ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 62,16% / 83,25% | 62,09% / 83,32% | 62,09% / 83,32% | 62,09% / 83,32% |
| disjoint | 3.902 | 70,53% / 91,36% | 70,48% / 91,34% | 70,48% / 91,34% | 70,48% / 91,34% |
| topimages-confirm | 3.869 | 80,77% / 95,97% | 80,72% / 96,07% | 80,72% / 96,07% | 80,72% / 96,07% |

Cada pérdida relativa es inferior a 1 punto porcentual. No se midió la validación completa de ImageNet-1k.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero y carga de contexto (10 calentamientos, 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro p95):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,559 | 1,191 | 23,6% |
| tflite | 1,403 | 1,125 | 19,8% |
| nativo | 3,024 | 2,367 | 21,7% |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm.

## Requisitos de hardware

- VRAM/RAM: los artefactos ocupan entre 20,95 y 21,05 MiB; la inferencia en CPU requiere del orden de decenas de MiB de RAM adicionales para buffers de activación (no se detalla cifra exacta).
- GPU recomendadas: no requiere GPU; el modelo está pensado para CPU (ONNX Runtime, LiteRT) y para el HTP de SoCs Qualcomm (QCS8550 probado).
- Cabe en cualquier GPU consumer y en dispositivos móviles/embebidos; no hay requisito de VRAM relevante.
- Opciones de despliegue: ONNX Runtime (CPU y Linux QNN EP), LiteRT/TFLite (CPU y Linux QNN delegate), QNN nativo con `qnn-net-run` y librerías `libQnnHtp.so` del runtime de Qualcomm (suministradas aparte).
- Latencia: p95 de 1,1-2,4 ms por imagen en QCS8550 HTP según runtime (ver tabla de benchmarks). En CPU no se proporcionan datos de latencia.
- Entorno de ejemplo: Python 3.12 en Linux, con `requirements.txt` incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (ResNet34-bt INT8) | ~21,8 M (base) | 224x224 RGB | Apache-2.0 | ONNX, TFLite, QNN | Cuantizado W8A8, normalización embebida, probado en QCS8550 |
| `timm/resnet34.bt_in1k` (FP32) | ~21,8 M | 224x224 RGB | Apache-2.0 | safetensors | Modelo base sin cuantizar; mayor precisión, mayor tamaño |
| ResNet-50 (timm) | ~25,6 M | 224x224 RGB | Apache-2.0 | safetensors, ONNX | Más precisión a costa de más cómputo; no incluye artefactos QNN |
| MobileNetV3 (timm) | ~5,4 M | 224x224 RGB | Apache-2.0 | safetensors, TFLite (vía conversión) | Más ligero y rápido en móvil, menor precisión Top-1 |

No se dispone de comparativas directas publicadas por el autor frente a estos modelos; los datos de parámetros y precisión de las alternativas son valores de referencia generales y no se han verificado en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet; no es un modelo generalista ni detecta objetos fuera de ese vocabulario.
- La precisión se evaluó en ImageNetV2 con un recorte bilineal de 224 píxeles distinto del usado en benchmarks del paper; el solapamiento con el conjunto de preentrenamiento es desconocido.
- No se midió la validación completa de ImageNet-1k, por lo que las cifras de precisión son parciales.
- La cuantización INT8 introduce una pérdida de hasta 1 punto porcentual en Top-1/Top-5 frente a FP32.
- El runtime nativo QNN requiere librerías de Qualcomm (`qnn-net-run`, `libQnnHtp.so`, runtime/DSP) suministradas por separado y no incluidas en el repositorio.
- La latencia solo está medida en QCS8550 HTP; no hay datos de rendimiento en CPU, GPU ni otros SoCs.
- La licencia Apache-2.0 permite uso comercial, pero las etiquetas WordNet tienen su propia licencia (ver `THIRD_PARTY_LICENSES.txt`).
- Riesgo de sesgo heredado del dataset ImageNet-1k (clases sesgadas hacia contextos occidentales y urbanos).
- El modelo no genera texto ni razona; cualquier uso como "asistente" es inapropiado.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet34.bt_in1k
- Checkpoint original: https://huggingface.co/timm/resnet34.bt_in1k/resolve/d8ef89ebcdbfdf4ce555688d810f034f783ded3f/model.safetensors
- ONNX: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN context: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensores: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Resultados de evaluación: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet34-bt-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
