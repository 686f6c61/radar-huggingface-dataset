# anan19990108/yolov5n-cls-int8

## Resumen

YOLOv5n-cls-int8 es un paquete de artefactos de inferencia cuantizados a INT8 del checkpoint oficial de clasificación YOLOv5n de Ultralytics, publicado por el usuario anan19990108. El modelo original predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224 píxeles, y este repositorio distribuye tres artefactos equivalentes: un grafo ONNX, un modelo TFLite y un contexto compilado para el backend HTP de Qualcomm, todos ellos con pesos de 8 bits.

La relevancia del paquete es practica: no se trata de un modelo nuevo, sino de un empaquetado reproducible orientado al despliegue en hardware Qualcomm (SoC ID 603, QAIRT 2.47.0) con medidas de latencia y precision documentadas. Incluye la receta determinista de calibracion y las transformaciones de grafo en el directorio de ejemplo, lo que permite reconstruir los artefactos a partir del checkpoint original.

El tamano del repositorio es de 0,0 GB y cada artefacto ronda los 2,5 MiB (2,55 MiB ONNX, 2,52 MiB TFLite, 2,54 MiB contexto nativo). La licencia es AGPL-3.0, heredada de Ultralytics. El modelo no es un modelo de lenguaje: es un clasificador de imagenes, por lo que las secciones de esta ficha se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5n en tarea de clasificacion (backbone YOLOv5n con cabeza de clasificacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 224 × 224 RGB) |
| Tipos de cuantizacion | INT8 (post-training quantization) |
| Idiomas soportados | no aplica (clasificacion de imagenes, etiquetas en ingles ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN HTP compilado (context.bin) |
| Entrada | 224 × 224 RGB; uint8 NCHW para ONNX/nativo, int8 NHWC para TFLite |
| Salida | 1.000 clases ImageNet con probabilidades |
| Normalizacion | ImageNet, integrada dentro del grafo INT8 |
| Runtime probado | ONNX Runtime QNN EP, LiteRT/TFLite QNN delegate, QTI Linux AArch64 HTP |
| Hardware objetivo | Qualcomm SoC ID 603, QAIRT 2.47.0, Linux AArch64 |
| Tamano de artefactos | 2,55 MiB (ONNX), 2,52 MiB (TFLite), 2,54 MiB (contexto) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el checkpoint oficial yolov5n-cls.pt de Ultralytics v7.0, una red convolucional de la familia YOLOv5 adaptada a clasificacion de imagenes en lugar de deteccion. El backbone es el de YOLOv5n (variante nano), con una cabeza de clasificacion especifica que produce las 1.000 clases de ImageNet. No hay datos publicados sobre el numero exacto de parametros ni sobre la composicion del dataset de entrenamiento mas alla de ImageNet; el autor no los detalla y se remite al checkpoint original.

La innovacion tecnica del paquete no esta en el modelo sino en el proceso de cuantizacion y empaquetado. Se aplica post-training quantization a INT8 con una receta de calibracion determinista (documentada en examples/rebuild/README.md) y transformaciones de grafo especificas. El resultado se exporta a tres formatos con layouts de tensor distintos pero semantica equivalente, y se compara contra una referencia construida con el flujo por defecto de Qualcomm (PTQ train400). Los hashes del checkpoint estan en config.json, lo que permite verificar la procedencia. No se menciona RLHF, DPO ni tecnicas de alineacion, logicamente por la naturaleza de la tarea.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224 × 224.
- Inferencia INT8 con precision dentro de un punto porcentual respecto a FP32 en top-1 y top-5, segun las tablas del autor.
- Tres rutas de ejecucion: ONNX Runtime con QNN EP, TFLite/LiteRT con QNN delegate y contexto nativo compilado para HTP.
- Preprocesamiento integrado: la normalizacion ImageNet se ejecuta dentro del grafo INT8.
- Ejemplos de uso en Python 3.12 que imprimen las cinco etiquetas y probabilidades mas altas.
- Utilidad para escribir la entrada nativa (rgb.raw) y leer las puntuaciones nativas (scores_native.raw).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador visual puro.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion en el borde sobre hardware Qualcomm: el contexto compilado se ejecuta en el HTP de un SoC ID 603 con latencias p95 de 0,725 ms (TFLite) a 2,423 ms (nativo), adecuado para pipelines de vision en tiempo real embebidos.
- Preetiquetado de datasets de imagenes: dado su bajo coste computacional y su top-5 cercano a FP32, sirve para generar etiquetas preliminares sobre grandes volumenes de imagenes antes de una revision humana.
- Filtrado rapido en aplicaciones moviles: el modelo TFLite de 2,52 MiB cabe en el almacenamiento de un dispositivo movil y permite descartar o priorizar imagenes antes de enviarlas a un modelo mayor en la nube.
- Modulo de verificacion en pipelines de CI: al ser determinista y con hashes documentados, se puede usar como prueba de regresion para comprobar que una cadena de cuantizacion o un runtime concreto no degrada la precision mas alla del umbral esperado.
- Demostraciones de cuantizacion INT8: el repositorio incluye la receta de reconstruccion y comparativas contra el flujo PTQ por defecto de Qualcomm, lo que lo convierte en material de referencia para evaluar tecnicas de cuantizacion.
- Clasificacion de bajo consumo en dispositivos con acelerador neuronal: la ejecucion en HTP libera la CPU para el preprocesamiento (decodificacion JPEG, resize/crop y ranking), que el autor mantiene en el host.
- Prototipado de aplicaciones de vision con ONNX Runtime: el grafo ONNX de 2,55 MiB se integra facilmente en entornos de escritorio o servidor con el execution provider QNN.

## Benchmarks y rendimiento

Precision top-1 / top-5 sobre recortes RGB identicos, segun el autor (medido el 2026-12-10):

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 50,54% / 74,16% | 50,21% / 73,71% | 50,27% / 73,75% | 50,21% / 73,71% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 59,76% / 83,06% | 59,23% / 82,37% | 59,25% / 82,34% | 59,23% / 82,37% |
| ImageNetV2 TopImages (confirmacion final disjunta) | 3869 | 71,44% / 91,26% | 70,66% / 90,70% | 70,79% / 90,93% | 70,66% / 90,70% |

Latencia Linux (JPEG a top-5, p95, medidas el 2026-12-03, mismas condiciones de placa, entrada 224 × 224 y afinidad de CPU; orden ABBABAAB, diez calentamientos y 500 imagenes por ejecucion; mediana de cuatro medidas p95):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 1,166 ms | 1,210 ms | 3,57% |
| TFLite QNN delegate | 0,725 ms | 0,916 ms | 20,86% |
| QNN nativo | 2,423 ms | 2,645 ms | 8,41% |

El autor advierte que estas medidas no sustituyen el benchmark oficial de validacion de ImageNet, que el solapamiento con el conjunto de entrenamiento es desconocido y que no se han medido consumo, temperatura ni memoria.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los artefactos ocupan entre 2,52 y 2,55 MiB, por lo que caben en cualquier acelerador objetivo con holgura.
- GPU recomendadas: no se documentan GPU de escritorio; el paquete esta orientado a Qualcomm SoC ID 603 con QAIRT 2.47.0 sobre Linux AArch64.
- Consumer GPU: el grafo ONNX podria ejecutarse en CPU o GPU convencional mediante ONNX Runtime, pero el autor solo valida el execution provider QNN; no hay datos de rendimiento en GPU de consumo.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con QNN delegate, y runtime QNN nativo con el contexto compilado.
- Python: 3.12 para los ejemplos incluidos.
- Latencia: p95 de 0,725 ms (TFLite), 1,166 ms (ONNX) y 2,423 ms (nativo) en el hardware de referencia, incluyendo decodificacion JPEG en memoria, resize/crop, empaquetado, inferencia HTP y ranking.
- Throughput: no disponible de forma explicita; a partir de las latencias p95 se puede estimar el orden de miles de imagenes por segundo en el hardware objetivo, pero el autor no publica una cifra de throughput.
- Memoria, potencia y consumo termico: no medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv5n-cls-int8 (este) | no disponible | 224 × 224 RGB | INT8 | ONNX, TFLite, contexto QNN | AGPL-3.0 | Hugging Face |
| YOLOv5n-cls FP32 (Ultralytics) | no disponible | 224 × 224 RGB | FP32 | PyTorch (.pt) | AGPL-3.0 | GitHub Ultralytics |
| Referencia PTQ train400 de Qualcomm | no disponible | 224 × 224 RGB | INT8 | contexto QNN | no disponible | no disponible (referencia interna del autor) |

Las alternativas comparables de la misma categoria (clasificadores ligeros tipo MobileNetV3, EfficientNet-B0 o ResNet-18) no aparecen en la informacion proporcionada con datos de rendimiento equiparables, por lo que no se incluyen cifras que no se puedan verificar.

## Limitaciones y advertencias

- Es un clasificador de imagenes, no un modelo de lenguaje: no genera texto, no razona y no soporta conversacion ni agentes.
- Las etiquetas son las 1.000 clases de ImageNet en ingles; no hay soporte multilingue ni clasificacion fuera de ese vocabulario.
- El recorte con Pillow difiere ligeramente del recorte legacy con OpenCV del flujo original, lo que puede introducir pequenas diferencias respecto a otras implementaciones.
- El solapamiento entre los conjuntos de evaluacion y el entrenamiento es desconocido; las cifras de precision no equivalen al benchmark oficial de validacion de ImageNet.
- No se han medido consumo energetico, temperatura ni uso de memoria, lo que limita las estimaciones para produccion en dispositivos con restricciones termicas.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial o la distribucion de derivados exige cumplir las obligaciones de la AGPL y las condiciones de licencia de Ultralytics; conviene revisar ultralytics.com/license antes de desplegar.
- El paquete esta validado unicamente en un SoC y una version de QAIRT concretos; otros hardware Qualcomm o versiones del runtime pueden requerir recompilacion del contexto.
- Riesgo de alucinacion no aplica, pero si de clasificacion erronea en clases visualmente proximas o en imagenes fuera de la distribucion de ImageNet.
- El repositorio tiene un tamano declarado de 0,0 GB y pocas descargas (15), lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolov5n-cls-int8
- Descarga ONNX: https://huggingface.co/anan19990108/yolov5n-cls-int8/resolve/main/onnx/model.onnx
- Descarga TFLite: https://huggingface.co/anan19990108/yolov5n-cls-int8/resolve/main/tflite/model.tflite
- Descarga contexto QNN: https://huggingface.co/anan19990108/yolov5n-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin
- Checkpoint original YOLOv5n-cls: https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5n-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Receta de reconstruccion (referenciada en la model card): examples/rebuild/README.md dentro del repositorio
- Detalles de evaluacion (referenciados en la model card): evaluation/results.json dentro del repositorio
