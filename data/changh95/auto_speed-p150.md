# changh95/auto_speed-p150

## Resumen

`changh95/auto_speed-p150` es un paquete de despliegue del detector AutoSpeed 2.0 de la Autoware Foundation (VisionPilot), empaquetado para ejecutarse sobre una única tarjeta Tenstorrent Blackhole p150. El modelo subyacente es un detector estilo YOLO de 9,3 millones de parámetros, con backbone de la familia AutoSteer y tres niveles de detección con regresión de cajas DFL, que identifica objetos frente al vehículo y los clasifica según su relación con la trayectoria del ego en cuatro clases, a partir de un único fotograma de cámara frontal.

El interés de este repositorio no está en el modelo en sí (ya publicado por Autoware Foundation en formato ONNX fp32), sino en el empaquetado: los pesos se cargan sin modificar y el grafo se ejecuta en hardware Tenstorrent con activaciones bf16 y acumulación fp32, exponiendo el servidor HTTP propio del modelo en el puerto 20000. Se publica con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1) bajo licencia Apache 2.0, con un tamaño de repositorio de 5,8 GB.

Es relevante ahora porque demuestra la portabilidad de un componente ADAS real (usado en la pila camera-only de VisionPilot, sin nodo de Autoware) a aceleradores alternativos a GPU, con una latencia de grafo trazado de 3,53 ms por fotograma en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector estilo YOLO (backbone familia AutoSteer, tres niveles de deteccion, regresion de cajas DFL) |
| Parametros totales | 9,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, un fotograma por inferencia) |
| Tipos de cuantizacion | no disponible; el paquete usa activaciones bf16 y acumulacion fp32 sobre el grafo ONNX fp32 original |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX fp32 (modelo base `AutowareFoundation/auto_speed`, fichero `models/autospeed_2_fp32.onnx`), empaquetado como contenedor Docker con manifiesto de `tt-model-manager` |

## Arquitectura y entrenamiento

AutoSpeed 2.0 es un detector de objetos de una sola etapa con arquitectura estilo YOLO: backbone de la familia AutoSteer, tres niveles de deteccion y regresion de cajas mediante Distribution Focal Loss (DFL). La salida clasifica cada objeto en cuatro clases segun su relacion con la trayectoria del ego (niveles CIPO: objeto mas cercano en trayectoria, carril adyacente o cut-in, y otros). El modelo fue entrenado sobre OpenLane CIPO; los detalles de entrenamiento deben consultarse en los repositorios upstream de Autoware Foundation, ya que este paquete no los reproduce.

La innovacion de este repositorio es de despliegue, no de arquitectura: el grafo publicado se ejecuta en una Tenstorrent Blackhole p150 con activaciones bf16 y acumulacion fp32, capturando una traza por fotograma (replay) para minimizar la sobrecarga de lanzamiento. El decodificado replica exactamente el de `auto_speed.cpp` de VisionPilot: por ancla se toma la clase con mayor sigmoide, se aplica umbral y NMS voraz. Como las salidas de clase del fichero ya son probabilidades, la regla efectiva mantiene probabilidades brutas >= 0,405 y las puntuaciones resultantes caen en el rango [0,5, 0,731].

## Capacidades

- Deteccion de objetos en primer plano a partir de un unico fotograma de camara frontal.
- Clasificacion de cada objeto en cuatro clases segun su relacion con la trayectoria del ego (CIPO).
- Regresion de cajas en pixeles de red (1024x512) y en pixeles de entrada.
- Seleccion del objeto CIPO mas cercano y calculo de distancia mediante la calibracion de la camara (funcion `select_cipo` de VisionPilot).
- Servidor HTTP propio con `POST /predict` (campo `images`, `params` opcionales con `conf_threshold` 0,6 e `iou_threshold` 0,45), `GET /health`, `GET /info` y un stub en `GET /v1/models`.
- No expone API compatible con OpenAI ni capacidades de chat, generacion de texto, tool calling o agentes.

## Casos de uso

- Prototipado de deteccion del objeto mas cercano en trayectoria para investigacion en ADAS camera-only con VisionPilot, usando un unico fotograma frontal y las cuatro clases CIPO.
- Procesamiento offline de grabaciones de conduccion: el servidor acepta fotogramas individuales por HTTP y devuelve detecciones con cajas en pixeles de entrada, adecuado para reetiquetar o evaluar secuencias ya grabadas.
- Demos en vivo junto a Autoware: el paquete se integra con el contrato HTTP de la coleccion de Autoware y puede alimentarse desde una camara virtual de 54 grados a 10 Hz, como en la demo con KITScenes Multimodal.
- Validacion de portabilidad a hardware Tenstorrent: comparar frame a frame la salida del p150 con la referencia onnxruntime fp32 (99,68 % de detecciones de referencia recuperadas con IoU >= 0,5).
- Estimacion de distancia al objeto relevante: combinando la caja detectada con la calibracion de camara y `select_cipo` se obtiene la distancia del objeto mas cercano en trayectoria, util en funciones de aviso de colision.
- Investigacion sobre cuantizacion y precision: el paquete sirve como caso de estudio de ejecucion bf16 con acumulacion fp32 frente a la referencia fp32, con un 80 % de las detecciones no emparejadas dentro de 0,02 del umbral efectivo.

## Benchmarks y rendimiento

Datos publicados en la model card (acuerdo con la ejecucion fp32 de onnxruntime del mismo fichero, sobre KITScenes Multimodal, 12 escenas de validacion, 4210 fotogramas a 10 Hz, camara frontal virtual de 54 grados y 1920x1080):

| Evaluacion | Valor |
|---|---|
| Detecciones de la referencia encontradas en el p150 (misma clase, IoU >= 0,5) | 99,68 % |
| Detecciones del p150 encontradas en la referencia | 99,63 % |
| Detecciones no emparejadas con probabilidad bruta a menos de 0,02 del umbral efectivo 0,405 | 80 % |

| Velocidad (batch 1, en caliente) | Valor |
|---|---|
| Grafo trazado en el dispositivo (replay) | 3,53 ms |
| Llamada de red sobre un fotograma de KITScenes (subida, dispositivo, lectura y cola en host), mediana | 6,6 ms |

No se han publicado resultados de benchmarks estandar (mAP, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: una Tenstorrent Blackhole p150 (malla `P150`). El paquete no esta pensado para GPU.
- VRAM: no aplica; el modelo se ejecuta en la memoria del dispositivo Tenstorrent. El repositorio ocupa 5,8 GB, principalmente por la imagen de contenedor y los artefactos de empaquetado.
- GPU recomendadas: no disponible (no es un despliegue para GPU). Como referencia, el modelo base puede ejecutarse en CPU/GPU mediante onnxruntime fp32, pero este paquete no lo cubre.
- Cabe en GPU consumer: no aplica a este paquete.
- Opciones de despliegue: `tt serve changh95/auto_speed-p150` (Tenstorrent CLI, `uv tool install tenstorrent`) o `tt-model serve changh95/auto_speed-p150`; requiere Docker y descarga los pesos `AutowareFoundation/auto_speed` en la revision `cee87c3a001cb1a0cbf0ffcb3f2121e4ef4935b7` al cache de Hugging Face. El servidor escucha en el puerto 20000 (o el siguiente libre).
- Arranque: la primera ejecucion con cache de kernels vacia compila los kernels (alrededor de un minuto segun la model card; el quickstart indica varios minutos en el primer arranque); los arranques posteriores estan listos en unos segundos. El servidor esta listo cuando registra `Application startup complete`.
- Latencia y throughput: 3,53 ms de replay del grafo trazado y 6,6 ms de mediana en la llamada de red completa por fotograma; la demo procesa 1280x720 a 10 fps.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros detectores CIPO ni de otros despliegues de AutoSpeed en la informacion proporcionada. La unica referencia directa es el propio modelo base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/auto_speed-p150` | 9,3 M | no aplica | 99,68 % de acuerdo con la referencia fp32; 3,53 ms en p150 | apache-2.0 | Hugging Face, requiere Tenstorrent p150 |
| `AutowareFoundation/auto_speed` | 9,3 M | no aplica | referencia fp32 (onnxruntime) | apache-2.0 | Hugging Face, ONNX fp32 |

## Limitaciones y advertencias

- El paquete solo funciona en Tenstorrent Blackhole p150; no hay soporte para GPU ni CPU en este repositorio.
- La API no es compatible con OpenAI: el cliente debe adaptarse al contrato propio (`POST /predict` con `images` y `params`).
- Las puntuaciones de salida estan comprimidas en [0,5, 0,731] por la regla de decodificado heredada de `auto_speed.cpp`; no son probabilidades calibradas en el sentido habitual.
- El umbral efectivo de 0,405 y el NMS voraz son fijos segun la implementacion de VisionPilot; cambios en `conf_threshold` o `iou_threshold` alteran el numero de detecciones.
- El modelo esta entrenado sobre OpenLane CIPO y evaluado en KITScenes Multimodal; no hay datos publicados de generalizacion a otros dominios, condiciones meteorologicas o camaras distintas.
- Riesgo de alucinacion: no aplica como modelo de lenguaje, pero si existen falsos positivos y detecciones inestables cerca del umbral (el 80 % de las no emparejadas estan a menos de 0,02 del umbral).
- La demo usa KITScenes Multimodal bajo CC BY-NC 4.0 con sus terminos; las imagenes de la demo no son de uso comercial.
- Licencia Apache 2.0 para el paquete, pero deben revisarse las condiciones de los repositorios upstream (VisionPilot, AutoSpeed) y del dataset de entrenamiento para uso en produccion.
- La primera compilacion de kernels puede tardar varios minutos; en entornos con cache efimero esto se repite en cada arranque.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/auto_speed-p150
- Modelo base: https://huggingface.co/AutowareFoundation/auto_speed
- VisionPilot (Autoware Foundation): https://github.com/autowarefoundation/vision_pilot
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisites): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Demo en video (KITScenes): https://huggingface.co/changh95/auto_speed-p150/resolve/main/media/auto_speed_p150_kitscenes_demo.mp4
- Poster de la demo: https://huggingface.co/changh95/auto_speed-p150/resolve/main/media/auto_speed_p150_kitscenes_demo.jpg
- KITScenes Multimodal: https://kitscenes.com
