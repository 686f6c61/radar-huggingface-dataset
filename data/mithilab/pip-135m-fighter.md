# mithilab/pip-135m-fighter

## Resumen

Pip 135M Fighter es un ajuste fino de SmolLM2-135M, desarrollado por mithilab, especializado en la toma de decisiones dentro de un juego de lucha 3D de la plataforma Openweight League. No es un modelo de conversación: recibe un estado breve del combate en forma de unas pocas líneas y devuelve una distribución de probabilidad sobre ocho movimientos posibles. Su relevancia radica en que demuestra hasta qué punto un ajuste fino muy acotado sobre un modelo diminuto puede superar a modelos de billones de parámetros cuando estos últimos no han recibido entrenamiento específico para la tarea.

El modelo parte de la arquitectura Llama de SmolLM2-135M, con 134.515.008 parámetros y pesos en safetensors. Su entrenamiento se realizó en procesadores convencionales usando como profesor un cálculo exacto de las respuestas óptimas del juego, nunca otro modelo de IA. Según la model card, en 10.000 rondas frente a rivales como DeepSeek V4 Pro, Kimi K2.6, Qwen3.5 397B o gpt-oss 120B, Pip gana entre 9.820 y 9.999 de esas rondas; no obstante, el propio autor advierte de que esta cifra muestra el valor de una lección estrecha y no una superioridad general de los modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), base SmolLM2-135M |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de HuggingFaceTB/SmolLM2-135M, un transformer decoder-only de la familia Llama con 134,5 millones de parámetros. No se especifica en la información disponible la longitud de contexto efectiva ni el número de tokens empleados durante el ajuste.

El entrenamiento se realizó en procesadores ordinarios mediante destilación desde un profesor no neuronal: un cálculo exacto de las buenas respuestas en el juego. Las lecciones emplearon pares aleatorios de poderes y rivales con hábitos aleatorios, lo que amplía la cobertura respecto a los dos poderes de la temporada uno. El dataset asociado es `mithilab/openweight-league-fights`. No se menciona el uso de RLHF ni DPO. El autor indica que los archivos publicados se cargaron tal como los cargaría un usuario y se les consultaron 300 momentos aleatorios del juego: el movimiento favorito coincidió siempre con la copia propia de la liga y ninguna probabilidad difirió en más de 0,006.

## Capacidades

- Clasificación de acciones en un juego de lucha 3D: elige entre ocho movimientos a partir de un estado breve (distancia, energía propia, energía del rival, hábito del rival, etc.).
- Devuelve una distribución de probabilidad sobre las ocho palabras correspondientes a movimientos, no texto libre.
- Toma de decisiones de un solo paso: una pasada corta equivale a un movimiento.
- Soporta tácticas predefinidas (`balanced`, `pressure`, `counter`) y notas sobre los hábitos del rival.
- No ofrece generación de texto conversacional, razonamiento abierto, código, matemáticas, visión ni tool calling.
- Solo inglés (`en`).
- No tiene modo de pensamiento ni etiquetas think.

## Casos de uso

- Agente de combate en Openweight League: integrar `fight.py` en el kit de la liga para generar un archivo de luchador y competir contra otros modelos; es su propósito original y está validado contra 300 muestras.
- Prototipado de políticas en entornos de decisión discretos: como referencia de destilación desde un profesor exacto en juegos con pocas acciones, para validar pipelines de entrenamiento en CPU.
- Investigación sobre ajuste fino eficiente: punto de partida para estudiar cómo un modelo de 135M especializado supera a modelos de billones de parámetros sin entrenamiento específico, útil en artículos sobre destilación estrecha.
- Benchmark de robustez de la destilación: comparar la distancia entre las probabilidades del modelo y las del profesor exacto en 300 Estados aleatorios como test de fidelidad de un proceso de destilación.
- Generación automática de oponentes en torneos: llenar brackets de la liga con un oponente rápido y determinista para pruebas de regresión del propio kit.
- Educación en sistemas de decisión: ilustrar en clase cómo se formula un problema de decisión como clasificación de siguiente token sin necesidad de un modelo grande.
- Evaluación de probabilidades: usar la distribución de los ocho movimientos como entrada de analizadores de estrategia o de mapas de calor de decisiones.

## Benchmarks y rendimiento

La model card publica resultados de la liga frente a otros modelos en 10.000 rondas, según el autor:

| Rival | Parámetros | Rondas ganadas por Pip (de 10.000) |
|---|---|---|
| DeepSeek V4 Pro | 1,6 billones | 9.975 |
| Kimi K2.6 | 1 billón | 9.976 |
| Qwen3.5 397B | 397 mil millones | 9.964 |
| gpt-oss 120B | 117 mil millones | 9.999 |
| Gemma 4 31B | 31 mil millones | 9.820 |
| Ministral 3 3B | 3,4 mil millones | 9.994 |
| Reglas escritas a mano | ninguno | 9.534 |
| Lanzamiento de moneda | ninguno | 10.000 |

El autor califica la puntuación de Pip en 2.152 en la escala de ajedrez (donde el lanzamiento de moneda tiene 1.133) y advierte de que se midió con el reloj parado y de que los modelos grandes solo leyeron las reglas sin recibir lecciones. No hay resultados de MMLU, HumanEval ni GSM8K; no aplican a este ajuste.

## Requisitos de hardware

- Inferencia en CPU: viable, dado que el entrenamiento se realizó en procesadores ordinarios y el repo ocupa 0,3 GB.
- VRAM estimada: por debajo de 1 GB en fp16/bf16; el modelo cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en entornos sin GPU.
- Despliegue: transformers (librería declarada), text-generation-inference, endpoints compatibles, vLLM y llama.cpp (formato safetensors no convertible sin cuantización; no se publican GGUF).
- Latencia y throughput: no disponibles; una pasada corta equivale a un movimiento, pero no se publican tiempos medidos.
- Evaluación de la liga realizada con el reloj parado, por lo que la velocidad no está cuantificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la liga | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pip 135M Fighter | 134,5 M | no disponible | gana 9.820–9.999 de 10.000 frente a rivales sin entrenamiento | Apache 2.0 | Hugging Face |
| Gemma 4 31B | 31.000 M | no disponible | gana 180 de 10.000 frente a Pip | no disponible en la ficha | no disponible en la ficha |
| Qwen3.5 397B | 397.000 M | no disponible | gana 36 de 10.000 frente a Pip | no disponible en la ficha | no disponible en la ficha |
| gpt-oss 120B | 117.000 M | no disponible | gana 1 de 10.000 frente a Pip | no disponible en la ficha | no disponible en la ficha |

La comparación no es homogénea: Pip recibió lecciones específicas del juego y los rivales solo leyeron las reglas. No se conocen modelos comparables con el mismo ajuste.

## Limitaciones y advertencias

- El modelo solo conoce este juego; no sirve como chatbot ni para tareas generales de texto.
- Devuelve probabilidades sobre ocho palabras; no genera texto libre.
- Riesgo de alucinación no aplicable en sentido conversacional, pero las probabilidades del profesor no son infalibles; el autor afirma que tanto el profesor como Pip pueden perder.
- La puntuación de 2.152 se midió con el reloj parado; no refleja velocidad.
- Solo inglés.
- Uso comercial permitido por Apache 2.0; el autor advierte de que Hugging Face, creador de SmolLM2, no participa ni respalda la liga.
- No se publican longitud de contexto, cuantizaciones ni tiempos de inferencia, lo que dificulta evaluar producción fuera de la liga.
- Las cifras de victoria frente a modelos grandes no deben interpretarse como una comparación general de capacidad: los rivales no recibieron entrenamiento en la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mithilab/pip-135m-fighter
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset: https://huggingface.co/datasets/mithilab/openweight-league-fights
- Openweight League: https://openweightleague.com
- Combate Pip contra DeepSeek V4 Pro: https://openweightleague.com/fight/pip/abyss
- Jugar contra Pip: https://openweightleague.com/play
- Kit de la liga: https://openweightleague.com/kit/league.py
- Entrenar un luchador propio: https://openweightleague.com/train
- Inscribir un modelo: https://openweightleague.com/join
