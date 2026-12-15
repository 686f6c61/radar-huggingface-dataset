# Machinemaker1/systemone-assist-laya

## Resumen

systemone-assist-laya es un checkpoint afinado del modelo Laya (encoder ModernBERT-large, ~421 millones de parametros) desarrollado por el usuario Machinemaker1 para la integracion System One Assist de Home Assistant. No es un modelo generativo: actua como **modelo de decision**, es decir, recibe una peticion hablada y una lista de opciones y puntua cada opcion para elegir la mas adecuada.

La integracion le plantea una cadena de preguntas de opcion multiple (categoria de dispositivo, area, dispositivo, accion y ajustes) y ejecuta las acciones seleccionadas. Un LLM separado se encarga unicamente de redactar la respuesta al usuario. El modelo esta pensado para ejecutarse en CPU con una latencia aproximada de 0,2-0,4 s por pregunta, lo que lo hace adecuado para despliegues domesticos sin GPU.

Su relevancia radica en separar la toma de decisiones determinista (clasificacion sobre opciones cerradas, verificable y barata) de la generacion de lenguaje natural, un patron util para automatizacion del hogar donde la fiabilidad y la previsibilidad importan mas que la fluidez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer), adaptado como modelo de decision multi-cabeza via Laya |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | `max_len` 768 y `head_max_len` 384 (segun `rl_agent_config.json`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~804 MB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint en ingles de Laya, que envuelve un encoder ModernBERT-large con cabezas de decision para responder preguntas de opcion multiple sobre un conjunto de opciones dado. La configuracion del agente Laya (`rl_agent_config.json`) define tamanos de cabeza, longitudes maximas (`max_len` 768, `head_max_len` 384) y una temperatura de calibracion. El repo incluye ademas `tokenizer/` y `encoder/` con las configuraciones correspondientes.

El afinado se realizo sobre aproximadamente 21.000 casos sinteticos y publicos: hogares y peticiones sinteticas generadas para el proyecto (algunas construidas a partir de listas de dispositivos de configuraciones publicas de Home Assistant con licencias permisivas MIT, Apache-2.0, BSD, ISC, Unlicense y CC0), el dataset "Home-Assistant-Requests" de home-llm (MIT), MASSIVE 1.1 (CC-BY-4.0) para peticiones fuera de alcance, y formulaciones expandidas a partir de la gramatica de intents de Home Assistant (CC-BY-4.0). No se utilizo historial privado de Assist.

## Capacidades

- Clasificacion de peticiones habladas sobre un conjunto cerrado de opciones (categoria de dispositivo, area, dispositivo, accion y ajustes).
- Puntuacion calibrada de cada opcion para permitir umbrales de confianza y reintentos.
- Deteccion implicita de peticiones fuera de alcance (entrenado con MASSIVE 1.1).
- Integracion con la cadena de preguntas de System One Assist y ejecucion de acciones en Home Assistant.
- No genera texto: solo selecciona entre opciones mostradas.
- No soporta tool calling generico, agentes multi-paso autonomos, vision ni audio.
- Soporte multilingue: no, solo ingles.

## Casos de uso

- Control por voz de dispositivos del hogar: la integracion envia la transcripcion y una lista de opciones y el modelo elige la accion correcta en 0,2-0,4 s por pregunta en CPU, sin necesidad de GPU en el servidor domestico.
- Automatizacion de rutinas multi-paso: la cadena de preguntas (categoria, area, dispositivo, accion, ajustes) permite resolver peticiones compuestas como encender luces de una habitacion concreta con un ajuste determinado.
- Despliegue en Raspberry Pi o mini-PC: al ser un encoder de 421M ejecutable en CPU, encaja en entornos con recursos limitados donde no es viable un LLM generativo local.
- Filtrado de peticiones fuera de alcance: gracias al entrenamiento con MASSIVE 1.1, el modelo puede rechazar peticiones que no corresponden a acciones del hogar antes de invocar al LLM de respuesta.
- Separacion decision/respuesta en arquitecturas hibridas: usar este modelo como capa determinista de seleccion y un LLM pequeno solo para redactar la confirmacion, reduciendo coste y latencia.
- Evaluacion y depuracion de integraciones de Home Assistant: el modelo sirve como referencia para medir aciertos por paso (87,6% en peticiones retenidas) y detectar preguntas mal formuladas en el catalogo.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con el pipeline de la integracion en CPU:

| Test | Resultado |
|---|---|
| Preguntas retenidas (500 filas, teacher-forced): conjunto de opciones seleccionado exacto | 96,0% |
| Peticiones retenidas respondidas correctamente en todos los pasos | 87,6% |
| Extremo a extremo, peticiones publicas (600 casos, splits de test de home-llm y MASSIVE) | 585 / 600 |
| Extremo a extremo, 11 hogares reales no vistos (400 casos, peticiones escritas por LLM) | 353 / 400 |

El propio autor advierte que el benchmark publico probablemente comparte formulaciones con el split de entrenamiento y por tanto sobreestima el rendimiento; el benchmark de hogares reales es el mas exigente. La mayoria de fallos corresponden a peticiones que nombran un dispositivo con un nombre inusual que la pregunta de categoria no puede ver. La variacion entre ejecuciones es de aproximadamente 7 casos por cada 400.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no aplica; no se documenta requisito de GPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~1 GB de memoria libre si se ejecuta en GPU, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: servidor `laya-serve` de la libreria `laya` (version 0.6.0 con extra `serve`), configurado con la variable `LAYA_EXTRA_MODELS` apuntando al repositorio y `LAYA_MODELS=ha-assist`.
- Latencia y throughput estimados: aproximadamente 0,2-0,4 s por pregunta en CPU segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| systemone-assist-laya | 421M | 768 (`max_len`) | Modelo de decision sobre opciones cerradas para Home Assistant | Apache-2.0 | Hugging Face |
| NandhaKishorM/laya (base) | ~421M | No disponible | Encoder ModernBERT con cabezas de decision genericas | No disponible | Hugging Face |
| home-llm | No disponible | No disponible | LLM generativo para Home Assistant con tool calling | MIT (dataset y proyecto) | Hugging Face / GitHub |
| ModernBERT-large | ~395M | 8192 | Encoder de proposito general para clasificacion y retrieval | Apache-2.0 | Hugging Face |

La diferencia clave frente a home-llm es el enfoque: home-llm genera texto y llamadas a herramientas, mientras que systemone-assist-laya solo clasifica entre opciones mostradas, lo que reduce el riesgo de alucinacion a costa de no poder formular respuestas ni acciones fuera del catalogo.

## Limitaciones y advertencias

- Solo funciona en ingles.
- No genera texto: elige entre opciones que se le muestran; no puede inventar acciones ni dispositivos fuera del catalogo.
- La formulacion de las preguntas forma parte del modelo: solo funciona con el `catalog.py` de la integracion, y cambiar el texto de una pregunta exige reentrenar.
- Puede seleccionar el dispositivo equivocado ante peticiones vagas; la integracion lo mitiga con opciones de "ninguno de estos", "no estoy seguro" y reintentos, y el LLM pregunta que dispositivo cuando ninguna opcion encaja.
- El benchmark publico probablemente comparte formulaciones con el entrenamiento, por lo que su cifra (585/600) debe interpretarse con cautela.
- Variabilidad de aproximadamente 7 casos por cada 400 entre ejecuciones.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; revisar obligaciones de la licencia base de Laya y de los datasets empleados (MIT, CC-BY-4.0) si se redistribuye.
- Repositorio con 2 descargas y 0 likes en el momento de la consulta: proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Machinemaker1/systemone-assist-laya
- Modelo base Laya (Hugging Face): https://huggingface.co/NandhaKishorM/laya
- Repositorio Laya: https://github.com/NandhaKishorM/laya
- Integracion System One Assist: https://github.com/taylor-giles/SystemOne-Assist
- Dataset home-llm "Home-Assistant-Requests": https://github.com/acon96/home-llm
- Dataset MASSIVE 1.1: https://github.com/alexa/massive
- Gramatica de intents de Home Assistant: https://github.com/home-assistant/intents
