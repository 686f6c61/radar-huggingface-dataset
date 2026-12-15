# anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn

## Resumen

MobileNetV4 Conv Small INT8 es una version cuantizada a INT8 del clasificador de imagenes MobileNetV4 Conv Small de timm, publicado por el usuario anan19990108. El modelo original fue entrenado por Ross Wightman sobre ImageNet-1k con entrada de 224 x 224 pixeles RGB y predice las cinco clases principales de ImageNet. Este repositorio distribuye el modelo convertido a tres formatos de inferencia: ONNX, TFLite y un contexto nativo QNN para el DSP HTP de Qualcomm.

El problema que resuelve es el despliegue de clasificacion de imagenes en dispositivos con recursos limitados, incluyendo aceleracion en el HTP de Qualcomm (probado sobre QCS8550 con Linux aarch64 y QAIRT 2.47.0). Al tratarse de un modelo convolucional pequeno cuantizado a 8 bits, los artefactos ocupan aproximadamente 4 MiB, lo que permite ejecutarlo en moviles, placas embebidas y edge devices con latencias inferiores al milisegundo en el HTP.

La relevancia actual radica en que ofrece un paquete reproducible y verificado con contratos de entrada/salida definidos, cifras de precision Top-1/Top-5 sobre subconjuntos de ImageNetV2 y mediciones de latencia p95 comparadas con la cuantizacion por defecto de Qualcomm AI Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 Conv Small (red convolucional, checkpoint timm/mobilenetv4_conv_small.e2400_r224_in1k) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | INT8 post-training quantization (con equalizacion de canales y normalizacion RGB entera) |
| Idiomas soportados | no aplica (clasificacion de imagenes, clases de ImageNet-1k) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (3.82 MiB), TFLite (3.96 MiB), QNN context binario (3.98 MiB) |

## Arquitectura y entrenamiento

El modelo base es MobileNetV4 Conv Small, una red neuronal convolucional disenada para clasificacion de imagenes eficiente en dispositivos moviles. El checkpoint original fue entrenado por Ross Wightman sobre ImageNet-1k con recortes de 224 x 224 pixeles RGB, segun la model card del modelo base en timm. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo tecnicas de ajuste como RLHF o DPO, que en cualquier caso no aplican a un clasificador de vision supervisado.

La conversion realizada en este repositorio aplica equalizacion de canales, normalizacion RGB en aritmetica entera y cuantizacion post-entrenamiento a INT8, usando 400 fotos de calibracion. El grafo incorpora la normalizacion RGB, de modo que ONNX y QNN nativo aceptan bytes NCHW sin signo y TFLite acepta bytes NHWC con signo. La salida son 1.000 puntuaciones que deben ordenarse de forma descendente, desempatando por ID de clase. El contexto QNN nativo esta compilado para el HTP de QCS8550 sobre Linux aarch64 con QAIRT 2.47.0.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k a partir de recortes RGB de 224 x 224.
- Devuelve las cinco clases principales con etiquetas y probabilidades cuantizadas.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Aceleracion en el DSP HTP de Qualcomm mediante el execution provider QNN de ONNX Runtime, el delegate QNN de LiteRT y el runtime nativo QNN.
- Contrato de entrada/salida documentado y reproducible (normalizacion RGB incluida en el grafo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un clasificador de vision.

## Casos de uso

- Clasificacion en tiempo real en moviles y placas embebidas: con artefactos de unos 4 MiB y latencias p95 por debajo de 1 ms en el HTP de QCS8550, el modelo es adecuado para etiquetar fotogramas o imagenes en pipelines de camara con presupuesto de computo muy ajustado.
- Filtrado previo en pipelines de vision: usar la clasificacion Top-5 como etapa de descarte rapido antes de invocar modelos mas pesados (deteccion, segmentacion o modelos generativos), reduciendo el coste computacional en el edge.
- Organizacion automatica de fototecas: clasificar lotes de imagenes en categorias de ImageNet para indexacion, busqueda o agrupacion en aplicaciones de gestion de medios.
- Monitorizacion industrial y agricola en dispositivos QCS8550: desplegar el contexto QNN nativo en el HTP para inspeccion visual de baja latencia en lineas de produccion o cultivos, con consumo energetico reducido.
- Prototipado rapido con ONNX Runtime en CPU: validar modelos de clasificacion en portatiles o servidores sin GPU gracias al peso reducido del fichero ONNX y a la compatibilidad con el execution provider QNN en Linux.
- Benchmarking y validacion de cuantizacion: el repositorio incluye mediciones comparativas frente a la cuantizacion por defecto de Qualcomm AI Hub, por lo que sirve como referencia para evaluar perdidas de precision al cuantizar a INT8 en distintas runtimes.
- Aplicaciones de accesibilidad o asistencia en dispositivos sin conexion: clasificacion local de imagenes en apps Android o Linux embebido usando TFLite con el delegate QNN, sin depender de la nube.

## Benchmarks y rendimiento

Precision Top-1 / Top-5 sobre subconjuntos de ImageNetV2, con el mismo recorte RGB para FP32 y las tres runtimes Linux HTP:

| Conjunto de evaluacion | Imagenes | FP32 | ONNX | TFLite | Native |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 59,85% / 81,92% | 59,31% / 81,14% | 59,31% / 81,14% | 59,31% / 81,14% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 68,94% / 89,36% | 68,45% / 88,75% | 68,45% / 88,75% | 68,45% / 88,75% |
| ImageNetV2 TopImages (subconjunto no usado) | 3869 | 79,22% / 95,37% | 79,32% / 95,17% | 79,32% / 95,17% | 79,32% / 95,17% |

Latencia p95 en Linux HTP (incluye decodificacion JPEG, redimensionado, inferencia HTP y ranking Top-5; 10 calentamientos y 500 JPEGs por ejecucion, cuatro repeticiones):

| Runtime Linux HTP | Modelo p95 | Qualcomm default p95 |
|---|---:|---:|
| ONNX Runtime | 0,704 ms | 1,097 ms |
| TFLite | 0,643 ms | 0,894 ms |
| QNN nativo | 1,891 ms | 2,522 ms |

La comparacion con "Qualcomm default" usa el mismo checkpoint FP32 y las mismas 400 fotos de calibracion, con cuantizacion INT8 por defecto de Qualcomm AI Hub.

## Requisitos de hardware

- VRAM/almacenamiento: los artefactos ocupan entre 3,82 y 3,98 MiB, por lo que caben en cualquier dispositivo con unos pocos megabytes libres.
- GPU recomendadas: no requiere GPU; esta disenado para CPU, DSP HTP de Qualcomm (probado en QCS8550) y dispositivos edge.
- Consumer GPU: no aplica; el modelo no necesita GPU dedicada y se ejecuta en CPU o en el HTP integrado.
- Opciones de despliegue: ONNX Runtime (CPU y execution provider QNN), LiteRT/TFLite (CPU y delegate QNN) y runtime nativo QNN con qnn-net-run sobre Linux aarch64 con QAIRT 2.47.0.
- Latencia y throughput: p95 de 0,643 ms con TFLite, 0,704 ms con ONNX Runtime y 1,891 ms con QNN nativo en el HTP de QCS8550, incluyendo preprocesado y ranking Top-5.
- Entorno de ejemplo: Python 3.12 en Linux, con el paquete descargado via huggingface_hub y los scripts de examples/infer.py.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision INT8 (ImageNetV2 MatchedFrequency, Top-1/Top-5) | Licencia | Formatos |
|---|---|---|---|---|---|
| MobileNetV4 Conv Small INT8 (este) | no disponible | 224 x 224 RGB | 59,31% / 81,14% | Apache 2.0 | ONNX, TFLite, QNN |
| MobileNetV4 Conv Small FP32 (timm) | no disponible | 224 x 224 RGB | 59,85% / 81,92% | Apache 2.0 | safetensors |
| Cuantizacion INT8 por defecto de Qualcomm AI Hub | no disponible | 224 x 224 RGB | no disponible | no disponible | QNN |

La unica comparativa con datos en la informacion proporcionada es frente al checkpoint FP32 original y frente a la cuantizacion por defecto de Qualcomm AI Hub en latencia. No se dispone de datos de otros clasificadores de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Solo clasifica imagenes en las 1.000 clases de ImageNet-1k; no genera texto, no responde preguntas y no soporta otras modalidades.
- La cuantizacion INT8 introduce una perdida de precision de aproximadamente 0,5 puntos porcentuales en Top-1 respecto al FP32 en los conjuntos evaluados.
- El contexto QNN nativo esta compilado especificamente para QCS8550 con QAIRT 2.47.0 sobre Linux aarch64; no es portable a otras plataformas sin recompilacion.
- Los contratos de entrada difieren entre formatos (NCHW sin signo para ONNX y nativo, NHWC con signo para TFLite) y el grafo aplica la normalizacion RGB; un preprocesado incorrecto degrada la precision.
- El desempate en la salida debe hacerse por ID de clase tras ordenar las 1.000 puntuaciones de forma descendente.
- No se documentan sesgos especificos del modelo en la informacion disponible, aunque hereda los sesgos del checkpoint original entrenado sobre ImageNet-1k.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar el fichero LICENSE del repositorio.
- El repositorio tiene un numero muy bajo de descargas (19) y likes (1), por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn
- Modelo base en timm: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Model card del modelo base: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k/blob/331fb803779522b685cf942e15f914fb6741c1eb/README.md
- Pesos fijados del modelo base: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k/resolve/331fb803779522b685cf942e15f914fb6741c1eb/model.safetensors
- Descarga ONNX: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/mobilenetv4-conv-small-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
