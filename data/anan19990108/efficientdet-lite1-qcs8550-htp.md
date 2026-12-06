# anan19990108/efficientdet-lite1-qcs8550-htp

## Resumen

EfficientDet-Lite1 384 es un modelo de deteccion de objetos derivado del checkpoint oficial EfficientDet-Lite1 de TensorFlow, empaquetado por el usuario anan19990108 para su despliegue en dispositivos edge con aceleracion NPU. Detecta las 80 categorias del dataset COCO sobre imagenes de 384 x 384 pixeles y se distribuye en tres formatos: ONNX para CPU, TFLite para CPU y un contexto QNN nativo compilado especificamente para el Hexagon Tensor Processor (HTP v73) del SoC Qualcomm QCS8550 en Android con QAIRT 2.47.

El modelo no es una creacion original sino una conversion y optimizacion de un checkpoint upstream publicado por el equipo de TensorFlow en Kaggle bajo licencia Apache-2.0. Su relevancia radica en que demuestra un flujo completo de despliegue de deteccion de objetos en NPU de movil, con mediciones de latencia y precision reales sobre hardware concreto. El repositorio incluye scripts de inferencia, sumas de verificacion SHA256 y resultados de evaluacion detallados.

Se trata de un modelo de vision por computador puro, sin capacidades de generacion de texto ni de lenguaje. Su tamano es reducido (17,85 MB en ONNX, 6,08 MB en TFLite, 12,20 MB el contexto QNN) y su ventana de entrada esta fija en 384 x 384 pixeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite1 (detector de objetos de una etapa, backbone tipo MobileNet con BiFPN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 384 x 384 pixeles) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en los formatos ONNX, TFLite y contexto QNN; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (17,85 MB), TFLite (6,08 MB), contexto QNN binario (12,20 MB) |

## Arquitectura y entrenamiento

EfficientDet es una familia de detectores de objetos de una etapa que combina un backbone convolucional ligero con una red de fusion de caracteristicas multi-escala BiFPN y cabezas de clasificacion y regresion de cajas ancladas. La variante Lite1 corresponde a la version optimizada para dispositivos moviles dentro de la familia EfficientDet-Lite, con un equilibrio entre precision y coste computacional. El modelo opera sobre entradas de 384 x 384 pixeles y produce detecciones para las 80 clases de COCO.

No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens o imagenes, composicion del dataset, tecnicas de aumento de datos o ajuste fino) en la informacion proporcionada. El checkpoint upstream procede del modelo EfficientDet-Lite1 publicado por TensorFlow en Kaggle, revision 1, bajo licencia Apache-2.0. El trabajo del autor del repositorio consiste en la conversion a ONNX y la compilacion del contexto QNN para el HTP del QCS8550, no en el entrenamiento. El preprocesado de imagen, la decodificacion de cajas y el NMS se ejecutan en el host, no en la NPU.

## Capacidades

- Deteccion de objetos en imagenes para las 80 categorias de COCO.
- Salida de cajas delimitadoras en formato `[x, y, width, height]` sobre la imagen original, junto con identificadores de categoria y puntuaciones de confianza.
- Inferencia en CPU mediante ONNX Runtime y TFLite.
- Inferencia acelerada en NPU mediante el delegado QNN sobre el HTP v73 del QCS8550 (Android, QAIRT 2.47).
- Preprocesado y postprocesado en host (redimensionado, decodificacion de cajas y NMS).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision-lenguaje; es exclusivamente vision.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos Android con SoC QCS8550: el contexto QNN nativo alcanza latencias p50 de 2,562 ms y p95 de 6,315 ms por invocacion TFLite, lo que permite procesar flujos de video a alta frecuencia de fotogramas en el propio dispositivo sin enviar imagenes a la nube.
- Vision artificial industrial embebida: el modelo puede integrarse en camaras o modulos edge con Qualcomm QCS8550 para inspeccion de piezas o conteo de objetos, aprovechando que el preprocesado y el NMS se ejecutan en host y solo la red neuronal se descarga en la NPU.
- Aplicaciones de realidad aumentada o asistencia movil: deteccion de objetos cotidianos (personas, vehiculos, animales, mobiliario) con 0,356 de bbox AP en el subconjunto de 100 imagenes de COCO val2017, suficiente para tareas de etiquetado en pantalla o filtros contextuales.
- Robotica de bajo consumo: integracion en robots moviles o drones con hardware Qualcomm para navegacion basada en deteccion de obstaculos, donde el presupuesto energetico y la latencia determinista son criticos.
- Procesamiento por lotes en CPU sin GPU: la version ONNX (17,85 MB) permite ejecutar deteccion sobre lotes de imagenes en servidores sin acelerador, con una precision de 0,302 bbox AP sobre las 5.000 imagenes de COCO val2017.
- Prototipado y validacion de pipelines de deteccion: el repositorio incluye scripts de inferencia y sumas SHA256 que facilitan la verificacion de integridad y la comparacion entre los tres runtimes (TFLite CPU, QNN HTP y ONNX Runtime QNN EP).
- Aplicaciones de conteo y analitica en retail o agricultura: deteccion de personas, productos o cultivos en dispositivos de bajo coste con QCS8550, donde la precision AP50 de 0,544 en el subconjunto HTP es adecuada para conteo aproximado.

## Benchmarks y rendimiento

| Runtime y conjunto de imagenes COCO val2017 | bbox AP | AP50 |
|---|---|---|
| TFLite CPU original, 5.000 imagenes | 0,302 | 0,471 |
| TFLite publicado + delegado QNN HTP, 100 imagenes fijas | 0,347 | 0,539 |
| ONNX Runtime QNN EP HTP, 100 imagenes fijas | 0,356 | 0,544 |
| Contexto nativo QNN HTP, 100 imagenes fijas | 0,356 | 0,544 |

El subconjunto de 100 imagenes corresponde a los primeros 100 identificadores de COCO val2017. La latencia de red en Android HTP fue de p50/p95 de 2,562 / 6,315 ms para `Invoke` de TFLite con un calentamiento por inicializacion, y de 8,104 / 20,739 ms para `Session.Run` de ONNX tras 10 calentamientos. La estimacion de latencia del log nativo es provisional.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo es de 6,08 a 17,85 MB de pesos, por lo que cabe holgadamente en memoria de cualquier dispositivo movil o GPU de consumo.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y NPU, no para GPU de escritorio.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1 GB de memoria libre puede ejecutar la version ONNX mediante ONNX Runtime, aunque no es el objetivo del modelo.
- Acelerador objetivo: Hexagon Tensor Processor v73 del Qualcomm QCS8550 con Android y QAIRT 2.47.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite (CPU y delegado QNN), contexto QNN nativo.
- Latencia y throughput: p50 de 2,562 ms y p95 de 6,315 ms por invocacion en TFLite HTP; p50 de 8,104 ms y p95 de 20,739 ms en ONNX Runtime QNN EP HTP.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | bbox AP (COCO val2017) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientDet-Lite1 384 (este) | no disponible | 384 x 384 | 0,302 (CPU, 5.000 imagenes) / 0,356 (HTP, 100 imagenes) | Apache-2.0 | Hugging Face |
| EfficientDet-Lite0 | no disponible | 320 x 320 | no disponible en la informacion proporcionada | Apache-2.0 | Kaggle / TensorFlow |
| EfficientDet-Lite2 | no disponible | 448 x 448 | no disponible en la informacion proporcionada | Apache-2.0 | Kaggle / TensorFlow |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa fiable mas alla de la jerarquia de tamanos de la familia EfficientDet-Lite (Lite0 < Lite1 < Lite2).

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto, no tiene capacidades de lenguaje ni de razonamiento.
- Precision limitada: 0,302 bbox AP sobre las 5.000 imagenes de COCO val2017 en CPU; los valores superiores en HTP (0,356) corresponden a un subconjunto de solo 100 imagenes y no son directamente comparables con el conjunto completo.
- Entrada fija de 384 x 384 pixeles: requiere redimensionado en host, lo que puede degradar objetos muy pequenos o muy alargados.
- Dependencia de hardware especifico: el contexto QNN solo funciona en QCS8550 con HTP v73, Android y QAIRT 2.47; fuera de esa combinacion debe usarse ONNX o TFLite en CPU.
- El delegado QNN debe coincidir con el usado para compilar el modelo TFLite; de lo contrario la inferencia en HTP fallara.
- Riesgo de alucinacion en el sentido de falsos positivos y detecciones espurias, inherente a los detectores de objetos; no se documentan sesgos especificos del dataset COCO mas alla de los conocidos de dicha base (desbalance de clases y sesgos geograficos y demograficos).
- Sin garantias de soporte ni mantenimiento por parte del autor original del checkpoint; el repositorio es una contribucion de un usuario individual con 99 descargas y 0 likes en el momento de la consulta.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del repositorio.
- El tamano del repositorio figura como 0,0 GB, lo que sugiere que los pesos pueden no estar alojados directamente o que la medicion no es fiable; conviene verificar la disponibilidad de los archivos antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/efficientdet-lite1-qcs8550-htp
- Checkpoint upstream en Kaggle: https://www.kaggle.com/models/tensorflow/efficientdet/TfLite/lite1-detection-default/1
- Resultados completos de evaluacion: https://huggingface.co/anan19990108/efficientdet-lite1-htp/blob/665f06f8bae7223df07fc2b80b1c03ad22e56b31/evaluation/results.json
- Configuracion de entrada/salida y postprocesado: https://huggingface.co/anan19990108/efficientdet-lite1-htp/blob/665f06f8bae7223df07fc2b80b1c03ad22e56b31/config.json
- Instrucciones de configuracion de placa y comandos HTP: https://huggingface.co/anan19990108/efficientdet-lite1-htp/blob/665f06f8bae7223df07fc2b80b1c03ad22e56b31/README.md#quick-start
- Sumas de verificacion SHA256: https://huggingface.co/anan19990108/efficientdet-lite1-htp/blob/665f06f8bae7223df07fc2b80b1c03ad22e56b31/SHA256SUMS
