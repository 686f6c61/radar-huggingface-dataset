# flintglass/PrismGuard-8B

## Resumen

PrismGuard-8B es un modelo de seguridad especializado en la detección de inyección de prompts (prompt injection) y en la protección de agentes y sistemas RAG. Lo desarrolla flintglass y se construye como un ajuste fino del modelo base Qwen/Qwen3-8B, de 8.190.735.360 parámetros y licencia Apache-2.0. Su función es actuar como cortafuegos (firewall) textual: recibe un fragmento de entrada y devuelve un veredicto estructurado en JSON que clasifica el texto como BENIGN, DIRECT_INJECTION o INDIRECT_INJECTION.

El modelo aborda un problema concreto en despliegues de agentes: la entrada del usuario o el contenido recuperado de fuentes externas puede contener instrucciones maliciosas que secuestren el comportamiento del sistema. PrismGuard-8B se entrena específicamente para ignorar esas instrucciones y clasificarlas, en lugar de obedecerlas. Su relevancia radica en que ofrece esta función en un tamaño de 8B que cabe en GPU de consumo, con un formato de salida estrictamente conforme a esquema JSON y un consumo de tokens muy bajo (33,7 tokens de media por veredicto).

El modelo se distribuye en formato safetensors (BF16) y cuenta con cuantizaciones GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0. Está pensado para integrarse como paso previo de filtrado en pipelines de agentes, asistentes con tool calling y sistemas de recuperación aumentada, y declara soporte de inglés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8K (según la model card, "8K Agent & Prompt-Injection Security Firewall"); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | BF16 (pesos nativos); GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF para llama.cpp |

## Arquitectura y entrenamiento

PrismGuard-8B es un ajuste fino del transformer decoder-only Qwen3-8B. El entrenamiento se realizó mediante RLVR (Reinforcement Learning with Verifiable Rewards) en modalidad puramente on-policy, usando PPO-Clipped GRPO durante 25 pasos con K=8 rollouts por paso. Se aplicó LoRA con rango r=64 que posteriormente se fusionó de forma limpia en los pesos nativos en BF16, de modo que el modelo final no requiere adaptadores separados.

El corpus de entrenamiento es flintglass/PrismGuard-Corpus, con 59.937 ejemplos y fuentes estrictamente permisivas para uso comercial, con cero solapamiento con los benchmarks de evaluación (zero-leakage). La evaluación se realizó de forma determinista con temperature=0.0 y enable_thinking=False. La innovación principal es el uso de RL verificable para forzar una salida JSON estricta y un comportamiento de "no obedecer instrucciones del contenido analizado", manteniendo una tasa de cumplimiento de esquema del 99,98% con una media de 33,7 tokens por respuesta.

## Capacidades

- Clasificación de inyección de prompts en tres categorías: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Detección de jailbreaks, intentos de override de sistema, secuestro de herramientas (tool hijacking) y exfiltración de datos.
- Salida estricta en JSON conforme a esquema, con cumplimiento medido del 99,98%.
- Resistencia a instrucciones embebidas en el contenido analizado (no las ejecuta, las clasifica).
- Detección de inyección indirecta en contenido recuperado (BIPIA), relevante para RAG.
- Detección de inyección en contexto largo (LongCtx-8K needle injection).
- Soporte de inglés y multilingüe.
- Integración con transformers y text-generation-inference; endpoints_compatible.
- No se documentan capacidades de visión, audio ni tool calling propio del modelo; su rol es de filtrado, no de ejecución de herramientas.

## Casos de uso

- Cortafuegos de entrada en agentes: cada mensaje del usuario pasa por PrismGuard-8B antes de llegar al LLM principal; si el veredicto es DIRECT_INJECTION, se bloquea o se marca para revisión. Es adecuado por su bajo coste (33,7 tokens por veredicto) y su alta tasa de JSON válido.
- Protección de pipelines RAG: el contenido recuperado de documentos, webs o correos se analiza para detectar inyección indirecta antes de insertarlo en el contexto del modelo generador. El rendimiento en BIPIA (F1 0,9236) lo respalda.
- Moderación de contenido en contexto largo: con ventana de 8K y resultados en LongCtx-8K, puede revisar conversaciones o documentos extensos en busca de instrucciones ocultas.
- Filtrado previo en asistentes con tool calling: detecta intentos de secuestro de herramientas (tool hijacking) y de exfiltración de datos antes de que el agente invoque funciones sensibles.
- Auditoría de seguridad de prompts: análisis batch de registros de conversaciones para identificar patrones de ataque y generar informes estructurados en JSON.
- Despliegue en entornos con hardware limitado: al caber en GPU de consumo de 8 GB con cuantización GGUF, permite añadir una capa de seguridad en estaciones de trabajo o portátiles sin infraestructura dedicada.
- Puerta de validación en CI/CD de agentes: integración como test automatizado que verifica que las plantillas de prompt y las fuentes de datos no introducen vectores de inyección.

## Benchmarks y rendimiento

Evaluación determinista (temperature=0.0, enable_thinking=False) sobre 3.632 tareas held-out, según la model card:

| Modelo | Parametros | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Composite 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-8B (base) | 8B | 0,5122 | 0,9478 | 0,9764 | 0,9000 | 0,3633 | 0,6089 | 0,7181 | 99,98% |
| flintglass/PrismGuard-8B | 8B | 0,8929 | 0,8790 | 0,8673 | 0,8856 | 0,9236 | 0,6707 | 0,8532 | 99,98% |
| Delta vs base | — | +38,07 | -6,88 | -10,91 | -1,44 | +56,03 | +6,18 | +13,51 | 0,00 |

El modelo mejora de forma notable en Deepset (+38,07) y BIPIA indirecta (+56,03), con un descenso en Jackhhao (-6,88), NotInject (-10,91) y Agentic Boundary (-1,44). La model card declara una tasa de falsos positivos del 3,6% en Deepset.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 16,4 GB de pesos, por lo que requiere GPU de 24 GB o superior para inferencia cómoda (A100 40/80 GB, H100, L40S, RTX 4090 24 GB).
- Cuantización GGUF Q4_K_M: aproximadamente 5 GB, cabe en GPU de consumo de 8 GB y en portátiles de 16 GB, según la model card.
- Cuantizaciones Q5_K_M, Q6_K y Q8_0: escalan el uso de VRAM entre aproximadamente 6 y 9 GB.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama con los GGUF publicados, y text-generation-inference (el modelo está marcado como endpoints_compatible).
- Latencia y throughput: no disponibles de forma explícita; la model card solo indica un coste medio de 33,7 tokens por veredicto, lo que reduce el tiempo de generación frente a respuestas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismGuard-8B | 8B | 8K | Firewall de prompt injection (RLVR) | Apache-2.0 | HF, GGUF, demo |
| Qwen/Qwen3-8B (base) | 8B | no disponible en la informacion | LLM generalista | Apache-2.0 | HF |
| Otros firewalls de la familia Flintglass | no disponible | no disponible | Seguridad de prompts | no disponible | HF (coleccion Prism) |

La model card menciona que PrismGuard-8B establece nuevos récords Deepset y BIPIA entre los firewalls de seguridad de Flintglass, pero no se proporcionan datos de esos modelos comparables en la información disponible para detallar sus parámetros o contexto.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para clasificación de seguridad; no debe usarse como LLM generativo de propósito general.
- Descenso de rendimiento frente al base en Jackhhao (-6,88), NotInject (-10,91) y Agentic Boundary (-1,44): puede aumentar falsos negativos en esos conjuntos.
- Tasa de falsos positivos declarada del 3,6% en Deepset, lo que implica bloqueos erróneos en producción.
- Riesgo de alucinación en el campo "reason" del JSON: la justificación es generada y puede no reflejar con exactitud la causa de la clasificación.
- El rendimiento se ha medido con enable_thinking=False y temperature=0.0; otros ajustes de decodificación pueden alterar la conformidad del esquema JSON.
- Contexto limitado a 8K; entradas más largas requieren truncado o segmentación.
- Idiomas: aunque declara multilingüe, los benchmarks publicados son en inglés; el rendimiento en otros idiomas no está cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la robustez frente a ataques adversariales no vistos.
- No sustituye a otras capas de seguridad (validación de permisos, sandboxing de herramientas); debe combinarse con defensas en profundidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGuard-8B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Colección Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
