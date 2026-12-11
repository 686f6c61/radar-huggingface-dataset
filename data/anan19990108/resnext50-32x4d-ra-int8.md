# anan19990108/resnext50-32x4d-ra-int8

## Resumen

ResNeXt50 32x4d INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes `timm/resnext50_32x4d.ra_in1k`, publicado por el usuario anan19990108 en Hugging Face. El modelo original es una red convolucional ResNeXt con cardinalidad 32 y ancho de cuello de botella 4d, entrenada con recetas de RandAugment sobre ImageNet-1k. Esta variante cuantizada clasifica recortes RGB de 224x224 píxeles en 1.000 clases de ImageNet y devuelve logits cuantizados.

El artefacto se distribuye en tres formatos: ONNX, TFLite y un contexto QNN nativo para el acelerador HTP de Qualcomm. La motivación principal es el despliegue eficiente en dispositivos con aceleradores neuronales, concretamente en el SoC QCS8550 con Linux aarch64. La cuantización es W8A8 (pesos y activaciones de 8 bits) y la normalización está integrada dentro del modelo, de modo que se le suministran bytes RGB crudos.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje ni un modelo generativo, sino un clasificador de imágenes de propósito general, cuantizado, con licencia Apache-2.0 y métricas de precisión y latencia publicadas contra el modelo FP32 de referencia. Es útil para quien necesite un backbone de clasificación ligero en edge o en producción con aceleración Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNeXt-50 32x4d (CNN con bloques residuales de cardinalidad 32) |
| Parametros totales | no disponible (el modelo base ResNeXt50 32x4d ronda los 25 M, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits), con correccion de sesgo INT32 en el clasificador |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model.tflite`), QNN context (`qnn/linux-aarch64-htp/context.bin`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNeXt-50 con cardinalidad 32 y ancho de cuello de botella 4d, un diseno convolucional con conexiones residuales agrupadas. El checkpoint base es `timm/resnext50_32x4d.ra_in1k`, entrenado con recetas de RandAugment sobre ImageNet-1k. Sobre ese checkpoint se aplica una cuantizacion post-entrenamiento a INT8 con pesos y activaciones de 8 bits, y se preservan los logits pre-Softmax en formato INT8.

La innovacion tecnica destacable es una correccion de sesgo INT32 en el clasificador final, ajustada solo con datos de entrenamiento (400 imagenes de Imagenette) emparejando logits FP32 y HTP, sin usar etiquetas. Ademas, el artefacto incorpora E/S de bytes (en lugar de E/S float en los bordes) y salida de logits, lo que reduce la latencia frente a la referencia reconstruida con W8A8 por defecto de Qualcomm AI Hub. La normalizacion esta integrada en el modelo: se suministran bytes RGB crudos en NCHW para ONNX/nativo y NHWC con signo para TFLite.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224.
- Salida de logits cuantizados (no probabilidades); requiere decodificacion externa para obtener etiquetas.
- Normalizacion interna de la entrada, lo que simplifica el preprocesado en produccion.
- Inferencia en CPU via ONNX Runtime y LiteRT, y en acelerador HTP de Qualcomm via QNN.
- Despliegue en Linux aarch64 con QAIRT 2.47.0.260601114230.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion de imagenes en edge con aceleracion Qualcomm: el contexto QNN para HTP permite ejecutar inferencia a unos 2,9 ms p95 en QCS8550, adecuado para pipelines de vision en tiempo real en dispositivos moviles.
- Preetiquetado de datasets de imagen: usar el modelo ONNX o TFLite en CPU para generar etiquetas top-5 sobre grandes volumenes de imagenes antes de una revision humana, aprovechando su precision cercana al FP32 (perdida relativa menor del 1 % en top-1 y top-5).
- Filtrado y moderacion de contenido visual: clasificar recortes en categorias ImageNet para descartar o enrutar imagenes en un pipeline de moderacion, con la ventaja de la normalizacion interna que reduce errores de preprocesado.
- Backbone de clasificacion en aplicaciones moviles: integrar el modelo TFLite en apps Android mediante el delegado QNN, con latencia p95 de 1,3 ms en el hardware probado.
- Analitica de retail o industria: clasificar productos o piezas en lineas de produccion usando el formato ONNX en CPU o el contexto nativo en hardware Qualcomm, segun el presupuesto de latencia.
- Prototipado rapido de vision por computador: usar el modelo como linea base cuantizada para comparar arquitecturas o tecnicas de cuantizacion, dado que publica metricas detalladas de precision y latencia frente a FP32 y a una referencia W8A8.

## Benchmarks y rendimiento

Precision sobre ImageNetV2 (top-1 / top-5):

| Split | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| MatchedFrequency | 10000 | 67,77 % / 87,27 % | 67,66 % / 87,18 % | 67,66 % / 87,18 % | 67,66 % / 87,18 % |
| Threshold0.7 (subconjunto disjunto) | 3902 | 75,96 % / 93,34 % | 75,68 % / 93,29 % | 75,68 % / 93,29 % | 75,68 % / 93,29 % |
| TopImages (subconjunto de confirmacion) | 3869 | 84,05 % / 97,26 % | 83,77 % / 97,21 % | 83,77 % / 97,21 % | 83,77 % / 97,21 % |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y top-5:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,994 | 1,581 | 20,7 % |
| tflite | 1,582 | 1,301 | 17,7 % |
| nativo | 3,533 | 2,925 | 17,2 % |

No se midieron la validacion oficial completa de ImageNet-1k ni el solapamiento con el pretraining.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de ~25 M de parametros en INT8, la huella es del orden de decenas de MB, pero no se confirma en la informacion.
- GPU recomendadas: no se proporcionan; el modelo esta orientado a CPU y a aceleradores Qualcomm HTP.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se confirma.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN), y QNN nativo con `qnn-net-run` en Linux aarch64.
- Latencia y throughput: p95 de 1,301 a 2,925 ms segun runtime en QCS8550 HTP; no se publica throughput.
- Requisitos de entorno: Python 3.12 en host Linux; para inferencia nativa, `RUNTIME_DIR` debe contener `qnn-net-run`, `lib/libQnnHtp.so` y las librerias de runtime/DSP correspondientes, suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Precision (ImageNetV2 MF top-1) |
|---|---|---|---|---|---|
| anan19990108/resnext50-32x4d-ra-int8 | no disponible | 224x224 | INT8 W8A8 | Apache-2.0 | 67,66 % |
| timm/resnext50_32x4d.ra_in1k (FP32) | no disponible | 224x224 | FP32 | Apache-2.0 | 67,77 % |
| Referencia Qualcomm AI Hub W8A8 (reconstruida) | no disponible | 224x224 | INT8 W8A8 | no disponible | no disponible (solo se comprobo en 500 imagenes diagnosticas) |

No se dispone de datos de otros clasificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet; no es un modelo generativo ni de lenguaje.
- Devuelve logits cuantizados, no probabilidades; requiere decodificacion y posible calibracion externa.
- La validacion oficial completa de ImageNet-1k no se midio; las metricas provienen de subconjuntos de ImageNetV2.
- La correccion de sesgo se ajusto con 400 imagenes de Imagenette sin etiquetas; puede no generalizar a dominios muy distintos.
- Riesgo de sesgo heredado del dataset ImageNet y de la receta de entrenamiento original.
- El contexto QNN esta atado a hardware QCS8550 HTP, Linux aarch64 y QAIRT 2.47.0.260601114230; no es portable a otros aceleradores sin recompilacion.
- La inferencia nativa requiere librerias de runtime/DSP suministradas por separado, lo que complica el despliegue.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las licencias de etiquetas y atribuciones incluidas en el repositorio.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8
- Modelo base: https://huggingface.co/timm/resnext50_32x4d.ra_in1k
- Checkpoint original: https://huggingface.co/timm/resnext50_32x4d.ra_in1k/resolve/5f3db49db76b4ccb53aa11ad65f41647e8063426/model.safetensors
- README del modelo base fijado: https://huggingface.co/timm/resnext50_32x4d.ra_in1k/blob/5f3db49db76b4ccb53aa11ad65f41647e8063426/README.md
- Licencia: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8/blob/main/NOTICE
- Licencias de terceros (etiquetas): https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8/blob/main/SHA256SUMS
- Contrato de tensores y decodificador: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8/blob/main/assets/labels.json
- Detalles de evaluacion: https://huggingface.co/anan19990108/resnext50-32x4d-ra-int8/blob/main/evaluation/results.json
- ImageNetV2 MatchedFrequency: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-matched-frequency.tar.gz
- ImageNetV2 Threshold0.7: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-threshold0.7.tar.gz
- ImageNetV2 TopImages: https://huggingface.co/datasets/vaishaal/ImageNetV2/resolve/d626240be2538720e83103a0e1178d24aca8b12c/imagenetv2-top-images.tar.gz
