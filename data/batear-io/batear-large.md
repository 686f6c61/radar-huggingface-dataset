# batear-io/batear-large

## Resumen
Batear large es un sistema de deteccion de drones por sonido desarrollado por batear-io, compuesto por cinco redes neuronales que clasifican fragmentos de audio de 10 segundos como presencia o ausencia de dron. La tarea concreta es la clasificacion acustica de UAV (drones) en entorno real, distinguiendo el sonido caracteristico de un dron del ruido de fondo de trafico, calles y maquinaria. El modelo esta pensado para ejecutarse en un ordenador, con un paso separado que permite diferenciar helicopteros.

Se trata de una preview temprana: los pesos no son publicos y la pagina de Hugging Face solo publica los resultados de test. El modelo esta orientado al idioma ingles (en) y su pipeline es `audio-classification`. Su relevancia actual radica en que supera a los detectores acusticos publicos comparados en el mismo protocolo de evaluacion (77 % de deteccion con 3 % de falsas alarmas frente a 50 % del mejor publico), aunque con las cautelas propias de un test acotado a dos tipos de dron y distancias de hasta 20 m.

La arquitectura concreta (transformer, CNN, etc.) no se detalla en la informacion disponible; la model card solo indica que se apoya en la red de audio preentrenada CED (Apache 2.0). El tamano de parametros y la longitud de contexto no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se apoya en la red de audio preentrenada CED, Apache 2.0) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (clasifica fragmentos de audio de 10 segundos) |
| Tipos de cuantizacion | No disponible (los pesos no son publicos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Other, `weights-not-public` (pesos no publicos; enlace a la propia pagina) |
| Formato de pesos | No disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna mas alla de indicar que Batear large es un conjunto de cinco redes que escuchan drones y que se construye sobre la red de audio preentrenada CED (Apache 2.0). No se detalla si son transformers, CNN o un hibrido, ni el numero de parametros. La clasificacion se realiza sobre piezas de audio de 10 segundos, y existe un paso adicional separado que permite distinguir helicopteros de drones.

Sobre los datos de entrenamiento, la model card indica que el modelo se entrena en gran parte con las grabaciones acreditadas en la pagina de Batear mini. Se especifica que los datos de entrenamiento incluyen otras grabaciones de un DJI Mavic 3 y de drones FPV de otro emplazamiento de la misma coleccion acustica, pero no se indica el numero de horas, la composicion exacta del dataset ni si se empleo RLHF/DPO o algun tipo de ajuste por refuerzo. La evaluacion se hizo sobre 681 grabaciones (1.841 piezas) que no estaban en el entrenamiento.

## Capacidades
- Clasificacion acustica binaria de presencia/ausencia de dron en fragmentos de audio de 10 segundos.
- Deteccion de drones tipos DJI Mavic 3 (a 10 m y 20 m) y dron FPV.
- Paso separado para diferenciar helicopteros de drones.
- Funcionamiento en un ordenador (inferencia local), sin requerir hardware especializado indicado.
- Capacidad de fijar el umbral de decision para intercambiar deteccion por falsas alarmas (los resultados se presentan a 3 %, 5 % y 8 % de falsas alarmas).
- Idioma: ingles (en).
- No se indican capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; el modelo es exclusivamente de clasificacion de audio.

## Casos de uso
- Seguridad perimetral de instalaciones criticas: el modelo analiza audio de microfonos fijos y marca piezas de 10 segundos con posible dron, permitiendo activar una alerta o enviar un operador a inspeccionar; es adecuado porque alcanza un 77 % de deteccion con solo un 3 % de falsas alarmas en el protocolo evaluado.
- Proteccion de infraestructuras (aeropuertos, subestaciones, plantas): deteccion temprana de intrusion de UAV mediante audio ambiente, combinada con otras fuentes (radar, camaras) dado que el autor advierte de no usarlo como unica alarma.
- Investigacion acustica de UAV: como referencia de baseline para estudiar la huella sonora de drones y comparar metodos de clasificacion, ya que la model card publica el protocolo de evaluacion y los resultados por tipo de dron.
- Monitorizacion de privacidad en espacios publicos: registrar episodios de sobrevuelo de drones en calles o zonas residenciales para estudios de ruido y privacidad, aprovechando que la evaluacion incluye grabaciones de calles de Londres y carreteras de Malta como ruido de fondo.
- Sistemas de vigilancia en zonas rurales o fronterizas: analisis de grabaciones de campo para detectar vuelos no autorizados, con la cautela de que el alcance maximo probado es de 20 m.
- Filtrado de archivos de audio para triaje manual: procesar lotes de grabaciones y priorizar los fragmentos con mayor probabilidad de dron para revision humana, reduciendo el volumen de escucha manual.
- Diferenciacion dron/helicoptero en entornos urbanos: el paso separado permite descartar falsos positivos de helicopteros antes de escalar una alerta.

## Benchmarks y rendimiento
Resultados de deteccion (% de piezas de 10 segundos con dron detectadas) con el umbral ajustado para igualar la tasa de falsas alarmas:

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

Protocolo: 681 grabaciones, 1.841 piezas. Drones: DJI Mavic 3 a 10 y 20 m (UaVirBASE) y un dron FPV en un emplazamiento (Acoustic UAV Field Recordings). Otros sonidos: fondo de esos emplazamientos, una carretera de la misma coleccion, calles de Londres (International Soundscape Database) y carreteras de Malta (GRN audio-visual traffic state). Las redes Batear no se entrenaron con ninguna de esas grabaciones, aunque su entrenamiento si incluye otras grabaciones de un Mavic 3 y de drones FPV de otro emplazamiento de la misma coleccion.

Cautelas declaradas por el autor: la eleccion entre versiones de las redes se hizo con estas mismas grabaciones, lo que favorece a Batear; solo hay dos tipos de dron, pocos emplazamientos y ninguna distancia superior a 20 m; los modelos publicos comparados se entrenaron para otros conjuntos y pueden funcionar mejor en ellos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (los pesos no son publicos; no se especifica el tamano del modelo).
- GPU recomendadas: no disponible; la model card solo indica que "se ejecuta en un ordenador".
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no disponible; no se publican pesos ni formatos (GGUF, safetensors, etc.), por lo que no hay despliegue con vLLM, llama.cpp, Ollama ni TGI. Existe una demo en navegador (Hugging Face Spaces) para probar el modelo con grabaciones propias.
- Latencia y throughput: no disponible.
- Alternativa descargable: Batear mini, que segun la model card es open source y se ejecuta en una placa de 15 dolares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion a 3 % FA | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Batear large | No disponible | Fragmentos de 10 s | 77 % | Other (`weights-not-public`) | No publicos (solo demo) |
| Batear mini | No disponible | Fragmentos de 10 s | 68 % | No disponible en la informacion | Open source, descargable |
| preszzz/drone-audio-detection-05-17-trial-0 | No disponible | No disponible | 50 % | No disponible | Publicos |
| Rashidbm/samid-drone-detector | No disponible | No disponible | 44 % | No disponible | Publicos |
| AntoineNaccache/drone-audio-detector | No disponible | No disponible | 36 % | No disponible | Publicos |

Todos los modelos comparados se evaluaron en el mismo protocolo descrito en la seccion de benchmarks. Los tres modelos publicos se ejecutaron con varias configuraciones de sonoridad y promediado, mostrando el mejor resultado de cada uno.

## Limitaciones y advertencias
- Los drones silenciosos, lejanos o distintos a los del entrenamiento pueden no detectarse.
- Algunos ruidos de trafico y maquinaria siguen provocando falsas alarmas.
- Solo se ha probado con grabaciones, no en una instalacion en directo.
- El autor advierte explicitamente: no confiar en el modelo como unica alarma.
- Cobertura de evaluacion muy acotada: dos tipos de dron (Mavic 3 y FPV), pocos emplazamientos y ninguna distancia superior a 20 m; los resultados no dicen nada sobre alcance.
- Sesgo metodologico reconocido: la seleccion entre versiones de las redes se hizo con las mismas grabaciones de test, lo que favorece a Batear large.
- Los modelos publicos comparados se entrenaron para otros conjuntos y podrian rendir mejor en ellos.
- Licencia `other` con `weights-not-public`: no hay acceso a los pesos, por lo que no se puede verificar el modelo ni usarlo en produccion propia; el uso comercial, la redistribucion y los derechos de explotacion no estan detallados en la informacion disponible.
- Idioma declarado: solo ingles (en).
- Es una preview temprana; el comportamiento en produccion no esta validado.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos segun los margenes indicados (14-23 % de piezas con dron no detectadas a 3-8 % de falsas alarmas).

## Enlaces
- Hugging Face (pagina del modelo): https://huggingface.co/batear-io/batear-large
- Licencia: https://huggingface.co/batear-io/batear-large
- Demo en navegador: https://huggingface.co/spaces/TINGENLI/batear-try
- Batear mini (modelo open source): https://huggingface.co/batear-io/batear-mini
- Datos de entrenamiento de Batear mini: https://huggingface.co/batear-io/batear-mini#training-data
- Red preentrenada CED: https://huggingface.co/mispeech/ced-base
- Modelo comparado preszzz: https://huggingface.co/preszzz/drone-audio-detection-05-17-trial-0
- Modelo comparado samid: https://huggingface.co/Rashidbm/samid-drone-detector
- Modelo comparado drone-audio-detector: https://huggingface.co/AntoineNaccache/drone-audio-detector
- Dataset UaVirBASE: https://zenodo.org/records/15391924
- Dataset Acoustic UAV Field Recordings: https://zenodo.org/records/21935566
- Dataset International Soundscape Database: https://zenodo.org/records/10672568
- Dataset GRN audio-visual traffic state: https://zenodo.org/records/10671679
- Contacto: mailto:contact@batear.io
