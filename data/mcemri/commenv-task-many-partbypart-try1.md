# mcemri/commenv-task-many-partbypart-try1

## Resumen

`mcemri/commenv-task-many-partbypart-try1` es un checkpoint de investigación derivado de Qwen/Qwen3-4B, publicado por el usuario mcemri (Mert Cemri) el 16 de diciembre de 2026. El modelo se ha ajustado mediante aprendizaje por refuerzo (GRPO) para resolver una tarea concreta de comunicación multi-agente: un único agente lee un conjunto de 108 pasajes de Wikipedia en seis llamadas parciales (36 pasajes por llamada) y debe producir una lista de respuestas correctas a una pregunta de QAMPARI, un benchmark donde cada pregunta tiene entre 5 y 15 respuestas válidas repartidas en pasajes distintos.

El interés de este checkpoint es metodológico: el autor documenta explícitamente un fallo en el diseño del entrenamiento (la recompensa se propagó solo a los primeros L tokens de las llamadas intermedias, con L igual a la longitud de la respuesta final, de modo que solo el 34 % de los tokens de las llamadas de notas recibieron señal de entrenamiento). Por eso se conserva como referencia histórica y como control frente a la ejecución corregida `mcemri/commenv-task-many-partbypart`. No es un modelo de producto, sino un artefacto de investigación con métricas publicadas sobre 800 preguntas reservadas.

El modelo mantiene la arquitectura y el tamaño de Qwen3-4B (4.000 millones de parámetros, transformer denso) y hereda la licencia Apache-2.0. Su relevancia actual radica en que demuestra que un agente único con memoria de notas limitada a 96 tokens y 6 llamadas de 8.192 tokens puede superar a un equipo de tres agentes entrenados en la misma tarea (F1 43,0 frente a 40,1) usando un tercio de los tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens por llamada (límite indicado en la model card para la tarea) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); el repo incluye además checkpoint del entrenador con estado del optimizador |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parámetros con atención completa y ventana de contexto nativa de Qwen3. Sobre esa base se aplicó ajuste fino con aprendizaje por refuerzo usando GRPO durante 30 pasos, con 32 preguntas por paso y 8 muestras (plays) por pregunta. La recompensa se define únicamente sobre la lista final de respuestas: mitad F1 de la lista y mitad exactitud de la lista completa.

La tarea de entrenamiento procede de QAMPARI (Amouyal et al., 2023): cada pregunta tiene de 5 a 15 respuestas correctas, cada una en un pasaje de Wikipedia distinto. Se entrega al agente un montón de 108 pasajes (los que contienen respuestas más los mejores resultados de una búsqueda por palabras clave), que excede los 8.192 tokens de una llamada. El agente lee el montón por partes: cada llamada muestra un tercio del montón (36 pasajes) más las notas propias acumuladas (máximo 96 tokens); seis llamadas muestran cada tercio dos veces y la última llamada pide la lista de respuestas.

El fallo documentado del entrenamiento afecta a la propagación del crédito: la recompensa se asignó a la última llamada y el entrenador la transmitió a llamadas anteriores solo en los primeros L tokens de cada una, donde L es la longitud de la respuesta final (unos 110 tokens). Como las llamadas de redacción de notas ocupan unos 240 tokens, solo el 34 % de esos tokens fue entrenado (medido con `commenv/calib/chain_cover.py`). La llamada de respuesta sí se entrenó completa. El autor indica que este fallo debilitó el entrenamiento respecto a lo previsto.

## Capacidades

- Generación de texto en inglés (idioma de QAMPARI y de los pasajes de Wikipedia usados).
- Lectura por partes de un contexto largo repartido en llamadas sucesivas, con memoria de notas de hasta 96 tokens entre llamadas.
- Resolución de preguntas con múltiples respuestas correctas (5 a 15 por pregunta) y producción de una lista final.
- Razonamiento multi-paso dentro de una secuencia de seis llamadas encadenadas.
- Aprendizaje por refuerzo aplicado a una tarea de comunicación y agregación de información.
- No se documenta soporte de tool calling, visión, audio ni modo de razonamiento extendido en la model card.
- No se documentan capacidades multilingües más allá de las heredadas del modelo base, que no se detallan.

## Casos de uso

- Evaluación de métodos de RL para agentes con memoria limitada: el checkpoint sirve como línea base controlada frente a la ejecución corregida `commenv-task-many-partbypart` y frente al equipo de tres agentes `commenv-task-many`, permitiendo medir el efecto de un fallo de propagación de recompensa en GRPO.
- Investigación en comunicación multi-agente: comparar un agente único que lee 108 pasajes en 6 llamadas (F1 43,0, 35.000 tokens por pregunta) con un equipo de tres agentes (F1 40,1, unas 15 llamadas y 103.000 tokens) para estudiar cuándo la división del trabajo compensa el coste en tokens.
- Reproducción de experimentos de QAMPARI: el autor publica código, ficheros de resultados y todas las conversaciones puntuadas en `https://github.com/mert-cemri/mas_research` (carpeta `marl`), lo que permite replicar el pipeline de evaluación sobre las 800 preguntas reservadas (400 de dev y 400 de test).
- Estudio de la cobertura de crédito en RL con recompensa terminal: el fallo documentado (34 % de tokens entrenados en llamadas de notas) es un caso de estudio concreto para analizar cómo la asignación parcial de recompensa afecta al aprendizaje de habilidades intermedias.
- Análisis de estrategias de lectura por partes: comparar el rendimiento en 6 llamadas (F1 43,0) frente a 3 llamadas (F1 38,6) y frente a una sola llamada con el fragmento que cabe (F1 27,1) para caracterizar el compromiso entre número de llamadas y calidad de la respuesta.
- Punto de partida para continuar el entrenamiento: el repo incluye el checkpoint del entrenador (`ckpt/global_step_30`, 22,5 GB con pesos y estado del optimizador) para reanudar el ajuste con una propagación de recompensa corregida.
- Referencia para el diseño de agentes con notas acotadas: el límite de 96 tokens de notas entre llamadas es un parámetro reproducible que puede trasladarse a otras tareas de agregación de información sobre corpus largos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 800 preguntas reservadas (400 de dev y 400 de test), F1 de la lista en escala 0 a 100, con intervalo de confianza al 95 % obtenido remuestreando las 800 preguntas 10.000 veces:

| Modo de uso | Sin entrenar | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|
| Un agente, por partes, 6 llamadas (modo de entrenamiento) | 37,7 | 43,0 | +5,3 (3,8 a 6,9) |
| Un agente, por partes, 3 llamadas | 33,8 | 38,6 | +4,8 (3,2 a 6,3) |
| Un agente, una llamada, el fragmento que cabe | 28,2 | 27,1 | -1,1 (-2,6 a 0,4) |
| Un agente, una llamada, el montón completo (límite mayor que en entrenamiento) | 26,6 | 28,2 | +1,6 (-0,2 a 3,5) |
| Equipo de tres agentes | 30,9 | 31,5 | +0,6 (-0,7 a 2,0) |

Métricas adicionales en el modo de 6 llamadas: el modelo encuentra el 49 % de las respuestas (41 % sin entrenar) y el 43 % de los nombres que lista son correctos (41 % sin entrenar). El equipo de tres agentes entrenado con estas preguntas (media de dos semillas) alcanza F1 40,1, 2,9 puntos por debajo de este agente en 6 llamadas (IC 95 % de 1,7 a 4,2), con unas 15 llamadas y 103.000 tokens por pregunta frente a 6 llamadas y 35.000 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el export en safetensors ocupa 8,8 GB (4.000 millones de parámetros en precisión de entrenamiento, aproximadamente bf16/fp16). Con cuantización de 8 bits se situaría en torno a 4-5 GB y con 4 bits en torno a 2,5-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: para el export sin cuantizar, una GPU con al menos 16 GB de VRAM (RTX 4080, RTX 4090, A10, L4, A100, H100). Con cuantización de 4 u 8 bits cabría en GPUs de consumo de 8-12 GB (RTX 3060 Ti, RTX 4070), siempre que se genere la cuantización a partir del export.
- Cabe en GPU de consumo: sí, en el export de 8,8 GB encaja en tarjetas de 12 GB o más; con cuantización, en tarjetas de 8 GB.
- Opciones de despliegue: el autor solo documenta carga con Transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder="export/global_step_30/policy"`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de 4.000 millones de parámetros en safetensors, vLLM y TGI deberían poder cargarlo, pero no está verificado en la información disponible.
- Latencia y throughput: no disponibles. El autor solo reporta el coste en tokens por pregunta (35.000 tokens en 6 llamadas para este agente; 103.000 tokens en unas 15 llamadas para el equipo de tres).
- Almacenamiento: el repo completo ocupa 33,0 GB, de los cuales 8,8 GB son el export de inferencia y 22,5 GB el checkpoint del entrenador con estado del optimizador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 en QAMPARI (800 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcemri/commenv-task-many-partbypart-try1` (este modelo) | 4.000 M | 8.192 tokens por llamada, 6 llamadas encadenadas | 43,0 (6 llamadas); 38,6 (3 llamadas); 27,1 (1 llamada) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `mcemri/commenv-task-many-partbypart` (ejecución corregida) | 4.000 M | 8.192 tokens por llamada, 6 llamadas encadenadas | no disponible en la información proporcionada | Apache-2.0 (heredada del base) | Hugging Face |
| `mcemri/commenv-task-many` (equipo de tres agentes) | 3 x 4.000 M | 8.192 tokens por llamada, unas 15 llamadas | 40,1 (media de dos semillas) | Apache-2.0 (heredada del base) | Hugging Face |
| Qwen/Qwen3-4B sin entrenar (línea base) | 4.000 M | 8.192 tokens por llamada | 37,7 (6 llamadas); 33,8 (3 llamadas); 28,2 (1 llamada) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El propio autor califica el checkpoint como "research checkpoints, not a product" y advierte de que el entrenamiento tiene un fallo documentado: solo el 34 % de los tokens de las llamadas de redacción de notas recibió señal de recompensa.
- El modelo está entrenado para una única tarea (QAMPARI con 108 pasajes y seis llamadas) y no se documenta su comportamiento fuera de ese protocolo; en el modo de una sola llamada con el fragmento que cabe el rendimiento empeora respecto al modelo sin entrenar (-1,1 puntos de F1).
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual fuera del benchmark; el 57 % de los nombres listados en el modo de 6 llamadas son incorrectos (43 % de precisión), lo que indica una tasa alta de falsos positivos en las listas.
- Sesgos conocidos: no disponibles. Los pasajes provienen de Wikipedia en inglés y el benchmark QAMPARI tiene una cobertura temática concreta, por lo que el modelo puede estar sesgado hacia ese dominio.
- Idiomas: la model card no declara idiomas soportados; la tarea de entrenamiento es en inglés y no hay evaluación multilingüe.
- Licencia: Apache-2.0, lo que permite uso comercial, pero al ser un artefacto de investigación con un fallo conocido no se recomienda su despliegue en producción.
- El repo incluye el estado del optimizador (22,5 GB) y no incluye el fichero `trainer_state.pt`, lo que puede complicar la reanudación exacta del entrenamiento.
- Un solo experimento, una sola semilla: los intervalos de confianza provienen de remuestrear las 800 preguntas, no de repetir el entrenamiento.
- La cuantización no está verificada por el autor; generar versiones GGUF o de 4 bits puede degradar aún más un rendimiento ya limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-many-partbypart-try1
- Ejecución corregida: https://huggingface.co/mcemri/commenv-task-many-partbypart
- Experimento de equipo de tres agentes: https://huggingface.co/mcemri/commenv-task-many
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
- Benchmark QAMPARI: https://github.com/samsam3232/qampari
