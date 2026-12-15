# anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn

## Resumen

RegNetX-004-pycls INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes RegNetX-004 de la librería `timm`, publicado por el usuario anan19990108. Clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet y se distribuye en tres formatos: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm (SoC QCS8550). La cuantización cubre tanto pesos como activaciones (W8A8) y el modelo incorpora la normalización en el propio grafo, de modo que la entrada son bytes RGB en crudo.

El interés de esta publicación no es la arquitectura en sí, sino el trabajo de despliegue: el autor compara el artefacto cuantizado frente a una referencia reconstruida con el flujo por defecto de Qualcomm AI Hub y reporta reducciones de latencia p95 del 32,7 % en ONNX, 24,3 % en TFLite y 22,5 % en nativo, con una pérdida de precisión inferior a un punto porcentual frente al modelo FP32 en tres subconjuntos de ImageNetV2. Es un ejemplo de empaquetado listo para producción en dispositivos con NPU Qualcomm.

La relevancia actual es acotada pero concreta: modelos de visión de ~5 MB y latencias sub-milisegundo en el acelerador HTP son útiles para pipelines de visión en móvil, robótica o cámaras inteligentes donde el presupuesto de cómputo y memoria es muy estrecho. El repositorio ocupa 0,0 GB y tiene 60 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX-004 (red convolucional por diseño de espacio de búsqueda, familia RegNet) |
| Parametros totales | No indicado explícitamente; los artefactos INT8 pesan 5,24 MiB (ONNX), 5,43 MiB (TFLite) y 6,04 MiB (contexto QNN) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite (LiteRT) y contexto QNN (`context.bin` para HTP) |

## Arquitectura y entrenamiento

El modelo base es `timm/regnetx_004.pycls_in1k`, un RegNetX-004 preentrenado en ImageNet-1k con el pipeline de `timm`. RegNetX es una familia de redes convolucionales cuyo diseño se obtuvo mediante búsqueda de arquitecturas sobre un espacio de diseño parametrizado (ancho, profundidad, grupos y resolución), en lugar de fijar bloques a mano. El checkpoint original se distribuye en safetensors y el autor lo referencia mediante un commit fijado.

Sobre ese checkpoint, el autor ha realizado una cuantización post-entrenamiento a INT8 (W8A8) y ha exportado el grafo a tres formatos. Un detalle técnico destacable es que el modelo resultante incluye la normalización dentro del grafo y acepta bytes RGB en crudo: NCHW para ONNX y nativo, y NHWC con signo para TFLite. La calibración se realizó con un conjunto de 400 imágenes según el flujo de Qualcomm AI Hub. No se documenta en la información disponible si hubo fine-tuning posterior a la cuantización, ni el número de tokens o composición del dataset de entrenamiento original (es un modelo de visión; el dato relevante sería el conjunto de imágenes, no disponible).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada INT8 en CPU (ONNX Runtime, LiteRT) y en el acelerador HTP de Qualcomm (SoC QCS8550) mediante el contexto QNN.
- Preprocesado integrado: normalización incluida en el grafo, entrada en bytes RGB crudos.
- Tres formatos de despliegue con contrato de tensor documentado (`config.json`) y etiquetas incluidas (`assets/labels.json`).
- Salida de Top-5 con identificadores de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles o embebidos: el artefacto TFLite de 5,43 MiB cabe en memoria de un teléfono o una cámara IP y se ejecuta en CPU LiteRT o en el delegado QNN, permitiendo etiquetar fotos o fotogramas sin salir del dispositivo.
- Visión en robótica o drones con SoC Qualcomm: el contexto QNN para HTP de QCS8550 ofrece latencias p95 por debajo de 1 ms en ONNX/TFLite y ~2 ms en nativo, adecuadas para bucles de percepción en tiempo real con presupuesto de cómputo muy ajustado.
- Filtrado previo en pipelines de datos: usar el modelo como primer nivel para descartar o etiquetar imágenes antes de pasarlas a un modelo mayor (por ejemplo, un VLM), reduciendo el coste computacional del pipeline.
- Monitorización de cámaras de seguridad: clasificación continua de recortes de 224x224 en el propio dispositivo, con la ventaja de que el modelo pesa ~5 MB y no requiere conexión a la nube.
- Prototipado de aplicaciones de visión con ONNX Runtime: el ONNX de 5,24 MiB se ejecuta en CPU con ONNX Runtime en Linux y sirve como base para integrar clasificación en servicios existentes sin dependencias pesadas.
- Benchmarking y validación de flujos de cuantización: el repositorio incluye scripts de reproducción, estudio de ingeniería y resultados de evaluación que permiten comparar el artefacto frente a una referencia reconstruida con el flujo por defecto de Qualcomm AI Hub.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, misma preprocesado para FP32 y los tres caminos HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 58,04 % / 80,14 % | 57,77 % / 79,78 % | 57,77 % / 79,78 % | 57,77 % / 79,78 % |
| disjoint | 3.902 | 67,35 % / 88,65 % | 67,12 % / 88,49 % | 67,12 % / 88,49 % | 67,12 % / 88,49 % |
| topimages-confirm | 3.869 | 78,08 % / 94,49 % | 77,93 % / 94,24 % | 77,93 % / 94,24 % | 77,93 % / 94,24 % |

La pérdida relativa de cada formato frente a FP32 es inferior a 1 punto porcentual. El autor advierte que el preprocesado difiere de los benchmarks del paper/publicador y que no se midió la validación completa de ImageNet-1k.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creación de contexto (10 calentamientos, 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro p95):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,247 | 0,839 | 32,7 % |
| tflite | 1,032 | 0,781 | 24,3 % |
| nativo | 2,669 | 2,068 | 22,5 % |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación es entre artefactos desplegables con distinto presupuesto de optimización, no entre algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM/RAM: los artefactos pesan entre 5,24 MiB (ONNX) y 6,04 MiB (contexto QNN), por lo que caben en cualquier dispositivo con unos pocos megabytes libres.
- GPU/NPU recomendadas: acelerador HTP de Qualcomm en SoC QCS8550 (probado con QAIRT 2.47.0.260601114230 en Linux aarch64); en CPU, ONNX Runtime y LiteRT.
- Cabe en GPU de consumo y en dispositivos móviles sin problema; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), y ejecución nativa con `qnn-net-run` y `libQnnHtp.so` en el target Linux aarch64.
- Latencia: p95 de 0,839 ms (ONNX), 0,781 ms (TFLite) y 2,068 ms (nativo) en QCS8550 HTP, según la medición del autor.
- Entorno de referencia: Python 3.12 en Linux para los ejemplos; el runtime nativo requiere las librerías de target y DSP de Qualcomm suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RegNetX-004-pycls INT8 (este) | ~5-6 MiB en INT8 | 224x224 RGB | MIT | ONNX, TFLite, QNN |
| `timm/regnetx_004.pycls_in1k` (FP32) | Checkpoint FP32 en safetensors | 224x224 RGB | MIT | PyTorch/safetensors |
| Referencia Qualcomm AI Hub W8A8 (reconstruida por el autor) | W8A8 con E/S float | 224x224 RGB | No aplica (no publicada) | No distribuida |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la única comparación cuantitativa disponible es la del propio autor frente a FP32 y frente a la referencia reconstruida con el flujo por defecto de Qualcomm AI Hub.

## Limitaciones y advertencias

- Solo clasifica imágenes de 224x224 en las 1.000 clases de ImageNet; no es un modelo de propósito general ni admite texto.
- La precisión se evaluó en subconjuntos de ImageNetV2, no en la validación completa de ImageNet-1k; el autor indica que el solapamiento con el preentrenamiento es desconocido.
- El preprocesado difiere de los benchmarks del paper/publicador, por lo que los números no son directamente comparables con cifras publicadas de RegNetX-004.
- La comparación de latencia se hace frente a una referencia reconstruida por el autor, no frente a un modelo oficial de Qualcomm; ambas usan distinto presupuesto de optimización local.
- El contexto QNN está probado únicamente en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras versiones de runtime o DSP pueden no ser compatibles.
- La ejecución nativa requiere runtime y librerías DSP suministradas por separado (`qnn-net-run`, `libQnnHtp.so`), lo que añade fricción de despliegue.
- Licencia MIT: permite uso comercial con atribución; el repositorio incluye `NOTICE`, `THIRD_PARTY_LICENSES.txt` y `SHA256SUMS` con las obligaciones de atribución de ejemplos y etiquetas.
- No se documentan sesgos específicos, pero como modelo entrenado en ImageNet hereda los sesgos de ese conjunto de datos y de las clases que contiene.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea fuera de la distribución de ImageNet.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnetx_004.pycls_in1k
- Checkpoint original (commit fijado): https://huggingface.co/timm/regnetx_004.pycls_in1k/resolve/96def0eae670bf27b9c6ae63b829357dd0f4a726/model.safetensors
- Descarga ONNX: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensor: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Resultados de evaluación: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Reproducción: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/evaluation/reproduction.md
- Estudio de ingeniería: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/evaluation/engineering-study.md
- Licencia: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
