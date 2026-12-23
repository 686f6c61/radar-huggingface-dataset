# leeyunjai/easydetect

## Resumen

easydetect es un paquete y una familia de modelos de deteccion de objetos en tiempo real desarrollada por el autor de Hugging Face `leeyunjai` (proyecto themakerrobot), publicada bajo licencia Apache-2.0. El repositorio `leeyunjai/easydetect` contiene los pesos de la familia COCO (`ed-n`, `ed-s`, `ed-m`, `ed-l`, `ed-x`), basada en la arquitectura DETR de prediccion end-to-end sin NMS, con backbones HGNetv2 y decodificadores de 3 a 6 capas.

El problema que resuelve es el despliegue de deteccion de objetos en hardware modesto: los modelos se distribuyen en formato OpenVINO IR (`.xml` + `.bin`) y ONNX (`.onnx`), de modo que la inferencia no requiere PyTorch y funciona en CPU Intel, GPU, NPU o Raspberry Pi. La variante `ed-s` (10M de parametros) alcanza 0.485 COCO mAP50-95 y procesa el pipeline completo en 26 ms sobre CPU Intel a 640 px.

Es relevante porque combina pesos COCO con licencia permisiva para uso comercial, un pipeline de instalacion ligero (`pip install easydetect` con numpy, OpenCV, OpenVINO y ONNX Runtime) y soporte de tareas adicionales sobre el mismo backbone: segmentacion con MobileSAM, estimacion de pose de 17 keypoints y clasificacion de imagen. El repositorio ocupa 26.1 GB porque agrupa todas las variantes en tres formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR end-to-end (sin NMS) con backbone HGNetv2 y decodificador de 3 a 6 capas |
| Parametros totales | 4M (`ed-n`), 10M (`ed-s`), 19M (`ed-m`), 31M (`ed-l`), 62M (`ed-x`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | 8 bits (mencionada para Raspberry Pi 4B a 320 px); INT8 via OpenVINO |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), ONNX (`.onnx`), PyTorch checkpoint (`.pt`) |

## Arquitectura y entrenamiento

La familia sigue el diseno DETR reportado por los autores de D-FINE: un backbone convolutional HGNetv2 (variantes B0, B2, B4 y B5 segun el tamano) seguido de un decodificador de 3, 4 o 6 capas que predice las cajas de forma end-to-end, sin necesidad de ajustar umbrales de NMS. El paquete descarta ademas la caja duplicada ocasional sobre un mismo objeto cuando el IoU supera 0.7.

Los pesos COCO se evaluan sobre COCO val2017 a 640 px con la metodologia de D-FINE. El repositorio incluye tambien checkpoints `.pt` pensados como punto de partida para `model.train(...)`, y la libreria expone tareas de segmentacion (MobileSAM), pose (17 keypoints) y clasificacion sobre el mismo backbone. No se dispone en la informacion proporcionada de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas de ajuste fino como RLHF/DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos en las 80 clases de COCO con prediccion end-to-end de cajas (sin NMS).
- Segmentacion de instancias mediante MobileSAM sobre el mismo backbone (`task="segment"`).
- Estimacion de pose con 17 keypoints (`task="pose"`).
- Clasificacion de imagen con modelos del hub (`Classifier("hub:...")`).
- Deteccion de anomalias y defectos con `Inspector`, que aprende a partir de unas 30 imagenes de productos correctos en CPU y sin etiquetas.
- Utilidades para robotica: calculo de giro, avance y distancia a un objeto, mas un nodo ROS 2.
- Inferencia en streaming desde webcam (`model.predict(0, stream=True, show=True)`).
- Ejecucion en CPU Intel, GPU, NPU y Raspberry Pi mediante OpenVINO u ONNX Runtime.
- Exportacion y entrenamiento desde el propio paquete (`model.train(...)`), con checkpoints PyTorch.
- No dispone de capacidades de lenguaje, tool calling ni agentes: es un modelo de vision.

## Casos de uso

- Inspeccion de calidad en linea de produccion: `Inspector` se entrena con unas 30 imagenes de producto correcto en CPU y sin etiquetas, y marca las piezas que se apartan de esa distribucion; encaja en cadenas donde no hay datos de defectos etiquetados.
- Robotica movil y manipulacion: el paquete calcula giro, avance y distancia a un objeto detectado y ofrece un nodo ROS 2, por lo que puede integrarse directamente en el lazo de control de un robot.
- Vigilancia y analitica de video en el borde: `ed-s` a 640 px tarda 26 ms en CPU Intel y 38 ms en NPU, lo que permite procesar video en tiempo real sin GPU dedicada.
- Despliegue en Raspberry Pi: `ed-s` a 320 px en 8 bits tarda 318 ms en una Raspberry Pi 4B, suficiente para aplicaciones de conteo o presencia a baja cadencia con ONNX Runtime.
- Clasificacion y segmentacion en pipelines de vision: el mismo backbone sirve para clasificar imagenes (por ejemplo, modelos del hub para fashion-mnist) y para generar mascaras con MobileSAM, evitando mantener varios frameworks.
- Docencia y prototipado sin codigo: easydetect lab permite etiquetar, entrenar y probar en el navegador, incluso sin conexion, orientado a aulas.
- Modelos de dominio listos para usar: el hub publica detectores, mascaras, pose y clasificacion para mas de 200 datasets publicos (peces, cartas, trigo, residuos, celulas sanguineas, placas de circuito), un archivo por modelo.

## Benchmarks y rendimiento

Resultados COCO val2017 a 640 px, segun la metodologia reportada por los autores de D-FINE:

| Modelo | Backbone | Decodificador | Parametros | COCO mAP50-95 |
|---|---|---|---|---|
| `ed-n` | HGNetv2-B0 | 3 capas | 4M | 0.428 |
| `ed-s` | HGNetv2-B0 | 3 capas | 10M | 0.485 |
| `ed-m` | HGNetv2-B2 | 4 capas | 19M | 0.523 |
| `ed-l` | HGNetv2-B4 | 6 capas | 31M | 0.540 |
| `ed-x` | HGNetv2-B5 | 6 capas | 62M | 0.558 |

Latencia del pipeline completo a 640 px sobre Core Ultra 5 250K Plus con OpenVINO 2026.4:

| Dispositivo | `ed-s` | `ed-l` |
|---|---|---|
| CPU | 26 ms | 76 ms |
| NPU | 38 ms (CPU libre) | 74 ms |
| GPU (RTX 5090 via OpenCL) | 14 ms | 40 ms |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros detectores (YOLO, D-FINE, RT-DETR) ni datos de throughput en lote.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4M a 62M de parametros, los modelos caben holgadamente en memoria de cualquier GPU consumer, y `ed-s` funciona integramente en CPU.
- GPU recomendadas: el autor reporta medidas con una RTX 5090 via OpenCL (14 ms para `ed-s`, 40 ms para `ed-l` a 640 px); no se publican cifras para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, cualquier GPU con soporte OpenCL/OpenVINO; tambien en CPU Intel y NPU Intel.
- Despliegue: OpenVINO (ruta principal, con seleccion de dispositivo `CPU`, `GPU` o `NPU`) y ONNX Runtime (instalacion ligera, pensada para Raspberry Pi). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y throughput: 26 ms (`ed-s`) y 76 ms (`ed-l`) en CPU a 640 px; 38 ms y 74 ms en NPU; 318 ms para `ed-s` a 320 px en 8 bits sobre Raspberry Pi 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| easydetect `ed-s` | 10M | 640 px | 0.485 COCO mAP50-95 | Apache-2.0 | Hugging Face + PyPI |
| easydetect `ed-l` | 31M | 640 px | 0.540 COCO mAP50-95 | Apache-2.0 | Hugging Face + PyPI |
| D-FINE | no disponible en la informacion | 640 px | referencia citada por el autor | no disponible | no disponible |
| YOLO (familia) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar dentro de la propia familia easydetect; no incluye cifras de D-FINE, YOLO ni RT-DETR para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Los pesos COCO cubren unicamente las 80 clases de COCO; cualquier dominio especifico requiere entrenamiento propio o un modelo del hub.
- No se publican datos sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en clases poco frecuentes.
- Riesgo de falsos positivos y de detecciones duplicadas: el paquete aplica un filtro heuristico de IoU > 0.7, pero no hay evaluacion publicada de ese comportamiento.
- La deteccion de anomalias con `Inspector` depende de la calidad y representatividad de las imagenes de producto correcto; no se documentan tasas de falsos positivos.
- El repositorio ocupa 26.1 GB al incluir todas las variantes en tres formatos; conviene descargar solo la carpeta del modelo necesario.
- La licencia Apache-2.0 permite uso comercial sin obligaciones de apertura, pero no se detallan las licencias de los datasets del hub ni de MobileSAM, que deben verificarse por separado.
- El campo `inference: false` en la model card indica que el modelo no se ejecuta desde el widget de Hugging Face; la inferencia se realiza con el paquete `easydetect`.
- No hay informacion sobre el soporte de idiomas ni sobre tareas fuera de vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leeyunjai/easydetect
- Hub de modelos: https://huggingface.co/leeyunjai/easydetect-hub
- Space de demostracion: https://huggingface.co/spaces/leeyunjai/easydetect
- Web del proyecto: https://themakerrobot.github.io/easydetect/
- Repositorio GitHub: https://github.com/themakerrobot/easydetect
- Paquete PyPI: https://pypi.org/project/easydetect/
- easydetect lab: https://themakerrobot.github.io/easydetect-lab/
- Documentacion de rendimiento: https://github.com/themakerrobot/easydetect/blob/main/docs/performance.md
- Paper referenciado en los tags: https://arxiv.org/abs/2410.13842
