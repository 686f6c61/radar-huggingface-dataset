# LibreYOLO/LibreYOLO26n-obb

## Resumen

LibreYOLO26n-obb es la variante "nano" de la familia LibreYOLO26 de LibreYOLO, especializada en deteccion de objetos orientados (oriented object detection, OBB). A diferencia de un detector de cajas alineadas con los ejes, devuelve cajas rotadas, lo que resulta necesario para objetos con orientacion arbitraria como barcos, aviones, vehiculos o edificios en imagenes aereas. El modelo parte del detector base LibreYOLO26n, afinado sobre el conjunto DOTA-v1.0 para las 15 clases de ese benchmark, con entrada de 1024 x 1024 pixeles.

Se trata de un modelo de vision por computador compacto y en tiempo real: 3,50 millones de parametros, 23,6 GFLOPs y 4,14 ms de latencia por imagen en una GPU T4 segun el autor. Su tamano lo situa en el rango de despliegue en dispositivos con recursos limitados, incluidas GPUs de consumo y plataformas de borde.

Es relevante ahora porque cubre un nicho, la deteccion con cajas rotadas en tiempo real, con pesos publicados bajo licencia Apache 2.0 y una libreria propia (`libreyolo`) que permite cargar el modelo en una sola linea. El repositorio en Hugging Face se creo el 24 de diciembre de 2026 y la model card no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos en tiempo real tipo YOLO con backbone HGNetv2; cabeza de deteccion orientada (OBB) |
| Parametros totales | 3,50 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; entrada de imagen de 1024 x 1024 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; sin etiquetas de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (archivo `LibreYOLO26n-obb.pt`, 14,4 MB) |
| Carga computacional | 23,6 GFLOPs |
| Latencia (GPU T4) | 4,14 ms por imagen |
| Tarea (pipeline) | object-detection |
| Libreria | `libreyolo` (a partir de la version 1.10.0) |
| Modelo base | LibreYOLO/LibreYOLO26n |
| Fecha de creacion | 24-12-2026 |
| Actualizacion | 27-12-2026 |

## Arquitectura y entrenamiento

El modelo es un detector de objetos orientados de una etapa. El backbone es una HGNetv2 inicializada desde el checkpoint de D-FINE entrenado sobre Objects365 (`dfine_s_obj365.pth`), que a su vez partia de pesos de PaddleClas en ImageNet; las primeras capas son propias de LibreYOLO y no proceden de ese archivo. Sobre ese backbone, el detector predice cajas con angulo de orientacion (rotated bounding boxes) para las 15 clases de DOTA-v1.0.

El entrenamiento se estructura en cuatro fases secuenciales que el autor documenta en la model card: (1) construccion del backbone a partir del checkpoint de D-FINE; (2) entrenamiento completo del detector sobre Objects365 v2, dando lugar a `LibreYOLO26n-obj365`; (3) ajuste fino sobre COCO train2017, produciendo `LibreYOLO26n`; y (4) ajuste fino para deteccion orientada sobre DOTA-v1.0, que genera este modelo. La model card no detalla el numero total de tokens ni la composicion exacta del dataset, ni indica si se empleo RLHF o DPO (no aplicables de todos modos a un detector de vision).

La innovacion principal del modelo, segun su model card y el repositorio de modelos asociados, se centra en la combinacion de esa HGNetv2 inicializada con pesos de D-FINE/Objects365 y un proceso de entrenamiento multietapa sobre datos reconocidos (Objects365 -> COCO -> DOTA). La model card no documenta mecanismos adicionales como decodificacion especulativa o atencion lineal, porque no aplican a un modelo detector.

## Capacidades

- Deteccion de objetos en tiempo real con cajas orientadas (rotated bounding boxes) para las 15 clases del benchmark DOTA-v1.0.
- Inferencia sobre imagenes de 1024 x 1024 pixeles.
- Carga directa desde `libreyolo` mediante la clase `LibreYOLO`, con una sola llamada `model("image.jpg", save=True)`.
- Ejecucion en una sola pasada de inferencia (modelo unico, sin pipeline de multiples etapas).
- Compatible con el ecosistema LibreYOLO26 y sus variantes de tarea (detect, segment, pose, classify) y tamano (n, s, m, l, xl).
- No dispone de capacidades de texto, generacion, razonamiento simbólico, tool calling ni agentes: es un modelo puramente vision.
- No se documentan capacidades multivista, de video ni de texto multilingue en la model card.

## Casos de uso

- Analisis de imagenes aereas y satelitales: el modelo devuelve cajas rotadas, lo que permite localizar y orientar barcos, aviones, vehiculos y estructuras en vistas cenitales donde las cajas alineadas con los ejes son insuficientes. La entrada de 1024 x 1024 y los 4,14 ms por imagen en T4 lo hacen apto para procesar mosaicos de gran resolucion.
- Deteccion en embarcaciones y trafico maritimo: las cajas orientadas capturan la direccion de veleros y buques en imagenes de camara o satelite, un caso practico habitual de DOTA-v1.0. El bajo coste computacional permite desplegar el modelo a bordo con aceleradores modestos.
- Inspeccion de infraestructuras y edificios: util para inventariar tejados, naves industriales o puentes con orientacion diversa. El modelo produce cajas rotadas directamente, reduciendo el postprocesado necesario frente a detectores convencionales.
- Vigilancia aerea de vehiculos y aeronaves: en escenarios de drone o satelite, los objetos rara vez estan alineados con los ejes; la cabeza OBB evita errores de caja y permite medir orientacion util para seguimiento.
- Prototipado y validacion rapida en investigacion: los pesos son pequenos (14,4 MB) y la carga es trivial desde Python, lo que facilita experimentar con la cabeza OBB y comparar con las variantes s/m/l/xl de la misma familia.
- Despliegue en dispositivos de borde o GPUs de consumo: con 3,50 M de parametros y 23,6 GFLOPs, el modelo se puede ejecutar en tiempo real incluso en hardware modesto, siempre que se disponga de un runtime compatible con el formato `.pt` o de una exportacion validada por el equipo (no documentada en la model card).
- Integracion en pipelines de vision existentes: la API de `libreyolo` permite sustituir un detector orientado sin cambiar la estructura del pipeline; util para equipos que ya trabajan con variantes YOLO en produccion.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index y de la tabla de resultados de la model card. No se han verificado de forma independiente (el campo `verified` es `false`).

| Modelo | Rotated mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | 4,14 |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | 9,20 |
| LibreYOLO26m-obb | 41,2 | 12,74 | 103,4 | 11,29 |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | 19,86 |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | 32,73 |

Resultado declarado en el model-index:

- Dataset: DOTA-v1.0 val.
- Metrica: Rotated mAP 50:95 = 37,22 (no verificado).

No se han publicado resultados de benchmarks frente a modelos de otros fabricantes en la informacion disponible.

## Requisitos de hardware

- Modelo muy ligero: 3,50 M de parametros y pesos de 14,4 MB en `.pt`, por lo que la VRAM necesaria para inferencia es reducida (no se documenta la cifra exacta en la model card).
- Latencia publicada: 4,14 ms por imagen en una NVIDIA T4 (120 fps teoricos por imagen), lo que indica que cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Probablemente ejecutable en placas embebidas (Jetson, Raspberry Pi con acelerador) por su tamano y FLOPs, aunque la model card no publica mediciones para estas plataformas.
- Opciones de despliegue: la model card solo documenta la libreria `libreyolo` (`pip install -U libreyolo`) con carga de `LibreYOLO26n-obb.pt`. No se listan exportaciones a ONNX, TensorRT, OpenVINO, vLLM, llama.cpp, Ollama ni TGI (no aplicables o no documentadas).
- No se documenta throughput agregado por lote ni latencia en CPU.

## Comparativa con modelos similares

| Modelo | Rotated mAP 50:95 | Parametros (M) | FLOPs (G) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LibreYOLO26n-obb | 37,2 | 3,50 | 23,6 | Apache 2.0 | Hugging Face + `libreyolo` |
| LibreYOLO26s-obb | 40,1 | 9,49 | 73,8 | Apache 2.0 | Hugging Face + `libreyolo` |
| LibreYOLO26m-obb | 41,2 | 12,74 | 103,4 | Apache 2.0 | Hugging Face + `libreyolo` |
| LibreYOLO26l-obb | 42,0 | 32,13 | 251,7 | Apache 2.0 | Hugging Face + `libreyolo` |
| LibreYOLO26xl-obb | 43,3 | 55,99 | 454,3 | Apache 2.0 | Hugging Face + `libreyolo` |

Dentro de la propia familia, `n-obb` es la variante mas ligera y rapida (4,14 ms en T4 frente a 32,73 ms del xl), con un coste de 6,1 puntos de rotated mAP respecto al xl. No se dispone de comparativa publicada frente a detectores OBB de terceros.

## Limitaciones y advertencias

- Entrenado exclusivamente para las 15 clases de DOTA-v1.0; no cubre clases fuera de ese conjunto sin reentrenamiento o ajuste fino.
- La entrada fija a 1024 x 1024 implica que objetos muy pequenos en imagenes de gran resolucion pueden perderse si no se trocea la imagen en mosaicos.
- Los resultados de benchmark declarados no estan verificados (campo `verified: false`); deben tomarse como referencia del autor.
- Es un modelo de deteccion: no genera texto, no tiene razonamiento ni tool calling, y la ventana de contexto en tokens no es aplicable.
- La model card no documenta sesgos especificos, aunque al derivar de DOTA y de datos aereos puede heredar sesgos de dominio (clase de escena, region geografica, tipo de plataforma) no cuantificados.
- No se documentan procedimientos de calibracion ni umbrales de confianza recomendados; el usuario debera calibrarlos en su propio dominio.
- Como todo detector, presenta riesgo de falsos negativos en objetos muy pequenos u ocluidos; la precision depende de la resolucion del mosaico y de las condiciones de captura.
- La licencia Apache 2.0 permite uso comercial, pero el archivo `NOTICE` recoge creditos de terceros (D-FINE, PaddleClas) que conviene mantener y revisar antes de redistribuir.
- El archivo `.pt` de 14,4 MB se descarga en el primer uso; un repositorio en Hugging Face de 0,0 GB sugiere que los pesos pueden residir en almacenamiento separado y conviene verificar el checksum (SHA-256 `3a56cbd9cd182da0df85a2aee85a7c678be...` en la model card) tras la descarga.
- El model card no documenta exportacion a formatos alternativos (ONNX, TensorRT, etc.), por lo que la compatibilidad con runtimes distintos de `libreyolo` no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-obb
- Repositorio principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper/modelo: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Variantes relacionadas: https://huggingface.co/LibreYOLO/LibreYOLO26s-obb, https://huggingface.co/LibreYOLO/LibreYOLO26m-obb, https://huggingface.co/LibreYOLO/LibreYOLO26l-obb, https://huggingface.co/LibreYOLO/LibreYOLO26xl-obb
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Checkpoint de referencia (D-FINE): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth
