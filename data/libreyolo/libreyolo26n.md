# LibreYOLO/LibreYOLO26n

## Resumen

LibreYOLO26n es el modelo de detección de objetos de tamano nano de la familia LibreYOLO26, desarrollado por LibreYOLO. Se trata de un detector en tiempo real entrenado para localizar las 80 clases del conjunto COCO a partir de entradas de 640 x 640 píxeles, y da nombre al repositorio un backbone HGNetv2 heredado del checkpoint Objects365 de D-FINE sobre inicializacion ImageNet de PaddleClas.

La relevancia de este modelo reside en su relacion exactitud-coste: con 3,38 millones de parametros y 8,7 GFLOPs alcanza un box mAP 50:95 de 41,8 en COCO val2017, con una latencia de 1,80 ms por imagen en una T4. Es la variante mas pequena de una familia que se extiende hasta LibreYOLO26xl (57,7 mAP, 55,18 M de parametros) y que cubre tareas de deteccion, segmentacion, pose, orientacion y clasificacion.

Se publica bajo licencia Apache 2.0 y se distribuye con la libreria `libreyolo` (a partir de la version 1.10.0), con pesos en formato PyTorch (`.pt`) que se descargan en el primer uso. La ficha del modelo no documenta idiomas ni una ventana de contexto, dado que se trata de un modelo de vision, no de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos en tiempo real con backbone HGNetv2 (inicializado desde el checkpoint Objects365 de D-FINE, a su vez desde pesos ImageNet de PaddleClas); las primeras capas son propias de LibreYOLO |
| Parametros totales | 3,38 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de 640 x 640 píxeles) |
| Tipos de cuantizacion | No disponible en la informacion disponible |
| Idiomas soportados | No disponible (la deteccion es sobre imagenes, no texto; se limita a las 80 clases COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) mediante la libreria `libreyolo` |
| Coste computacional | 8,7 GFLOPs |
| Tamano del repositorio | 0,0 GB (pesos descargados en el primer uso) |
| Fecha de creacion | 24 de diciembre de 2026 |
| Ultima actualizacion | 27 de diciembre de 2026 |

## Arquitectura y entrenamiento

LibreYOLO26n emplea una arquitectura de deteccion de un solo estadio típica de la familia YOLO, con un backbone HGNetv2 como extractor de caracteristicas. Segun la model card, ese backbone parte del checkpoint Objects365 de D-FINE (`dfine_s_obj365.pth`), que a su vez se inicializo con pesos ImageNet de PaddleClas; las primeras capas de la red no provienen de ese archivo y son propias de LibreYOLO.

El entrenamiento se completo en dos fases: primero se entreno el detector completo sobre Objects365 v2, lo que dio lugar a `LibreYOLO26n-obj365` (21,7 mAP), y despues se afinado sobre el conjunto de deteccion de COCO para producir el modelo de la ficha (41,8 mAP en COCO val2017). La model card menciona ademas oportunidades de ajuste fino, y reporta una puntuacion media de 57,7 mAP en las 100 tareas del benchmark RF100-VL. El modelo es de tamano nano (3,38 M de parametros, 8,7 GFLOPs) y esta disenado para inferencia de baja latencia en hardware modesto.

## Capacidades

- Deteccion de objetos en tiempo real sobre las 80 clases del conjunto COCO, con entrada de 640 x 640 píxeles.
- Localizacion de objetos como cajas delimitadoras, con una puntuacion box mAP 50:95 de 41,78 en COCO val2017.
- Inferencia de alta velocidad: 1,80 ms por imagen en una GPU NVIDIA T4, segun la model card.
- Forma parte de un ecosistema multifuncion: la familia LibreYOLO26 incluye variantes para segmentacion (36,3 mask mAP en su version nano), pose (56,9 keypoint mAP), orientacion (37,2 rotated mAP) y clasificacion (73,4 top-1).
- Entrenado en dos fases sobre Objects365 y COCO, lo que faculta la transferencia a dominios personalizados mediante ajuste fino; la model card reporta un mAP medio de 57,7 en RF100-VL.
- Capacidad de ajuste fino sobre conjuntos propios segun la documentacion de la model card.
- Interfaz de programacion sencilla a traves de `libreyolo.LibreYOLO` y de la libreria de pyTorch; sin soporte de tool calling, agentes, razonamiento multi-paso ni multimodalidad de texto, que no aplican a este tipo de modelo.

## Casos de uso

- Deteccion de objetos en video a baja latencia: el modelo procesa un fotograma de 640 x 640 en 1,80 ms en T4, lo que permite desplegar analitica de video en directo (deteccion de personas y vehiculos) en servidores modestos o dispositivos perimetrales.
- Conteo y monitorizacion industrial: su coste computacional de 8,7 GFLOPs permite ejecutar varios flujos de camaras en una sola GPU, detectando productos, cajas o equipos en cadenas de produccion.
- Automatizacion de analisis de imagenes de aforo y seguridad: las 80 clases COCO cubren personas y vehiculos, lo que habilita estimacion de ocupacion en espacios publicos con un modelo Apache 2.0 sin restricciones comerciales.
- Punto de partida para ajuste fino con datos propios: el modelo se entrego inicialmente sobre Objects365 y se afinó sobre COCO, de modo que la model card recomienda un ajuste fino con imagenes propias; RF100-VL reporta 57,7 mAP medio, una cifra que permite valorarlo en dominios como agricultura, inspeccion de carreteras o sanidad.
- Clasificacion previa dentro de un pipeline de vision: puede actuar como filtro de deteccion especifica en aplicaciones de recuperacion o gestores de galerias, delimitando regiones de interes que despues tratan modelos mas especializados.
- Procesamiento de imagenes satelitales o aereas no tripuladas: con entrada de 640 x 640 y bajo coste de inferencia, es viable ejecutarlo en drones o sistemas embebidos que requieran deteccion de objetivos en tiempo real.
- Aplicaciones de deteccion en tiempo real en navegadores o perimetros de borde: la combinacion de 3,38 M de parametros y licencia Apache 2.0 facilita su integracion en productos comerciales con requisitos de huella reducida.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Modelo | Box mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,78 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,7 | 9,18 | 27,5 | 3,78 |
| LibreYOLO26m | 52,4 | 12,37 | 38,7 | 4,70 |
| LibreYOLO26l | 56,0 | 31,39 | 95,1 | 8,54 |
| LibreYOLO26xl | 57,7 | 55,18 | 173,8 | 14,00 |

Otros resultados declarados en la model card para la variante nano:

| Tarea | Metrica | Valor |
|---|---|---|
| Segmentacion | mask mAP | 36,3 |
| Pose | keypoint mAP | 56,9 |
| Orientacion | rotated mAP | 37,2 |
| Clasificacion | top-1 | 73,4 |
| Objects365 | mAP | 21,7 |

La model card afirma ademas que LibreYOLO26n obtiene 57,7 mAP en RF100-VL, "por encima de otros YOLO populares del mismo tamano", y remite al repositorio del articulo para la metodologia. No se aportan cifras concretas de los modelos de comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 3,38 M de parametros y entradas de 640 x 640, la huella de memoria esperable es reducida, pero no se publica una cifra.
- GPU recomendadas: no se especifica una GPU minima; la model card reporta una latencia de 1,80 ms por imagen en una NVIDIA T4, hardware de gama media de centro de datos.
- Cabida en GPU de consumo: no se proporciona un listado explicito de GPU de consumo compatibles; por el tamano (3,38 M de parametros, 8,7 GFLOPs) cabe holgadamente en GPU de consumo, pero no se documentan modelos concretos.
- Opciones de despliegue: `libreyolo` (a partir de 1.10.0), con pesos `.pt` descargados en el primer uso mediante `LibreYOLO("LibreYOLO26n.pt")`; tambien hay un notebook de inicio rapido en Colab. No se mencionan exportaciones a TensorRT, ONNX ni otros formatos.
- Latencia y throughput: latencia de 1,80 ms por imagen en T4 segun la model card; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Box mAP 50:95 | Latencia T4 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LibreYOLO26n | 3,38 | 41,78 | 1,80 | Apache 2.0 | Hugging Face |
| LibreYOLO26s | 9,18 | 50,7 | 3,78 | No indicada en la ficha | Hugging Face |
| LibreYOLO26m | 12,37 | 52,4 | 4,70 | No indicada en la ficha | Hugging Face |
| LibreYOLO26l | 31,39 | 56,0 | 8,54 | No indicada en la ficha | Hugging Face |
| LibreYOLO26xl | 55,18 | 57,7 | 14,00 | No indicada en la ficha | Hugging Face |

La model card afirma que LibreYOLO26n supera en RF100-VL a otros YOLO populares del mismo tamano, pero no incluye en la informacion disponible los nombres ni las cifras concretas de esos competidores, por lo que una comparativa detallada con modelos externos queda "no disponible".

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al estar entrenado sobre COCO y Objects365, la distribucion de clases y dominios queda heredada de esos conjuntos.
- Alucinaciones: en deteccion de objetos, el riesgo se traduce en falsos positivos y falsos negativos; la informacion no reporta analisis de robustez ante dominios fuera de distribucion.
- Cobertura limitada de clases: el modelo reportado en la ficha esta entrenado para las 80 clases COCO (tambien existe una variante Objects365 con 21,7 mAP); las clases fuera de ese vocabulario no se detectan.
- Contexto y entrada: no hay longitud de contexto textual; la arquitectura asume entradas de 640 x 640 píxeles y no se documenta el comportamiento con otras resoluciones.
- Licencia: Apache 2.0, con lo que se permite uso comercial y modificacion; no obstante, el backbone procede de un checkpoint Objects365 de D-FINE inicializado con ImageNet de PaddleClas, y la model card no detalla condiciones adicionales de los pesos derivados.
- Validacion: la metrica de mAP figura como `verified: false` en el `model-index`, es decir, declarada por el autor y no verificada de forma independiente.
- Despliegue: la model card no documenta exportaciones a formatos de inferencia como ONNX o TensorRT; el despliegue se limita a PyTorch y `libreyolo` en la informacion disponible.
- Fecha: el modelo se creo el 24 de diciembre de 2026, por lo que apenas cuenta con comunidad y validacion externa (0 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Repositorio principal en GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del articulo: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook Colab de inicio rapido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base (Objects365): https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365
- Benchmark RF100-VL: https://rf100-vl.org
- Checkpoint de D-FINE citado como origen del backbone: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth
