# hmkz-1981/gemma-4-e4b-agentic-rl-think-r6

## Resumen

gemma-4-e4b-agentic-rl-think-r6 es un ajuste fino del modelo google/gemma-4-E4B-it, desarrollado por el usuario hmkz-1981, orientado a tareas de agente: seguimiento de instrucciones, jerarquia de instrucciones, uso de herramientas y salida estructurada. El modelo parte de la base multimodal Gemma 4 E4B (7.941.100.874 parametros segun los pesos safetensors publicados) y aplica un pipeline de post-entrenamiento por refuerzo (GRPO con perdida tipo DAPO) combinado con destilacion por pistas y autodestilacion, en seis rondas sucesivas mas una fase SFT intermedia.

La motivacion es concreta: mejorar en un modelo pequeno comportamientos que la base no domina de forma fiable, como priorizar las instrucciones del sistema frente a las del usuario o de las respuestas de herramientas, no invocar herramientas cuando no hace falta, respetar restricciones de formato y longitud, y gestionar conversaciones multi-turno con reglas que cambian. El autor reporta mejoras medibles en IFEval, IFBench, IHEval, BFCL-v3 y MultiChallenge respecto a la base, con resultados cercanos a Nemotron-3.5-Bolt-E4B en varias de esas pruebas.

El modelo esta publicado con licencia Apache-2.0, soporta japones e ingles, y expone modos de conversacion y de razonamiento (thinking) configurables por peticion. Su tamano lo hace desplegable en una sola GPU de gama alta de consumo con cuantizacion, lo que resulta relevante para prototipos de agentes y pipelines de herramientas en produccion ligera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B; codificadores de imagen y audio sin reentrenar) |
| Parametros totales | 7.941.100.874 (7,94 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors se puede cuantizar a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Google Gemma 4 E4B, un transformer de aproximadamente 7,94 mil millones de parametros con capacidad multimodal (la model card menciona codificadores de imagen y audio que se mantienen congelados, es decir, no se entrenaron en este ajuste). El ajuste se aplica mediante LoRA con rango 32, fusionada tras cada etapa, y el entrenamiento se realiza en modo thinking, con 8 respuestas por pregunta y perdida de tipo DAPO.

El pipeline de post-entrenamiento consta de seis rondas de GRPO intercaladas con fases de SFT. La ronda 1 entrena siete tareas propias (seguimiento de instrucciones, jerarquia, uso de herramientas, salida estructurada, respuestas con justificacion, multi-turno y modo conversacional) con recompensas verificadas programaticamente y ejecucion real de herramientas. La fase SFT usa destilacion por pistas para comportamientos que la base nunca lograba (prioridad de reglas del sistema, reglas revocadas, aclaracion de peticiones ambiguas). Las rondas 2 y 3 continuan con filtrado por dificultad y anaden entrenamiento para evitar rechazos excesivos cuando el sistema delimita el alcance. La ronda 4 introduce 54 tipos de restricciones no vistas, seguida de una autodestilacion que filtra solo respuestas que cumplen todas las restricciones (con Nemotron-3.5-Bolt-E4B como profesor en los casos fallidos). La ronda 5 refuerza la jerarquia de instrucciones con OpenAI IH-Challenge y datos de NVIDIA, y la ronda 6 entrena tareas largas de agente: uso multietapa de herramientas de oficina (workplace assistant) y prediccion del siguiente paso en conversaciones con politica (Pivot).

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento explicito opcional mediante etiquetas think, activable por peticion (`enable_thinking`).
- Seguimiento estricto de instrucciones: formato, longitud, uso de palabras y restricciones multiples (hasta cinco restricciones combinadas).
- Jerarquia de instrucciones: prioriza las reglas del sistema sobre peticiones del usuario y sobre contenido de resultados de herramientas, incluida la resistencia a inyeccion de prompts.
- Uso de herramientas (tool calling / function calling) con manejo de errores, identificadores invalidos y deteccion de llamadas innecesarias.
- Razonamiento multi-paso y agentes: tareas de oficina con multiples herramientas (correo, calendario, CRM) y prediccion del siguiente paso en conversaciones con politica.
- Salida estructurada: generacion de JSON, CSV y otros formatos validables.
- Respuestas con justificacion (grounded answers) y multi-turno con reglas que cambian y persistencia de instrucciones.
- Modo conversacional (`conversational_mode`) para respuestas cortas orientadas a lectura en voz alta (maximo dos frases, sin Markdown).
- Capacidades de vision y audio heredadas de la base, aunque los codificadores no se reentrenaron.

## Casos de uso

- Atencion al cliente automatizada con politica: el modelo predice el siguiente paso en una conversacion (que herramienta invocar con que argumentos o que aclaracion pedir al usuario), lo que encaja con el entrenamiento de la ronda 6 sobre el dataset Pivot de NVIDIA.
- Agente de oficina multietapa: gestion de correo, calendario y CRM encadenando varias llamadas a herramientas y verificando el estado final de los datos, gracias al entrenamiento con workplace_assistant.
- Asistente con herramientas en produccion: integracion en pipelines donde el modelo debe decidir cuando NO llamar a una herramienta y cuando recuperarse de errores o identificadores invalidos, comportamiento entrenado explicitamente (tool/no_tool y tool/bad_id).
- Cumplimiento estricto de formato en generacion de datos: produccion de JSON, CSV y respuestas con restricciones de longitud o vocabulario, util para rellenar plantillas y validar con esquemas.
- Defensa frente a inyeccion de prompts: despliegues donde el contenido de herramientas o documentos no es fiable y el modelo debe mantener las reglas del sistema por encima de instrucciones embebidas.
- Chatbot de lectura en voz alta: uso del modo conversacional para respuestas de dos frases sin Markdown en asistentes de voz o altavoces.
- Evaluacion de agentes y generacion de trayectorias: modelo pequeno y desplegable en una GPU para generar trayectorias de herramientas y datos sinteticos de entrenamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos en un entorno comun (EvalScope, codigo oficial de IHEval, prompt de puntuacion oficial de MultiChallenge, juez GPT-4o), con thinking activado y reejecutados para los modelos comparados. No son directamente comparables con las cifras publicadas por cada modelo.

| Benchmark | Gemma 4 E4B (base) | Este modelo | Nemotron-3.5-Bolt-E4B |
|---|---|---|---|
| IFEval (prompt strict) | 85,6 | 90,9 | 90,9 |
| IFBench (prompt strict) | 35,3 | 51,0 | 60,5 |
| IHEval (conflict) | 74,2 | 84,1 | 84,0 |
| BFCL-v3 (overall) | 64,0 | 66,9 | 65,4 |
| MultiChallenge | 37,1 | 44,9 | no disponible |
| tau2-bench (pass^1) | no disponible | 41,0 | no disponible |
| MATH-500 | 90,8 | 90,8 | no disponible |
| AIME 2025 | 36,7 | 40,0 | no disponible |

Evaluacion propia del autor (7 tareas x 40 preguntas no usadas en entrenamiento), media por ronda: base 0,887; round1 0,905; sft 0,934; round2 0,949; round3 0,958; round4 0,962; round5 0,962; round6 0,972. Destacan tool (0,755 base a 1,000 en round6), ih (0,675 a 0,975) y struct (0,948 a 1,000). En tareas largas no vistas, Pivot pasa de 0,387 a 0,453 y workplace assistant de 0,620 a 0,820. En la prueba de rechazo excesivo con alcance delimitado por sistema, in-scope sube de 0,930 a 1,000 y off-topic se mantiene en 1,000.

## Requisitos de hardware

- VRAM estimada: en BF16, unos 16 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits, aproximadamente 8-9 GB; en 4 bits, en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16 con contexto amplio; RTX 3090/4080 o superiores para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion (RTX 4090 en BF16 justo, 3090/4080 en 8 bits, GPUs de 8 GB en 4 bits con contexto reducido).
- Despliegue: vLLM es la opcion documentada por el autor (`vllm serve ... --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`); tambien son viables llama.cpp, Ollama y TGI previa conversion a GGUF u otros formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (strict) | IFBench (strict) | BFCL-v3 | Licencia |
|---|---|---|---|---|---|---|
| gemma-4-e4b-agentic-rl-think-r6 | 7,94 mil M | no disponible | 90,9 | 51,0 | 66,9 | Apache-2.0 |
| google/gemma-4-E4B-it (base) | 7,94 mil M | no disponible | 85,6 | 35,3 | 64,0 | Gemma (terminos propios) |
| Nemotron-3.5-Bolt-E4B | no disponible | no disponible | 90,9 | 60,5 | 65,4 | OpenMDW |

El modelo iguala a Nemotron-3.5-Bolt-E4B en IFEval, queda por debajo en IFBench (51,0 frente a 60,5) y por encima en BFCL-v3 (66,9 frente a 65,4). Frente a la base, mejora en todas las pruebas de instrucciones y agentes manteniendo MATH-500. La ventaja practica frente a la base es la licencia Apache-2.0 declarada en este ajuste, aunque conviene verificar los terminos heredados de Gemma.

## Limitaciones y advertencias

- Solo soporta japones e ingles de forma declarada; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion inherente a un modelo de 8 mil millones de parametros; las respuestas con justificacion no eliminan ese riesgo.
- En tool/ambiguous el rendimiento es bajo (0,440 en round6), por lo que la aclaracion de peticiones ambiguas sigue siendo un punto debil.
- En tool/injection se observa una caida en la ultima ronda (de 1,000 a 0,880), lo que sugiere cierta regresion en resistencia a inyeccion tras la ronda 6.
- Los codificadores de vision y audio no se entrenaron; las capacidades multimodales no se han optimizado en este ajuste.
- Los benchmarks son autoinformados por el autor y medidos con un juez GPT-4o; no hay evaluacion independiente.
- El autor advierte que las cifras no son comparables con las publicadas por cada modelo por diferencias de entorno.
- Verificar la compatibilidad de la licencia Apache-2.0 declarada con los terminos de la base Gemma antes de uso comercial.
- El modelo se creo en diciembre de 2026 y no tiene descargas ni validacion de la comunidad; tratarlo como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-r6
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset allenai/IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset nvidia/Nemotron-RL-instruction_following: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following
- Dataset openai/ih-challenge: https://huggingface.co/datasets/openai/ih-challenge
- Dataset nvidia/Nemotron-RL-agent-workplace_assistant: https://huggingface.co/datasets/nvidia/Nemotron-RL-agent-workplace_assistant
- Dataset nvidia/Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1
- Modelo profesor NVIDIA-Nemotron-3.5-Bolt-E4B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Repositorio allenai/open-instruct (evaluador IFEvalG): https://github.com/allenai/open-instruct
- Entorno NVIDIA-NeMo/Gym (workplace_assistant): https://github.com/NVIDIA-NeMo/Gym
