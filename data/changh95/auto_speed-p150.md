# changh95/auto_speed-p150

## Resumen

auto_speed-p150 es un paquete de despliegue publicado por el usuario changh95 que empaqueta el modelo AutoSpeed 2.0 de la Autoware Foundation (VisionPilot) para ejecutarse sobre hardware Tenstorrent Blackhole p150. No se trata de un modelo nuevo: los pesos son los mismos que los del archivo ONNX fp32 publicado en AutowareFoundation/auto_speed, sin modificar, pero envueltos en un runtime propio (tt-model) que compila el grafo para el acelerador de Tenstorrent y expone un servidor HTTP con el contrato de la coleccion Autoware.

El modelo subyacente es un detector estilo YOLO de 9,3 millones de parametros, con backbone de la familia AutoSteer y tres niveles de deteccion con regresion de cajas DFL. A partir de un unico fotograma de camara frontal, localiza los objetos que hay delante y los clasifica en cuatro clases segun su relacion con la trayectoria del vehiculo (deteccion del objeto mas cercano en la ruta). Es, por tanto, un componente de percepcion para investigacion en ADAS basado solo en camara, no un modelo de lenguaje.

La relevancia de este paquete es de infraestructura: demuestra como llevar una red de vision pequena y ya entrenada a un acelerador Blackhole con precision casi identica a la referencia fp32 (99,68 % de detecciones coincidentes) y latencias de 3,50 ms en el grafo trazado en dispositivo y 10,6 ms por llamada de red completa. Es util para quien quiera evaluar el stack VisionPilot sobre hardware Tenstorrent en prototipos, procesamiento offline de grabaciones o demos junto a Autoware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector estilo YOLO (backbone familia AutoSteer, tres niveles de deteccion con regresion de cajas DFL) |
| Parametros totales | 9,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de imagen 1024x512) |
| Tipos de cuantizacion | bf16 en activaciones con acumulacion fp32; pesos originales fp32 (ONNX) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX fp32 (autospeed_2_fp32.onnx) cargado por el runtime; paquete con codigo de serving y parches tt-metal |
| Hardware objetivo | Tenstorrent Blackhole p150 (mesh P150) |
| Entrada | Un fotograma de camara frontal, 1024x512 pixeles |
| Salida | detections[] (class_id, score, box_xyxy, box_xyxy_input, class_prob) y num_detections |
| Clases | Cuatro clases segun relacion del objeto con la trayectoria del ego |
| Umbrales por defecto | conf_threshold 0,6; iou_threshold 0,45 |
| Tamano del repo | 3,3 GB |

## Arquitectura y entrenamiento

La red es un detector de objetos de una sola etapa con estructura tipo YOLO. El backbone pertenece a la familia AutoSteer y alimenta tres niveles de deteccion que predicen cajas mediante regresion DFL (Distribution Focal Loss) y una clasificacion en cuatro clases que describen la relacion del objeto detectado con la ruta del vehiculo. La entrada es un unico fotograma de camara frontal redimensionado a 1024x512 pixeles; la salida se decodifica siguiendo la logica de VisionPilot en auto_speed.cpp: por cada ancla se toma la clase con mayor sigmoide de la salida de clase, se aplica umbral y despues NMS voraz.

El entrenamiento se realizo sobre OpenLane CIPO, segun indica la model card, y los detalles completos de entrenamiento remiten a los repositorios upstream (AutowareFoundation/auto_speed y autowarefoundation/vision_pilot). Este paquete no reentrena ni modifica pesos: toma el archivo ONNX fp32 publicado en el commit cee87c3a001cb1a0cbf0ffcb3f2121e4ef4935b7 y lo ejecuta en el p150 con activaciones bf16 y acumulacion fp32, capturando una traza por fotograma (replay). La innovacion tecnica del paquete es el port y el runtime: compilacion de kernels para el dispositivo, despacho en los nucleos Ethernet del chip y un servidor HTTP propio con endpoints /predict, /health, /info y un stub /v1/models.

## Capacidades

- Deteccion de objetos en primer plano a partir de un unico fotograma de camara frontal.
- Clasificacion de cada deteccion en cuatro clases segun su relacion con la trayectoria del vehiculo (deteccion del objeto mas cercano en la ruta).
- Regresion de cajas delimitadoras en pixeles de red (1024x512) y en pixeles de la imagen de entrada.
- Salida de probabilidades crudas por clase (class_prob) ademas de la puntuacion final.
- Filtrado por umbral de confianza y supresion no maxima (NMS) configurables por peticion.
- Servicio HTTP con contrato propio (no compatible con OpenAI): /predict para inferencia, /health e /info para estado.
- Procesamiento de un fotograma por peticion, en lote 1 y una peticion a la vez.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es exclusivamente un detector de vision.

## Casos de uso

- Prototipado de ADAS basado solo en camara: el modelo detecta el objeto mas cercano en la ruta a partir de un fotograma frontal, lo que permite validar rapidamente ideas de percepcion con VisionPilot sobre hardware Tenstorrent antes de invertir en un stack completo.
- Procesamiento offline de grabaciones de conduccion: al aceptar fotogramas individuales y devolver cajas y probabilidades, se puede pasar un dataset de video fotograma a fotograma para etiquetar o analizar escenas sin necesidad de inferencia en tiempo real.
- Demos en vivo junto a Autoware: el servidor HTTP en el puerto 20000 permite conectar el detector a una pila de demostracion y mostrar detecciones en pantalla durante presentaciones o evaluaciones internas.
- Evaluacion comparativa de aceleradores: la paridad medida con la referencia fp32 (99,68 % de detecciones coincidentes con IoU >= 0,5) y la latencia de 3,50 ms en replay convierten este paquete en una referencia util para comparar el rendimiento de Blackhole p150 frente a ejecuciones en CPU con onnxruntime.
- Investigacion en percepcion de trayectoria: las cuatro clases que relacionan cada objeto con la ruta del ego permiten estudiar heuristicas de seleccion del objeto relevante para planificacion, sin entrenar un modelo propio.
- Integracion en pipelines de investigacion con Docker: el arranque mediante tt serve descarga la imagen y los pesos y levanta el servidor, lo que facilita reproducir experimentos en maquinas con un p150 y aislar el entorno.
- Pruebas de humo y validacion de despliegue: el repositorio incluye un smoke_test.py y muestras sinteticas (synthetic_road_*) generadas sin datos de terceros, utiles para verificar que el dispositivo y los kernels funcionan antes de conectar datos reales.

## Benchmarks y rendimiento

La model card no publica metricas de precision sobre conjuntos con etiquetas; los datos disponibles miden paridad con la ejecucion fp32 de onnxruntime sobre KITScenes Multimodal (KIT-MRT, 12 escenas, 4210 fotogramas a 10 Hz, con una camara frontal virtual de 54 grados y 1920x1080 recortada de camera_ring_front).

| Evaluacion | Valor |
|---|---|
| Detecciones de la referencia encontradas en el p150 (misma clase, IoU >= 0,5) | 99,68 % |
| Detecciones del p150 encontradas en la referencia | 99,63 % |
| Detecciones no emparejadas cuya probabilidad cruda esta a menos de 0,02 del umbral efectivo 0,405 | 80 % |

| Velocidad (lote 1, en caliente) | Valor |
|---|---|
| Grafo trazado en el dispositivo (replay) | 3,50 ms |
| Llamada de red completa sobre un fotograma de KITScenes (subida, dispositivo, lectura y cola en host), mediana | 10,6 ms |

Las mediciones se realizaron con el codigo del paquete en un p150a con host AMD de 32 hilos compartido con una simulacion de Autoware. KITScenes no tiene etiquetas para estas tareas, por lo que los numeros miden paridad con la red fp32, no exactitud.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole p150 obligatorio; el paquete esta pensado para un unico p150 (despacho en los nucleos Ethernet del chip).
- No cabe en GPU de consumo: el runtime depende del hardware Tenstorrent y no se ofrece una ruta alternativa en el paquete.
- VRAM estimada: no aplica; el modelo se ejecuta en la memoria del p150, no en GPU convencional.
- Host: se ha medido con un host AMD de 32 hilos; se requiere Docker y el CLI tt (uv tool install tenstorrent) o tt-model.
- Despliegue: tt serve changh95/auto_speed-p150 o tt-model serve changh95/auto_speed-p150; el servidor escucha en el puerto 20000 o el siguiente libre.
- Arranque: la primera ejecucion con cache de kernels vacia compila durante varios minutos (alrededor de un minuto por compilacion de kernels); los arranques posteriores estan listos en unos segundos.
- Latencia: 3,50 ms de replay en dispositivo y 10,6 ms de mediana por llamada de red completa sobre un fotograma de KITScenes.
- Capacidad: lote 1, una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| auto_speed-p150 | 9,3 M | Imagen 1024x512 | Tenstorrent Blackhole p150 | Apache-2.0 | Paquete de despliegue del detector AutoSpeed 2.0; paridad del 99,68 % con fp32; 3,50 ms en replay |
| AutowareFoundation/auto_speed | 9,3 M | Imagen 1024x512 | CPU/GPU via ONNX | Apache-2.0 | Modelo base original en fp32; referencia de paridad de este paquete |
| changh95/auto_steer-p150 | no disponible | no disponible | Tenstorrent Blackhole p150 | no disponible | Otro paquete VisionPilot del mismo autor para el p150, mencionado en la model card |

No se dispone de datos de benchmarks comparativos con otros detectores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse para conducir ni controlar un vehiculo ni como funcion de seguridad: VisionPilot es software de investigacion y este paquete no es un componente certificado.
- Las activaciones en bf16 con acumulacion fp32 pueden invertir valores cercanos a un umbral de decision; el 80 % de las detecciones no emparejadas esta a menos de 0,02 del umbral efectivo.
- Lote 1 y una peticion a la vez; la entrada de red es fija en 1024x512, sin soporte de otras resoluciones.
- Funciona solo en un p150 y depende del runtime tt-model y de Docker; no hay ruta de despliegue en GPU convencional.
- El servidor expone un contrato propio, no una API compatible con OpenAI; /v1/models es solo un stub.
- La evaluacion publicada mide paridad con la red fp32, no exactitud: KITScenes no tiene etiquetas para estas tareas, por lo que no hay cifras de precision reales.
- No hay informacion sobre sesgos del detector ni sobre el equilibrio de clases del dataset de entrenamiento (OpenLane CIPO) en la documentacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se aplica a los pesos originales y al codigo del paquete; conviene revisar las condiciones de los repositorios upstream antes de un uso en produccion.
- El repositorio registra 0 descargas y 0 likes, y las fechas de creacion y actualizacion son de diciembre de 2026, lo que sugiere un paquete muy reciente y sin validacion comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/changh95/auto_speed-p150
- Modelo base: https://huggingface.co/AutowareFoundation/auto_speed
- Repositorio VisionPilot: https://github.com/autowarefoundation/vision_pilot
- Runtime tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent (tt-cli): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Otro paquete del autor en p150: https://huggingface.co/changh95/auto_steer-p150
