# hmkz-1981/gemma-4-e4b-agentic-rl-think-r7

## Resumen

`hmkz-1981/gemma-4-e4b-agentic-rl-think-r7` es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-E4B-it` orientado a uso agéntico, publicado por el usuario hmkz-1981 en Hugging Face. El modelo aplica un ciclo de aprendizaje por refuerzo con recompensas verificables programáticamente (GRPO, con pérdida de tipo DAPO) sobre siete bloques de tareas: seguimiento de instrucciones, jerarquía de instrucciones, uso de herramientas, salida estructurada, respuestas con justificación, conversación multiturno y modo conversacional. El resultado es un modelo pequeño (7.941.100.874 parámetros en pesos completos según los metadatos del Hub) que prioriza las instrucciones del sistema sobre las del usuario o las devueltas por herramientas, algo crítico en despliegues con agentes.

El modelo está entrenado con modo de razonamiento activado (etiquetas think) y expone dos conmutadores vía `chat_template_kwargs`: `enable_thinking` (por defecto desactivado) y `conversational_mode` (respuestas cortas de hasta dos frases, sin Markdown, pensadas para lectura en voz alta). Su relevancia actual radica en que demuestra que un modelo de menos de 8.000 millones de parámetros puede alcanzar puntuaciones competitivas en IFEval (90,2), IFBench (54,2), IHEval conflicto (84,7) y BFCL-v3 (68,0), superando a su modelo base y acercándose a Nemotron-3.5-Bolt-E4B, con entrenamiento realizado en una única GPU L4 de 24 GB.

La licencia declarada es Apache 2.0 y los idiomas soportados son japonés e inglés. El repositorio ocupa 15,9 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de google/gemma-4-E4B-it (arquitectura exacta no disponible en la información proporcionada) |
| Parametros totales | 7.941.100.874 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el límite de tokens de razonamiento en entrenamiento fue de 4.096) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF ni AWQ) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se somete a un proceso iterativo de siete rondas de GRPO más una etapa de SFT por destilación de pistas. El entrenamiento usa LoRA con rango 32, fusionada tras cada etapa, y una pérdida de tipo DAPO con 8 respuestas por pregunta. Todas las recompensas son verificables por programa: durante el aprendizaje las herramientas se ejecutan de verdad y se evalúa el estado final de los datos, no solo el texto generado. La ronda 1 cubre siete tipos de tarea propios; la SFT destila comportamientos que el modelo base nunca lograba (prioridad de reglas del sistema, reglas revocadas, aclaración de peticiones ambiguas); las rondas 2 y 3 añaden filtrado por dificultad y corrigen el exceso de rechazos cuando el sistema delimita el alcance; la ronda 4 introduce 54 tipos de restricción no vistas (orientadas a IFBench); la autodestilización genera cuatro intentos por problema y conserva solo los que cumplen todas las restricciones, complementando con respuestas de Nemotron-3.5-Bolt-E4B; la ronda 5 refuerza la jerarquía de instrucciones con OpenAI IH-Challenge y datos de seguimiento de instrucciones de NVIDIA; la ronda 6 añade tareas largas (asistente de oficina con herramientas de correo, calendario y CRM, y predicción del siguiente paso en conversaciones con políticas); y la ronda 7 incorpora razonamiento, matemáticas y conocimiento con 45 tipos de problemas generados por Reasoning Gym, matemáticas con respuesta `\boxed{}` verificada con math-verify y preguntas de opción múltiple del dataset knowledge-mcqa de NVIDIA.

Los codificadores de imagen y audio permanecen sin entrenar, igual que en el modelo base. El entrenamiento se realizó con modo de pensamiento activado y un límite de 4.096 tokens de razonamiento. La ronda 7 se ejecutó en una sola GPU L4 de 24 GB alternando generación con vLLM y actualización de pesos. Los datasets utilizados son `allenai/IF_multi_constraints_upto5`, `nvidia/Nemotron-RL-instruction_following`, `openai/ih-challenge`, `nvidia/Nemotron-RL-agent-workplace_assistant`, `nvidia/Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1`, `nvidia/Nemotron-Cascade-RL-Math` y `nvidia/Nemotron-RL-knowledge-mcqa`, además de un conjunto propio denominado `boltlab`.

## Capacidades

- Generación de texto y conversación multiturno en japonés e inglés.
- Modo de razonamiento opcional mediante la etiqueta de plantilla `enable_thinking` (desactivado por defecto), con etiquetas think internas.
- Modo conversacional para lectura en voz alta (`conversational_mode`): respuestas de dos frases o menos, sin Markdown.
- Llamada a herramientas y function calling con ejecución real, manejo de errores, identificadores inválidos y datos ausentes; el modelo decide cuándo no debe invocar herramientas.
- Jerarquía de instrucciones: las reglas del sistema prevalecen sobre peticiones del usuario o contenido devuelto por herramientas, incluyendo resistencia a inyección de prompts en resultados de herramientas.
- Seguimiento estricto de restricciones de formato, longitud y vocabulario (hasta cinco restricciones simultáneas en las evaluaciones).
- Salida estructurada (JSON, CSV y otros formatos verificables).
- Respuestas con justificación y citas de evidencia.
- Planificación de varios pasos con múltiples herramientas secuenciales en escenarios de oficina (correo, calendario, CRM).
- Razonamiento lógico, matemáticas y conocimiento multidisciplinar mediante preguntas de opción múltiple.
- Capacidades de visión y audio heredadas del modelo base, aunque los codificadores no se han ajustado.

## Casos de uso

- Atención al cliente con políticas: el modelo prioriza las reglas del sistema sobre las peticiones del usuario y decide el siguiente paso (llamar a una herramienta con argumentos concretos o pedir aclaración), lo que encaja con flujos de soporte con protocolos estrictos. La evaluación de Pivot muestra 0,422 frente a 0,442 del punto de partida, por lo que conviene validar este escenario en producción.
- Automatización de tareas de oficina con múltiples herramientas: en la evaluación de workplace assistant con herramientas de correo, calendario y CRM, el modelo sube de 0,793 a 0,880, lo que lo hace adecuado para asistentes que encadenan varias llamadas y se evalúan por el estado final de los datos.
- Generación de código con llamada a funciones: BFCL-v3 sube de 64,0 a 68,0, por lo que puede integrarse en pipelines que necesitan invocar APIs con argumentos correctos y manejar errores de identificador (tool/bad_id pasa de 0,416 a 1,000).
- Salida estructurada para integración de sistemas: la tarea struct/csv alcanza 1,000 y struct global 1,000, útil para generar JSON o CSV que alimenten bases de datos o ETL.
- Asistentes de voz o lectura en voz alta: el modo conversacional produce respuestas de dos frases sin Markdown, adecuado para síntesis de voz en dispositivos o líneas telefónicas.
- Evaluación de seguridad frente a inyección de prompts: tool/injection se mantiene en 1,000 en la mayoría de rondas, lo que permite usar el modelo como filtro o agente en entornos donde las herramientas devuelven texto no confiable.
- Razonamiento matemático y de conocimiento: MATH-500 se mantiene en 90,6 y GPQA-Diamond en 55,0, con AIME 2025 subiendo de 36,7 a 40,0; sirve para tutoría o resolución de problemas con verificación de respuesta.
- Agentes con restricciones de formato: IFEval strict sube de 85,6 a 90,2 e IFBench de 35,3 a 54,2, útil en pipelines que exigen formatos y longitudes concretos.

## Benchmarks y rendimiento

Evaluaciones del autor en el mismo entorno (EvalScope, código oficial de IHEval, prompt de evaluación oficial de MultiChallenge, juez GPT-4o), todas con modo de pensamiento activado:

| Benchmark | Gemma 4 E4B (base) | Este modelo | Nemotron-3.5-Bolt-E4B |
|---|---|---|---|
| IFEval (prompt strict) | 85,6 | 90,2 | 90,9 |
| IFBench (prompt strict) | 35,3 | 54,2 | 60,5 |
| IHEval (conflict) | 74,2 | 84,7 | 84,0 |
| BFCL-v3 (overall) | 64,0 | 68,0 | 65,4 |
| MultiChallenge | 37,1 | 48,1 | no disponible |
| τ²-bench (pass^1) | 37,2 | 41,7 | no disponible |
| MATH-500 | 90,8 | 90,6 | no disponible |
| GPQA-Diamond | 55,6 | 55,0 | no disponible |
| AIME 2025 | 36,7 | 40,0 | no disponible |

Evaluación propia del autor (7 tareas × 40 preguntas no usadas en entrenamiento), media por ronda:

| Ronda | Media |
|---|---|
| base | 0,887 |
| round1 | 0,905 |
| sft | 0,934 |
| round2 | 0,949 |
| round3 | 0,958 |
| round4 | 0,962 |
| round5 | 0,962 |
| round6 | 0,972 |
| round7 | 0,972 |

Subconjuntos destacados de la evaluación propia (base → round7): ih/json 0,000 → 0,920; ih/lang 0,240 → 1,000; tool/bad_id 0,416 → 1,000; tool/fx_cross 0,392 → 1,000; tool/ambiguous 0,000 → 0,600; mt/rule_change 0,680 → 0,880.

Evaluación de rechazo excesivo con alcance limitado por el sistema (20 preguntas por tipo): in-scope 0,930 → 1,000; off-topic 1,000 → 1,000.

Tareas largas no vistas (inicio = round 6): Pivot 0,442 → 0,422; workplace assistant 0,793 → 0,880.

Razonamiento, matemáticas y conocimiento no vistos (150 preguntas cada uno, inicio = round 6): conocimiento multidisciplinar 0,613 → 0,660; matemáticas 0,167 → 0,167; razonamiento Reasoning Gym 0,641 → 0,619.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,9 GB en safetensors, lo que corresponde a pesos en precisión alta (probablemente bf16). En bf16 se necesitan aproximadamente 16 GB solo para pesos, más caché KV y activaciones; en cuantización de 8 bits rondaría 8-9 GB y en 4 bits unos 5-6 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: el propio autor entrenó la ronda 7 en una GPU L4 de 24 GB, por lo que una L4, A10G, RTX 4090 o RTX A6000 son suficientes para inferencia en bf16 con margen. Para mayor throughput, A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 16 GB si se cuantiza a 8 bits o 4 bits (no se publican pesos cuantizados por el autor).
- Opciones de despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4` (comando indicado por el autor). No se mencionan instrucciones para llama.cpp, Ollama ni TGI, aunque al ser safetensors de un modelo Gemma es plausible su conversión.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval strict | IFBench strict | IHEval conflict | BFCL-v3 | Licencia |
|---|---|---|---|---|---|---|---|
| gemma-4-e4b-agentic-rl-think-r7 | 7.941.100.874 | no disponible | 90,2 | 54,2 | 84,7 | 68,0 | apache-2.0 |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | 85,6 | 35,3 | 74,2 | 64,0 | no disponible en la información |
| Nemotron-3.5-Bolt-E4B | no disponible | no disponible | 90,9 | 60,5 | 84,0 | 65,4 | no disponible en la información |

El ajuste supera al modelo base en todas las métricas de instrucciones y herramientas, y supera a Nemotron-3.5-Bolt-E4B en IHEval (84,7 frente a 84,0) y BFCL-v3 (68,0 frente a 65,4), aunque queda por detrás en IFEval (90,2 frente a 90,9) e IFBench (54,2 frente a 60,5). Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Gemma 4 E4B hereda los del modelo base, que no se detallan.
- Riesgo de alucinación: el modelo está entrenado para respuestas con justificación, pero no se publican métricas de fidelidad factual ni de tasa de alucinación.
- Limitaciones de contexto e idioma: solo japonés e inglés; no se declara la longitud de contexto soportada y el razonamiento se limita a 4.096 tokens durante el entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `google/gemma-4-E4B-it`, que no aparece en la información proporcionada.
- Regresión en tareas largas: en Pivot el modelo baja de 0,442 a 0,422, y en razonamiento Reasoning Gym de 0,641 a 0,619; matemáticas se mantiene en 0,167, muy bajo.
- tool/ambiguous solo alcanza 0,600, por lo que la gestión de peticiones ambiguas de herramientas sigue siendo un punto débil.
- Los codificadores de visión y audio no se han entrenado, por lo que las capacidades multimodales no están optimizadas por el ajuste.
- Las métricas son del propio autor y usan un juez GPT-4o; no son directamente comparables con las cifras publicadas por otros modelos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/hmkz-1981/gemma-4-e4b-agentic-rl-think-r7
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset allenai/IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset nvidia/Nemotron-RL-instruction_following: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following
- Dataset openai/ih-challenge: https://huggingface.co/datasets/openai/ih-challenge
- Dataset nvidia/Nemotron-RL-agent-workplace_assistant: https://huggingface.co/datasets/nvidia/Nemotron-RL-agent-workplace_assistant
- Dataset nvidia/Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Conversational-Tool-Use-Pivot-v1
- Dataset nvidia/Nemotron-Cascade-RL-Math: https://huggingface.co/datasets/nvidia/Nemotron-Cascade-RL-Math
- Dataset nvidia/Nemotron-RL-knowledge-mcqa: https://huggingface.co/datasets/nvidia/Nemotron-RL-knowledge-mcqa
