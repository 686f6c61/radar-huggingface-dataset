# Moear/AzurLane-RVC-v2

## Resumen

AzurLane-RVC-v2 es una coleccion de 50 modelos de conversion de voz (voice conversion) basados en la arquitectura RVC v2, entrenados por el usuario Moear a partir de las voces en japones del juego Azur Lane. Cada personaje dispone de su propio conjunto de pesos (`.pth`), un indice de recuperacion de caracteristicas (`.index`) y un fichero JSON de metadatos, con un tamano aproximado de 88 MiB por personaje. El repositorio completo ocupa 4,6 GB.

El modelo resuelve el problema de la sintesis de voz personalizada con identidades de personaje: recibe audio de entrada (locucion en japones, chino o canto en seco) y transforma el timbre manteniendo el contenido linguistico y la prosodia original. Es relevante para proyectos de doblaje, fan dubbing, videojuegos y creacion de contenido, ya que permite reutilizar una voz concreta sin necesidad de grabar al actor original.

La pipeline declarada es `audio-to-audio` y el idioma etiquetado es japones (`ja`). No se dispone de informacion sobre la arquitectura interna mas alla de la designacion RVC v2, ni sobre la licencia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (voice conversion, audio-to-audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo de audio) |
| Tipos de cuantizacion | no disponible (pesos `.pth` en punto flotante) |
| Idiomas soportados | japones (`ja`) |
| Licencia | no disponible |
| Formato de pesos | `.pth` + `.index` + `.json` por personaje |
| Tamano del repositorio | 4,6 GB |
| Tamano por personaje | aproximadamente 88 MiB |
| Numero de personajes | 50 |
| Dataset de entrenamiento | Moear/AzurLane-Voice-20261118 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RVC v2 (Retrieval-based Voice Conversion), un sistema de conversion de voz que combina un codificador de contenido, un extractor de caracteristicas de hablante y un decodificador neuronal, junto con un indice de recuperacion (`.index`) que permite sustituir caracteristicas acusticas por las del hablante objetivo durante la inferencia. No se dispone de informacion detallada sobre las capas, dimensiones ni el tipo de red exacta empleada en esta version.

El entrenamiento se realizo sobre el dataset `Moear/AzurLane-Voice-20261118`, compuesto por las voces en japones extraidas del juego Azur Lane. La model card indica que antes del entrenamiento se verifico el doblaje, se elimino duplicado y se separo un conjunto de validacion. El numero de epocas varia por personaje, entre 120 y 300, en funcion de la duracion del audio disponible: desde 68 minutos y 25 segundos para el personaje con mas material (大凤) hasta alrededor de 19 minutos para los personajes con menos. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Conversion de voz (voice conversion) de audio a audio: transforma el timbre de una locucion manteniendo el texto y la prosodia.
- Soporte de entrada en japones, chino o canto en seco, segun la model card.
- 50 identidades de personaje independientes, cada una con sus pesos y su indice de recuperacion.
- Integracion con la herramienta Neiroha-RVC: el fichero JSON asociado muestra el nombre del personaje y asigna el indice al hablante 0.
- Flujo de trabajo con TTS: si solo se dispone de texto, se genera primero un audio con un sistema TTS y despues se aplica la conversion RVC.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Doblaje de fan projects: convertir las lineas de un doblaje amateur al timbre de un personaje concreto del juego, manteniendo la interpretacion original del actor de doblaje aficionado.
- Creacion de contenido en video: generar narraciones o dialogos con la voz de un personaje para videos de YouTube, TikTok o directos, a partir de un TTS previo y una pasada de RVC.
- Mods y parches de audio para juegos: sustituir locuciones originales por nuevas lineas con la voz del personaje, por ejemplo en mods de la comunidad.
- Prototipado de personajes para desarrollo de juegos indie: evaluar como suena un personaje con una voz concreta antes de contratar a un actor real.
- Produccion musical y covers: convertir voces cantadas en seco al timbre de un personaje para covers o remixes, siempre que la entrada sea audio limpio.
- Investigacion en conversion de voz: usar los 50 modelos como banco de pruebas para comparar tecnicas de RVC, calidad de conversion o metodos de recuperacion de caracteristicas.
- Accesibilidad y personalizacion: ofrecer una voz consistente y reconocible en asistentes o audiolibros generados con TTS y postprocesados con RVC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos (aproximadamente 88 MiB por personaje) y la naturaleza de RVC v2, la inferencia es viable en GPU consumer.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el perfil de RVC v2, cabria esperar funcionamiento en GPU consumer de gama media (por ejemplo, RTX 3060 o superiores), pero no se confirma en la model card.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido de cada conjunto de pesos, aunque no se especifica.
- Opciones de despliegue: la model card menciona Neiroha-RVC como herramienta de inferencia; no se citan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AzurLane-RVC-v2 | RVC v2 (voice conversion) | no disponible | no aplica | no disponible | Hugging Face (Moear) |
| RVC v2 base (comunidad) | RVC v2 | no disponible | no aplica | no disponible | Repositorios comunitarios |
| So-VITS-SVC | SVC (singing voice conversion) | no disponible | no aplica | no disponible | Repositorios comunitarios |
| OpenVoice | Voice cloning / TTS | no disponible | no aplica | no disponible | Repositorios comunitarios |

La comparativa se limita a categorias conocidas de conversion y clonado de voz; no se dispone de datos verificados de parametros, contexto ni licencia para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de utilizarlo en produccion.
- Las voces provienen de un videojuego comercial (Azur Lane) y de actores de doblaje reales; el uso de las identidades puede tener implicaciones de derechos de imagen y de voz.
- El modelo esta orientado a japones; el soporte de otros idiomas de entrada (chino) se menciona en la model card, pero no se detalla su calidad.
- La calidad de la conversion depende de la duracion y limpieza del audio de entrenamiento: los personajes con menos material (alrededor de 19-20 minutos) pueden presentar peor fidelidad que los que superan los 60 minutos.
- No se han publicado benchmarks objetivos (MOS, similitud de hablante, inteligibilidad), por lo que la evaluacion de calidad es subjetiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion de la comunidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a un modelo de conversion) ni restricciones tecnicas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Moear/AzurLane-RVC-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Moear/AzurLane-Voice-20261118
- Directorio de personajes (ejemplo): https://huggingface.co/Moear/AzurLane-RVC-v2/tree/main/%E5%A4%A7%E5%87%A4
