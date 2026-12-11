# anan19990108/resnet50d-a3-int8

## Resumen

resnet50d-a3-int8 es una version cuantizada a INT8 del modelo de clasificacion de imagenes timm/resnet50d.a3_in1k, publicada por el usuario anan19990108. Se trata de un ResNet-50-D (la variante "deep" con bloque stem mejorado) entrenado originalmente por el equipo de timm sobre ImageNet-1k y posteriormente convertido a tres formatos de despliegue cuantizados: ONNX, TFLite y un contexto nativo para el acelerador HTP de Qualcomm. El modelo clasifica un recorte RGB de 224x224 pixeles en una de las 1.000 clases de ImageNet.

La relevancia de esta ficha no reside en la arquitectura, que es un CNN clasico, sino en el trabajo de cuantizacion y empaquetado para inferencia en el borde (edge). El autor publica artefactos listos para ejecutar en CPU (ONNX Runtime, LiteRT) y en el HTP del SoC QCS8550, con pesos y activaciones en 8 bits, y documenta la perdida de precision frente al modelo FP32 original. Es un ejemplo practico de como llevar un backbone de vision a produccion en dispositivos con recursos limitados manteniendo una precision casi identica.

El repositorio es pequeno (0,1 GB) y contiene unicamente los artefactos de inferencia, no los pesos en formato de entrenamiento. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50-D (CNN con conexiones residuales, variante deep stem) |
| Parametros totales | no disponible (el modelo base ResNet-50-D ronda los 25,6 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, contexto QNN nativo (context.bin) |

## Arquitectura y entrenamiento

El modelo base es un ResNet-50-D, una variante de ResNet-50 que modifica el bloque stem (tres convoluciones 3x3 en lugar de la 7x7 inicial) y el downsample, mejorando la precision sin cambiar sustancialmente el coste computacional. Fue entrenado por el equipo de timm sobre ImageNet-1k con el pipeline de entrenamiento de referencia de la libreria (resolucion 224, aumentos de datos estandar). No se dispone de informacion detallada sobre el numero de tokens, composicion del dataset ni uso de RLHF, ya que no aplica a un clasificador de vision.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion post-entrenamiento a INT8. El autor genera tres artefactos independientes (ONNX, TFLite y QNN) y los evalua por separado en el HTP del QCS8550 con QAIRT 2.47.0. El modelo incorpora la normalizacion en su interior y acepta pixeles RGB en bruto como entrada: NCHW para ONNX y nativo, y NHWC con signo para TFLite. El calibrado se realizo con un conjunto de 400 imagenes, segun se deduce de la comparacion con el modelo de referencia de Qualcomm AI Hub. No se documenta el algoritmo exacto de cuantizacion (probablemente PTQ con calibracion por entropia o min-max, no confirmado).

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Inferencia acelerada en el HTP del SoC Qualcomm QCS8550 mediante el contexto QNN nativo.
- Devuelve los cinco IDs de clase, etiquetas y probabilidades cuantizadas.
- Normalizacion integrada en el grafo: no requiere preprocesado externo mas alla del recorte y el formateo de pixeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un clasificador de vision puro).
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el contexto QNN nativo permite ejecutar el modelo en el HTP del QCS8550 con una latencia p95 de 2,685 ms por imagen (incluyendo decodificacion JPEG, recorte, empaquetado e inferencia), lo que lo hace adecuado para aplicaciones de camara en tiempo real.
- Moderacion de contenido visual en movil: con un coste de ~1,5 ms por imagen en ONNX CPU, se pueden procesar lotes de imagenes en un servidor modesto o en un dispositivo antes de enviarlas a la nube, reduciendo ancho de banda y latencia.
- Pre-etiquetado de datasets: el modelo puede usarse para generar etiquetas iniciales de ImageNet sobre grandes colecciones de imagenes, que luego se revisan manualmente, acelerando el etiquetado.
- Filtrado en pipelines de vision industrial: clasificacion rapida de recortes en lineas de inspeccion donde el HTP o una CPU integrada pueden ejecutar el modelo sin GPU dedicada.
- Prototipado de sistemas de recuperacion de imagenes: el clasificador puede actuar como extractor de etiquetas para indexar y buscar imagenes por categoria en un catalogo.
- Demostracion de cuantizacion INT8 en formacion: el repositorio incluye scripts de inferencia para ONNX y TFLite y un flujo nativo documentado, util como referencia para llevar otros backbones de timm a INT8 en Qualcomm.
- Clasificacion offline en dispositivos sin conectividad: al ser un artefacto pequeno (0,1 GB) y ejecutable en CPU, puede desplegarse en entornos aislados.

## Benchmarks y rendimiento

El autor publica resultados de precision sobre tres splits de ImageNetV2 (no sobre ImageNet-1k completo) comparando FP32 con los tres artefactos INT8. La perdida relativa se mantiene por debajo de 1 punto porcentual en todos los casos.

| Split de ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX INT8 | TFLite INT8 | Nativo INT8 |
|---|---:|---|---|---|---|
| mf | 10.000 | 66,61% / 86,16% | 66,48% / 86,05% | 66,48% / 86,05% | 66,48% / 86,05% |
| disjoint | 3.902 | 74,47% / 92,31% | 74,45% / 92,08% | 74,45% / 92,08% | 74,45% / 92,08% |
| topimages-confirm | 3.869 | 82,61% / 96,30% | 82,40% / 96,25% | 82,40% / 96,25% | 82,40% / 96,25% |

Latencia medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0), p95 en milisegundos, extremo a extremo incluyendo decodificacion JPEG, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero y creacion de contexto:

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,854 | 1,489 | 19,7% |
| tflite | 1,557 | 1,275 | 18,1% |
| nativo | 3,315 | 2,685 | 19,0% |

La referencia es un modelo reconstruido por el autor con el W8A8 por defecto de Qualcomm AI Hub y el mismo conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. La comparacion de latencia no aisla algoritmos de cuantizacion, sino artefactos desplegables con distintos presupuestos de optimizacion. No se midio la validacion completa de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, un modelo INT8 de este tamano ocupa del orden de decenas de MB, aunque no se documenta el uso en GPU.
- GPU recomendadas: no se documenta uso en GPU; el modelo esta optimizado para CPU (ONNX Runtime, LiteRT) y para el HTP del QCS8550.
- Cabe en cualquier GPU consumer y en CPU de gama baja; el repositorio completo pesa 0,1 GB.
- Opciones de despliegue: ONNX Runtime (CPU), LiteRT/TFLite (CPU y delegado QNN en Linux), y ejecucion nativa con qnn-net-run sobre el HTP del QCS8550 (QAIRT 2.47.0.260601114230).
- Latencia: p95 de 1,489 ms (ONNX), 1,275 ms (TFLite) y 2,685 ms (nativo QNN) en QCS8550 HTP, extremo a extremo con decodificacion JPEG incluida.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; para inferencia nativa se necesita RUNTIME_DIR con qnn-net-run, lib/libQnnHtp.so y las librerias de runtime/DSP correspondientes, suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50d-a3-int8 (este) | no disponible (~25,6 M en el base) | 224x224 RGB | INT8 W8A8 | Apache-2.0 | ONNX, TFLite, QNN |
| timm/resnet50d.a3_in1k (base) | no disponible (~25,6 M) | 224x224 RGB | FP32 | Apache-2.0 | safetensors en HF |
| Referencia Qualcomm AI Hub W8A8 | no disponible | 224x224 RGB | INT8 W8A8 | no disponible | artefacto generado por el autor, no publicado |

No se dispone de datos de benchmarks de otros clasificadores comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la referencia de cuantizacion construida por el autor. No se han publicado comparaciones con MobileNet, EfficientNet u otros backbones en este repositorio.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet; no es un modelo generativo ni un detector de objetos.
- La validacion se realizo sobre splits de ImageNetV2, no sobre la validacion completa de ImageNet-1k; el autor lo indica explicitamente.
- El solapamiento entre el conjunto de preentrenamiento y los datos de evaluacion es desconocido, lo que impide descartar contaminacion.
- La comparacion de latencia se hace contra un modelo de referencia construido por el autor, no contra un artefacto publicado por Qualcomm; no aisla el efecto del algoritmo de cuantizacion.
- La inferencia nativa requiere el runtime QNN y las librerias DSP suministradas por separado, lo que anade complejidad de despliegue.
- El modelo incorpora la normalizacion internamente y espera pixeles RGB en bruto; usar un pipeline de preprocesado estandar de timm puede degradar la precision.
- El repositorio no incluye los pesos en formato de entrenamiento (safetensors), solo artefactos de inferencia cuantizados.
- Riesgo de sesgo: hereda los sesgos de ImageNet-1k en cuanto a representacion de clases y contextos.
- Licencia Apache-2.0 permite uso comercial, pero las etiquetas WordNet tienen su propia licencia recogida en THIRD_PARTY_LICENSES.txt, que debe revisarse.
- No hay garantia de soporte ni mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet50d-a3-int8
- Modelo base: https://huggingface.co/timm/resnet50d.a3_in1k
- README del modelo base (commit fijado): https://huggingface.co/timm/resnet50d.a3_in1k/blob/ec3a00f2c039542078d2d103e6bb5852e9865923/README.md
- Checkpoint original: https://huggingface.co/timm/resnet50d.a3_in1k/resolve/ec3a00f2c039542078d2d103e6bb5852e9865923/model.safetensors
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de comprobacion: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/SHA256SUMS
- Detalles de evaluacion: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/evaluation/results.json
- Contrato de tensor: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet50d-a3-int8/blob/main/assets/labels.json
