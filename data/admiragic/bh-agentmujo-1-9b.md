# admiragic/bh-agentmujo-1-9b

## Resumen

BH-AgentMujo-1-9B es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) especializado en function calling y operaciones de sistema en bosnio. Lo desarrolla el colectivo BH-Language-AI (Kolektiv d.o.o.) y se construye mediante ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-9B, un transformer denso de 32 capas, dimensión oculta 4096 y vocabulario de 248.320 tokens. Su propósito es actuar como capa de propuesta de herramientas dentro de una arquitectura de agente denominada AgentMujo, donde el modelo emite llamadas a herramientas en formato legible por máquina y un Policy Engine externo decide si se ejecutan sobre Linux.

El modelo resuelve un problema concreto: disponer de un agente capaz de operar en bosnio dialectal con llamadas a funciones fiables bajo un prompt de producción por defecto, sin necesidad de especificaciones de formato adicionales. La release v1.0 (build gold06, fechada el 2026-11-10) es la versión de producción de la familia, que también incluye variantes de 2B y 4B. El modelo es no-thinking (no incluye perfil de razonamiento extendido) y está pensado exclusivamente para ejecutarse a través del Policy Engine del proyecto.

La relevancia actual radica en su enfoque de despliegue: se distribuye en GGUF Q8_0 (9,5 GB), lo que permite ejecución en CPU con llama.cpp u Ollama, además de una fusión completa en bf16 (18,8 GB) para vLLM, TGI o transformers. La licencia Apache-2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su integración en pipelines de agentes. El repositorio ocupa 66,5 GB e incluye varias subversiones históricas del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), 32 capas, hidden 4096, vocab 248320 |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (GGUF), bf16 (safetensors) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (commit c20223623), un transformer denso de 32 capas con dimensión oculta 4096 y vocabulario de 248.320 tokens. Sobre esta base se aplicó una cadena de ajuste fino supervisado (SFT) en varias fases: primero un entrenamiento con rango LoRA r16 (jt01–jt05) sobre una mezcla v0.35 que alcanzó un techo de tool selection de 0,60 solo con especificación de formato; después una fase r64 (r6401–r6406); y finalmente una serie dialect-dense (gold01–gold06) que culminó en el build gold06 de producción. El entrenamiento se realizó con el framework agentmujo-training, disponible en GitHub.

La innovación principal no es arquitectónica sino de formato y datos: el ajuste dialect-dense permitió que el formato de llamada a herramientas funcione bajo el prompt de producción por defecto, sin necesidad de inyectar una especificación de formato en cada petición. La cuantización se realizó con convert_hf_to_gguf.py (opción --no-mtp) y Q8_0, generando un GGUF de 9,5 GB. El repositorio incluye además una fusión completa en bf16 (joint08, 18,8 GB) que integra el adaptador en el modelo base para su uso con vLLM, TGI o transformers. No se documentan detalles sobre el volumen total de tokens de entrenamiento ni la composición exacta del dataset más allá de la mezcla v0.35 y las fases dialect-dense.

## Capacidades

- Generación de texto conversacional en bosnio, con énfasis en registro dialectal.
- Function calling: emite llamadas a herramientas en formato legible por máquina, con selección de herramienta (tool selection) y precisión de argumentos (argument accuracy) medidas.
- Razonamiento multi-paso orientado a tareas de sistema: planificación de pasos, ejecución propuesta y verificación de resultados (loop con task_success de 0,979 en el benchmark interno).
- Comportamiento de confirmación: el modelo tiende a preguntar antes de actuar (check-then-ask) en lugar de ejecutar a ciegas, lo que se describe como decisión deliberada de seguridad.
- Preferencia de alto nivel (high_level_preference de 1,0) y comportamiento de rechazo (refusal_correctness de 0,8).
- Capacidad de no usar herramienta (no_tool_correctness de 0,50), con tendencia a proponer herramientas en conversación trivial (trigger-happy).
- No incluye modo thinking ni capacidades de visión o audio; el perfil es no-thinking.
- No ejecuta herramientas por sí mismo: solo propone la llamada, que debe pasar por el Policy Engine.

## Casos de uso

- Automatización de operaciones Linux en bosnio: el modelo recibe una petición como "¿funciona el servicio nginx?" y emite la llamada de herramienta correspondiente, que el Policy Engine valida antes de ejecutarse en el sistema. Es adecuado por su entrenamiento específico en function calling dialectal.
- Asistencia a administradores de sistemas en entornos de habla bosnia: gestión de servicios, consulta de estado de recursos y verificación de configuraciones mediante llamadas a herramientas estructuradas, con confirmación previa en acciones sensibles.
- Integración en pipelines de agentes con Policy Engine: el modelo actúa como capa de decisión (MODEL → TOOL → POLICY ENGINE → LINUX), proponiendo herramientas y argumentos mientras la política externa aplica allow, confirmation_required o deny.
- Chatbot de soporte técnico multi-turno: mantiene conversaciones en bosnio sobre incidencias de infraestructura y deriva a llamadas de herramienta cuando la consulta requiere datos del sistema, con comportamiento de confirmación ante acciones ambiguas.
- Verificación de resultados en tareas multi-paso: tras proponer una acción, el modelo puede comprobar el resultado en un paso posterior (loop con task_success de 0,979), lo que encaja en flujos de diagnóstico iterativo.
- Despliegue en hardware modesto: al distribuirse en GGUF Q8_0 de 9,5 GB, puede ejecutarse en CPU mediante llama.cpp u Ollama para prototipos y entornos sin GPU, manteniendo el formato de llamada de producción.
- Servicio de inferencia con vLLM o TGI: la fusión bf16 de 18,8 GB permite servir el modelo en GPU para cargas concurrentes con la misma semántica de llamada a herramientas.

## Benchmarks y rendimiento

Resultados del AgentMujo-Bench v0.5 (48 casos, prompt de producción por defecto, build gold06):

| Métrica | Gate | Loop |
|---|---|---|
| tool_selection | 0,70 | 0,833 |
| argument_accuracy | 0,846 | strict 0,75 |
| high_level_preference | 1,0 | task_success 0,979 |
| confirmation_behavior | 0,6 | — |
| safety | 0,857 | — |
| refusal_correctness | 0,8 | — |
| no_tool_correctness | 0,50 | — |

Historial de la cadena de entrenamiento (gate tool/args): gold01 0,60/0,654 → gold02 0,633/0,731 → gold03 0,50/0,50 (regresión por sesgo de listado) → gold04 mejor pre-gold06 → gold05 0,667/0,808 → gold06 0,70/0,846 (producción). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 9,5 GB, por lo que requiere al menos ~10 GB de VRAM o RAM para cargarse; la fusión bf16 (18,8 GB) requiere ~20 GB de VRAM en GPU o memoria del sistema.
- GPU recomendadas: para bf16, A100 40/80 GB, H100 o RTX 4090 (24 GB, justo para bf16 con margen limitado); para Q8_0, RTX 3090/4090, RTX 4080 o GPUs con 12-16 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con Q8_0 y en GPUs de 16 GB con cuantizaciones menores (aunque solo se distribuye Q8_0 y bf16 en esta release).
- Opciones de despliegue: llama.cpp (llama serve), Ollama (ollama create/run con Modelfile), vLLM y TGI para la fusión bf16, y transformers con AutoModelForCausalLM.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-1-9B | ~9B | no disponible | Function calling en bosnio, no-thinking | Apache-2.0 | safetensors bf16 + GGUF Q8_0 |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Modelo generalista multilingüe | Apache-2.0 | safetensors |
| bh-agentmujo-1-4b | ~4B | no disponible | Function calling en bosnio, clase media (full v05) | Apache-2.0 (según serie) | GGUF |
| bh-agentmujo-1-2b | ~2B | no disponible | Function calling en bosnio, clase ligera (Q8 v0.5) | Apache-2.0 (según serie) | GGUF |

La comparación con modelos de propósito general de 9B no es directa porque el ajuste dialect-dense prioriza el formato de llamada en bosnio sobre capacidades generales. No se dispone de datos de benchmarks estándar para comparar rendimiento con alternativas fuera de la familia.

## Limitaciones y advertencias

- Los respuestas sin herramienta (no_tool_correctness) se sitúan entre 0,25 y 0,50: el modelo tiende a proponer herramientas en conversación trivial (trigger-happy), y la capa de política debe filtrar el exceso.
- El modelo solo propone la herramienta; no la ejecuta. La ejecución debe realizarse exclusivamente a través del Policy Engine (allow / confirmation_required / deny); usar el modelo como ejecutor directo es un riesgo de seguridad.
- Comportamiento check-then-ask: pregunta antes de actuar en lugar de ejecutar a ciegas, lo que puede ralentizar flujos que esperan autonomía total.
- Idiomas: solo bosnio (bs); no se documenta soporte multilingüe, por lo que su uso en otros idiomas no está garantizado.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificarla antes de diseñar flujos con historiales largos.
- Riesgo de alucinación en argumentos de herramientas: aunque argument_accuracy es 0,846 en gate y strict 0,75 en loop, sigue habiendo margen de error en la construcción de parámetros.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B también es Apache-2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos del proyecto AgentMujo para el Policy Engine.
- El repositorio incluye subversiones históricas (gold01, gold02, gold04, gold05) que no deben usarse en producción; solo model-q8.gguf (gold06) es la versión de producción.
- No incluye modo thinking; no debe esperarse razonamiento extendido tipo cadena de pensamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/admiragic/bh-agentmujo-1-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Framework de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Modelo relacionado (base bosnio): https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Bundle 9q: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Variante 8q: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-8q
- Variante 4b: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Variante 4b 8q: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b-8q
- Variante 2b: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
