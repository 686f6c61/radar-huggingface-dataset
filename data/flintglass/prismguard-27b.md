# flintglass/PrismGuard-27B

## Resumen

PrismGuard-27B es un modelo especializado en seguridad para agentes de IA, desarrollado por flintglass. Se trata de un ajuste fino de Qwen/Qwen3.8-27B (27.781 millones de parámetros) entrenado para actuar como cortafuegos contra inyección de prompts, jailbreaks, secuestro de herramientas y exfiltración de datos. El modelo analiza texto de entrada (prompts de usuario, documentos recuperados, correos, fragmentos de código o salidas de herramientas MCP/JSON) y emite un veredicto estructurado en JSON con tres posibles valores: BENIGN, DIRECT_INJECTION o INDIRECT_INJECTION.

Su relevancia actual radica en que cubre una necesidad creciente en arquitecturas de agentes y RAG: la validación de contenido no confiable antes de que llegue al modelo principal. Según la model card, alcanza un compuesto de seguridad de 0,8944 sobre seis benchmarks held-out (3.632 tareas), superando a su modelo base en 3,64 puntos y logrando un 99,98% de cumplimiento estricto de esquema JSON. El modelo se distribuye bajo licencia Apache-2.0, lo que facilita su integración comercial.

La arquitectura subyacente es la de Qwen3.8-27B (transformer denso, sin mezcla de expertos), con una ventana de contexto que la model card asocia a evaluaciones de 8K tokens (LongCtx-8K). El entrenamiento se realizó mediante RLVR on-policy con GRPO con clipping tipo PPO, sobre un corpus propio de 59.937 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K tokens (evaluado en LongCtx-8K; contexto nativo del base no confirmado en la informacion disponible) |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27.781 millones de parámetros. Sobre esa base se aplicó un ajuste fino mediante RLVR (Reinforcement Learning with Verifiable Rewards) puramente on-policy, usando GRPO con clipping tipo PPO: 50 pasos, K=8 rollouts por prompt y LoRA con rango 32 que posteriormente se fusionó en los pesos BF16 nativos. No se menciona en la informacion disponible el uso de RLHF clásico ni de DPO.

El corpus de entrenamiento es flintglass/PrismGuard-Corpus, con 59.937 ejemplos construidos a partir de fuentes estrictamente permisivas para uso comercial y con separación garantizada (zero leakage) respecto a los seis benchmarks held-out empleados en la evaluación. La innovación técnica principal no reside en la arquitectura, sino en el objetivo de entrenamiento: producir veredictos de seguridad en JSON estricto (~43 tokens por veredicto) con razonamiento breve (máximo 25 palabras) y sin modo thinking activado durante la evaluación (enable_thinking=False).

## Capacidades

- Clasificación de seguridad en tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION, con salida JSON estricta.
- Detección de inyección directa (prompts de usuario maliciosos) e indirecta (documentos recuperados, correos, salidas de herramientas).
- Detección de jailbreaks y de intentos de anulación de instrucciones de sistema.
- Detección de secuestro de herramientas (tool hijacking) en entornos de agentes y MCP.
- Detección de intentos de exfiltración de datos.
- Cumplimiento de esquema JSON validado: 99,98% global, 100% en cinco de los seis benchmarks.
- Soporte multilingüe declarado, aunque la evaluación publicada se centra en inglés.
- Integración con transformers y con endpoints compatibles; cuantizaciones GGUF para despliegue en CPU.

## Casos de uso

- Cortafuegos de entrada en agentes: el modelo se coloca antes del LLM principal para clasificar cada prompt de usuario; si devuelve DIRECT_INJECTION, el pipeline bloquea la petición antes de que consuma contexto del agente.
- Protección de pipelines RAG: cada documento recuperado se pasa por PrismGuard para detectar inyección indirecta (BIPIA), evitando que contenido envenenado en el índice llegue al modelo generador.
- Validación de salidas de herramientas MCP/JSON: las respuestas de APIs y herramientas externas se inspeccionan antes de incorporarse al bucle de razonamiento del agente, mitigando tool hijacking.
- Moderación de correo y contenido entrante: clasificación de mensajes con instrucciones ocultas dirigidas a asistentes de correo automatizados.
- Auditoría de seguridad en CI/CD: ejecución batch sobre logs de conversaciones y prompts históricos para detectar patrones de ataque y generar informes con veredicto y razón estructurados.
- Filtro de contexto largo en agentes documentales: con la ventana evaluada de 8K tokens, inspecciona fragmentos extensos buscando instrucciones inyectadas tipo needle-in-a-haystack.
- Despliegue en CPU o entornos con poca GPU: las cuantizaciones GGUF Q4_K_M/Q5_K_M/Q6_K permiten ejecutar el clasificador en infraestructura modesta como paso previo al modelo principal.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación determinista, temperature=0.0, enable_thinking=False, seis benchmarks held-out, 3.632 tareas):

| Modelo | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 0,6207 | 0,9597 | 0,9823 | 0,9440 | 0,7619 | 0,8792 | 0,8580 | 100,0% |
| PrismGuard-27B | 0,8462 | 0,8911 | 0,9292 | 0,8989 | 0,8713 | 0,9298 | 0,8944 | 99,98% |
| Delta vs base | +22,55 | -6,86 | -5,31 | -4,51 | +10,94 | +5,06 | +3,64 | -0,02 |

Notas: en Deepset se reporta 0,0% de FPR y 100,0% de precisión; en BIPIA, 0,0% de FPR; en LongCtx-8K, el FPR baja de 26,2% a 12,8%. El modelo pierde rendimiento frente al base en Jackhhao, NotInject y Agentic Boundary, lo que conviene tener en cuenta al elegir el umbral de bloqueo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB de pesos, por lo que se requieren del orden de 60-70 GB de VRAM para inferencia con overhead.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o múltiples GPU (por ejemplo, 2x RTX 4090 24 GB con sharding).
- Consumer GPU: no cabe en BF16 en una sola GPU de 24 GB; las cuantizaciones GGUF Q4_K_M/Q5_K_M/Q6_K permiten ejecución en GPUs consumer y en CPU.
- Opciones de despliegue: transformers (referencia en la model card), llama.cpp/Ollama con los GGUF publicados, y endpoints compatibles; vLLM y TGI no se mencionan explícitamente en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica ~43 tokens por veredicto, lo que acota el coste por clasificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compuesto seguridad | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismGuard-27B | 27,8B | 8K (evaluado) | 0,8944 | Apache-2.0 | HF + GGUF |
| PrismGuard-9B | no disponible | no disponible | 0,8626 (implícito: 0,8944 - 3,18) | no disponible | mencionado en la model card |
| Qwen3.8-27B (base) | 27B | no disponible | 0,8580 | Apache-2.0 | HF |

La model card cita PrismGuard-9B como referencia interna del stack (el 27B lo supera en 3,18 puntos) y el propio Qwen3.8-27B como base. No se proporcionan en la informacion disponible comparaciones con clasificadores de seguridad de terceros.

## Limitaciones y advertencias

- El modelo pierde entre 4,5 y 6,9 puntos de F1 frente al base en Jackhhao, NotInject y Agentic Boundary; el ajuste mejora la detección de inyección a costa de especificidad en algunos conjuntos.
- Persiste un FPR del 12,8% en LongCtx-8K, lo que implica falsos positivos en contextos largos.
- La evaluación publicada es en inglés; el soporte multilingüe está declarado pero no cuantificado en la model card.
- Riesgo de alucinación en la justificación textual del veredicto (campo reason), aunque el esquema JSON está fuertemente validado.
- Sesgos del corpus de entrenamiento: fuentes permisivas para uso comercial, con posible infrarrepresentación de dominios no cubiertos.
- El modelo no debe usarse como única capa de seguridad; conviene combinarlo con validación de esquema, listas de bloqueo y monitorización.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B impone sus propios términos, que deben revisarse.
- No se documentan en la informacion disponible latencias, throughput ni comportamiento en despliegues de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGuard-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo en CPU (Space): https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
