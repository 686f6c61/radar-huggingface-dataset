# anan19990108/regnety-002-pycls-int8-onnx-tflite-qnn

## Resumen

RegNetY-002-pycls INT8 es un modelo de clasificacion de imagenes cuantizado en 8 bits, derivado del checkpoint `timm/regnety_002.pycls_in1k` (familia RegNetY de Facebook AI Research, variante de 002). Clasifica una imagen RGB de 224x224 pixeles en 1.000 clases de ImageNet. Lo publica el usuario anan19990108 como artefacto listo para despliegue en tres formatos: ONNX, TFLite y un contexto nativo QNN para el HTP de Qualcomm.

El modelo resuelve el problema de llevar un clasificador de vision compacto a dispositivos edge (moviles, SoC Qualcomm) con pesos y activaciones en int8, manteniendo una perdida de precision inferior a 1 punto porcentual respecto al modelo FP32 original. Su relevancia practica radica en que incluye artefactos ya empaquetados y verificados para ONNX Runtime, LiteRT/TFLite y el backend QNN de Qualcomm, con mediciones de latencia p95 sobre un QCS8550.

El repositorio ocupa aproximadamente 0,0 GB y contiene tres ficheros de pesos de entre 3,30 y 4,34 MiB. La licencia es MIT y el pipeline declarado es `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (red convolucional de la familia RegNet, variante 002) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (3,30 MiB), TFLite (3,44 MiB), contexto QNN para HTP Linux aarch64 (4,34 MiB) |

## Arquitectura y entrenamiento

La arquitectura base es RegNetY, una red convolucional disenada mediante busqueda de espacio de diseno (Design Space Design). La variante `regnety_002.pycls_in1k` de `timm` corresponde a un modelo pequeno preentrenado y ajustado sobre ImageNet-1k con el pipeline `pycls` de Facebook AI Research. El autor no documenta en la model card el numero exacto de parametros ni los detalles de entrenamiento (tokens, epocas, aumento de datos), por lo que esos datos quedan como no disponibles.

La innovacion principal de este artefacto es la cuantizacion int8 completa (pesos y activaciones) con E/S en bytes crudos, en lugar de mantener fronteras en punto flotante como hace la referencia por defecto de Qualcomm AI Hub. La normalizacion esta integrada en el modelo, de modo que la entrada es RGB crudo: NCHW para ONNX y nativo, y NHWC con signo para TFLite. Se proporcionan tres artefactos ejecutables (ONNX, TFLite y contexto QNN) generados independientemente y verificados sobre Linux con el runtime QAIRT 2.47.0.260601114230.

## Capacidades

- Clasificacion de imagenes: asigna una imagen RGB de 224x224 a una de las 1.000 clases de ImageNet, devolviendo los cinco mejores identificadores, etiquetas y probabilidades cuantizadas.
- Inferencia en tres backends: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN) y contexto nativo QNN para el HTP de Qualcomm.
- Ejecucion en edge: pensado para SoC Qualcomm (probado en QCS8550 HTP, Linux aarch64).
- Sin capacidades de texto, razonamiento, generacion, tool calling ni agentes: es exclusivamente un clasificador de vision.
- Sin soporte multilingue: las etiquetas de salida son las 1.000 clases de ImageNet (ingles).
- Normalizacion integrada: acepta pixeles RGB en bruto, sin preprocesado externo de media/desviacion.

## Casos de uso

- Clasificacion en tiempo real en dispositivos moviles: con 0,95-0,96 ms p95 en ONNX/TFLite sobre QCS8550 y un modelo de ~3 MiB, es adecuado para etiquetar fotogramas de camara en un movil o camara conectada sin salir del dispositivo.
- Filtrado previo en pipelines de vision: usar la clasificacion de 1.000 clases como etapa de criba para decidir si una imagen merece un modelo mayor (deteccion, segmentacion, VLM), reduciendo coste computacional.
- Aplicaciones de accesibilidad: describir el contenido de una imagen capturada con la camara del telefono mediante las etiquetas Top-5, con latencia inferior a 1 ms por inferencia en el HTP.
- Moderacion y organizacion de galerias: etiquetar automaticamente fotos en una biblioteca local para busqueda por categoria, aprovechando que el modelo cabe en ~3 MiB y no requiere conexion.
- Vision industrial embebida: inspeccion basica de piezas o productos en lineas de montaje con SoC Qualcomm, donde la cuantizacion int8 y la E/S en bytes reducen latencia y consumo.
- Prototipado de modelos edge: servir como referencia cuantizada y reproducible (con scripts de inferencia ONNX/TFLite/nativo incluidos) para validar un pipeline de despliegue antes de entrenar un clasificador propio.
- Clasificacion por lotes en servidor CPU: con ONNX Runtime en CPU, procesar grandes volumenes de imagenes de 224x224 para anotacion automatica o generacion de datasets.

## Benchmarks y rendimiento

Precision sobre ImageNetV2 (crop bilineal de 224 pixeles, mismo preprocesado para FP32 y las tres rutas HTP):

| Split de ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 55,86% / 78,56% | 55,82% / 78,46% | 55,82% / 78,46% | 55,82% / 78,46% |
| disjoint | 3.902 | 64,97% / 87,37% | 64,81% / 87,47% | 64,81% / 87,47% | 64,81% / 87,47% |
| topimages-confirm | 3.869 | 75,58% / 93,82% | 75,76% / 93,93% | 75,76% / 93,93% | 75,76% / 93,93% |

La perdida relativa de cada ruta cuantizada frente a FP32 es inferior a 1 punto porcentual. No se midio la validacion completa de ImageNet-1k.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), medida de extremo a extremo incluyendo decodificacion JPEG en memoria, crop, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creacion de contexto; 10 calentamientos y 500 imagenes por ejecucion, orden ABBABAAB, mediana de cuatro valores p95 por brazo:

| Runtime | Referencia por defecto p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,367 | 0,964 | 29,5% |
| tflite | 1,185 | 0,947 | 20,1% |
| nativo | 2,805 | 2,218 | 20,9% |

La referencia se reconstruyo desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. La referencia mantiene E/S en punto flotante, mientras que este modelo usa E/S en bytes. La comparacion es entre artefactos desplegables con distintos presupuestos de optimizacion, no entre algoritmos de cuantizacion aislados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; los ficheros de pesos ocupan entre 3,30 y 4,34 MiB, por lo que la huella es minima y cabe en cualquier dispositivo con unos pocos cientos de MB de RAM.
- GPU recomendadas: no aplica; el modelo esta orientado a CPU (ONNX Runtime, LiteRT) y al HTP de Qualcomm (QCS8550). No se documentan requisitos de GPU de escritorio.
- Cabe en dispositivos consumer y edge: si; cualquier movil, placa Linux aarch64 o SoC Qualcomm con HTP.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y delegado QNN), y ejecucion nativa con `qnn-net-run` y librerias QNN HTP (QAIRT 2.47.0.260601114230). Requiere Python 3.12 en host Linux para los scripts de ejemplo.
- Latencia y throughput estimados: p95 de 0,964 ms (ONNX), 0,947 ms (TFLite) y 2,218 ms (nativo) en QCS8550 HTP, segun la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision (ImageNetV2 mf Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetY-002-pycls INT8 (este) | no disponible | 224x224 RGB | 55,82% (int8) | MIT | Hugging Face (ONNX/TFLite/QNN) |
| timm/regnety_002.pycls_in1k (FP32) | no disponible | 224x224 RGB | 55,86% (FP32) | MIT | Hugging Face |
| Referencia W8A8 Qualcomm AI Hub | no disponible | 224x224 RGB | no disponible (verificada en 500 imagenes diagnosticas) | no disponible | no disponible |

No se dispone de datos de otros clasificadores comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Solo clasifica imagenes de 224x224 RGB en 1.000 clases de ImageNet; no es un modelo generativo ni multimodal y no acepta texto.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: la precision Top-1 en ImageNetV2 mf es del 55,82%, por lo que casi la mitad de las predicciones son incorrectas en ese split.
- El preprocesado (crop bilineal de 224 pixeles) difiere de los benchmarks del publicador y del paper; el solapamiento con el preentrenamiento es desconocido.
- No se midio la validacion completa de ImageNet-1k, por lo que las cifras de precision no son directamente comparables con las publicadas para el modelo original.
- Las latencias se midieron en un unico SoC (QCS8550 HTP) con un runtime concreto (QAIRT 2.47.0.260601114230); no son extrapolables a otros dispositivos.
- La ejecucion nativa requiere `RUNTIME_DIR` con `qnn-net-run`, `lib/libQnnHtp.so` y librerias de runtime/DSP del target, suministradas por separado.
- La licencia MIT permite uso comercial, pero se deben respetar las licencias de los ejemplos y etiquetas incluidas (`THIRD_PARTY_LICENSES.txt`) y la atribucion (`NOTICE`).
- El autor no documenta sesgos especificos; al tratarse de un clasificador entrenado sobre ImageNet, hereda los sesgos de ese dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnety-002-pycls-int8-onnx-tflite-qnn
- Modelo base (timm/regnety_002.pycls_in1k): https://huggingface.co/timm/regnety_002.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnety_002.pycls_in1k/resolve/3c4d5882de76610654d238ecd8f265519505aa51/model.safetensors
- Descarga ONNX: https://huggingface.co/anan19990108/regnety-002-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnety-002-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN: https://huggingface.co/anan19990108/regnety-002-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
