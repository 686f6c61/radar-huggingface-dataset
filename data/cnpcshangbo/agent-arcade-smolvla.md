# cnpcshangbo/agent-arcade-smolvla

## Resumen

Agent Arcade SmolVLA es un ajuste fino (fine-tuning) del modelo base `lerobot/smolvla_base`, desarrollado por el usuario cnpcshangbo para jugar a Agent Arcade, un juego de navegador de tres carriles en el que el agente debe recoger monedas y esquivar obstáculos. Se trata de una política vision-language-action (VLA) orientada a robótica e imitación, entrenada con LeRobot 0.7.0 a partir de datos generados por un experto basado en reglas, sin demostraciones humanas ni datos de robots reales.

El modelo recibe una imagen de cámara del estado del juego, un vector de estado de 4 dimensiones (desplazamiento lateral y distancia al obstáculo o moneda más cercano) y un texto de tarea fijo. Produce una acción continua 1-D en {-1, 0, +1} (izquierda, quedarse, derecha) mediante chunking de acciones de longitud 10, replanificado cada 10 pasos a 10 fps nominales. Con 450 millones de parámetros, su relevancia es fundamentalmente didáctica: sirve como ejemplo reproducible de cómo la calidad de los datos del profesor impacta más que el tamaño del modelo en un caso de imitación.

El repositorio es un artefacto de enseñanza para el taller "Python for AI Research" de Merit Point Academy (5 de diciembre de 2026) y no está pensado como política robótica general. Su licencia es Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), ajuste fino de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: 1 imagen + estado 4-D + texto fijo de tarea) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (texto de tarea fijo en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una política VLA basada en SmolVLA que combina percepción visual, estado numérico y condicionamiento textual para generar acciones continuas. En este ajuste fino, la entrada es una única imagen de cámara (`observation.images.camera1`), un estado de 4 dimensiones (`observation.state` con el desplazamiento lateral y la distancia al obstáculo o moneda más cercano) y el texto de tarea fijo "Play the three-lane arcade game: collect coins and avoid hazards.". La salida es una acción continua 1-D en {-1, 0, +1}, decodificada por umbralización en ±0.5, con un chunk de acciones de 10 pasos y replanificación cada 10 pasos a 10 fps nominales. La generación de acciones emplea muestreo por flow-matching, que es estocástico.

El entrenamiento se realizó con LeRobot 0.7.0 durante 20.000 pasos con batch de 64, en aproximadamente 70 minutos sobre una RTX 5090, partiendo de `lerobot/smolvla_base`. Los datos provienen de un experto basado en reglas (versión 2): 240 episodios y 108.000 fotogramas renderizados a 960×540 y almacenados a 320×180 a 10 fps, sin demostraciones humanas. La distribución de acciones es fuertemente sesgada: 91,5 % quedarse, 4,3 % izquierda y 4,3 % derecha. No hubo RLHF ni DPO; es imitación supervisada pura. El repositorio corresponde al checkpoint final (20k) con un ajuste de forma de configuración para que cargue directamente (estado [4], una cámara).

## Capacidades

- Generación de acciones continuas 1-D en {-1, 0, +1} para un juego de tres carriles, con decodificación por umbralización en ±0.5.
- Planificación por chunks de 10 acciones, replanificados cada 10 pasos a 10 fps nominales.
- Condicionamiento multimodal: imagen de cámara + estado numérico de 4 dimensiones + texto de tarea fijo.
- Imitación de un experto basado en reglas, con precisión de acción de 0,9500 frente a las etiquetas v2 (ejecución única).
- Juego en bucle cerrado en un simulador propio: puntuación media de 241,10 sobre los 10 primeros seeds de test (dos ejecuciones, 300 pasos cada una), frente a 250,00 del profesor.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni capacidades multilingües. Un único texto de tarea fijo en inglés.

## Casos de uso

- Docencia de aprendizaje por imitación en robótica: usar el modelo como ejemplo reproducible en talleres para mostrar el flujo completo con LeRobot (generación de datos con experto, entrenamiento, evaluación en bucle cerrado), cargándolo con `SmolVLAPolicy.from_pretrained("cnpcshangbo/agent-arcade-smolvla")`.
- Estudio del impacto de la calidad de los datos: comparar el resultado del profesor v1 (158,60 de puntuación con 62.213 fotogramas) frente al profesor v2 (241,10 con 108.000 fotogramas) manteniendo los mismos hiperparámetros, para ilustrar que la calidad de los datos, no el tamaño del modelo, fue el cuello de botella.
- Reproducción de experimentos de VLA en simulador: emplear el entorno del juego y el arnés de evaluación descritos en los materiales del taller para validar políticas SmolVLA de forma controlada.
- Prototipado de políticas de control discreto por umbralización: usar la decodificación de acción continua a {-1, 0, +1} mediante umbral ±0.5 como referencia para tareas de control con tres acciones discretas.
- Análisis de sesgo de acción y estocasticidad: estudiar cómo un dataset con 91,5 % de acciones de "quedarse" afecta a la precisión por clase (0,70 en izquierda y 0,78 en derecha frente a 0,9500 global) y cómo el muestreo por flow-matching introduce variabilidad entre ejecuciones.
- Comparación de estrategias de chunking: evaluar el efecto de chunks de 10 acciones replanificados cada 10 pasos a 10 fps en la estabilidad del comportamiento en bucle cerrado.

## Benchmarks y rendimiento

Datos de la model card sobre los 10 primeros seeds de test mantenidos aparte (300 pasos cada uno, media de 2 ejecuciones):

| Política | Puntuación media | Precisión de acción (fuente de etiquetas) |
|---|---|---|
| Este modelo (datos expert-v2, 20k) | 241,10 (241,00–241,20) | 0,9500 frente a etiquetas v2 (ejecución única) |
| Mismos hiperparámetros, datos del profesor v1 defectuoso (62.213 fotogramas) | 158,60 ejecución única (media repetida 153,37) | 0,9817 frente a etiquetas v1 (no comparable entre profesores) |
| Línea base siempre-quedarse | 17,45 | 0,8733 frente a etiquetas v1 (la precisión es engañosa) |
| Experto de reglas v2 (el profesor; no es un techo demostrado) | 250,00 | — |

Los 10 seeds de test sobrevivieron los 300 pasos completos en ambas ejecuciones. El profesor (no esta política) se comprobó además en 100 seeds nuevos con una puntuación de 230,80. No se publican benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no está orientado a esas tareas.

## Requisitos de hardware

- El repositorio ocupa 0,9 GB con 450 millones de parámetros; los pesos en safetensors requieren aproximadamente 1,8 GB en precisión completa (fp32) o menos en fp16/bf16, sin cuantizaciones publicadas.
- Entrenamiento de referencia: 70 minutos en una RTX 5090 con batch 64 durante 20.000 pasos.
- Cabe en GPU de consumo, incluidas las de gama media, aunque no se proporcionan medidas de VRAM específicas.
- Despliegue con LeRobot 0.7.0 mediante `SmolVLAPolicy.from_pretrained` y los pre/procesadores incluidos. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles; la evaluación se realizó a 10 fps nominales sobre un simulador propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnpcshangbo/agent-arcade-smolvla | 450.046.176 | 1 imagen + estado 4-D + texto fijo | 241,10 de puntuación en Agent Arcade (10 seeds, 2 ejecuciones) | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de creación) |
| lerobot/smolvla_base | no disponible en la información proporcionada | no disponible | no disponible para este juego (es la base sin ajustar) | Apache-2.0 | Hugging Face |
| Política con datos del profesor v1 (mismos hiperparámetros) | igual que el modelo | igual que el modelo | 158,60 ejecución única / 153,37 media repetida | Apache-2.0 | no disponible como repositorio público en la información proporcionada |

## Limitaciones y advertencias

- Un solo juego, un único texto de tarea y una sola vista de cámara. No se reclama ni se espera transferencia a robots reales, otros juegos u otras instrucciones.
- No es un resultado puro de píxeles a acción: la política recibe los 4 números de sensor hechos a mano que usa el profesor.
- Al imitar a un experto basado en reglas, hereda su comportamiento y sus posibles defectos. La precisión frente al profesor es 0,9500, con movimientos izquierda/derecha como parte difícil (0,70 y 0,78).
- La evaluación son 10 seeds de test con 2 ejecuciones de un único simulador; debe tratarse como una medición de aula, no como una afirmación de benchmark.
- Los seeds de test no están intactos: la corrección del profesor v2 surgió del análisis de un fallo en uno de ellos, y la elección de checkpoint usó los mismos seeds. El profesor se comprobó en 100 seeds nuevos (230,80), pero la política no tiene evaluación en seeds nuevos.
- El muestreo por flow-matching es estocástico y las ejecuciones individuales varían.
- Licencia Apache-2.0 (uso comercial permitido, conservando avisos); los datos de entrenamiento provienen del simulador y del experto del propio autor.
- Repositorio creado y actualizado el 2026-12-29, con 0 descargas y 0 likes: artefacto de taller recién publicado, sin comunidad ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cnpcshangbo/agent-arcade-smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Materiales del taller (entorno, generación de datos y evaluación): https://cnpcshangbo.github.io/slides/python-ai-research/
