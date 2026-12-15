# anan19990108/regnetx-006-pycls-int8

## Resumen

RegNetX-006-pycls INT8 es un modelo de clasificacion de imagenes cuantizado a 8 bits, derivado del checkpoint `timm/regnetx_006.pycls_in1k` de la libreria timm. Clasifica un recorte RGB de 224x224 pixeles en 1.000 clases de ImageNet. El autor, anan19990108, lo publica en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm.

El modelo esta pensado para inferencia en el borde (edge), concretamente en hardware Qualcomm QCS8550 con Linux aarch64, donde el autor reporta latencias p95 por debajo de 1 ms en ONNX y TFLite y de 2,2 ms en la ruta nativa QNN. La cuantizacion W8A8 (pesos y activaciones de 8 bits) reduce el tamano de los artefactos a entre 6,2 y 7,5 MiB, lo que facilita su integracion en dispositivos con memoria limitada.

Su relevancia radica en que ofrece artefactos listos para produccion con contratos de entrada documentados (RGB crudo, NCHW para ONNX y NHWC con signo para TFLite), normalizacion incluida en el grafo y una evaluacion de precision frente al modelo FP32 original en tres particiones de ImageNetV2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (red neuronal convolucional, familia RegNet) |
| Parametros totales | no disponible (modelo base RegNetX-006; el paquete cuantizado ocupa 6,20-7,49 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8: pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite y QNN context (context.bin) |

## Arquitectura y entrenamiento

La arquitectura es RegNetX, una familia de redes convolucionales disenada mediante busqueda de diseno de espacio (design space exploration) que parametriza la anchura y profundidad de las etapas. El modelo base es `timm/regnetx_006.pycls_in1k`, entrenado para clasificacion de ImageNet-1k con 1.000 clases. El autor no documenta el numero de parametros totales ni los detalles del entrenamiento original; esa informacion pertenece al checkpoint de timm, no a esta ficha.

La innovacion tecnica de esta publicacion es la cuantizacion y el empaquetado para despliegue: se generan tres artefactos independientes (ONNX de 6,20 MiB, TFLite de 6,37 MiB y contexto QNN de 7,49 MiB) con pesos y activaciones de 8 bits. El modelo incorpora la normalizacion dentro del grafo, de modo que la entrada es RGB crudo en bytes: NCHW para ONNX y nativo, y NHWC con signo para TFLite. El autor indica que la cuantizacion se calibro con un conjunto de 400 imagenes y que la referencia de comparacion es un modelo reconstruido con el flujo por defecto de Qualcomm AI Hub (W8A8), no un modelo publicado por Qualcomm.

## Capacidades

- Clasificacion de imagenes: asigna un recorte RGB de 224x224 a una de 1.000 clases de ImageNet.
- Inferencia cuantizada INT8 en CPU (ONNX Runtime, LiteRT) y en el acelerador HTP de Qualcomm (QNN).
- Contrato de entrada documentado con normalizacion integrada en el grafo.
- Salida con cinco IDs de clase, etiquetas y probabilidades cuantizadas (segun los ejemplos del autor).
- No soporta generacion de texto, codigo, matematicas, vision generativa, tool calling ni agentes.
- No tiene capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Clasificacion en el borde en dispositivos Qualcomm QCS8550: el contexto QNN nativo permite ejecutar inferencia en el HTP con latencia p95 de 2,192 ms, adecuado para pipelines de camara en tiempo real.
- Filtrado y enrutado de imagenes en aplicaciones moviles: con artefactos de 6-7 MiB y latencias sub-milisegundo en ONNX/TFLite, el modelo puede preclasificar fotos antes de enviarlas a un modelo mayor o a la nube.
- Moderacion de contenido basica: clasificacion de recortes en 1.000 categorias para descartar o etiquetar imagenes en un servidor de borde con CPU.
- Indexacion y etiquetado automatico de galerias: genera etiquetas de clase para organizar colecciones de imagenes sin GPU.
- Prototipado rapido con ONNX Runtime: el formato ONNX de 6,20 MiB se ejecuta en CPU Linux sin dependencias de acelerador, util para validar pipelines antes de portar a QNN.
- Integracion en aplicaciones Android/Linux con LiteRT: el TFLite de 6,37 MiB con entrada NHWC con signo encaja en el flujo estandar de LiteRT y su delegado QNN en Linux.
- Benchmarking de cuantizacion: sirve como referencia reproducible para comparar presupuestos de optimizacion local frente al flujo por defecto de Qualcomm AI Hub.

## Benchmarks y rendimiento

Precision en ImageNetV2 (recorte bilineal de 224 pixeles, mismo preprocesado para FP32 y las tres rutas HTP):

| Particion ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 59,82% / 82,08% | 59,51% / 81,39% | 59,51% / 81,39% | 59,51% / 81,39% |
| disjoint | 3.902 | 68,91% / 89,16% | 68,61% / 88,72% | 68,61% / 88,72% | 68,61% / 88,72% |
| topimages-confirm | 3.869 | 79,48% / 95,06% | 78,99% / 95,01% | 78,99% / 95,01% | 78,99% / 95,01% |

Latencia en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 (mediana de cuatro valores p95 por brazo, 10 calentamientos y 500 imagenes por ejecucion, orden ABBABAAB; incluye decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluye E/S de fichero, carga y creacion de contexto):

| Runtime | p95 referencia por defecto (ms) | p95 este modelo (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,346 | 0,964 | 28,4% |
| tflite | 1,199 | 0,953 | 20,5% |
| nativo | 2,805 | 2,192 | 21,8% |

El autor advierte de que la referencia se reconstruyo desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibracion de 400 imagenes, que no es un modelo publicado por Qualcomm, y que la comparacion mide artefactos desplegables con distintos presupuestos de optimizacion local, no algoritmos de cuantizacion aislados. No se midio la validacion completa de ImageNet-1k.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; los artefactos ocupan entre 6,20 y 7,49 MiB, por lo que la huella de memoria es minima y cabe en dispositivos embebidos.
- GPU recomendadas: no aplica; el modelo esta orientado a CPU (ONNX Runtime, LiteRT) y al acelerador HTP de Qualcomm QCS8550.
- Cabe en GPU consumer: no aplica (modelo de clasificacion de borde, no requiere GPU).
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), y ejecucion nativa con `qnn-net-run` y `libQnnHtp.so` en Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia estimada: p95 de 0,964 ms (ONNX), 0,953 ms (TFLite) y 2,192 ms (nativo) en QCS8550 HTP, segun las mediciones del autor.
- Throughput: no disponible de forma explicita; con latencias p95 inferiores a 1 ms en ONNX/TFLite, el modelo admite procesamiento de imagenes a velocidad de video en el hardware probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetX-006-pycls INT8 (este) | no disponible (artefacto 6,20-7,49 MiB) | Imagen 224x224 RGB | 59,51% Top-1 en ImageNetV2 mf | MIT | Hugging Face, ONNX/TFLite/QNN |
| timm/regnetx_006.pycls_in1k (FP32) | no disponible | Imagen 224x224 RGB | 59,82% Top-1 en ImageNetV2 mf | MIT | Hugging Face, safetensors |
| Referencia W8A8 de Qualcomm AI Hub | no disponible | Imagen 224x224 RGB | no disponible (comprobada en 500 imagenes de diagnostico) | no disponible | Reconstruida por el autor, no publicada |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El preprocesado del autor difiere de los benchmarks del publicador y del paper; el solapamiento con el pretraining es desconocido.
- No se midio la validacion completa de ImageNet-1k; las cifras de precision proceden de tres particiones de ImageNetV2.
- La perdida relativa de precision frente a FP32 es de hasta 1 punto porcentual (por ejemplo, 59,82% a 59,51% en Top-1 en mf).
- La comparacion de latencia usa una referencia reconstruida por el autor con distinto presupuesto de optimizacion, no un modelo oficial de Qualcomm.
- La ruta nativa QNN requiere `RUNTIME_DIR` con `qnn-net-run`, `lib/libQnnHtp.so` y bibliotecas de runtime/DSP del objetivo, suministradas por separado.
- El modelo solo clasifica imagenes en 1.000 clases de ImageNet; no genera texto ni soporta otras modalidades.
- La cuantizacion INT8 puede degradar la calibracion de probabilidades; las salidas son probabilidades cuantizadas.
- Licencia MIT: permite uso comercial, pero deben respetarse las atribuciones y licencias de ejemplo y etiquetas incluidas en el paquete (`NOTICE`, `THIRD_PARTY_LICENSES.txt`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnetx-006-pycls-int8
- Modelo base: https://huggingface.co/timm/regnetx_006.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnetx_006.pycls_in1k/resolve/dd492dec3433aab0642bfb52a8ea1a2a3010d75b/model.safetensors
- README del modelo base: https://huggingface.co/timm/regnetx_006.pycls_in1k/blob/dd492dec3433aab0642bfb52a8ea1a2a3010d75b/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/regnetx-006-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnetx-006-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/regnetx-006-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
