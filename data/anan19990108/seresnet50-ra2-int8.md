# anan19990108/seresnet50-ra2-int8

## Resumen

seresnet50-ra2-int8 es una version cuantizada a int8 del clasificador de imagenes timm/seresnet50.ra2_in1k, publicado por el usuario anan19990108. El modelo resuelve una tarea acotada y bien definida: clasificar un recorte RGB de 224x224 pixeles en una de las 1.000 clases de ImageNet. No es un modelo generativo ni un LLM, sino una red convolucional de vision (SE-ResNet-50 con pesos preentrenados en ImageNet-1k) convertida a formatos de despliegue eficientes en hardware de borde.

La relevancia del artefacto esta en su empaquetado: se distribuyen tres formatos con pesos y activaciones de 8 bits (ONNX, TFLite y contexto QNN para el DSP Hexagon de Qualcomm), todos verificados sobre la misma tuberia de preprocesado y medidos en latencia sobre un SoC QCS8550. El autor compara cada formato contra una referencia reconstruida con la cuantizacion W8A8 por defecto de Qualcomm AI Hub y reporta reducciones de latencia p95 de entre el 15,9% y el 36,1% segun el runtime.

El tamano del repositorio es de 0,1 GB, la licencia es Apache-2.0 y la fecha de creacion indicada es 2026-12-11. El modelo base conserva la arquitectura SE-ResNet-50, con aproximadamente 28 millones de parametros en su version original en coma flotante; la ficha no documenta el recuento exacto tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet-50 (red convolucional con modulos squeeze-and-excitation), derivada de timm/seresnet50.ra2_in1k |
| Parametros totales | no disponible (el modelo base SE-ResNet-50 ronda los 28 M en FP32; no se documenta el recuento tras cuantizar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | int8 (pesos y activaciones, W8A8) en ONNX, TFLite y contexto QNN |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las etiquetas estan en ingles via WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (.onnx), TFLite (.tflite), contexto QNN (.bin para Hexagon HTP); el checkpoint original esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es SE-ResNet-50, una ResNet-50 con modulos squeeze-and-excitation que recalibran canales mediante atencion global. El checkpoint base timm/seresnet50.ra2_in1k fue entrenado con la receta "ra2" de timm (RandAugment y mezcla de datos) sobre ImageNet-1k, con resolucion de entrenamiento y pruebas de 224 pixeles. No se dispone de informacion sobre el numero exacto de tokens, la composicion del dataset ni si hubo etapas de ajuste fino adicionales mas alla del preentrenamiento estandar.

La innovacion tecnica de este artefacto no esta en el entrenamiento sino en la cuantizacion y el empaquetado. El autor genera tres artefactos independientes con cuantizacion estatica W8A8, verifica que los tres producen predicciones coherentes con FP32 sobre tres particiones de ImageNetV2 (mf, disjoint y topimages-confirm) y documenta el contrato de tensores: entrada de bytes RGB crudos, NCHW para ONNX y nativo, NHWC con signo para TFLite, con la normalizacion incluida dentro del grafo. Para el contexto QNN se especifica compatibilidad con QCS8550 HTP, Linux aarch64 y QAIRT 2.47.0.260601114230.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada int8 en CPU (ONNX Runtime, LiteRT) y en DSP Hexagon (QNN HTP).
- Salida de las cinco clases mas probables con identificadores, etiquetas y probabilidades cuantizadas.
- Preprocesado integrado: normalizacion incluida en el modelo, entrada en bytes RGB crudos.
- Despliegue nativo en Linux aarch64 mediante qnn-net-run para el contexto QNN.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues: es un clasificador discriminativo de proposito unico.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el modelo cabe en 0,1 GB y se ejecuta en el HTP de un QCS8550 con latencias p95 de 1,4 a 3,2 ms, lo que permite etiquetar fotogramas en tiempo real en camaras, drones o robots sin enviar datos a la nube.
- Filtrado y triaje de grandes volumenes de imagenes: con latencias de milisegundos por imagen, se puede preclasificar un lote de miles de fotos antes de pasarlas a un modelo mayor o a revision humana.
- Moderacion de contenido basica: las 1.000 clases de ImageNet permiten descartar categorias no deseadas en pipelines de subida de imagenes con un coste computacional minimo.
- Etiquetado asistido para construir datasets: generar etiquetas preliminares de ImageNet sobre imagenes sin anotar para acelerar el trabajo de anotadores humanos.
- Despliegue en moviles y sistemas embebidos Android/Linux: los formatos TFLite y QNN estan pensados para LiteRT y el delegado QNN, lo que facilita integrar el clasificador en aplicaciones moviles con aceleracion por DSP.
- Benchmarking de pipelines de cuantizacion: el repositorio incluye scripts de evaluacion, contratos de tensores y resultados de latencia que sirven como referencia reproducible para comparar herramientas de cuantizacion (ONNX Runtime, LiteRT, QAIRT).
- Clasificacion en entornos sin conectividad: al ser un modelo pequeno y local, funciona en dispositivos aislados o con requisitos de privacidad estrictos donde no se puede usar un servicio en la nube.

## Benchmarks y rendimiento

El autor reporta precision top-1 y top-5 sobre tres particiones de ImageNetV2, comparando FP32 con los tres artefactos int8 (ONNX, TFLite y nativo), que obtienen resultados identicos entre si.

| Particion ImageNetV2 | Imagenes | FP32 top-1 / top-5 | int8 top-1 / top-5 |
|---|---:|---|---|
| mf | 10.000 | 68,27% / 88,46% | 68,16% / 88,11% |
| disjoint | 3.902 | 76,55% / 94,64% | 76,73% / 94,49% |
| topimages-confirm | 3.869 | 84,65% / 97,52% | 84,67% / 97,57% |

La perdida relativa se mantiene dentro de 1 punto porcentual en todas las particiones. El autor advierte que el preprocesado difiere del usado en los benchmarks del publicador original, que se desconoce el solapamiento con el preentrenamiento y que no se midio la validacion completa de ImageNet-1k.

Latencia p95 medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y top-5, excluyendo E/S de fichero, carga y creacion de contexto:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 2,288 | 1,896 | 17,1% |
| tflite | 1,704 | 1,433 | 15,9% |
| native | 4,966 | 3,173 | 36,1% |

La referencia se reconstruyo desde el mismo checkpoint con la cuantizacion W8A8 por defecto de Qualcomm AI Hub; el autor aclara que no es un modelo publicado por Qualcomm y que la comparacion enfrenta artefactos con presupuestos de optimizacion distintos, no algoritmos de cuantizacion aislados.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el repositorio ocupa 0,1 GB y la inferencia int8 requiere un consumo de memoria muy reducido, del orden de decenas de MB, aunque el autor no publica cifras exactas de memoria en ejecucion.
- GPU recomendadas: no se documenta uso de GPU; los formatos estan orientados a CPU (ONNX Runtime, LiteRT) y al DSP Hexagon de Qualcomm (QCS8550 HTP).
- Compatibilidad consumer: si, cabe holgadamente en cualquier equipo de consumo; el modelo base SE-ResNet-50 en FP32 tambien se ejecuta en CPU y GPU de gama media.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT / TFLite (CPU y delegado QNN), y ejecucion nativa con qnn-net-run sobre Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia: p95 de 1,433 ms (TFLite), 1,896 ms (ONNX) y 3,173 ms (nativo) en QCS8550 HTP, medidas con 500 imagenes por ejecucion y 10 calentamientos.
- Throughput: no disponible de forma explicita; a partir de las latencias p95 se puede estimar un orden de centenares a miles de imagenes por segundo en el HTP, pero el autor no publica la cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seresnet50-ra2-int8 (este) | no disponible (base ~28 M) | 224x224 | 68,16% top-1 en ImageNetV2 mf | Apache-2.0 | Hugging Face |
| timm/seresnet50.ra2_in1k (base FP32) | ~28 M | 224x224 | 68,27% top-1 en ImageNetV2 mf | Apache-2.0 | Hugging Face |
| timm/resnet50.a1_in1k | ~25,6 M | 224x224 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| MobileNetV3 (variantes timm) | ~2-5 M | 224x224 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

La comparacion cuantitativa con alternativas solo es posible frente al modelo base, ya que la informacion proporcionada no incluye resultados de otros clasificadores. Frente al base FP32, este artefacto mantiene la precision dentro de 1 punto porcentual y reduce la latencia entre un 15,9% y un 36,1% en el hardware medido.

## Limitaciones y advertencias

- Solo clasifica 1.000 clases de ImageNet; cualquier imagen fuera de ese vocabulario se asignara a la clase mas cercana, con riesgo de etiquetas erroneas.
- No se midio la validacion completa de ImageNet-1k; las cifras de precision proceden de tres particiones de ImageNetV2 y el preprocesado difiere del de los benchmarks originales.
- Se desconoce el solapamiento entre los datos de evaluacion y el preentrenamiento del modelo base, por lo que las cifras pueden estar optimistas.
- El modelo base puede heredar sesgos de ImageNet en la representacion de personas, culturas y objetos; no se documenta ningun analisis de sesgo.
- La comparacion de latencia se hace contra una referencia reconstruida por el autor con presupuestos de optimizacion distintos; no debe interpretarse como una comparacion entre algoritmos de cuantizacion.
- El contexto QNN solo esta verificado en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otros SoC, versiones de QAIRT o plataformas no estan soportadas segun la documentacion.
- La ejecucion nativa requiere librerias de runtime y DSP suministradas por separado (qnn-net-run, libQnnHtp.so), lo que anade complejidad al despliegue.
- Las etiquetas WordNet tienen su propia licencia, documentada en THIRD_PARTY_LICENSES.txt, independiente de la Apache-2.0 del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente por parte de la comunidad.
- No es un modelo generativo: no admite prompting, tool calling, agentes ni conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/seresnet50-ra2-int8
- Modelo base: https://huggingface.co/timm/seresnet50.ra2_in1k
- README del modelo base (version fijada): https://huggingface.co/timm/seresnet50.ra2_in1k/blob/8118272381463a53463a4f6e34af166bffc83555/README.md
- Checkpoint original (safetensors): https://huggingface.co/timm/seresnet50.ra2_in1k/resolve/8118272381463a53463a4f6e34af166bffc83555/model.safetensors
- Licencia Apache-2.0: https://huggingface.co/anan19990108/seresnet50-ra2-int8/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/seresnet50-ra2-int8/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/seresnet50-ra2-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificacion: https://huggingface.co/anan19990108/seresnet50-ra2-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/seresnet50-ra2-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/seresnet50-ra2-int8/blob/main/assets/labels.json
- Detalles de evaluacion: https://huggingface.co/anan19990108/seresnet50-ra2-int8/blob/main/evaluation/results.json
