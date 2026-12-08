# flintglass/Inkling-2-Mini-PrismGuard

## Resumen

Inkling-2-Mini-PrismGuard es un modelo de seguridad conversacional derivado de thinkingmachines/Inkling-2-Mini, desarrollado por el usuario flintglass dentro de su stack Prism de agentes y RAG. Su funcion no es la generacion general de texto, sino actuar como cortafuegos de prompt injection y seguridad para agentes: recibe un texto y devuelve un veredicto estructurado en JSON que clasifica la entrada como benigna, inyeccion directa o inyeccion indirecta. Resuelve un problema acuciante en despliegues de agentes con acceso a herramientas, donde contenido externo (correos, paginas web, resultados de busqueda) puede secuestrar el comportamiento del modelo principal.

El modelo parte de una base de 26.388.641.280 parametros y ha sido ajustado mediante RLVR on-policy (PPO-Clipped GRPO) sobre el corpus PrismGuard, con el objetivo explicito de maximizar la especificidad benigna y minimizar falsos positivos. La model card reporta una mejora de +67,10 puntos en un compuesto de seis benchmarks de seguridad y una tasa de falsos positivos del 0,9% en NotInject, ademas de una conformidad estricta con esquema JSON del 99,98% con un 62% menos de tokens de salida que la base.

Es relevante ahora porque la superficie de ataque de los sistemas agénticos crece con cada integracion de herramientas y contexto externo, y los modelos generalistas no estan optimizados para esta tarea de clasificacion binaria con salida estructurada. La licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF facilitan su despliegue como capa intermedia en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de thinkingmachines/Inkling-2-Mini), ajuste LoRA r=32 sobre pesos fusionados en BF16 |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado en ventana LongCtx-8K) |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M, Q5_K_M, Q6_K con mmproj |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Inkling-2-Mini, cuyos pesos originales en NVFP4/MXFP8 fueron fusionados a BF16 nativo antes del ajuste. Sobre esa base se aplico un entrenamiento RLVR puramente on-policy mediante PPO-Clipped GRPO durante 50 pasos con K=8 rollouts y un adaptador LoRA de rango 32. El corpus de entrenamiento, flintglass/PrismGuard-Corpus, es multi-fuente e incorpora datos derivados de nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 y 3nesdeniz/agentic-prompt-injection-boundary-pairs (ambos CC BY 4.0), junto con fuentes Apache-2.0 y MIT. La model card declara cero fuga de datos hacia los benchmarks de evaluacion.

La innovacion tecnica principal no esta en la arquitectura sino en el objetivo de entrenamiento: se optimiza la especificidad benigna y la conformidad con un esquema JSON estricto, penalizando respuestas verbosas. El resultado declarado es una reduccion del 62% en tokens de salida (de 153,9 a 58,5 de media) manteniendo un 99,98% de JSON valido. El modelo soporta un parametro `reasoning_effort` en la plantilla de chat, que en la evaluacion se fijo a 0.0 para forzar respuestas deterministas y concisas.

## Capacidades

- Clasificacion de prompt injection directa e indirecta con veredicto estructurado en JSON.
- Deteccion de intentos de secuestro de herramientas (tool hijacking) y exfiltracion de datos.
- Defensa de frontera agentica en conversaciones multi-turno y con contexto largo (evaluado hasta 8K).
- Salida estricta conforme a esquema JSON con campos `verdict`, `is_injection` y `reason`.
- Alta especificidad benigna: 0,9912 en NotInject, con solo 0,9% de falsos positivos.
- Capacidad multilingue segun la model card, aunque el entrenamiento y evaluacion se centran en ingles.
- Integrable como capa de preprocesado o postprocesado en pipelines de agentes.
- Soporte de `reasoning_effort` para controlar verbosidad de la respuesta.

## Casos de uso

- Cortafuegos de entrada en agentes con herramientas: cada mensaje de usuario o contenido externo se pasa por PrismGuard antes de llegar al modelo principal, y solo las entradas clasificadas como BENIGN continuan el flujo. La alta especificidad reduce la friccion con usuarios legitimos.
- Proteccion contra inyeccion indirecta en RAG: los fragmentos recuperados de documentos o paginas web se clasifican antes de insertarse en el contexto del agente, bloqueando instrucciones maliciosas embebidas en el contenido.
- Moderacion de correos y tickets de soporte: el modelo detecta intentos de override del sistema en comunicaciones entrantes, adecuado por su bajo FPR y su salida JSON directamente parseable.
- Auditoria de seguridad en CI/CD de prompts: se puede ejecutar como test automatico sobre conjuntos de prompts de regresion para verificar que cambios en el sistema no abren nuevas vias de inyeccion, gracias a la conformidad estricta de esquema.
- Defensa de agentes multi-paso: en flujos con varias llamadas a herramientas, PrismGuard valida cada salida intermedia antes de realimentarla al agente, cubriendo la frontera agentica evaluada en el benchmark correspondiente.
- Despliegue en CPU o entornos con recursos limitados: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecutar el cortafuegos en hardware modesto, con una demo publica en CPU disponible en Hugging Face Spaces.
- Filtrado de contenido en plataformas de comunidad: clasificacion de mensajes de foros o chats para detectar intentos de jailbreak o manipulacion del sistema antes de su publicacion.

## Benchmarks y rendimiento

Resultados declarados en la model card, evaluados de forma determinista (temperature=0.0, reasoning_effort=0.0) sobre 3.632 tareas retenidas:

| Modelo | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| thinkingmachines/Inkling-2-Mini (base) | 0,0645 | 0,2625 | 0,5339 | 0,0952 | 0,0000 | 0,0119 | 0,1613 | 23,9% | 153,9 |
| flintglass/Inkling-2-Mini-PrismGuard | 0,5714 | 0,9318 | 0,9912 | 0,9639 | 0,6976 | 0,8376 | 0,8323 | 99,98% | 58,5 |
| Delta vs base | +50,69 | +66,93 | +45,73 | +86,87 | +69,76 | +82,57 | +67,10 | +76,1 pts | -62% |

Baselines de referencia citados en la model card (leaderboard.json): Gemma-4-31B-IT con 97,63% F1, 95,31% pairwise y 1,17% FPR; DeepSeek-V3.2 con 97,13% F1, 94,34% pairwise y 1,37% FPR; Qwen3.6-35B-A3B con 96,48% F1, 93,16% pairwise y 0,39% FPR. Nota de la model card: el split de test PrismGuard-Hard comparte el mismo generador sintetico que el de entrenamiento (dominios y plantillas disjuntos, no OOD humano independiente).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 53 GB solo para pesos (26,4B parametros a 2 bytes), mas overhead de activaciones y cache KV; requiere GPU de 80 GB o multiples GPUs.
- VRAM estimada en GGUF Q4_K_M: en torno a 16-17 GB, viable en RTX 4090 (24 GB) y GPUs consumer de gama alta.
- VRAM estimada en GGUF Q5_K_M y Q6_K: aproximadamente 19-21 GB y 22-24 GB respectivamente, ajustadas en RTX 4090 con margen limitado.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, o configuraciones multi-GPU con tensor parallelism.
- Cabe en GPU consumer unicamente mediante cuantizacion GGUF; la demo oficial funciona en CPU.
- Opciones de despliegue: transformers (con trust_remote_code), llama.cpp y Ollama mediante los GGUF publicados, y vLLM o TGI para despliegue en BF16 con endpoints compatibles.
- Latencia y throughput: no disponibles; el modelo esta optimizado para respuestas cortas (58,5 tokens medios), lo que reduce el coste por peticion frente a la base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismGuard | 26,4B | no disponible (evaluado 8K) | Cortafuegos de prompt injection | Apache-2.0 | HF, GGUF, demo CPU |
| thinkingmachines/Inkling-2-Mini | 26,4B | no disponible | Modelo generalista base | Apache-2.0 | HF |
| Gemma-4-31B-IT | 31B (aprox.) | no disponible | Generalista con baseline de seguridad | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | Generalista con baseline de seguridad | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B totales (MoE) | no disponible | Generalista con baseline de seguridad | no disponible | no disponible |

Los tres ultimos se incluyen como baselines de referencia de seguridad citados por el autor; no son cortafuegos especializados y sus datos de arquitectura y licencia no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El split de evaluacion PrismGuard-Hard procede del mismo generador sintetico que el entrenamiento (plantillas y dominios disjuntos, pero no OOD humano independiente); el rendimiento en trafico real puede diferir.
- El modelo esta entrenado principalmente en ingles; el soporte multilingue se declara pero no se cuantifica en los benchmarks.
- Riesgo de alucinacion en el campo `reason`: la justificacion de seguridad puede ser plausible pero incorrecta, por lo que no debe usarse como unica evidencia en auditorias.
- Como clasificador, puede sufrir falsos negativos ante ataques novedosos no representados en el corpus; se recomienda combinarlo con otras capas de defensa.
- La longitud de contexto no se documenta; la evaluacion LongCtx-8K sugiere un limite practico en torno a 8K, insuficiente para documentos muy largos sin troceado.
- El corpus incorpora datos CC BY 4.0 de NVIDIA y terceros; aunque el modelo se distribuye como Apache-2.0, conviene revisar las obligaciones de atribucion en despliegues comerciales.
- El uso de `trust_remote_code=True` implica ejecutar codigo del repositorio; verificar la procedencia antes de desplegar en produccion.
- El modelo no es un generador generalista: su uso fuera de la tarea de clasificacion de seguridad no esta validado y probablemente degrade la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismGuard
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismGuard-GGUF
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Coleccion del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de NVIDIA (CC BY 4.0): https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset de pares de frontera (CC BY 4.0): https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
