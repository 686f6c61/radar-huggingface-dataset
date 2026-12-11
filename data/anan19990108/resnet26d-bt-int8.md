# anan19990108/resnet26d-bt-int8

## Resumen

resnet26d-bt-int8 es una version cuantizada a INT8 del modelo de clasificacion de imagenes timm/resnet26d.bt_in1k, publicada por el usuario anan19990108. Se trata de una ResNet de tipo "deep tiered" (resnet26d) entrenada originalmente sobre ImageNet-1k y redistribuida en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm. El modelo clasifica un recorte RGB de 224x224 pixeles en una de las 1.000 clases de ImageNet.

La relevancia de esta ficha no reside en la arquitectura (una CNN convolucional clasica, sin atencion ni componentes generativos), sino en el trabajo de cuantizacion y empaquetado para inferencia en el borde. El autor reporta que las tres rutas INT8 (ONNX, TFLite y nativo QNN) mantienen la precision Top-1 y Top-5 dentro de 1 punto porcentual respecto al modelo FP32 sobre tres splits de ImageNetV2, y reducen la latencia p95 entre un 21,7 % y un 26,8 % frente a una referencia reconstruida con la cuantizacion por defecto de Qualcomm AI Hub.

El modelo esta pensado para despliegue en dispositivos con acelerador Hexagon (QCS8550) bajo Linux aarch64, aunque tambien funciona en CPU mediante ONNX Runtime o LiteRT. La licencia es Apache-2.0 y el checkpoint base es de timm, lo que facilita su reutilizacion en pipelines de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet "deep tiered" (resnet26d), CNN convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (context.bin) |

## Arquitectura y entrenamiento

La arquitectura base es resnet26d, una variante "deep tiered" de ResNet con 26 capas y conexiones residuales, tal como la implementa la libreria timm. El checkpoint original (timm/resnet26d.bt_in1k) fue entrenado sobre ImageNet-1k; el sufijo "bt" hace referencia a la receta de entrenamiento de timm (bag of tricks). Esta version no ha sido reentrenada: es una conversion del checkpoint original a INT8 mediante cuantizacion post-entrenamiento.

El autor no detalla en la model card el algoritmo exacto de cuantizacion ni el conjunto de calibracion utilizado para generar los artefactos, mas alla de mencionar que la referencia comparativa emplea el conjunto de calibracion de 400 imagenes de Qualcomm AI Hub. La innovacion tecnica destacable es el empaquetado: el modelo incluye la normalizacion internamente y acepta pixeles RGB en bruto como entrada (NCHW para ONNX y nativo, NHWC con signo para TFLite), lo que elimina pasos de preprocesado en el dispositivo. El contexto QNN esta compilado para el HTP de QCS8550 con QAIRT 2.47.0.260601114230.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia INT8 con pesos y activaciones de 8 bits en los tres formatos.
- Preprocesado integrado: normalizacion incluida en el grafo, entrada de pixeles en bruto.
- Despliegue en CPU via ONNX Runtime y LiteRT, y en acelerador Hexagon HTP via QNN.
- Salida de cinco clases con IDs, etiquetas y probabilidades cuantizadas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad beyond classification.

## Casos de uso

- Clasificacion de imagenes en el borde: el modelo cabe en el HTP de un QCS8550 y procesa un recorte 224x224 en torno a 1 ms p95, lo que permite etiquetar fotogramas o imagenes en dispositivos moviles y de IoT sin enviar datos a la nube.
- Preetiquetado de datasets de vision: usar la salida Top-5 para sugerir etiquetas ImageNet sobre grandes volumenes de imagenes antes de la revision humana, aprovechando el throughput del formato ONNX en CPU.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias gruesas de ImageNet para descartar o enrutar contenido antes de un modelo mas costoso.
- Pipelines de vision embebida en Linux aarch64: integrar el contexto QNN en aplicaciones nativas que ya usan QAIRT, manteniendo el paquete y las librerias del runtime en el objetivo.
- Benchmarking de cuantizacion: servir como artefacto de referencia para comparar estrategias W8A8 y medir la perdida de precision frente a FP32 en ImageNetV2.
- Prototipado rapido en CPU: con ONNX Runtime o LiteRT se puede validar un pipeline de clasificacion sin hardware Qualcomm, usando los mismos artefactos que luego se desplegaran en el dispositivo.
- Educacion y demos: ejemplo compacto de conversion de un checkpoint timm a INT8 en tres formatos con scripts de inferencia incluidos.

## Benchmarks y rendimiento

Precision sobre ImageNetV2 (Top-1 / Top-5), comparando FP32 con las tres rutas INT8:

| Split | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 63,50 % / 84,85 % | 63,68 % / 84,68 % | 63,68 % / 84,68 % | 63,68 % / 84,68 % |
| disjoint | 3.902 | 72,73 % / 91,82 % | 72,76 % / 91,44 % | 72,76 % / 91,44 % | 72,76 % / 91,44 % |
| topimages-confirm | 3.869 | 80,98 % / 96,23 % | 81,08 % / 96,28 % | 81,08 % / 96,28 % | 81,08 % / 96,28 % |

Latencia p95 medida en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 (mediana de cuatro valores p95 por brazo, 500 imagenes por ejecucion, 10 calentamientos):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,495 | 1,095 | 26,8 % |
| tflite | 1,237 | 0,955 | 22,8 % |
| nativo | 2,996 | 2,347 | 21,7 % |

El autor advierte que la referencia se reconstruyo con la cuantizacion W8A8 por defecto de Qualcomm AI Hub sobre el mismo checkpoint y no es un modelo publicado por Qualcomm; ademas, la referencia conserva E/S en coma flotante mientras este modelo usa E/S en bytes, por lo que la comparacion refleja artefactos desplegables con distinto presupuesto de optimizacion. No se midio la validacion completa de ImageNet-1k.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de vision y esta orientado a inferencia en dispositivo, no a GPU de escritorio.
- GPU recomendadas: no aplica para el objetivo principal; el despliegue nativo esta pensado para el acelerador Hexagon HTP de QCS8550.
- Consumer GPU: no se documenta soporte ni rendimiento en GPU de consumo (RTX 4090, etc.); el modelo se distribuye para CPU y HTP.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT (CPU y delegado QNN en Linux), y QNN nativo con qnn-net-run sobre Linux aarch64.
- Latencia: p95 de aproximadamente 0,955 ms (TFLite), 1,095 ms (ONNX) y 2,347 ms (nativo) en QCS8550 HTP, incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creacion de contexto.
- Throughput: no disponible de forma explicita; se puede derivar del p95 pero el autor no lo publica.
- Requisitos de entorno: Python 3.12 en host Linux; el despliegue nativo requiere RUNTIME_DIR con qnn-net-run, lib/libQnnHtp.so y librerias de runtime/DSP del objetivo, suministradas aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet26d-bt-int8 (este) | no disponible | 224x224 RGB | INT8 W8A8 | Apache-2.0 | ONNX, TFLite, QNN |
| timm/resnet26d.bt_in1k (base) | no disponible | 224x224 RGB | FP32 | Apache-2.0 | safetensors (timm) |
| Referencia Qualcomm AI Hub W8A8 | no disponible | 224x224 RGB | INT8 W8A8 | no disponible | no disponible |

La comparativa se limita al checkpoint base y a la referencia reconstruida por el autor, ya que la model card no incluye otros modelos de clasificacion comparables. No se dispone de datos de parametros totales ni de comparaciones con otras familias (MobileNet, EfficientNet, ViT) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no es un modelo generativo ni multilingue.
- La validacion se realizo sobre splits de ImageNetV2, no sobre la validacion completa de ImageNet-1k; el propio autor lo senala como limitacion.
- El solapamiento entre el conjunto de preentrenamiento y los datos de evaluacion es desconocido, por lo que las cifras de precision pueden estar optimistas.
- La comparacion de latencia frente a la referencia no aisla algoritmos de cuantizacion: los artefactos difieren en E/S (bytes frente a coma flotante) y en presupuesto de optimizacion.
- El contexto QNN esta compilado para QCS8550 HTP con una version concreta de QAIRT; no es portable a otros aceleradores sin recompilacion.
- El despliegue nativo exige suministrar manualmente las librerias de runtime y DSP de Qualcomm, que no se incluyen en el repositorio.
- Riesgo de sesgo heredado de ImageNet-1k en las categorias y en el etiquetado WordNet.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- Licencia Apache-2.0 permite uso comercial, pero las etiquetas WordNet tienen su propia licencia recogida en THIRD_PARTY_LICENSES.txt, que debe revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet26d-bt-int8
- Modelo base: https://huggingface.co/timm/resnet26d.bt_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/resnet26d.bt_in1k/resolve/56e8d0a94adb195dfff8525f3eac6b5f415d4444/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/resnet26d.bt_in1k/blob/56e8d0a94adb195dfff8525f3eac6b5f415d4444/README.md
- Licencia Apache-2.0: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/NOTICE
- Licencias de terceros (WordNet): https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificacion: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/assets/labels.json
- Detalles de evaluacion: https://huggingface.co/anan19990108/resnet26d-bt-int8/blob/main/evaluation/results.json
