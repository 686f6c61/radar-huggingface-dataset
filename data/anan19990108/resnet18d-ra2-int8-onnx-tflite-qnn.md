# anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn

## Resumen

`anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn` es un paquete de artefactos cuantizados a INT8 del clasificador de imagenes `timm/resnet18d.ra2_in1k`, una ResNet-18 con variante `d` y receta de entrenamiento `ra2` (RandAugment 2) de la libreria `timm`. Clasifica recortes RGB de 224x224 en las 1.000 clases de ImageNet-1k y se distribuye en tres formatos: ONNX, TFLite y un contexto nativo de Qualcomm QNN para el HTP del SoC QCS8550.

El valor del repositorio no esta en la arquitectura (una CNN clasica de ~11,7 millones de parametros), sino en el empaquetado: pesos y activaciones en 8 bits, I/O en bytes sin normalizacion externa, y artefactos listos para ejecutarse en CPU (ONNX Runtime, LiteRT) y en aceleradores NPU de Qualcomm. El autor publica mediciones de precision frente a FP32 en tres splits de ImageNetV2 y de latencia p95 en el HTP, con reducciones de entre el 21,5 % y el 30,8 % respecto a una referencia reconstruida con la configuracion por defecto de Qualcomm AI Hub.

Es relevante para desarrolladores que necesiten un clasificador de imagenes pequeno, con licencia Apache-2.0 y sin dependencia de frameworks pesados, orientado a despliegue en dispositivos moviles, edge y SoCs con NPU. El repositorio tiene un tamano de 0.0 GB reportado por la plataforma, aunque los artefactos individuales pesan en torno a 11 MiB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 variante `d` (timm `resnet18d`), CNN con bloques residuales; receta de entrenamiento `ra2` (RandAugment 2) |
| Parametros totales | ~11,7 millones (derivados de `timm/resnet18d.ra2_in1k`; no se indica explicitamente en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8); I/O en bytes sin normalizacion externa |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas en ingles, WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN (`context.bin`) |
| Modelo base | `timm/resnet18d.ra2_in1k` (relacion: quantized) |
| Entrada | Imagen RGB 224x224; NCHW en ONNX/nativo, NHWC con signo en TFLite |
| Salida | 1.000 clases ImageNet-1k (etiquetas en `assets/labels.json`) |
| Tamano de artefactos | ONNX 11,27 MiB; TFLite 11,33 MiB; QNN 11,29 MiB |
| Plataforma QNN probada | QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 |

## Arquitectura y entrenamiento

La red es una ResNet-18 en la variante `d` de `timm`, que sustituye el primer bloque de 7x7 por tres convoluciones 3x3 con strides reducidos, y que fue entrenada con la receta `ra2` (RandAugment 2). El checkpoint original es `timm/resnet18d.ra2_in1k`, fijado en el commit `ad962375b19d6416bf7e99fbca...` y publicado en safetensors. La model card no detalla el numero de tokens ni el dataset de entrenamiento (mas alla de ImageNet-1k implicito en el nombre `in1k`), ni si hubo tecnicas de ajuste fino adicionales.

La contribucion tecnica del repositorio es la cuantizacion y el empaquetado multiplataforma. Los tres artefactos usan pesos y activaciones de 8 bits, incorporan la normalizacion dentro del grafo y aceptan pixeles RGB en bruto (bytes) como entrada, lo que elimina el preprocesamiento en punto flotante en el dispositivo. El contexto QNN se genero con Qualcomm AI Runtime (QAIRT) 2.47.0.260601114230 para el HTP del QCS8550. La referencia de latencia se reconstruyo con la configuracion W8A8 por defecto de Qualcomm AI Hub y el mismo conjunto de calibracion de 400 imagenes, manteniendo I/O en punto flotante en la frontera, frente al I/O en bytes de este modelo.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k sobre recortes RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite), y en NPU Qualcomm HTP mediante QNN.
- Entrada en bytes RGB sin normalizacion externa (normalizacion embebida en el grafo).
- Salida con IDs de clase, etiquetas y probabilidades cuantizadas (Top-5 en los ejemplos).
- Ejecucion nativa en Linux aarch64 con `qnn-net-run`, `libQnnHtp.so` y librerias DSP del objetivo.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision para clasificacion.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion en dispositivos edge sin GPU: el modelo cabe en ~11 MiB y se ejecuta en CPU con ONNX Runtime o LiteRT, lo que permite etiquetar imagenes en moviles, Raspberry Pi o gateways industriales sin acelerador dedicado.
- Inferencia en NPU de Qualcomm: el contexto QNN para QCS8550 HTP permite ejecutar la clasificacion en el acelerador con latencias p95 de 0,8-2,1 ms segun runtime, adecuado para pipelines de camara en tiempo real.
- Filtrado y triaje de imagenes en servidores: con 11 MiB de pesos y clasificacion Top-5, se puede desplegar como microservicio para preetiquetar grandes volumenes de imagenes antes de un modelo mayor o de revision humana.
- Clasificacion embebida en aplicaciones moviles Android: el artefacto TFLite con I/O en bytes NHWC con signo se integra en apps que ya usan LiteRT, sin necesidad de conversiones adicionales ni de normalizacion en Kotlin/Java.
- Prototipado rapido de pipelines de vision: el ONNX se carga en ONNX Runtime en CPU para validar etiquetas y umbrales antes de portar el modelo a un dispositivo concreto.
- Benchmarking de cuantizacion en hardware Qualcomm: el repositorio incluye scripts y mediciones de latencia p95 y precision frente a FP32, utiles como referencia para comparar estrategias de cuantizacion W8A8 en HTP.
- Clasificacion de bajo consumo en sistemas Linux aarch64: el paquete nativo con `qnn-net-run` permite integrar la inferencia en servicios del sistema sin dependencias de Python en produccion.

## Benchmarks y rendimiento

Precision en ImageNetV2 (recorte bilineal de 224 pixeles, mismo preprocesamiento para FP32 y las tres rutas HTP):

| Split de ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 59,24 % / 81,66 % | 59,09 % / 81,54 % | 59,09 % / 81,54 % | 59,09 % / 81,54 % |
| disjoint | 3.902 | 68,48 % / 89,72 % | 68,61 % / 89,70 % | 68,61 % / 89,70 % | 68,61 % / 89,70 % |
| topimages-confirm | 3.869 | 79,53 % / 95,37 % | 79,56 % / 95,45 % | 79,56 % / 95,45 % | 79,56 % / 95,45 % |

La perdida relativa de cada ruta cuantizada frente a FP32 es inferior a 1 punto porcentual. El autor advierte que el preprocesamiento difiere de los benchmarks del publicador/paper y que el solapamiento con el pretraining es desconocido; la validacion completa de ImageNet-1k no se midio.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creacion de contexto (10 calentamientos y 500 imagenes por ejecucion, orden ABBABAAB, mediana de cuatro p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,291 | 0,894 | 30,8 % |
| tflite | 1,086 | 0,801 | 26,2 % |
| nativo | 2,730 | 2,141 | 21,5 % |

La referencia se reconstruyo desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. La precision de la referencia se comprobo en 500 imagenes de diagnostico.

## Requisitos de hardware

- VRAM/RAM para inferencia: en torno a 11 MiB de pesos INT8; el pico de memoria en CPU ronda decenas de MiB incluyendo el runtime, aunque no se publica una cifra exacta.
- GPU recomendadas: no aplica; el modelo esta pensado para CPU y NPU, no para GPU de datacenter. No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en cualquier consumer GPU y en CPU de escritorio o movil por su tamano; no requiere acelerador grafico.
- Despliegue: ONNX Runtime en CPU (Linux), LiteRT/TFLite en CPU (Linux), y QNN nativo en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230. No se mencionan vLLM, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia p95 medida en QCS8550 HTP: 0,894 ms (ONNX), 0,801 ms (TFLite) y 2,141 ms (nativo), extremo a extremo con decodificacion JPEG incluida.
- Throughput: no se publica una cifra explicita de imagenes por segundo; a partir de la latencia p95 se puede estimar del orden de 1.000-1.250 imagenes/s en el HTP para ONNX/TFLite, pero es una estimacion no confirmada por el autor.
- Entorno de ejemplo: Python 3.12 en host Linux con `requirements.txt`; para inferencia nativa se necesita `qnn-net-run`, `libQnnHtp.so` y librerias DSP del objetivo, suministradas aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| `anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn` | ~11,7 M | 224x224 RGB | no aplica | Apache-2.0 | ONNX, TFLite, QNN | INT8 W8A8, I/O en bytes, probado en QCS8550 HTP |
| `timm/resnet18d.ra2_in1k` (modelo base) | ~11,7 M | 224x224 RGB | no aplica | Apache-2.0 | safetensors | FP32, sin cuantizar; referencia de precision |
| ResNet-18 estandar (torchvision) | ~11,7 M | 224x224 RGB | no aplica | BSD-3-Clause | PyTorch, ONNX | Sin variante `d` ni receta `ra2`; requiere conversion y cuantizacion manual |
| MobileNetV3 (torchvision) | ~5,4 M (Large) | 224x224 RGB | no aplica | BSD-3-Clause | PyTorch, TFLite | Menor coste computacional, precision top-1 inferior en ImageNet-1k |

No se dispone de comparativas publicadas por el autor frente a otros modelos cuantizados en el mismo hardware; la unica comparacion incluida es frente a una referencia reconstruida con W8A8 por defecto de Qualcomm AI Hub.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado sobre ImageNet-1k hereda los sesgos de etiquetas y clases de ese dataset (WordNet).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo siempre devuelve una de las 1.000 clases con una probabilidad, incluso ante imagenes fuera de dominio; las probabilidades estan cuantizadas y no deben interpretarse como calibradas.
- Limitaciones de contexto o idioma: no hay contexto textual; las etiquetas estan en ingles (WordNet) y el modelo no procesa texto ni otros idiomas.
- Precision: la validacion completa de ImageNet-1k no se midio; los resultados se limitan a tres splits de ImageNetV2 con un preprocesamiento distinto al del paper, y el solapamiento con el pretraining es desconocido.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las etiquetas WordNet tienen su propia licencia (`THIRD_PARTY_LICENSES.txt`) que debe revisarse; se incluye `NOTICE` de atribucion.
- Caveat de produccion: el contexto QNN esta probado solo en QCS8550 HTP con QAIRT 2.47.0.260601114230 y Linux aarch64; otras versiones de QAIRT o SoCs no estan validadas. La inferencia nativa requiere librerias DSP y `libQnnHtp.so` suministradas aparte, no incluidas en el repositorio.
- La comparacion de latencia se hace contra una referencia no publicada por Qualcomm y con presupuestos de optimizacion distintos, por lo que no aísla el efecto del algoritmo de cuantizacion.
- El repositorio reporta un tamano de 0.0 GB en la plataforma, lo que puede indicar que los artefactos se almacenan de forma externa o que la metrica no esta actualizada; conviene verificar los ficheros antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet18d.ra2_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/resnet18d.ra2_in1k/resolve/ad962375b19d6416bf7e99fbca.../model.safetensors (enlace truncado en la model card)
- ONNX: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN context: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensores: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Resultados de evaluacion: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet18d-ra2-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
