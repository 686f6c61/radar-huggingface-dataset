# mcemri/commenv-task-many

## Resumen

mcemri/commenv-task-many es un checkpoint de investigación publicado por mcemri (Mert Cemri) que consiste en Qwen3-4B ajustado mediante aprendizaje por refuerzo (GRPO) durante 30 pasos para operar como un equipo de tres agentes que se comunican a través de un tablero compartido. El modelo resuelve una tarea derivada de QAMPARI (Amouyal et al., 2023), un benchmark de preguntas con múltiples respuestas correctas (entre 5 y 15), donde cada respuesta aparece en un pasaje de Wikipedia distinto y el modelo debe recuperar el mayor número posible.

La relevancia del checkpoint es metodológica: no es un producto, sino una prueba controlada de si el entrenamiento conjunto de un equipo de agentes mejora el rendimiento frente a un único agente. Los resultados indican que el entrenamiento en equipo eleva la F1 del equipo en 9,0 puntos (intervalo del 95 %: 7,6 a 10,3), pero el equipo entrenado no supera a un único agente del mismo modelo que lee la pila de pasajes por partes en 6 llamadas (+1,0 puntos, intervalo -0,4 a 2,5).

El modelo se distribuye en formato Transformers (safetensors, 8,8 GB) y en un checkpoint del entrenador de 22,5 GB con estado del optimizador. La licencia es Apache-2.0, heredada del modelo base Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con ajuste GRPO |
| Parametros totales | 4 mil millones (heredados de Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los posts en el tablero se limitan a 96 tokens; la pila de 108 pasajes se reparte en 3 llamadas de 36 pasajes) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible (la tarea se basa en QAMPARI, en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers); checkpoint del entrenador con estado del optimizador en `ckpt/global_step_30` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4 mil millones de parámetros, y se ajusta con GRPO (Group Relative Policy Optimization) durante 30 pasos partiendo del modelo sin entrenar. La tarea se construye a partir de QAMPARI: cada pregunta llega con una pila de 108 pasajes que combina los pasajes que contienen las respuestas correctas con los mejores resultados de una búsqueda por palabras clave. Tres copias del modelo reciben 36 pasajes cada una, se comunican mediante un tablero compartido durante un máximo de seis turnos (cada post limitado a 96 tokens) y cada agente debe entregar su propia lista de respuestas. La recompensa es la F1 de la lista individual del agente (2 × precisión × recall / (precisión + recall)), considerando correcta una entrada cuando coincide con un nombre aceptado de alguna respuesta.

El entrenamiento usa las preguntas del split de entrenamiento de QAMPARI y se evalúa sobre 800 preguntas reservadas (400 del split dev y 400 del test). Se trata de una única ejecución de entrenamiento; una segunda semilla se detuvo en el paso 20 de 30 y no se puntuó. Los intervalos de confianza se obtienen remuestreando las 800 preguntas 10.000 veces. El código, los ficheros de resultados y todas las conversaciones puntuadas están en el repositorio `mert-cemri/mas_research`, carpeta `marl`.

## Capacidades

- Generación de texto y razonamiento extractivo sobre pasajes de Wikipedia para localizar entidades que responden a una pregunta.
- Comunicación multi-agente mediante un tablero compartido con mensajes de hasta 96 tokens y hasta seis turnos.
- Consolidación de información entre agentes: el modelo integra en su propia lista el 66 % de las respuestas que otro agente ha nombrado (frente al 49 % del modelo sin entrenar).
- Recuperación de respuestas múltiples: encuentra el 43,6 % de las respuestas de cada pregunta (frente al 29,0 % sin entrenar).
- Formato de salida como lista de entidades evaluable con F1.
- No dispone de tool calling, function calling ni modo thinking documentados en la información disponible.
- Capacidades multilingües: no documentadas; la tarea y el benchmark son en inglés.

## Casos de uso

- Investigación en aprendizaje por refuerzo multi-agente: sirve como checkpoint de referencia para reproducir o comparar experimentos de comunicación entre agentes con GRPO sobre Qwen3-4B, usando el código de `mas_research/marl`.
- Estudio de protocolos de comunicación: permite analizar cómo se propagan las respuestas correctas por un tablero compartido y qué fracción de aciertos ajenos adopta cada agente en su lista final.
- Evaluación de agregación de evidencia distribuida: útil para experimentos sobre cómo repartir una pila de documentos entre varios agentes y fusionar sus conclusiones.
- Baseline para tareas de question answering con múltiples respuestas: el checkpoint y sus resultados en QAMPARI (F1 de 39,9 en el equipo) sirven de punto de comparación para métodos alternativos de recuperación y fusión.
- Docencia y divulgación: ejemplo reproducible de entrenamiento con recompensa basada en F1 y de análisis estadístico con intervalos de confianza por remuestreo.
- Exploración de alternativas de despliegue de un solo agente: el propio autor compara el equipo con un agente que lee la pila por partes en 6 llamadas, lo que permite evaluar arquitecturas de lectura iterativa frente a equipos de agentes.

## Benchmarks y rendimiento

F1 de la lista sobre una escala de 0 a 100, evaluado en 800 preguntas reservadas (400 de dev y 400 de test) de QAMPARI:

| Quien entrega la lista | Sin entrenar | Este modelo | Un agente entrenado en solitario a responder en una llamada |
|---|---|---|---|
| Un agente del equipo de tres | 30,9 | 39,9 | 35,1 |
| Un agente que lee la pila por partes, un tercio por llamada con notas propias, 6 llamadas | 37,7 | 38,8 | 40,9 |
| Un agente con la parte de la pila que cabe en una llamada (unos 56 pasajes) | 28,2 | 31,5 | 39,5 |
| Un agente al que se le dan los 108 pasajes (más de lo que cabe en una llamada en entrenamiento) | 26,6 | 31,2 | 44,8 |

Métricas adicionales del equipo entrenado frente al no entrenado: encuentra el 43,6 % de las respuestas (29,0 % sin entrenar); la proporción de nombres correctos en las listas es similar (42,5 % frente a 43,8 %); en el tablero, el 57 % de las respuestas de una pregunta son nombradas por algún agente (46 % sin entrenar); un agente adopta el 66 % de las respuestas nombradas por otro (49 % sin entrenar). El entrenamiento en equipo aporta +9,0 puntos de F1 al equipo (intervalo del 95 %: 7,6 a 10,3). Frente a un agente del mismo modelo leyendo por partes en 6 llamadas: +1,0 puntos (-0,4 a 2,5). Frente al agente entrenado en solitario (`mcemri/commenv-task-many-alone`): +0,4 (-1,3 a 1,9) en una llamada y -4,9 (-6,6 a -3,3) cuando a ese agente se le da la pila completa.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 8,8 GB; en fp16 se necesita aproximadamente esa cantidad más el overhead de activaciones y caché KV, por lo que 12-16 GB de VRAM son un mínimo práctico.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM o TGI; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en fp16 o bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, ajustado) y en tarjetas de 12 GB solo con cuantización, que no se publica en el repositorio.
- Opciones de despliegue: Transformers (código de carga incluido en la model card), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.
- El checkpoint del entrenador (`ckpt/global_step_30`, 22,5 GB) solo es necesario para continuar el entrenamiento y requiere además el estado del optimizador en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en QAMPARI (equipo / un agente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-many | 4 mil millones | no disponible | 39,9 / 38,8 (lectura por partes) | apache-2.0 | Hugging Face |
| mcemri/commenv-task-many-alone | 4 mil millones | no disponible | 35,1 / 44,8 (pila completa) | no disponible | Hugging Face |
| Qwen/Qwen3-4B (sin entrenar) | 4 mil millones | no disponible | 30,9 / 37,7 (lectura por partes) | apache-2.0 | Hugging Face |

La comparación relevante es interna al propio experimento: el equipo entrenado mejora al equipo sin entrenar, pero no supera de forma significativa a un único agente del mismo modelo leyendo por partes, y queda por debajo del agente entrenado en solitario cuando este recibe la pila completa. No se dispone de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo describe explícitamente como tal y no está pensado para uso en producción.
- Entrenamiento de solo 30 pasos y una única ejecución; una segunda semilla se detuvo en el paso 20 de 30 y no se puntuó, lo que limita la solidez de las conclusiones.
- El equipo entrenado no supera a un único agente del mismo modelo leyendo la pila por partes (+1,0 puntos, intervalo que cruza cero) y pierde 4,9 puntos frente al agente entrenado en solitario con la pila completa.
- La tarea está restringida a QAMPARI y a preguntas con 5-15 respuestas extraídas de Wikipedia; el modelo puede degradarse fuera de ese dominio.
- Los posts del tablero están limitados a 96 tokens y a seis turnos, lo que restringe la cantidad de información que puede intercambiarse.
- No se documentan idiomas soportados; el benchmark es en inglés.
- Riesgo de alucinación en la generación de nombres de entidades no presentes en los pasajes, aunque la métrica F1 penaliza las entradas incorrectas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 heredada de Qwen3-4B, que permite uso comercial, pero el estado de investigación del checkpoint desaconseja su despliegue sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-many
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint del agente entrenado en solitario: https://huggingface.co/mcemri/commenv-task-many-alone
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
- Benchmark QAMPARI: https://github.com/samsam3232/qampari
