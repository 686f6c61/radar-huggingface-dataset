# jkminder/1pp-2.81b-v2-raw-search-rl-abstain

## Resumen

1pp-2.81b-v2-raw-search-rl-abstain es un checkpoint de investigación publicado por el usuario jkminder que convierte un modelo base de 2,81 mil millones de parámetros en un agente de búsqueda sobre Wikipedia. Parte de Raghav-Singhal/1pp-2.81b-v2-raw-sft, un modelo de la familia One Persona Pretraining (1PP) en su condición "raw" y semilla 28, y lo entrena en dos fases: un arranque en caliente supervisado sobre conversaciones de búsqueda y un ajuste posterior con GRPO (Group Relative Policy Optimization) en la librería verl.

El objetivo del modelo es responder preguntas mediante llamadas a una herramienta de búsqueda BM25 sobre el corpus de Wikipedia de 2018 de Search-R1, con un rasgo distintivo: puede contestar "no lo sé" cuando no encuentra la respuesta. Esto se entrena explícitamente ocultando los pasajes que contienen la respuesta en un 2 % de las preguntas, de modo que abstenerse es la conducta correcta. El checkpoint publicado corresponde al paso 860, equivalente al 4,8 % del cómputo de preentrenamiento del modelo base.

Es relevante ahora porque documenta de forma transparente el equilibrio entre cobertura (cuántas preguntas responde) y precisión (cuántas de las que responde son correctas), un compromiso central en el diseño de agentes de búsqueda que deben saber cuándo callar. Su tamaño reducido (2,81 B de parámetros) y su formato safetensors lo hacen manejable para experimentación, aunque se trata de un artefacto de investigación sin endurecimiento de seguridad más allá del SFT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, plantilla de chat con etiquetas im_start e im_end) |
| Parametros totales | 2.807.699.328 (2,81 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (la conversación completa debe caber en esa ventana) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada, ver repositorio) |
| Formato de pesos | safetensors |
| Modelo base | Raghav-Singhal/1pp-2.81b-v2-raw-sft (revisión 216fc67) |
| Tarea | reinforcement-learning (agente de búsqueda) |
| Tamano del repo | 11,2 GB |
| Descargas / likes | 52 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base 1PP de 2,81 B, un transformer decoder-only de la familia Llama con la plantilla de chat original del modelo (etiquetas im_start e im_end). El entrenamiento se organiza en dos etapas. Primero, un arranque en caliente de una época de SFT sobre 2.417 conversaciones: 2.175 episodios de búsqueda reescritos por Claude en el estilo de chat de los modelos SFT (aproximadamente el 1 % terminan en "no pude encontrar la respuesta") y 242 conversaciones de chat ordinarias. Después, RL con GRPO en verl mediante un entrenador asíncrono en la misma GPU (los episodios tienen como máximo dos versiones de pesos de antigüedad), durante 860 pasos de 256 preguntas por 8 rollouts, en 4 nodos con 16 GPU.

El optimizador es Muon con tasa de aprendizaje 1e-4 para las matrices y grupos AdamW con las proporciones del preentrenamiento; la pérdida KL es 0,001 (estimador de baja varianza) respecto al arranque en caliente. Las preguntas de entrenamiento provienen de HotpotQA, NQ, 2WikiMultihopQA y MuSiQue, más conversaciones multiturno con seguimientos escritos por Claude (198.002 filas); en el 2 % de las preguntas se ocultan de la búsqueda los pasajes que contienen la respuesta para que "no lo sé" sea la respuesta correcta. La recompensa por pregunta es 1 por respuesta correcta (coincidencia exacta de la respuesta etiquetada o coincidencia suave PEDANTS a 0,5 con regla de solapamiento de palabras), 0 por no responder y -0,5 por respuesta incorrecta, menos 0,03 por cada búsqueda después de la primera, 0,1 por error de formato y 0,3 por responder sin buscar. Se aplica un filtro de corrección que sustituye grupos de preguntas cuyos 8 rollouts puntúan igual y omite las preguntas acertadas en los 8 intentos en sus siguientes extracciones (revisadas tras 3 omisiones). Además, en cada actualización se incorporan 32 conversaciones de chat de repetición (pérdida solo en tokens del asistente, peso 0,1) procedentes de 60.000 chats de la mezcla de entrenamiento de los modelos SFT, de los cuales aproximadamente el 37 % proviene de los conjuntos de seguridad WildJailbreak y WildGuardMix. El cómputo total hasta el paso 860 equivale al 4,8 % del cómputo de preentrenamiento del modelo base (convención 6ND, muestreo incluido). Los pasos 791-860 se reentrenaron desde el checkpoint del paso 790 del run original, con muestreo nuevo y ajustes idénticos, porque los pesos posteriores del run original se habían borrado.

## Capacidades

- Generación de texto y respuesta a preguntas con búsqueda: formula consultas a una herramienta de búsqueda BM25 sobre Wikipedia 2018 y responde con la información recuperada.
- Llamada a herramientas mediante un formato estructurado: emite tool_call con nombre "search" y argumentos de consulta; recibe los resultados en un turno de usuario tool_response con los 3 pasajes principales (título y primeras 100 palabras).
- Respuesta etiquetada: devuelve la respuesta dentro de exactamente una etiqueta answer, o una respuesta sin etiqueta cuando no encuentra la respuesta.
- Abstención calibrada: puede contestar "no lo sé" cuando los pasajes recuperados no contienen la respuesta, comportamiento entrenado explícitamente.
- Conversación multiturno: admite preguntas de seguimiento en turnos de usuario posteriores, con un máximo de 5 búsquedas por pregunta de usuario.
- Razonamiento multihop: entrenado con preguntas de HotpotQA, 2WikiMultihopQA y MuSiQue, que requieren encadenar varias búsquedas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Agente de preguntas y respuestas sobre Wikipedia: el modelo recibe la pregunta, lanza búsquedas BM25 y devuelve la respuesta etiquetada; es adecuado porque su entrenamiento RL está específicamente orientado a maximizar la precisión entre las preguntas que decide responder (68,1 % en dev).
- Sistemas que priorizan no alucinar: en flujos donde una respuesta incorrecta es más costosa que una abstención, su capacidad de decir "no lo sé" (responde solo el 55,5 % de las preguntas en dev) permite derivar el resto a un humano o a otra fuente.
- Investigación en aprendizaje por refuerzo para agentes: sirve como referencia reproducible de un pipeline GRPO con verl, recompensas por formato y corrección, filtro de corrección y repetición de chat, útil para estudiar estabilidad del entrenamiento y equilibrio cobertura-precisión.
- Evaluación de abstención y calibración: al contar con preguntas de respuesta oculta en el conjunto de desarrollo, se puede medir la tasa de abstención correcta frente a la de respuestas inventadas en un entorno controlado.
- Prototipado de asistentes documentales con recuperación: el patrón de tool_call y tool_response es directamente reutilizable para conectar el modelo a índices propios (por ejemplo, BM25 sobre documentación interna) y comparar su comportamiento con el de otros recuperadores.
- Estudio de conversaciones multiturno con seguimiento: los seguimientos escritos por Claude en el entrenamiento permiten analizar cómo el modelo mantiene el contexto de la pregunta original a lo largo de varios turnos dentro de la ventana de 4.096 tokens.
- Análisis de sesgos de razonamiento en agentes pequeños: al ser un modelo de 2,81 B, es viable ejecutar barridos de evaluación a gran escala en pocas GPU para estudiar cuándo cita hechos que ningún pasaje contiene.

## Benchmarks y rendimiento

Resultados en desarrollo (768 preguntas, 8 intentos cada una a temperatura 1), comparando el arranque en caliente con este checkpoint:

| Metrica | Arranque en caliente | Este modelo |
|---|---|---|
| Acierto en un intento (pass@1), % | 10,4 | 30,6 |
| Acierto en al menos uno de 8 intentos (pass@8), % | 30,7 | 41,7 |
| Acierto entre las preguntas que responde, % | 16,7 | 68,1 |
| Proporción de preguntas que responde, % | 83,3 | 55,5 |
| Chats reservados: NLL de tokens del asistente | 1,712 | 1,543 |
| Chats reservados: proporción con llamada de búsqueda, % | 20 | 0 |

El conjunto de desarrollo contiene 128 preguntas por fuente de HotpotQA, NQ, 2WikiMultihopQA, MuSiQue, conversaciones y preguntas con respuesta oculta, todas reservadas; "acierto" es la puntuación de respuesta de la recompensa de entrenamiento y "no lo sé" cuenta como no acertada. Los chats reservados son 128 conversaciones ordinarias que no requieren búsqueda. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,81 B de parámetros, en bf16 los pesos ocupan aproximadamente 5,6 GB, y en cuantizaciones de 8 y 4 bits bajarían a unos 2,8 GB y 1,4 GB respectivamente (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizó en 4 nodos con 16 GPU, lo que indica que el ajuste con GRPO requiere hardware de centro de datos; para inferencia, una GPU de consumo con suficiente VRAM debería bastar, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización, si bien no hay confirmación del autor.
- Opciones de despliegue: no se documentan; al ser un modelo de la familia Llama con safetensors, es compatible con los runners habituales (llama.cpp, Ollama, vLLM, TGI) previa conversión, pero el formato de tool_call y las etiquetas de respuesta requieren un manejo específico del prompt.
- Latencia y throughput: no disponibles. Cada pregunta puede implicar hasta 5 búsquedas y la conversación completa debe caber en 4.096 tokens, lo que condiciona el coste por interacción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1pp-2.81b-v2-raw-search-rl-abstain | 2,81 B | 4.096 | Agente de búsqueda con GRPO y abstención | other | Hugging Face (52 descargas) |
| Raghav-Singhal/1pp-2.81b-v2-raw-sft (modelo base) | 2,81 B | No disponible | SFT sobre el que se construye este checkpoint | No disponible | Hugging Face |
| Search-R1 (familia de referencia del corpus) | No disponible | No disponible | Agentes de búsqueda entrenados con RL sobre Wikipedia 2018 | No disponible | No disponible |

La comparación directa con otros agentes de búsqueda de tamaño similar no está disponible en la información proporcionada; el propio autor compara únicamente contra su arranque en caliente y menciona una comparación de seis modelos (asst, raw, ua; repetición de chat con y sin rechazos) evaluados en el mismo paso 860, sin publicar aquí sus cifras.

## Limitaciones y advertencias

- Las respuestas de "no lo sé" son formulaicas ("None of these passages mention ..."), lo que puede resultar poco natural en producción y delatar el patrón de abstención.
- El razonamiento a veces cita hechos que ningún pasaje contiene, incluso cuando la respuesta final es correcta; no debe tratarse la cadena de razonamiento como evidencia verificada.
- Es un checkpoint de investigación y no está ajustado para seguridad más allá del SFT del modelo base; no se recomienda su uso directo en entornos de producción sensibles.
- La ventana de contexto es de 4.096 tokens para toda la conversación, incluidos los pasajes recuperados, lo que limita la profundidad de las cadenas de búsqueda y el historial multiturno.
- El máximo es de 5 búsquedas por pregunta de usuario; preguntas que requieran más recuperaciones no podrán resolverse.
- Solo responde el 55,5 % de las preguntas en el conjunto de desarrollo, por lo que la cobertura es limitada frente a modelos que siempre contestan.
- La licencia es "other" y no se detallan sus términos en la información disponible; es imprescindible revisar el repositorio antes de cualquier uso comercial.
- No se documentan los idiomas soportados; el entrenamiento se realizó sobre corpus y conversaciones en inglés, por lo que el rendimiento en castellano es incierto.
- Los resultados de los pasos 791-860 provienen de un reentrenamiento parcial desde el paso 790, no del run original completo, lo que conviene tener en cuenta al reproducir experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jkminder/1pp-2.81b-v2-raw-search-rl-abstain
- Modelo base (SFT): https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-raw-sft
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la búsqueda web realizada.
