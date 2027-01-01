# batear-io/batear-large

## Resumen

Batear large es un conjunto de cinco redes neuronales para la deteccion de drones (UAV) a partir de audio acustico, desarrollado por batear-io. El modelo resuelve el problema de la deteccion temprana de drones por su firma sonora, una tarea relevante para seguridad perimetral, proteccion de infraestructuras criticas y defensa. La pagina de Hugging Face no publica los pesos: actua como repositorio de resultados de evaluacion y remite a una demo en el navegador y al modelo abierto Batear mini.

La arquitectura se construye sobre la red de audio preentrenada CED (Apache 2.0), segun indica la model card. El modelo esta etiquetado como `audio-classification` y trabaja con fragmentos de 10 segundos. Los resultados publicados muestran una tasa de deteccion del 81 % con un 3 % de falsas alarmas, del 86 % con un 5 % y del 90 % con un 8 %, superando a tres modelos publicos comparables en los mismos datos de prueba.

Es relevante ahora porque la deteccion acustica de drones es una alternativa de bajo coste frente a radar y vision, y este modelo publica una evaluacion comparativa reproducible con umbrales igualados por tasa de falsas alarmas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion de audio basada en CED (pretrained audio network) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: fragmentos de audio de 10 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta `en`; la tarea es acustica, no linguistica) |
| Licencia | other / weights-not-public (pesos no publicos) |
| Formato de pesos | no disponible (los pesos no son publicos) |

## Arquitectura y entrenamiento

Batear large es un grupo de cinco redes que escuchan drones, segun la model card. Se apoya en la red de audio preentrenada CED (Apache 2.0) y se entrena en gran medida con las grabaciones acreditadas en la pagina de Batear mini. La card no detalla el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO; esos datos no estan disponibles.

Un paso separado del sistema permite distinguir helicopteros de drones. El entrenamiento incluye grabaciones de un DJI Mavic 3 y de drones FPV de otro emplazamiento de la misma coleccion. La evaluacion se realizo sobre 681 grabaciones (1.841 fragmentos) de Mavic 3 a 10 y 20 m, un dron FPV, y sonidos de fondo de carretera, calles de Londres y carreteras de Malta.

## Capacidades

- Clasificacion de audio para deteccion de drones (UAV) en fragmentos de 10 segundos.
- Deteccion de dos tipos de dron: DJI Mavic 3 (a 10 y 20 m) y dron FPV.
- Distincion de helicopteros mediante un paso separado del sistema.
- Operacion sobre grabaciones de audio; la card indica que se ha probado con grabaciones, no en instalacion en vivo.
- Umbral configurable para ajustar la tasa de falsas alarmas.
- Demo interactiva en el navegador con grabaciones propias, sin cuenta.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Seguridad perimetral en instalaciones criticas: el modelo analiza fragmentos de 10 segundos de microfonos fijos para detectar la firma acustica de un dron y activar una alerta, ajustando el umbral al nivel de falsas alarmas tolerable.
- Proteccion de infraestructuras (aeropuertos, subestaciones, plantas industriales): integrado en un pipeline que procesa audio continuo por ventanas de 10 segundos y filtra falsos positivos de trafico y maquinaria.
- Investigacion acustica de UAV: uso como referencia de evaluacion frente a otros detectores publicos, dado que la card publica una comparativa con umbrales igualados.
- Sistemas de alerta temprana complementarios a radar o vision: el modelo actua como segunda senal acustica que corrobora detecciones de otros sensores.
- Monitorizacion de espacios urbanos: deteccion de drones sobre ruido de fondo de calle, con la advertencia de que el trafico y ciertas maquinas generan falsas alarmas.
- Evaluacion y prototipado mediante la demo en navegador: probar grabaciones propias antes de decidir una integracion, sin necesidad de descargar pesos.
- Distincion dron frente a helicoptero: el paso separado del sistema permite reducir alertas causadas por trafico aereo tripulado.

## Benchmarks y rendimiento

Porcentaje de fragmentos de 10 segundos con dron detectados, con el umbral de cada modelo ajustado para igualar la tasa de falsas alarmas en fragmentos sin dron:

| Falsas alarmas | Batear large | Batear mini | preszzz | samid | drone-audio-detector |
|---|---|---|---|---|---|
| 3 % | 81 % | 68 % | 50 % | 44 % | 36 % |
| 5 % | 86 % | 74 % | 55 % | 50 % | 44 % |
| 8 % | 90 % | 78 % | 59 % | 54 % | 49 % |

Por tipo de dron (media de las tres filas anteriores):

| | Batear large | Batear mini | preszzz | samid | drone-audio-detector |
|---|---|---|---|---|---|
| DJI Mavic 3 a 10 m | 88 % | 78 % | 54 % | 54 % | 60 % |
| DJI Mavic 3 a 20 m | 86 % | 71 % | 44 % | 36 % | 49 % |
| Dron FPV | 82 % | 69 % | 66 % | 59 % | 20 % |

Condiciones del test: 681 grabaciones, 1.841 fragmentos. Las redes Batear no se entrenaron con estas grabaciones, aunque sus datos de entrenamiento incluyen otras grabaciones de un Mavic 3 y drones FPV de otro emplazamiento de la misma coleccion. Los modelos publicos se ejecutaron con varios ajustes de sonoridad y promediado, mostrando el mejor resultado de cada uno. La seleccion entre versiones de las redes Batear se hizo con estas grabaciones, lo que favorece a Batear large.

## Requisitos de hardware

- VRAM estimada: no disponible (los pesos no son publicos y no se publican tamanos de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para Batear large. La card remite a Batear mini para ejecucion local, que segun el autor funciona en una placa de 15 dolares.
- Latencia y throughput: no disponible.
- Prueba sin instalacion: demo en navegador en el Space de TINGENLI.

## Comparativa con modelos similares

| Modelo | Licencia / disponibilidad | Deteccion a 3 % falsas alarmas | Deteccion a 5 % | Deteccion a 8 % | Notas |
|---|---|---|---|---|---|
| Batear large | Pesos no publicos | 81 % | 86 % | 90 % | Mejor resultado en la comparativa |
| Batear mini | Open source | 68 % | 74 % | 78 % | Ejecutable en placa de 15 dolares |
| preszzz | Publico en Hugging Face | 50 % | 55 % | 59 % | Mejor en FPV (66 %) |
| samid | Publico en Hugging Face | 44 % | 50 % | 54 % | — |
| drone-audio-detector | Publico en Hugging Face | 36 % | 44 % | 49 % | — |

## Limitaciones y advertencias

- Los pesos no son publicos: no se puede descargar ni desplegar Batear large localmente; solo se ofrece demo en navegador y contacto comercial.
- Drones silenciosos, lejanos o distintos de los de entrenamiento pueden pasar desapercibidos.
- El trafico y ciertas maquinas siguen provocando falsas alarmas.
- Solo se ha probado con grabaciones, no en una instalacion en vivo.
- La evaluacion cubre dos tipos de dron, pocos emplazamientos y ninguna distancia superior a 20 m; no dice nada sobre alcance.
- La seleccion de versiones de las redes Batear se hizo con los mismos datos de prueba, lo que favorece sus resultados.
- Los modelos comparados se construyeron para otras grabaciones y pueden rendir mejor en ellas.
- El autor advierte explicitamente de no confiar en el modelo como unica senal de alarma.
- La licencia es "other" con pesos no publicos; no se detallan condiciones de uso comercial.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/batear-io/batear-large
- Demo en el navegador: https://huggingface.co/spaces/TINGENLI/batear-try
- Batear mini (open source): https://huggingface.co/batear-io/batear-mini
- Red preentrenada CED: https://huggingface.co/mispeech/ced-base
- Modelo preszzz: https://huggingface.co/preszzz/drone-audio-detection-05-17-trial-0
- Modelo samid: https://huggingface.co/Rashidbm/samid-drone-detector
- Modelo drone-audio-detector: https://huggingface.co/AntoineNaccache/drone-audio-detector
- Dataset UaVirBASE: https://zenodo.org/records/15391924
- Dataset Acoustic UAV Field Recordings: https://zenodo.org/records/21935566
- Dataset International Soundscape Database: https://zenodo.org/records/10672568
- Dataset GRN audio-visual traffic state: https://zenodo.org/records/10671679
- Contacto: contact@batear.io
