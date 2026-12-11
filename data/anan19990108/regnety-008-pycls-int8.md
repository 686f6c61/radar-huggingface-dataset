# anan19990108/regnety-008-pycls-int8

## Resumen

regnety-008-pycls-int8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/regnety_008.pycls_in1k, publicada por el usuario anan19990108. Se trata de un clasificador de visión por computador que recibe un recorte RGB de 224x224 píxeles y lo asigna a una de las 1.000 clases de ImageNet. El modelo base es una RegNetY de la familia de redes neuronales convolucionales con conexiones de agregación por grupos, diseñada originalmente por Facebook AI Research y distribuida a través de la librería timm.

La relevancia de esta ficha no reside en la arquitectura en sí, sino en el empaquetado: el autor ofrece tres artefactos cuantizados de forma independiente (ONNX, TFLite y contexto QNN para el acelerador HTP de Qualcomm) con pesos y activaciones de 8 bits, orientados al despliegue en dispositivos edge con NPU. El modelo incluye la normalización de entrada dentro del propio grafo, de modo que acepta píxeles RGB en bruto, y publica mediciones de precisión y latencia sobre el chip QCS8550.

El contexto de uso es el despliegue de clasificación de imágenes de bajo coste en hardware móvil o embebido con aceleración Qualcomm. El repositorio tiene un tamaño declarado de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y los pesos en formato safetensors originales no se incluyen: solo los artefactos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (CNN con conexiones de agregación por grupos), base timm/regnety_008.pycls_in1k |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) en ONNX, TFLite y QNN |
| Idiomas soportados | no disponible (no aplica; clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, contexto QNN (context.bin); safetensors no incluido |

## Arquitectura y entrenamiento

El modelo base es una RegNetY, una familia de redes convolucionales descubierta mediante búsqueda de arquitecturas que parametriza el diseño por anchura, profundidad y resolución de grupos. La variante 008 corresponde al miembro más pequeño de la familia, con un coste computacional reducido. Incluye bloques con conexiones de tipo Squeeze-and-Excitation (la "Y" del nombre) y fue entrenada sobre ImageNet-1k con resolución de 224 píxeles, según la referencia al checkpoint timm/regnety_008.pycls_in1k fijado en el commit ad27a8e.

La información proporcionada no detalla el número de tokens, la composición exacta del dataset ni si hubo ajuste fino con RLHF o DPO; para un clasificador de imágenes estos datos no aplican en los términos habituales de los modelos de lenguaje. La innovación técnica de esta publicación es la cuantización: el autor genera tres artefactos INT8 ejecutados de forma independiente sobre el HTP de Qualcomm, integra la normalización dentro del grafo y sustituye las E/S de frontera en coma flotante por E/S de bytes. La calibración del modelo de referencia se realizó con un conjunto de 400 imágenes.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada INT8 con pesos y activaciones de 8 bits en tres runtimes: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux) y QNN nativo sobre HTP.
- Preprocesado integrado: el modelo incorpora la normalización, por lo que acepta píxeles RGB en bruto (NCHW para ONNX y nativo, NHWC con signo para TFLite).
- Salida de las cinco clases más probables con identificadores, etiquetas y probabilidades cuantizadas.
- Ejecución nativa en dispositivos Linux aarch64 con acelerador Qualcomm HTP (QCS8550).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general ni audio.

## Casos de uso

- Clasificación de imágenes en dispositivos edge con NPU Qualcomm: el artefacto de contexto QNN permite ejecutar la inferencia directamente sobre el HTP del QCS8550 con una latencia p95 de 2,226 ms por imagen, adecuada para pipelines en tiempo real embebidos.
- Moderación de contenido visual en aplicaciones móviles: el modelo TFLite con delegado QNN puede integrarse en apps Android o Linux para etiquetar recortes de imagen antes de enviarlos a un servidor, reduciendo el ancho de banda y la latencia de respuesta.
- Preetiquetado en pipelines de anotación: dado su bajo coste computacional, sirve para generar etiquetas preliminares de ImageNet sobre grandes lotes de imágenes y que los anotadores humanos solo revisen los casos dudosos.
- Indexación y búsqueda visual en catálogos: clasificar automáticamente productos o fotografías en categorías de alto nivel para organizar bibliotecas de imágenes o motores de búsqueda internos.
- Filtrado previo en cámaras y sistemas de vigilancia: descartar fotogramas sin contenido relevante o clasificar escenas antes de activar modelos más pesados, aprovechando el rendimiento del HTP.
- Prototipado y validación de cuantización: el repositorio incluye scripts de inferencia para ONNX y TFLite y un contrato de tensores en config.json, lo que facilita comparar la precisión INT8 frente a FP32 en un despliegue real.
- Despliegue en CPU sin GPU: el artefacto ONNX funciona con ONNX Runtime en CPU, lo que permite usarlo en servidores sin acelerador para tareas de clasificación por lotes de baja criticidad.

## Benchmarks y rendimiento

Precisión sobre ImageNetV2 (el autor no midió la validación completa de ImageNet-1k; el preprocesado difiere del de los benchmarks del paper y se desconoce el solapamiento con el preentrenamiento):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX INT8 | TFLite INT8 | Nativo INT8 |
|---|---:|---|---|---|---|
| mf | 10.000 | 63,43% / 84,55% | 62,73% / 83,95% | 62,73% / 83,95% | 62,73% / 83,95% |
| disjoint | 3.902 | 72,17% / 91,00% | 72,01% / 90,70% | 72,01% / 90,70% | 72,01% / 90,70% |
| topimages-confirm | 3.869 | 81,31% / 95,99% | 80,41% / 95,84% | 80,41% / 95,84% | 80,41% / 95,84% |

Latencia medida en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 (p95 en ms, mediana de cuatro valores p95 por brazo, 500 imágenes por ejecución tras 10 calentamientos, orden ABBABAAB):

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,412 | 1,065 | 24,5% |
| tflite | 1,171 | 0,922 | 21,2% |
| nativo | 2,866 | 2,226 | 22,3% |

La referencia se reconstruyó desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La comparación mide artefactos desplegables con presupuestos de optimización distintos, no algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para CPU y NPU, no para GPU de escritorio.
- GPU recomendadas: no aplica. El despliegue objetivo es CPU (ONNX Runtime, LiteRT) y el acelerador HTP de Qualcomm (QCS8550).
- Cabe en GPU de consumo: no aplica; el modelo es un clasificador convolucional pequeño cuantizado a INT8 y se ejecuta en CPU o NPU.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux) y QNN nativo con qnn-net-run sobre Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia: p95 de 1,065 ms en ONNX, 0,922 ms en TFLite y 2,226 ms en nativo sobre el HTP del QCS8550, incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, pero excluyendo E/S de fichero, carga y creación de contexto.
- Throughput: no disponible de forma explícita; a partir de las latencias p95 indicadas, el orden de magnitud es de cientos a un millar de imágenes por segundo según runtime.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; en destino nativo, RUNTIME_DIR debe contener qnn-net-run, libQnnHtp.so y las librerías de runtime y DSP correspondientes, que se suministran por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Precisión INT8 | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| regnety-008-pycls-int8 (este) | no disponible | 224x224 RGB | Top-1 62,73% (ImageNetV2 mf) | ONNX, TFLite, QNN | MIT | Hugging Face |
| timm/regnety_008.pycls_in1k (base FP32) | no disponible | 224x224 RGB | Top-1 63,43% (ImageNetV2 mf) | safetensors | MIT (según el modelo base) | Hugging Face |
| Referencia W8A8 Qualcomm AI Hub | no disponible | 224x224 RGB | no disponible (verificada solo en 500 imágenes de diagnóstico) | artefacto QNN | no disponible | no disponible |

No se dispone de datos de benchmarks de otros clasificadores comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la referencia de cuantización del propio autor.

## Limitaciones y advertencias

- Solo se han publicado pesos cuantizados INT8; no se incluyen los safetensors originales ni una versión FP32 lista para usar.
- La validación se realizó únicamente sobre ImageNetV2, no sobre la validación completa de ImageNet-1k, y el preprocesado difiere del usado en el paper original; se desconoce el solapamiento con el conjunto de preentrenamiento.
- La pérdida de precisión respecto a FP32 es de hasta 0,9 puntos porcentuales en Top-1 (split topimages-confirm), dentro del margen del 1% declarado por el autor.
- El modelo está limitado a 1.000 clases de ImageNet; no cubre categorías fuera de ese vocabulario ni tareas de detección, segmentación o descripción.
- No hay información sobre sesgos demográficos, geográficos o culturales del modelo base; como todo clasificador ImageNet, puede heredar desequilibrios del dataset original.
- Riesgo de clasificación errónea en imágenes fuera de distribución, con baja resolución o con iluminación atípica; las probabilidades de salida están cuantizadas.
- El artefacto nativo QNN requiere hardware Qualcomm concreto (QCS8550 HTP), Linux aarch64 y QAIRT 2.47.0.260601114230; las librerías de runtime y DSP no se incluyen en el repositorio.
- El repositorio declara 0.0 GB de tamaño y cero descargas; conviene verificar la integridad de los artefactos con SHA256SUMS antes de usarlos en producción.
- La licencia MIT del modelo no cubre necesariamente las licencias de los ejemplos y etiquetas, que se detallan en THIRD_PARTY_LICENSES.txt; revisar antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnety-008-pycls-int8
- Modelo base: https://huggingface.co/timm/regnety_008.pycls_in1k
- README del modelo base fijado: https://huggingface.co/timm/regnety_008.pycls_in1k/blob/ad27a8e42099466890afc4dbcc24cce1340776b9/README.md
- Checkpoint original: https://huggingface.co/timm/regnety_008.pycls_in1k/resolve/ad27a8e42099466890afc4dbcc24cce1340776b9/model.safetensors
- Licencia MIT del modelo: LICENSE (en el repositorio del modelo)
- Atribución: NOTICE (en el repositorio del modelo)
- Licencias de ejemplos y etiquetas: THIRD_PARTY_LICENSES.txt (en el repositorio del modelo)
- Sumas de verificación: SHA256SUMS (en el repositorio del modelo)
- Contrato de tensores: config.json (en el repositorio del modelo)
- Etiquetas: assets/labels.json (en el repositorio del modelo)
- Detalles de evaluación: evaluation/results.json (en el repositorio del modelo)
