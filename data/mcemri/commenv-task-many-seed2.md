# mcemri/commenv-task-many-seed2

## Resumen

`mcemri/commenv-task-many-seed2` es un checkpoint de investigacion (no un producto) que consiste en Qwen3-4B ajustado mediante aprendizaje por refuerzo (GRPO) para operar como un equipo de tres agentes que se comunican a traves de un tablero compartido. El modelo resuelve una tarea multiagente construida sobre el benchmark QAMPARI: cada pregunta tiene entre 5 y 15 respuestas correctas, cada una en un pasaje de Wikipedia distinto, y se entrega un monton de 108 pasajes que los tres agentes se reparten (36 cada uno) y discuten durante hasta seis turnos con mensajes de 96 tokens como maximo.

Es la segunda semilla (seed 43) del experimento `mcemri/commenv-task-many`, con la misma tarea, datos, recompensa y configuracion. El entrenamiento duro 30 pasos de GRPO partiendo del modelo sin entrenar, con una pausa en el paso 20. La relevancia radica en que demuestra empiricamente que el entrenamiento conjunto de un equipo de agentes mejora el F1 de la lista de respuestas en 9,5 puntos (intervalo del 95 %: 8,1 a 11,0) frente al modelo base, y que el equipo supera a un agente individual que lee los pasajes por partes en seis llamadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B); no se detalla configuracion interna en la informacion disponible |
| Parametros totales | 4B (modelo base Qwen3-4B; no se especifica si el checkpoint tiene parametros adicionales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en entrenamiento, un mensaje del tablero tiene un maximo de 96 tokens; una llamada no puede contener los 108 pasajes completos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y se ajusta con aprendizaje por refuerzo usando GRPO durante 30 pasos (con un checkpoint intermedio en el paso 20, fechado el 2026-12-06, y continuacion hasta el paso 30 el 2026-12-16). La recompensa es el F1 de la lista de respuestas propia de cada agente. La tarea se construye a partir de QAMPARI (Amouyal et al. 2023): cada pregunta tiene entre 5 y 15 respuestas correctas, cada una en un pasaje distinto de Wikipedia, y se entrega un monton de 108 pasajes que incluye los pasajes con respuestas y los mejores resultados de una busqueda por palabras clave.

Tres copias del modelo reciben 36 pasajes cada una y se comunican a traves de un tablero compartido durante hasta seis turnos, con publicaciones de 96 tokens como maximo; cada agente debe entregar su propia lista de respuestas. La innovacion tecnica destacable es el protocolo de comunicacion multiagente con tablero compartido y la evaluacion del efecto del entrenamiento conjunto frente a agentes entrenados en solitario.

## Capacidades

- Generacion de texto y razonamiento sobre pasajes de Wikipedia para extraer listas de entidades.
- Comunicacion multiagente mediante un tablero compartido con turnos acotados (hasta seis turnos, mensajes de 96 tokens).
- Extraccion de respuestas multiples (5 a 15 respuestas correctas por pregunta) a partir de evidencia distribuida en varios pasajes.
- Cooperacion entre tres copias del mismo modelo con reparto de contexto (36 pasajes por agente).
- Capacidad de lectura por partes en seis llamadas con notas propias (evaluada, aunque no entrenada especificamente para ello).
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en sistemas multiagente: el checkpoint sirve como referencia reproducible para estudiar el efecto del entrenamiento conjunto (GRPO) en equipos de agentes que comparten informacion, con codigo y conversaciones puntuadas publicadas en el repositorio del autor.
- Extraccion de respuestas multiples con evidencia distribuida: dado un monton de pasajes donde cada respuesta aparece en un documento distinto, el modelo reparte la lectura entre tres agentes y consolida listas, util en tareas de recuperacion de entidades tipo QAMPARI.
- Evaluacion de protocolos de comunicacion: el tablero compartido con turnos y limite de 96 tokens permite comparar estrategias de coordinacion (quien habla, cuando, que comparte) frente a un agente unico que lee por partes.
- Estudio de colaboracion emergente: el modelo aprende a reutilizar respuestas nombradas por otros agentes (77 % de las respuestas ajenas incorporadas frente al 49 % del modelo sin entrenar), lo que permite analizar comportamientos de cooperacion en LLM.
- Linea base para ablaciones: al ser la segunda semilla de un mismo experimento, permite medir la varianza entre semillas del entrenamiento por refuerzo multiagente (la primera semilla gano 9,0 puntos frente a los 9,5 de esta).
- Analisis de coste computacional en sistemas multiagente: el equipo realiza unas 15 llamadas al modelo y lee y escribe unos 106.000 tokens por pregunta, frente a 6 llamadas y unos 35.000 tokens del agente que lee por partes, lo que sirve para estudiar el compromiso entre precision y coste.

## Benchmarks y rendimiento

Resultados sobre 800 preguntas reservadas (400 del split de desarrollo, 400 del split de test). Metrica: F1 de la lista de respuestas en escala de 0 a 100.

| Quien entrega la lista | Sin entrenar | Este modelo | Un agente entrenado en solitario a responder en una llamada |
|---|---|---|---|
| Un agente del equipo de tres | 30,9 | 40,4 | 35,1 |
| Un agente que lee el monton por partes (un tercio por llamada, con notas propias, 6 llamadas) | 37,7 | 38,0 | 40,9 |
| Un agente con la parte del monton que cabe en una llamada (unos 56 pasajes) | 28,2 | 33,0 | 39,5 |
| Un agente con los 108 pasajes completos (mas de lo que cabe en una llamada de entrenamiento) | 26,6 | 31,9 | 44,8 |

Datos adicionales del entrenamiento conjunto:

- El entrenamiento en equipo sube el F1 del equipo en 9,5 puntos (intervalo del 95 %: 8,1 a 11,0); la primera semilla gano 9,0.
- Los agentes encuentran el 46,0 % de las respuestas (29,0 % sin entrenar), con una proporcion similar de nombres correctos en sus listas (42,1 % frente a 43,8 % sin entrenar).
- En el tablero, el 56 % de las respuestas de una pregunta son nombradas por algun agente (46 % sin entrenar), y un agente incorpora a su lista el 77 % de las respuestas que otro agente nombro (49 % sin entrenar).
- Frente a un agente unico que lee por partes en 6 llamadas: +2,4 puntos (0,8 a 4,0) en esta semilla; media de las dos semillas: +1,7 (0,5 a 2,9); la primera semilla por si sola no supera claramente al agente unico.
- Frente a un agente entrenado en solitario a responder en una llamada (`mcemri/commenv-task-many-alone`): +0,9 (-0,8 a 2,6) en una llamada y -4,4 (-6,1 a -2,6) cuando a ese agente se le da el monton completo.
- Los intervalos se obtienen remuestreando las 800 preguntas 10.000 veces.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Qwen3-4B en precision completa (fp16/bf16) requiere del orden de 8-9 GB de VRAM, y en cuantizacion de 4 bits del orden de 2,5-3 GB; estos valores corresponden al modelo base, no a una medicion publicada del checkpoint.
- GPU recomendadas: no disponible. El checkpoint se distribuye en safetensors (tamano del repo: 33,0 GB, lo que sugiere pesos en precision alta junto con posibles ficheros adicionales del entrenamiento).
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano del modelo base (4B), es plausible en GPUs de consumo con cuantizacion, pero no hay datos publicados para este checkpoint.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles. Como dato de coste por pregunta en el experimento: el equipo realiza unas 15 llamadas al modelo y lee y escribe unos 106.000 tokens por pregunta; el agente que lee por partes hace 6 llamadas y unos 35.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea (F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcemri/commenv-task-many-seed2` (este) | 4B (base Qwen3-4B) | no disponible | 40,4 como agente del equipo de tres | apache-2.0 | Hugging Face |
| `mcemri/commenv-task-many` (primera semilla) | 4B (base Qwen3-4B) | no disponible | Ganancia de 9,0 puntos frente al modelo sin entrenar (frente a 9,5 de esta semilla) | apache-2.0 (segun la model card citada) | Hugging Face |
| `mcemri/commenv-task-many-alone` (agente entrenado en solitario) | 4B (base Qwen3-4B) | no disponible | 35,1 en una llamada; 44,8 con el monton completo | no disponible en la informacion proporcionada | Hugging Face |
| Qwen/Qwen3-4B (modelo base sin entrenar) | 4B | no disponible | 30,9 como agente del equipo; 26,6-37,7 segun variante de lectura | apache-2.0 (modelo base) | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigacion, no un producto: el propio autor lo declara explicitamente; no esta pensado para uso en produccion.
- Entrenamiento corto: solo 30 pasos de GRPO, con una pausa en el paso 20; el rendimiento puede ser inestable.
- El equipo no supera claramente a un agente entrenado en solitario cuando a este se le da el monton completo (-4,4 puntos, intervalo -6,1 a -2,6); la ventaja del equipo se limita a escenarios de contexto restringido.
- La primera semilla por si sola no supera claramente al agente unico que lee por partes; la ventaja del equipo es pequena (+1,7 puntos en la media de las dos semillas).
- No hay ningun agente entrenado para leer por partes en el momento de escribir la model card, lo que limita las comparativas.
- Coste elevado por pregunta: unas 15 llamadas y unos 106.000 tokens leidos/escritos en el equipo, frente a 6 llamadas y unos 35.000 tokens del agente que lee por partes.
- Idioma y contexto: no se documentan los idiomas soportados ni la longitud de contexto; en entrenamiento, cada mensaje del tablero esta limitado a 96 tokens y una llamada no puede contener los 108 pasajes completos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; la metrica principal es F1 sobre listas de entidades, con una proporcion de nombres correctos del 42,1 % en las listas de los agentes.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial segun los terminos de esa licencia; no obstante, el autor lo califica como checkpoint de investigacion.
- Tarea muy especifica (QAMPARI, respuestas multiples en pasajes de Wikipedia): la transferencia a otros dominios no esta evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/mcemri/commenv-task-many-seed2
- Primera semilla: https://huggingface.co/mcemri/commenv-task-many
- Agente entrenado en solitario: https://huggingface.co/mcemri/commenv-task-many-alone
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo, ficheros de resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
- Benchmark QAMPARI: https://github.com/samsam3232/qampari
