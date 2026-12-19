# hmkz-1981/gemma-4-e4b-agentic-rl-think-r6

## Resumen

`hmkz-1981/gemma-4-e4b-agentic-rl-think-r6` es un ajuste fino (post-entrenamiento) del modelo base `google/gemma-4-E4B-it` de Google, desarrollado por el usuario hmkz-1981. El objetivo es especializar un modelo compacto de aproximadamente 7,94 mil millones de parámetros en tareas de agente: seguimiento estricto de instrucciones, respeto de la jerarquía de instrucciones (priorizar las del sistema sobre las del usuario o de resultados de herramientas), uso de herramientas con recuperación de errores y razonamiento multi-paso.

El entrenamiento combina GRPO (Group Relative Policy Optimization) en seis rondas con SFT por destilación de pistas y autodestilación, usando recompensas verificables programáticamente. El modelo soporta japonés e inglés, licencia Apache 2.0 y se distribuye en formato safetensors (tamaño del repositorio: 15,9 GB).

Su relevancia radica en que demuestra que un modelo de tamaño pequeño puede alcanzar un rendimiento competitivo en tareas agénticas e instruccionales frente a alternativas como Nemotron-3.5-Bolt-E4B, con mejoras notables en IFEval (90,9), IFBench (51,0), IHEval (84,1) y BFCL-v3 (66,9) respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B) |
| Parametros totales | 7.941.100.874 (~7,94 mil millones) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-E4B-it |
| Metodo de ajuste | LoRA (r=32), GRPO + SFT (destilacion de pistas y autodestilacion) |
| Modos de inferencia | thinking (opcional), conversational_mode (opcional) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer de la familia Gemma 4 con aproximadamente 7,94 mil millones de parametros. No se especifica si la variante E4B emplea una arquitectura MoE o densa; la model card no lo detalla. Los encoders de imagen y audio se mantienen intactos respecto al modelo base (no se entrenaron), por lo que las capacidades multimodales del base se conservan sin ajuste especifico.

El post-entrenamiento se realizo en seis rondas de GRPO combinadas con fases de SFT. La ronda 1 entreno con siete tipos de tareas propias (seguimiento de instrucciones, jerarquia de instrucciones, uso de herramientas, salida estructurada, respuestas con justificacion, multi-turno y conversacion), con recompensas verificadas programaticamente y ejecucion real de herramientas durante el entrenamiento. La fase SFT uso destilacion de pistas para ensenar comportamientos que el modelo base no lograba (priorizar reglas del sistema, obedecer reglas revocadas, pedir aclaracion ante solicitudes ambiguas). Las rondas 2 y 3 continuaron con GRPO y filtrado por dificultad; la ronda 3 anadio practica para evitar rechazos excesivos cuando el sistema delimita el alcance. La ronda 4 introdujo 54 tipos de restricciones no vistas (orientado a IFBench). La autodestilacion uso SFT con respuestas que cumplian todas las restricciones, incluyendo respuestas del modelo Nemotron-3.5-Bolt-E4B como profesor en casos dificiles. Las rondas 5 y 6 anadieron datos de OpenAI IH-Challenge y NVIDIA (instruccion following, workplace assistant, Pivot). Se uso perdida tipo DAPO, 8 respuestas por pregunta y aprendizaje con modo thinking activado.

## Capacidades

- Generacion de texto en japones e ingles con modo thinking opcional (activado mediante `{"enable_thinking": true}` en `chat_template_kwargs`).
- Seguimiento estricto de instrucciones: formato, longitud, uso de palabras y restricciones multiples (hasta 5 restricciones simultaneas en los datos de entrenamiento).
- Jerarquia de instrucciones: prioriza las instrucciones del sistema sobre las del usuario y sobre las contenidas en resultados de herramientas.
- Uso de herramientas (tool calling / function calling) con recuperacion de errores, manejo de identificadores invalidos y solicitud de aclaracion ante peticiones ambiguas.
- Razonamiento multi-paso y ejecucion de cadenas de herramientas (multi-step tool use).
- Salida estructurada (JSON, CSV) y respuestas con justificacion.
- Conversacion multi-turno con persistencia de reglas y adaptacion a cambios de reglas.
- Modo conversacional (`{"conversational_mode": true}`): respuestas cortas (2 frases o menos, sin Markdown) orientadas a lectura en voz alta.
- Capacidades multimodales heredadas del modelo base (imagen y audio), aunque los encoders no fueron ajustados.
- Razonamiento matematico (MATH-500: 90,8; AIME 2025: 40,0).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno respetando reglas del sistema (politicas de la empresa) y priorizandolas sobre peticiones del usuario, con capacidad de pedir aclaracion cuando la solicitud es ambigua (evaluado en tareas `tool/ambiguous` y `mt/persist`).
- Agentes de oficina con herramientas: ejecucion de cadenas de herramientas sobre correo, calendario y CRM, con verificacion del estado final de los datos (evaluado en workplace assistant: 0,820 frente a 0,620 del base).
- Generacion de codigo y salida estructurada en pipelines: produce JSON y CSV validos (struct/csv: 1,000) y sigue restricciones de formato, adecuado para integracion en flujos automatizados donde la salida debe ser parseable.
- Asistentes con jerarquia de permisos: escenarios donde las instrucciones del sistema deben prevalecer sobre inyecciones de prompt en resultados de herramientas (tool/injection: 0,880; IHEval conflict: 84,1).
- Razonamiento matematico asistido: resolucion de problemas de competicion con modo thinking activado (MATH-500: 90,8; AIME 2025: 40,0).
- Asistentes de voz o lectura: el modo conversacional genera respuestas de 2 frases sin Markdown, apto para sintesis de voz en interfaces habladas.
- Evaluacion de agentes en entornos simulados: util como modelo de referencia para investigacion en RL agéntico y seguimiento de instrucciones, dado que el autor publica evaluaciones por ronda y tarea.

## Benchmarks y rendimiento

Resultados comparativos publicados en la model card (evaluados con EvalScope, codigo oficial de IHEval y prompt de evaluacion oficial de MultiChallenge; evaluador GPT-4o; todos medidos en modo thinking):

| Benchmark | Gemma 4 E4B (base) | Este modelo | Nemotron-3.5-Bolt-E4B |
|---|---|---|---|
| IFEval (prompt strict) | 85,6 | 90,9 | 90,9 |
| IFBench (prompt strict) | 35,3 | 51,0 | 60,5 |
| IHEval (conflict) | 74,2 | 84,1 | 84,0 |
| BFCL-v3 (overall) | 64,0 | 66,9 | 65,4 |
| MultiChallenge | 37,1 | 44,9 | no disponible |
| tau2-bench (pass^1) | 37,2 | 41,0 | no disponible |
| MATH-500 | 90,8 | 90,8 | no disponible |
| GPQA-Diamond | 55,6 | 48,5 | no disponible |
| AIME 2025 | 36,7 | 40,0 | no disponible |

Evaluacion propia del autor (7 tareas x 40 preguntas no usadas en entrenamiento), media por ronda de entrenamiento:

| Etapa | Media |
|---|---|
| base | 0,887 |
| round1 | 0,905 |
| sft | 0,934 |
| round2 | 0,949 |
| round3 | 0,958 |
| round4 | 0,962 |
| round5 | 0,962 |
| round6 | 0,972 |

Evaluaciones focalizadas (25 preguntas por tipo) destacadas: `ih/json` pasa de 0,000 (base) a 0,920 (round6); `ih/lang` de 0,240 a 0,840; `tool/ambiguous` de 0,000 a 0,440; `tool/fx_cross` de 0,392 a 0,968. Prueba de rechazo excesivo: in-scope 0,930 (base) frente a 1,000 (entrenado); off-topic 1,000 en ambos. Tareas largas no vistas en entrenamiento: Pivot 0,387 a 0,453; workplace assistant 0,620 a 0,820.

Nota del autor: los valores no son directamente comparables con las cifras publicadas por cada modelo debido a diferencias en el entorno de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de ~7,94 mil millones de parametros: en BF16 se requieren aproximadamente 16 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 8 GB; en 4 bits, unos 4-5 GB (estimaciones genericas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; por tamano, un modelo de ~8B en cuantizacion de 4 bits podria caber en GPUs de consumo con 8-12 GB, pero no hay datos del autor.
- Opciones de despliegue: vLLM, con los argumentos `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | IFBench | IHEval | BFCL-v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| gemma-4-e4b-agentic-rl-think-r6 | ~7,94 B | no disponible | 90,9 | 51,0 | 84,1 | 66,9 | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | ~7,94 B | no disponible | 85,6 | 35,3 | 74,2 | 64,0 | Apache 2.0 (segun el ajuste) | Hugging Face |
| Nemotron-3.5-Bolt-E4B | no disponible | no disponible | 90,9 | 60,5 | 84,0 | 65,4 | OpenMDW | Hugging Face |

El modelo supera al base en todas las metricas de instrucciones y agentes, y supera a Nemotron-3.5-Bolt-E4B en IHEval (84,1 frente a 84,0) y BFCL-v3 (66,9 frente a 65,4), aunque queda por debajo en IFBench (51,0 frente a 60,5). En tareas de conocimiento general, GPQA-Diamond cae respecto al base (48,5 frente a 55,6), lo que sugiere un intercambio entre capacidades agénticas y conocimiento.

## Limitaciones y advertencias

- Caida en GPQA-Diamond (55,6 a 48,5) y ligera caida en tareas de seguimiento de instrucciones basicas en algunas rondas (`if` pasa de 0,968 en base a 0,953 en round6), indicando posible olvido catastrofico parcial.
- El rendimiento en `tool/ambiguous` es bajo (0,440), por lo que la gestion de solicitudes ambiguas sigue siendo un punto debil.
- El rendimiento en Pivot (0,453) y en tareas largas no vistas es limitado; no es adecuado para cadenas de herramientas muy largas sin validacion adicional.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, existe riesgo en tareas de conocimiento factual.
- Idiomas: solo japones e ingles; no hay soporte documentado para espanol ni otros idiomas.
- Encoders de imagen y audio sin ajuste: las capacidades multimodales no fueron entrenadas y su rendimiento en tareas agénticas multimodales no esta validado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Google y conviene verificar los terminos heredados de Gemma 4.
- Los benchmarks publicados usan un entorno distinto al de las cifras oficiales de cada modelo; no son directamente comparables.
- El modelo fue entrenado con modo thinking; el modo sin thinking (por defecto) puede rendir peor en tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-r6
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset allenai/IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Repositorio allenai/open-instruct (evaluador IFEvalG): https://github.com/allenai/open-instruct
- Dataset nvidia/Nemotron-RL-instruction_following: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following
- Dataset openai/ih-challenge: https://huggingface.co/datasets/openai/ih-challenge
- Modelo profesor nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Dataset nvidia/Nemotron-RL-agent-workplace_assistant: https://huggingface.co/datasets/nvidia/Nemotron-RL-agent-workplace_assistant
- Entorno NVIDIA-NeMo/Gym: https://github.com/NVIDIA-NeMo/Gym
