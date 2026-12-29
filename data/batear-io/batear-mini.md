# batear-io/batear-mini

## Resumen

Batear mini es un clasificador acústico binario de detección de drones (UAV) desarrollado por batear-io. Se trata de una red neuronal convolucional muy pequena —65.677 pesos en total— pensada para ejecutarse en microcontroladores como el ESP32-S3 con un coste de componentes de unos 15 dólares, y que aqui se distribuye como un fichero `safetensors` de 69 KB en 8 bits acompanado de un programa NumPy que permite ejecutarlo en un ordenador o una Raspberry Pi sin GPU ni framework de deep learning.

El modelo procesa audio mono a 16 kHz y devuelve, a partir de los 5 segundos de audio, una puntuación cada 128 ms; la alarma se dispara a partir de +0,5. Es relevante porque demuestra que la detección acústica de drones puede llevarse al extremo del edge computing (TinyML) con una huella de memoria minima y sin dependencias pesadas, lo que abre la puerta a sensores de bajo coste distribuidos.

La licencia es MIT, los pesos son publicos y el repositorio ocupa 0,0 GB. La model card reporta comparativas frente a otros tres detectores publicos en Hugging Face con datos de test propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) pequena sobre espectrogramas; 5 convoluciones en frecuencia sobre 3 tramas + 2 convoluciones temporales; agregacion sobre los ultimos 5 s |
| Parametros totales | 65.677 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de inferencia de 5 s de audio, con una puntuacion cada 128 ms |
| Tipos de cuantizacion | 8 bits (pesos en `safetensors` de 69 KB); no se indican otras |
| Idiomas soportados | No aplica (audio); etiqueta de idioma `en` en metadatos |
| Licencia | MIT |
| Formato de pesos | `safetensors` (8 bits) + programa NumPy |
| Entrada | Audio mono a 16 kHz, tramas de 128 ms, espectro de 800 lineas de 62,5 Hz a 6,3 kHz |
| Salida | Un score cada 128 ms a partir de 5 s; alarma a partir de +0,5 |
| Libreria | numpy |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

Cada trama de 128 ms se convierte en un espectro de 800 lineas entre 62,5 Hz y 6,3 kHz, que se compara con las lineas vecinas. Sobre esa representacion se aplican cinco convoluciones pequenas que buscan patrones en frecuencia sobre tres tramas a la vez, seguidas de dos convoluciones temporales; la agregacion de los ultimos 5 segundos produce una unica puntuacion. El modelo se distribuye en 8 bits y la inferencia se realiza en NumPy puro.

Los datos de entrenamiento incluyen `batear-io/drone-audio` (MIT), el dataset de monitoreo acustico terrestre de drones de Wang et al. (DJI Flip y fondo, CC BY 4.0), el dataset de senales acusticas de UAV de Miesikowska (CC BY 4.0), el ITU ARIS Lab Acoustic Drone Dataset (CC BY 4.0) y 1.582 clips de FSD50K (vehiculos, sirenas, voz, musica y maquinas). No se indican en la informacion disponible el numero de tokens, las tecnicas de RLHF/DPO ni detalles de la optimizacion.

## Capacidades

- Clasificacion acustica binaria: distingue audio con dron frente a audio sin dron.
- Salida temporal: una puntuacion cada 128 ms una vez transcurridos los primeros 5 s.
- Inferencia en CPU sin GPU ni framework de deep learning (solo NumPy).
- Ejecucion en dispositivos edge: ESP32-S3 (firmware v3.6.0) y Raspberry Pi.
- Uso programatico desde Python: `BatearMini()(samples)` devuelve `(score, alarm)`.
- Umbral configurable (+0,5 por defecto) para ajustar sensibilidad frente a falsas alarmas.
- Paridad con el firmware C: en 139 grabaciones los scores coinciden dentro de 0,001 y todas las alarmas coinciden.
- No se indica soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Vigilancia perimetral en sensores autonomos: colocar un ESP32-S3 con microfono y el detector para avisar de la aproximacion de drones a instalaciones; el coste de componentes ronda los 15 dolares.
- Monitorizacion distribuida de bajo coste: desplegar nodos en Raspberry Pi que ejecutan el modelo en NumPy y envian alarmas a un panel central.
- Prototipado rapido en escritorio: usar el script `batear_mini.py` sobre ficheros WAV para validar grabaciones antes de portar el detector al firmware.
- Investigacion acustica: emplear el modelo como linea base ligera frente a la que comparar nuevos detectores en datasets de UAV.
- Aplicaciones de defensa o seguridad con restricciones de privacidad: como el modelo solo emite un score y no almacena audio, encaja en escenarios donde no se quiere transmitir contenido de audio.
- Integracion en pipelines de datos: ejecutar la inferencia estilo batch sobre grandes colecciones de WAV (por ejemplo, para etiquetado previo o filtrado).
- Sensores en vehiculos o infraestructuras: aprovechar la ventana de 5 s para detectar drones en movimiento, siempre que se ajuste el umbral a la tasa de falsas alarmas aceptable.

## Benchmarks y rendimiento

La model card compara el modelo frente a otros tres detectores publicos. Porcentaje de piezas de 10 s con dron detectadas, con el umbral fijado para igualar la tasa de falsas alarmas en piezas sin dron:

| Falsas alarmas | Batear large | Batear mini | preszzz | samid | drone-audio-detector |
|---|---|---|---|---|---|
| 3 % | 77 % | 68 % | 50 % | 44 % | 36 % |
| 5 % | 82 % | 74 % | 55 % | 50 % | 44 % |
| 8 % | 86 % | 78 % | 59 % | 54 % | 49 % |

Por tipo de dron (media de las tres filas anteriores):

| Escenario | Batear large | Batear mini | preszzz | samid | drone-audio-detector |
|---|---|---|---|---|---|
| DJI Mavic 3 a 10 m | 85 % | 78 % | 54 % | 54 % | 60 % |
| DJI Mavic 3 a 20 m | 79 % | 71 % | 44 % | 36 % | 49 % |
| Dron FPV | 81 % | 69 % | 66 % | 59 % | 20 % |

Bateria de test: 681 grabaciones, 1.841 piezas; drones de UaVirBASE (Mavic 3 a 10 y 20 m) y del Acoustic UAV Field Recordings (FPV). Los modelos comparados se ejecutaron con varios ajustes de volumen y promediado, mostrando su mejor resultado. El firmware completo (con promediado de 2 s y logica de alarma) detecta el 67 % de las piezas con dron con un 2,2 % de falsas alarmas, con el filtro de silencio desactivado.

## Requisitos de hardware

- VRAM: no aplica; ejecucion en CPU (NumPy), sin GPU.
- Huella: 65.677 pesos en 8 bits; fichero de 69 KB y repositorio de 0,0 GB.
- Dispositivos objetivo: ESP32-S3 (firmware v3.6.0) y Raspberry Pi; tambien ordenador sin GPU.
- No cabe en GPU/CPU porque no necesita GPU; no se indican GPUs recomendadas.
- Opciones de despliegue: script NumPy incluido (`batear_mini.py`) y port al firmware C de batear-io.
- Latencia y throughput: no disponibles; la salida se actualiza cada 128 ms a partir de los 5 s de contexto.
- Dependencias: `numpy`, `soundfile`, `soxr`, `safetensors`, `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (media 3 umbrales, Mavic 3 10 m) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Batear mini | 65.677 | 5 s de audio | 78 % | MIT | Pesos publicos en HF |
| Batear large | no disponible | no disponible | 85 % | no disponible | Pesos no publicos (demo en HF Spaces) |
| preszzz/drone-audio-detection-05-17-trial-0 | no disponible | no disponible | 54 % | no disponible | Publico en HF |
| Rashidbm/samid-drone-detector | no disponible | no disponible | 54 % | no disponible | Publico en HF |
| AntoineNaccache/drone-audio-detector | no disponible | no disponible | 60 % | no disponible | Publico en HF |

## Limitaciones y advertencias

- Drones breves: solo una de cada dos piezas de 6 s y una de cada cinco de 3 s disparan la alarma.
- Drones silenciosos o modelos poco conocidos pueden pasar desapercibidos a cualquier distancia; con todos los DJI Flip fuera de entrenamiento, una red similar detecto el 24 % a 10 m.
- En grabaciones cortas propias de un FPV de 5 pulgadas, 7 de 11 dispararon la alarma; el detector anterior de Batear acerto al menos 10.
- Motores, trafico y ruidos cortos aun generan falsas alarmas.
- La deteccion con el microfono propio del dispositivo no se ha medido todavia.
- Las pruebas se hicieron con dos tipos de dron, pocos lugares y sin distancias mayores de 20 m; la model card advierte que los resultados no informan sobre el alcance.
- La eleccion de la version del modelo se hizo con esas mismas grabaciones, lo que favorece sus cifras.
- Los modelos comparados se entrenaron con otros datos y pueden rendir mejor en sus grabaciones de origen.
- Advertencia explicita del autor: no usarlo como unica fuente de aviso.
- Licencia MIT (permite uso comercial), pero al ser un modelo de un solo proposito no debe extrapolarse a otros tipos de deteccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batear-io/batear-mini
- Modelo grande (demo): https://huggingface.co/spaces/TINGENLI/batear-try
- Modelo grande en HF: https://huggingface.co/batear-io/batear-large
- Dataset propio: https://huggingface.co/datasets/batear-io/drone-audio
- Documentacion tecnica: https://docs.batear.io/how-it-works/
- Firmware: https://github.com/batear-io/batear
- Codigo de entrenamiento: https://github.com/batear-io/batear/tree/main/training
- Web del proyecto: https://www.batear.io
- Envio de grabaciones: https://www.batear.io/upload/
- Dataset UaVirBASE: https://zenodo.org/records/15391924
- Acoustic UAV Field Recordings: https://zenodo.org/records/21935566
- International Soundscape Database: https://zenodo.org/records/10672568
- GRN audio-visual traffic state: https://zenodo.org/records/10671679
- Dataset de 16 canales de Wang et al.: https://zenodo.org/records/23613504
- Dataset de Miesikowska: https://zenodo.org/records/15190811
- ITU ARIS Lab Acoustic Drone Dataset: https://zenodo.org/records/22682339
- FSD50K: https://zenodo.org/records/4060432
- Modelo comparado preszzz: https://huggingface.co/preszzz/drone-audio-detection-05-17-trial-0
- Modelo comparado samid: https://huggingface.co/Rashidbm/samid-drone-detector
- Modelo comparado drone-audio-detector: https://huggingface.co/AntoineNaccache/drone-audio-detector
