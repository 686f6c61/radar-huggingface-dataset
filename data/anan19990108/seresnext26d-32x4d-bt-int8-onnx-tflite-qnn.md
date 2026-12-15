# anan19990108/seresnext26d-32x4d-bt-int8-onnx-tflite-qnn

## Resumen

El modelo `seresnext26d-32x4d-bt-int8-onnx-tflite-qnn`, publicado por el usuario anan19990108, es una versión cuantizada a INT8 del clasificador de imágenes SE-ResNeXt26d-32x4d con pesos preentrenados en ImageNet-1k del repositorio `timm` (`timm/seresnext26d_32x4d.bt_in1k`). Clasifica una imagen RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm.

Su relevancia radica en que no es un modelo de lenguaje ni un modelo generativo, sino un artefacto de inferencia optimizado para edge computing. Incluye la normalización dentro del propio grafo, acepta píxeles RGB en bruto como entrada (NCHW para ONNX y nativo, NHWC con signo para TFLite) y publica mediciones de latencia y precisión sobre el HTP del SoC QCS8550 con QAIRT 2.47.0.260601114230. El paquete completo ocupa aproximadamente 0,1 GB y cada formato pesa entre 16,48 y 16,77 MiB.

La ficha describe un modelo de visión por computador cuantizado, por lo que las secciones de contexto, tool calling, agentes o benchmarks de lenguaje no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt26d-32x4d (CNN con bloques ResNeXt y Squeeze-and-Excitation), variante `bt` de timm |
| Parametros totales | no disponible (el checkpoint base `timm/seresnext26d_32x4d.bt_in1k` no declara el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones de 8 bits) en los tres formatos: ONNX, TFLite y QNN |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (16,48 MiB), TFLite (16,77 MiB), QNN context para HTP Linux aarch64 (16,64 MiB); el checkpoint original esta en safetensors |
| Pipeline | image-classification |
| Modelo base | timm/seresnext26d_32x4d.bt_in1k (relacion: quantized) |
| Entrada | RGB en bruto, 224x224; NCHW para ONNX/nativo, NHWC con signo para TFLite; normalizacion incluida en el modelo |
| Salida | 1.000 clases ImageNet con probabilidades cuantizadas (los ejemplos devuelven Top-5 con IDs, etiquetas y probabilidades) |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 66 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base es una red convolucional SE-ResNeXt26d-32x4d de la libreria `timm`, con cardinalidad 32 y ancho de grupo 4d, e incorpora modulos Squeeze-and-Excitation para recalibracion de canales. La variante `bt_in1k` corresponde a un checkpoint preentrenado en ImageNet-1k mediante el pipeline de entrenamiento de timm; la informacion proporcionada no detalla el numero de epocas, el regimen de aumento de datos ni la composicion exacta del dataset mas alla de ImageNet-1k.

Sobre ese checkpoint se ha aplicado una cuantizacion INT8 de pesos y activaciones. El autor indica que la calibracion de la referencia Qualcomm AI Hub utilizo un conjunto de 400 imagenes, y que su artefacto emplea E/S de tipo byte mientras la referencia mantenia E/S en coma flotante en los limites del grafo. El paquete incluye scripts de ejemplo (`examples/infer.py`, `examples/run-native.sh`) y un contrato de tensores en `config.json`, ademas de las etiquetas en `assets/labels.json`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU con ONNX Runtime y LiteRT, y en acelerador Qualcomm HTP mediante QNN EP, delegado de LiteRT o ejecucion nativa con `qnn-net-run`.
- Normalizacion integrada en el grafo: la entrada son bytes RGB en bruto, sin preprocesado externo de media y desviacion.
- Salida Top-5 con IDs de clase, etiquetas y probabilidades cuantizadas.
- Ejecucion en Linux aarch64 sobre QCS8550 con QAIRT 2.47.0.260601114230 (contexto QNN precompilado).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue, por tratarse de un clasificador de vision.

## Casos de uso

- Clasificacion en dispositivos edge con acelerador Qualcomm: el contexto QNN precompilado para HTP permite ejecutar la inferencia en el SoC QCS8550 con latencias p95 de 1,161 a 2,682 ms segun runtime, adecuado para camaras inteligentes o terminales industriales sin GPU dedicada.
- Filtrado y etiquetado previo en pipelines de datos: con 16,5 MiB por artefacto y precision Top-1 del 65,04 % en ImageNetV2-mf (FP32), sirve para preetiquetar grandes volumenes de imagenes antes de un modelo mayor o de una revision humana.
- Aplicaciones moviles Android con LiteRT: el formato TFLite de 16,77 MiB con entrada NHWC con signo se integra en el delegado QNN o en CPU LiteRT para clasificacion en tiempo real en camaras de movil.
- Servicios de clasificacion en CPU con ONNX Runtime: el modelo ONNX de 16,48 MiB, con normalizacion incluida y E/S de bytes, simplifica el despliegue en contenedores Linux sin dependencias de preprocesado.
- Prototipado de vision en aarch64 Linux: los scripts `examples/infer.py` y `examples/run-native.sh` permiten validar el flujo completo (decodificacion JPEG, recorte, empaquetado, inferencia y Top-5) en el dispositivo objetivo.
- Benchmarking de cuantizacion: el repositorio publica comparativas frente a una referencia W8A8 reconstruida con los valores por defecto de Qualcomm AI Hub, util para evaluar el impacto de la cuantizacion en precision y latencia en HTP.

## Benchmarks y rendimiento

Precision sobre ImageNetV2 (recorte bilineal de 224 pixeles, misma entrada para FP32 y los tres caminos HTP):

| Split de ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 65,04 % / 85,38 % | 64,76 % / 84,96 % | 64,76 % / 84,96 % | 64,76 % / 84,96 % |
| disjoint | 3.902 | 73,30 % / 92,41 % | 72,73 % / 91,59 % | 72,73 % / 91,59 % | 72,73 % / 91,59 % |
| topimages-confirm | 3.869 | 81,70 % / 96,82 % | 81,52 % / 96,41 % | 81,52 % / 96,41 % | 81,52 % / 96,41 % |

La perdida relativa frente a FP32 es inferior a 1 punto porcentual en todos los splits. El autor advierte de que el preprocesado difiere de los benchmarks del publicador y del paper, que el solapamiento con el preentrenamiento es desconocido y que no se midio la validacion completa de ImageNet-1k.

Latencia en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 (p95 en milisegundos, mediana de cuatro valores p95 por brazo, 10 calentamientos y 500 imagenes por ejecucion, orden ABBABAAB; incluye decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluye E/S de fichero, carga y creacion de contexto):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,781 | 1,389 | 22,0 % |
| tflite | 1,447 | 1,161 | 19,8 % |
| nativo | 3,327 | 2,682 | 19,4 % |

La referencia es una reconstruccion del mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. La comparacion mide artefactos desplegables con presupuestos de optimizacion distintos, no algoritmos de cuantizacion aislados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; los artefactos pesan entre 16,48 y 16,77 MiB en INT8 y se ejecutan en CPU o en el HTP de Qualcomm.
- GPU recomendadas: no se documentan GPU; el objetivo declarado es el HTP del SoC QCS8550 con QAIRT 2.47.0.260601114230 en Linux aarch64.
- Compatibilidad consumer: cabe en cualquier CPU moderna via ONNX Runtime o LiteRT; en moviles Android mediante el delegado QNN o LiteRT en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT (CPU y delegado QNN), y ejecucion nativa con `qnn-net-run` sobre Linux aarch64 con `libQnnHtp.so` y librerias de runtime/DSP del objetivo.
- Latencia y throughput: p95 de 1,161 ms (TFLite), 1,389 ms (ONNX) y 2,682 ms (nativo) en QCS8550 HTP; el throughput no se reporta explicitamente.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; el paquete debe conservar su estructura de directorios en el objetivo Linux para la inferencia nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seresnext26d-32x4d-bt-int8-onnx-tflite-qnn | no disponible (base SE-ResNeXt26d-32x4d) | 224x224 RGB | no aplica | Apache-2.0 | Hugging Face, 3 formatos (ONNX, TFLite, QNN) |
| timm/seresnext26d_32x4d.bt_in1k (FP32) | no disponible | 224x224 RGB | no aplica | Apache-2.0 | Hugging Face, safetensors |
| Referencia W8A8 de Qualcomm AI Hub (misma arquitectura) | no disponible | 224x224 RGB, E/S float | no aplica | no disponible | Reconstruida por el autor, no publicada por Qualcomm |

No se han proporcionado datos de otros clasificadores comparables (por ejemplo, ResNet o EfficientNet cuantizados) en la informacion disponible.

## Limitaciones y advertencias

- Modelo de vision: no procesa texto ni mantiene conversaciones; cualquier uso como modelo de lenguaje es invalido.
- Precision limitada: Top-1 del 65,04 % en ImageNetV2-mf en FP32, con perdida de hasta 0,57 puntos porcentuales tras la cuantizacion en el split disjoint.
- El preprocesado empleado en las mediciones difiere del de los benchmarks del publicador y del paper, y el solapamiento con el preentrenamiento es desconocido; los numeros no son directamente comparables con resultados publicados de ImageNet-1k.
- No se midio la validacion completa de ImageNet-1k.
- La comparativa de latencia frente a la referencia W8A8 de Qualcomm AI Hub no aisla algoritmos de cuantizacion y usa presupuestos de optimizacion distintos.
- El contexto QNN esta compilado para QCS8550 HTP, Linux aarch64 y QAIRT 2.47.0.260601114230; otras versiones de QAIRT o de DSP pueden requerir recompilacion.
- La inferencia nativa requiere `RUNTIME_DIR` con `qnn-net-run`, `lib/libQnnHtp.so` y librerias de runtime/DSP proporcionadas aparte.
- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado en ImageNet-1k hereda los sesgos de etiquetas y distribucion de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en clases fuera de la distribucion de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial; las etiquetas de WordNet tienen licencia propia recogida en `THIRD_PARTY_LICENSES.txt`.
- Repositorio con 0 likes y 66 descargas: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k/resolve/1214c4b9e7470f613b1ffb1f3c0243ce2736b925/model.safetensors
- README fijado del modelo base: https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k/blob/1214c4b9e7470f613b1ffb1f3c0243ce2736b925/README.md
- ONNX: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN context: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
