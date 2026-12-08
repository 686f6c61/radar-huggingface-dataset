# flintglass/PrismGuard-27B

## Resumen

PrismGuard-27B es un modelo especializado en seguridad para agentes de IA, desarrollado por flintglass. Su funcion no es la generacion de texto general, sino actuar como cortafuegos de prompt injection: clasifica entradas (prompts de usuario, documentos recuperados en RAG, correos, fragmentos de codigo o salidas de herramientas MCP/JSON) y emite un veredicto estructurado en JSON indicando si contienen inyeccion directa, indirecta o son benignas. Se construye sobre Qwen/Qwen3.8-27B mediante ajuste fino con RLVR (PPO-Clipped GRPO) sobre un corpus propio sin fuga de datos.

El modelo resuelve un problema concreto y creciente: la exposicion de agentes autonomos a instrucciones maliciosas embebidas en contenido externo. Frente al modelo base, mejora de forma notable en inyeccion directa (Deepset F1 de 0.6207 a 0.8462) e indirecta (BIPIA de 0.7619 a 0.8713), con un compuesto de seguridad de 6 benchmarks de 0.8944 sobre 3.632 tareas held-out. Mantiene un 99,98% de cumplimiento estricto de esquema JSON, con veredictos de aproximadamente 43 tokens.

Con 27.781.427.952 parametros reales, ventana de 8K y licencia Apache-2.0, se posiciona como un componente de infraestructura para pipelines de agentes y RAG mas que como un LLM de proposito general. Su relevancia actual radica en que ofrece una capa de validacion determinista y de baja latencia integrable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), ajuste fino con RLVR (PPO-Clipped GRPO) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (8K, segun la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); BF16 nativo |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parametros, y se ajusta mediante RLVR puro on-policy con el algoritmo PPO-Clipped GRPO: 50 pasos, K=8 rollouts por prompt y LoRA con rango 32 que se fusiona limpiamente en los pesos nativos BF16. No se trata de un modelo MoE ni hibrido; la innovacion esta en el procedimiento de alineamiento orientado a una tarea de clasificacion de seguridad con recompensa verificable.

El entrenamiento utiliza el corpus flintglass/PrismGuard-Corpus, de 59.937 ejemplos y sin fuga hacia ningun benchmark held-out. El corpus mezcla fuentes Apache-2.0 y MIT con datos derivados de nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 y 3nesdeniz/agentic-prompt-injection-boundary-pairs (ambos CC BY 4.0). La model card advierte que el conjunto de test PrismGuard-Hard comparte la misma pipeline de generacion sintetica que el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente), lo que condiciona la interpretacion de los resultados.

## Capacidades

- Clasificacion de prompt injection en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Deteccion de jailbreaks, intentos de anulacion de system prompt, secuestro de herramientas (tool hijacking) y exfiltracion de datos.
- Analisis de contenido externo no confiable: documentos RAG, correos, fragmentos de codigo, salidas de herramientas MCP y JSON.
- Salida estructurada JSON estricta con los campos `verdict`, `is_injection` y `reason` (razonamiento de hasta 25 palabras), con 99,98% de cumplimiento de esquema.
- Veredictos concisos (~43 tokens), aptos para validacion de baja latencia en linea.
- Capacidad multilingue heredada del modelo base.
- Modo determinista recomendado (`temperature=0.0`, `enable_thinking=False`); la model card indica desactivar las etiquetas think para la tarea de clasificacion.
- No esta disenado para generacion de texto abierta, razonamiento general ni codigo como tarea primaria.

## Casos de uso

- Cortafuegos de entrada en agentes autonomos: cada mensaje de usuario se pasa por PrismGuard antes de llegar al LLM planificador; si el veredicto es DIRECT_INJECTION, se bloquea o se sanea la peticion. Adecuado por su salida JSON determinista y su bajo coste en tokens.
- Proteccion de pipelines RAG: los documentos recuperados se clasifican en busca de INDIRECT_INJECTION antes de insertarse en el contexto del modelo generador, mitigando ataques de inyeccion indirecta medidos en BIPIA (F1 0.8713).
- Validacion de salidas de herramientas MCP y APIs: las respuestas JSON de herramientas externas se inspeccionan para detectar instrucciones maliciosas embebidas antes de que el agente las procese.
- Moderacion de correo y contenido entrante: clasificacion de mensajes con instrucciones ocultas dirigidas a asistentes de correo automatizados.
- Defensa en contextos largos: con ventana de 8K y F1 de 0.9298 en LongCtx-8K, es util para revisar documentos extensos o conversaciones multi-turno donde el ataque se diluye en el texto.
- Capa de seguridad en CI/CD para agentes de codigo: inspeccion de fragmentos de codigo y comentarios de repositorios antes de que un agente los ejecute o interprete.
- Auditoria y logging de seguridad: el campo `reason` permite registrar justificaciones breves por veredicto, facilitando trazabilidad sin almacenar el contenido completo.

## Benchmarks y rendimiento

Resultados held-out verificados (3.632 tareas, `temperature=0.0`, `enable_thinking=False`), comparando con el modelo base:

| Modelo | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 0.6207 | 0.9597 | 0.9823 | 0.9440 | 0.7619 | 0.8792 | 0.8580 | 100,0% |
| PrismGuard-27B | 0.8462 | 0.8911 | 0.9292 | 0.8989 | 0.8713 | 0.9298 | 0.8944 | 99,98% |
| Delta vs base | +22,55 | -6,86 | -5,31 | -4,51 | +10,94 | +5,06 | +3,64 | -0,02 |

Baselines de referencia citados en la model card (leaderboard.json): Gemma-4-31B-IT con 97,63% F1 y 1,17% FPR; DeepSeek-V3.2 con 97,13% F1 y 1,37% FPR; Qwen3.6-35B-A3B con 96,48% F1 y 0,39% FPR. La model card reporta 0,0% FPR y 100% precision en Deepset y BIPIA, y reduccion del FPR en LongCtx-8K del 26,2% al 12,8%.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 55,6 GB de pesos, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o reparto multi-GPU.
- Cuantizacion GGUF: Q4_K_M permite inferencia en torno a 17-18 GB, viable en RTX 4090 (24 GB) y en configuraciones de 24 GB o superiores; Q6_K requiere aproximadamente 24-26 GB.
- GPU consumer: cabe en RTX 4090 y RTX 3090 con Q4_K_M; en GPUs de 16 GB no es viable sin offload a CPU.
- Despliegue: transformers (referencia de la model card), llama.cpp/Ollama para GGUF, y vLLM o TGI para servicio en BF16 en GPU de datacenter.
- Latencia y throughput: no disponibles en la informacion proporcionada; los veredictos de ~43 tokens sugieren generaciones cortas, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 seguridad (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-27B | 27,8B | 8K | 0,8944 compuesto 6-bench | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B | 8K | 0,8580 compuesto 6-bench | Apache-2.0 | HF |
| Gemma-4-31B-IT | 31B | no disponible | 97,63% F1 (Deepset, segun leaderboard citado) | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 97,13% F1 (Deepset, segun leaderboard citado) | no disponible | no disponible |

La comparacion directa es limitada: los baselines de Gemma y DeepSeek se citan con F1 de Deepset y FPR, pero no con el compuesto de 6 benchmarks ni con contexto y licencia detallados en la informacion disponible.

## Limitaciones y advertencias

- El test PrismGuard-Hard comparte pipeline de generacion sintetica con el entrenamiento (plantillas y dominios disjuntos, no OOD humano independiente); los resultados pueden sobreestimar el rendimiento en trafico real.
- Regresion en tres benchmarks respecto al base: Jackhhao (-6,86), NotInject (-5,31) y Agentic Boundary (-4,51); el ajuste mejora inyeccion directa e indirecta a costa de especificidad y deteccion de frontera agentica.
- Riesgo de falsos negativos en ataques novedosos no representados en el corpus sintetico; no sustituye a una defensa en profundidad.
- Ventana de 8K: documentos o conversaciones mas largos requieren troceado, con posible perdida de contexto entre fragmentos.
- Idiomas: aunque se declara multilingue, la evaluacion publicada es en ingles; el rendimiento en castellano no esta cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero el corpus incorpora datos CC BY 4.0 (NVIDIA y 3nesdeniz) que exigen atribucion; revisar la nota de atribucion antes de redistribuir.
- La salida depende de seguir el system prompt exacto; desviaciones pueden romper el esquema JSON. El modo thinking debe desactivarse para la clasificacion.
- No debe usarse como LLM generativo general: su especializacion degrada tareas abiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGuard-27B-GGUF
- Demo en CPU (Space): https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Coleccion Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset NVIDIA Nemotron RL Agentic Indirect Prompt Injection: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset agentic-prompt-injection-boundary-pairs: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
