# anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn

## Resumen

RegNetY-008-pycls INT8 es una version cuantizada a 8 bits del modelo de clasificacion de imagenes RegNetY-008 de la libreria timm, publicado por el usuario anan19990108 en Hugging Face. El modelo clasifica recortes RGB de 224x224 pixeles en las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm. La cuantizacion cubre tanto pesos como activaciones (W8A8), lo que reduce el peso de los artefactos a entre 6,34 y 7,05 MiB.

El modelo resuelve un problema de despliegue en el borde: llevar un clasificador de imagenes de calidad razonable a dispositivos con recursos limitados, en particular plataformas Linux aarch64 con DSP Hexagon de Qualcomm (QCS8550). La relevancia actual radica en que ofrece artefactos listos para produccion con contrato de tensor documentado, etiquetas incluidas y mediciones de latencia y precision publicadas, algo poco comun en repositorios de cuantizacion.

Al tratarse de una version cuantizada de un checkpoint existente, no aporta arquitectura nueva ni entrenamiento adicional: hereda la arquitectura RegNetY de timm y la somete a un proceso de cuantizacion post-entrenamiento con calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional de la familia RegNet con bloques Squeeze-and-Excitation), variante 008 |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 con cuantizacion de pesos y activaciones (W8A8) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (6,34 MiB), TFLite (6,55 MiB), contexto QNN nativo (7,05 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es RegNetY-008, una red convolucional de la familia RegNet disenada por Facebook AI Research y distribuida a traves de timm. Los bloques RegNetY incorporan capas Squeeze-and-Excitation, que aplican atencion por canal para recalibrar las caracteristicas intermedias. El checkpoint base es `timm/regnety_008.pycls_in1k`, entrenado sobre ImageNet-1k con la receta de timm.

Sobre ese checkpoint se ha aplicado un proceso de cuantizacion post-entrenamiento a 8 bits para pesos y activaciones. El autor indica que la calibracion se realizo con un conjunto de 400 imagenes y que la referencia de comparacion se reconstruyo desde el mismo checkpoint con la configuracion W8A8 por defecto de Qualcomm AI Hub. El modelo integra la normalizacion en el propio grafo: la entrada es RGB en bruto, en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. No se ha realizado reentrenamiento ni ajuste fino adicional; el autor senala que el solapamiento con los datos de preentrenamiento es desconocido.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet a partir de un recorte RGB de 224x224 pixeles.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Aceleracion en DSP Hexagon HTP de Qualcomm mediante el backend QNN, en Linux aarch64.
- Normalizacion integrada en el modelo, lo que simplifica el preprocesado en produccion.
- Salida de Top-5 con identificadores de clase, etiquetas y probabilidades cuantizadas.
- Contrato de tensor documentado en `config.json` y fichero de etiquetas en `assets/labels.json`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un clasificador de vision.

## Casos de uso

- Clasificacion de imagenes en dispositivos moviles o embebidos: el artefacto TFLite de 6,55 MiB cabe en memoria flash y RAM de dispositivos modestos, permitiendo clasificar fotos en local sin conexion ni envio a la nube.
- Inferencia acelerada en hardware Qualcomm: el contexto QNN de 7,05 MiB se ejecuta en el HTP de un QCS8550 con una latencia p95 de 2,226 ms por imagen en el benchmark del autor, adecuado para pipelines de vision en tiempo real en camaras o robots.
- Filtrado y etiquetado previo en pipelines de datos: con una latencia inferior a 3 ms por imagen en el acelerador, el modelo sirve para preetiquetar grandes lotes de imagenes antes de un proceso de anotacion humana o de un modelo mayor.
- Moderacion y triaje de contenido visual: clasificar imagenes subidas por usuarios en un servidor Linux con ONNX Runtime (p95 de 1,065 ms) para derivar solo las categorias relevantes a revision humana.
- Prototipado rapido de aplicaciones de vision: el paquete incluye scripts de ejemplo (`examples/infer.py`) y etiquetas, lo que permite tener una linea base funcional en minutos con `hf download`.
- Sistemas de bajo consumo en el borde: al usar cuantizacion W8A8 y entradas de bytes en lugar de float, reduce el ancho de banda de memoria y el consumo energetico frente a la version FP32.
- Verificacion de despliegue en produccion: el autor publica checksums (`SHA256SUMS`) y resultados de evaluacion en `evaluation/results.json`, lo que facilita la trazabilidad y la validacion de artefactos antes de desplegarlos.

## Benchmarks y rendimiento

El autor publica resultados de precision sobre tres subconjuntos de ImageNetV2, comparando FP32 con los tres artefactos cuantizados (ONNX, TFLite y nativo), todos ejecutados en Linux HTP con el mismo recorte bilineal de 224 pixeles:

| Subconjunto ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 63,43% / 84,55% | 62,73% / 83,95% | 62,73% / 83,95% | 62,73% / 83,95% |
| disjoint | 3.902 | 72,17% / 91,00% | 72,01% / 90,70% | 72,01% / 90,70% | 72,01% / 90,70% |
| topimages-confirm | 3.869 | 81,31% / 95,99% | 80,41% / 95,84% | 80,41% / 95,84% | 80,41% / 95,84% |

La perdida relativa en cada subconjunto es inferior a 1 punto porcentual. El autor advierte de que el preprocesado difiere de los benchmarks del publicador o del paper, que el solapamiento con el preentrenamiento es desconocido y que no se ha medido la validacion completa de ImageNet-1k.

En cuanto a latencia, medida en QCS8550 HTP con QAIRT 2.47.0.260601114230, con 10 calentamientos y 500 imagenes por ejecucion, la tabla reporta la mediana de cuatro valores p95 por brazo:

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,412 | 1,065 | 24,5% |
| tflite | 1,171 | 0,922 | 21,2% |
| nativo | 2,866 | 2,226 | 22,3% |

La medicion cubre decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga del modelo y creacion del contexto. La referencia se reconstruyo desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. El autor senala que la comparacion enfrenta artefactos desplegables con presupuestos de optimizacion local distintos, no algoritmos de cuantizacion aislados.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo pesa entre 6,34 y 7,05 MiB en disco y requiere una huella de memoria en el orden de decenas de MiB para activaciones intermedias, aunque el dato exacto de pico de memoria no esta disponible.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU y a DSP Hexagon HTP, no se documentan requisitos de GPU.
- Cabe en GPU de consumo: si, por tamano, aunque no es su escenario objetivo y no se han publicado mediciones en GPU.
- Plataformas objetivo documentadas: CPU con ONNX Runtime, CPU con LiteRT, y Linux aarch64 con QNN EP o el runtime nativo QNN sobre QCS8550 HTP.
- Opciones de despliegue: `onnxruntime` (CPU y QNN EP), LiteRT/TFLite (CPU y QNN delegate), y `qnn-net-run` con `libQnnHtp.so` y las librerias de runtime y DSP del objetivo (suministradas aparte).
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; QAIRT 2.47.0.260601114230 para la ruta nativa.
- Latencia y throughput estimados: p95 de 0,922 ms (TFLite), 1,065 ms (ONNX) y 2,226 ms (nativo) en QCS8550 HTP, segun las mediciones del autor; el throughput no se publica de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Contexto de uso |
|---|---|---|---|---|---|
| RegNetY-008 INT8 (este modelo) | no disponible | 224x224 RGB | ONNX, TFLite, QNN | MIT | Clasificacion ImageNet en CPU y DSP Qualcomm |
| `timm/regnety_008.pycls_in1k` (FP32) | no disponible | 224x224 RGB | safetensors | MIT | Checkpoint original sin cuantizar; mayor tamano y sin artefactos de despliegue |
| `timm/regnety_016.pycls_in1k` | no disponible | 224x224 RGB | safetensors | MIT | Variante mayor de la misma familia; no disponible en este repositorio en formato INT8 |

No se dispone de datos de benchmarks comparativos con otros modelos cuantizados de la misma categoria en la informacion proporcionada. Las unicas comparaciones publicadas son frente a la version FP32 del mismo checkpoint y frente a una referencia reconstruida con W8A8 por defecto de Qualcomm AI Hub.

## Limitaciones y advertencias

- La evaluacion se ha realizado sobre subconjuntos de ImageNetV2, no sobre la validacion completa de ImageNet-1k; el rendimiento en dominios distintos de ImageNet no esta medido.
- El preprocesado usado en los benchmarks difiere del de los benchmarks del publicador y del paper, por lo que las cifras no son directamente comparables con las publicadas para el modelo original.
- El solapamiento entre los datos de preentrenamiento y los conjuntos de evaluacion es desconocido, lo que impide descartar contaminacion.
- La cuantizacion W8A8 introduce una perdida de precision de hasta 1 punto porcentual en Top-1 y Top-5 respecto a FP32 en los subconjuntos medidos.
- El modelo clasifica exclusivamente en las 1.000 clases de ImageNet; no detecta objetos, no segmenta y no genera descripciones.
- La ruta nativa QNN requiere librerias de runtime y DSP suministradas por separado y una version concreta de QAIRT (2.47.0.260601114230); no es un artefacto autocontenido.
- La comparacion de latencia se hace frente a una referencia reconstruida por el autor, no frente a un modelo publicado por Qualcomm, y con presupuestos de optimizacion distintos.
- Las etiquetas y los ejemplos incluidos tienen licencias propias recogidas en `THIRD_PARTY_LICENSES.txt`, que deben revisarse antes de un uso comercial.
- La licencia del modelo es MIT, permisiva para uso comercial, pero la atribucion debe conservarse segun `NOTICE`.
- No se documentan sesgos especificos del modelo; al derivar de ImageNet-1k, hereda los sesgos de clases y de representacion de ese conjunto de datos.
- El riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si el de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnety_008.pycls_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/regnety_008.pycls_in1k/resolve/ad27a8e42099466890afc4dbcc24cce1340776b9/model.safetensors
- README del modelo base (version fijada): https://huggingface.co/timm/regnety_008.pycls_in1k/blob/ad27a8e42099466890afc4dbcc24cce1340776b9/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensor: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Resultados de evaluacion: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/blob/main/NOTICE
- Checksums: https://huggingface.co/anan19990108/regnety-008-pycls-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
