# batear-io/batear-mini

## Resumen

Batear mini es un clasificador de audio acústico de detección de drones (UAV) desarrollado por batear-io, diseñado para ejecutarse en hardware de muy bajos recursos como un ESP32-S3 en el firmware Batear v3.6.1. Con 65.677 parámetros de pesos, el modelo procesa audio mono a 16 kHz y produce una puntuación de alarma cada 128 ms a partir de los 5 segundos de audio, sin necesidad de GPU ni de framework de deep learning: la inferencia se realiza con un pequeño programa en NumPy.

El modelo se distribuye como un archivo `safetensors` de 8 bits de 69 KB, lo que permite su despliegue en un ordenador, una Raspberry Pi o directamente en el firmware de un dispositivo empotrado con un coste de componentes de aproximadamente 15 dólares. Es relevante porque demuestra que la detección acústica de drones puede llevarse a TinyML con muy pocos parámetros, ofreciendo una alternativa de bajo coste a detectores basados en visión o radar.

La arquitectura es una red convolucional pequeña que opera sobre espectrogramas de 800 líneas (62,5 Hz a 6,3 kHz) derivados de tramas de 128 ms, con cinco convoluciones para patrones en frecuencia, dos más sobre el tiempo y un pooling final sobre los últimos 5 segundos que produce una única puntuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional sobre espectrograma (5 conv en frecuencia + 2 conv en tiempo + pooling final) |
| Parametros totales | 65.677 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de inferencia de 5 s (puntuación cada 128 ms a partir de 5 s) |
| Tipos de cuantizacion | 8 bits (archivo safetensors de 69 KB) |
| Idiomas soportados | en (etiqueta de idioma; la tarea es clasificación de audio, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (8 bits), con programa de inferencia en NumPy |

## Arquitectura y entrenamiento

Cada trama de 128 ms se transforma en un espectro de 800 líneas entre 62,5 Hz y 6,3 kHz, normalizado frente a las líneas vecinas. Sobre esa representación, cinco convoluciones pequeñas buscan patrones a lo largo de la frecuencia en tres tramas consecutivas, dos convoluciones adicionales los siguen en el tiempo y los últimos 5 segundos se agregan en una única puntuación. La salida es un valor por cada 128 ms a partir de los 5 s de audio; el umbral de alarma por defecto es +0,5. En 139 grabaciones, las puntuaciones coinciden con el código C del firmware con una diferencia inferior a 0,001 y todas las alarmas son idénticas.

Los datos de entrenamiento incluyen el conjunto `batear-io/drone-audio` (MIT) y varios conjuntos acústicos de drones publicados en Zenodo (Wang et al. con DJI Flip, Mięsikowska, ITU ARIS Lab), además de 1.582 clips de FSD50K (solo CC0 o CC BY) para vehículos, sirenas, voz, música y maquinaria. No se especifica el número total de tokens ni de horas de audio, ni si hubo RLHF o DPO (no aplica a un clasificador). La model card indica que las redes Batear no se entrenaron con las grabaciones de test, aunque sí con otras grabaciones de un Mavic 3 y de drones FPV de otro sitio de la misma colección.

## Capacidades

- Clasificación de audio binaria: detección de presencia de dron (UAV) frente a fondo acústico.
- Procesamiento de audio mono a 16 kHz con tramas de 128 ms y ventana efectiva de 5 s.
- Salida continua: una puntuación por cada 128 ms a partir de los 5 s, con umbral configurable (por defecto +0,5).
- Ejecución en CPU sin GPU ni framework de deep learning, mediante NumPy.
- Compatible con despliegue en ESP32-S3 (firmware Batear v3.6.1), Raspberry Pi y ordenador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador acústico.
- Capacidades multilingües: no aplica (el modelo no procesa texto).

## Casos de uso

- Vigilancia perimetral de bajo coste en instalaciones críticas: el modelo puede ejecutarse en un ESP32-S3 con micrófono y batería para emitir una alarma cuando detecta el espectro característico de un dron, con un coste de hardware de unos 15 dólares y sin necesidad de GPU.
- Detección de drones en entornos rurales o agrícolas: al funcionar en Raspberry Pi o en un nodo empotrado, permite desplegar una red de sensores acústicos distribuidos que monitoricen cultivos o zonas forestales frente a vuelos no autorizados.
- Prototipado rápido de sistemas anti-dron: el programa de inferencia en NumPy permite integrar el detector en un pipeline Python existente (por ejemplo, con `soundfile` y `soxr`) para validar umbrales y lógica de alarma antes de pasar al firmware.
- Investigación en TinyML y audio: con 65.677 parámetros y 69 KB en 8 bits, sirve como referencia reproducible para estudiar el compromiso entre tamaño, latencia (puntuación cada 128 ms) y tasa de detección en clasificación acústica.
- Monitorización de ruido en infraestructuras: combinado con los datos de FSD50K usados en entrenamiento, el modelo puede formar parte de un sistema que distinga drones de tráfico, sirenas o maquinaria en grabaciones de campo.
- Integración en firmware de dispositivos empotrados: al estar validado frente al código C del firmware Batear v3.6.1 (coincidencia de puntuaciones dentro de 0,001), es adecuado para equipos que necesiten una alarma local sin conexión a la nube.
- Educación y demostraciones: su tamaño reducido y la ausencia de dependencias pesadas permiten usarlo en talleres de audio y machine learning en dispositivos de recursos limitados.

## Benchmarks y rendimiento

Porcentaje de fragmentos de 10 s con dron detectados, con el umbral ajustado para igualar la tasa de falsas alarmas en fragmentos sin dron:

| Falsas alarmas | Batear large | Batear mini | preszzz | samid | drone-audio-detector |
|---|---|---|---|---|---|
| 3 % | 81 % | 68 % | 50 % | 44 % | 36 % |
| 5 % | 86 % | 74 % | 55 % | 50 % | 44 % |
| 8 % | 90 % | 78 % | 59 % | 54 % | 49 % |

Por tipo de dron (media de las tres filas anteriores):

| Escenario | Batear large | Batear mini | preszzz | samid | drone-audio-detector |
|---|---|---|---|---|---|
| DJI Mavic 3 a 10 m | 88 % | 78 % | 54 % | 54 % | 60 % |
| DJI Mavic 3 a 20 m | 86 % | 71 % | 44 % | 36 % | 49 % |
| Dron FPV | 82 % | 69 % | 66 % | 59 % | 20 % |

El conjunto de test comprende 681 grabaciones y 1.841 fragmentos: DJI Mavic 3 a 10 y 20 m (UaVirBASE), un dron FPV en un emplazamiento (Acoustic UAV Field Recordings) y sonidos de fondo de carretera, calles de Londres (International Soundscape Database) y carreteras de Malta (GRN audio-visual traffic state). El firmware completo, con su promedio de 2 segundos y su lógica de alarma, detecta el 67 % de los fragmentos con dron con un 2,2 % de falsas alarmas en las mismas grabaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU con NumPy y pesa 69 KB en 8 bits.
- GPU recomendadas: no requiere GPU. Funciona en CPU de ordenador, Raspberry Pi y ESP32-S3.
- Cabe en GPU consumer: sí, aunque es innecesario; el cuello de botella es la CPU y el micrófono.
- Opciones de despliegue: programa Python con NumPy (`batear_mini.py`), firmware Batear v3.6.1 en ESP32-S3, Raspberry Pi, o integración en pipelines Python con `soundfile`, `soxr`, `safetensors` y `huggingface_hub`.
- Latencia y throughput: una puntuación cada 128 ms a partir de los 5 s de audio; no se publican cifras de throughput ni de latencia por inferencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento (5 % FA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Batear mini | 65.677 | 5 s (salida cada 128 ms) | 74 % | MIT | Pesos públicos en Hugging Face |
| Batear large | no disponible | no disponible | 86 % | no disponible | Pesos no públicos; demo en navegador |
| preszzz/drone-audio-detection-05-17-trial-0 | no disponible | no disponible | 55 % | no disponible | Público en Hugging Face |
| Rashidbm/samid-drone-detector | no disponible | no disponible | 50 % | no disponible | Público en Hugging Face |
| AntoineNaccache/drone-audio-detector | no disponible | no disponible | 44 % | no disponible | Público en Hugging Face |

Los tres modelos públicos comparados se ejecutaron con varias configuraciones de loudness y promediado, mostrando el mejor resultado de cada uno. La model card advierte que fueron creados para otras grabaciones y pueden rendir mejor en sus propios datos.

## Limitaciones y advertencias

- Drones oídos brevemente se detectan mal: aproximadamente la mitad de los fragmentos de 6 s y una quinta parte de los de 3 s activan la alarma.
- Drones silenciosos o de modelos poco familiares pueden pasar desapercibidos a cualquier distancia; con todas las grabaciones de DJI Flip excluidas del entrenamiento, una red similar detectó el 24 % de los fragmentos a 10 m.
- En grabaciones propias cortas de un dron FPV de 5 pulgadas, 7 de 11 activaron la alarma, frente a al menos 10 del detector Batear anterior.
- Algunos motores, tráfico y ruidos cortos siguen provocando falsas alarmas.
- La detección de un dron real a través del micrófono del propio dispositivo no se ha medido todavía.
- Los tests usan grabaciones, no audio en tiempo real; dos tipos de dron, pocos emplazamientos y ninguna distancia más allá de 20 m, por lo que no dice nada sobre alcance.
- La selección de versiones de la red se hizo con estas mismas grabaciones, lo que favorece a Batear en la comparativa.
- La model card advierte explícitamente: no confiar en el modelo como única señal de alarma.
- Licencia MIT: permite uso comercial, pero no hay garantía ni soporte asociados.
- El modelo está etiquetado con idioma `en`, aunque al ser un clasificador de audio la noción de idioma no aplica a su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batear-io/batear-mini
- Modelo Batear large: https://huggingface.co/batear-io/batear-large
- Demo en navegador de Batear large: https://huggingface.co/spaces/TINGENLI/batear-try
- Documentación técnica: https://docs.batear.io/how-it-works/
- Firmware y código de entrenamiento: https://github.com/batear-io/batear
- Código de entrenamiento: https://github.com/batear-io/batear/tree/main/training
- Sitio del proyecto: https://www.batear.io
- Subida de grabaciones: https://www.batear.io/upload/
- Dataset batear-io/drone-audio: https://huggingface.co/datasets/batear-io/drone-audio
- UaVirBASE (Zenodo): https://zenodo.org/records/15391924
- Acoustic UAV Field Recordings (Zenodo): https://zenodo.org/records/21935566
- International Soundscape Database (Zenodo): https://zenodo.org/records/10672568
- GRN audio-visual traffic state (Zenodo): https://zenodo.org/records/10671679
- 16-Channel Acoustic Dataset (Zenodo): https://zenodo.org/records/23613504
- Dataset de señales acústicas de UAV y voz (Zenodo): https://zenodo.org/records/15190811
- ITU ARIS Lab Acoustic Drone Dataset (Zenodo): https://zenodo.org/records/22682339
- FSD50K (Zenodo): https://zenodo.org/records/4060432
- Modelo preszzz: https://huggingface.co/preszzz/drone-audio-detection-05-17-trial-0
- Modelo samid: https://huggingface.co/Rashidbm/samid-drone-detector
- Modelo drone-audio-detector: https://huggingface.co/AntoineNaccache/drone-audio-detector
