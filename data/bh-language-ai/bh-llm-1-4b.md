# BH-Language-AI/bh-llm-1-4b

## Resumen

BH-LLM-1-4B (denominado en la model card como BH-LLM-Basic-1-4B v1.0) es un modelo de lenguaje de 3.653.938.176 parámetros (~3,65B) especializado en function calling y flujos de agentes en bosnio (variante ijekavica) con soporte secundario de inglés. Lo desarrolla BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) y deriva del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`, un transformer de 32 capas, dimensión oculta 2560 y vocabulario de 32768 tokens con ventana de contexto de 32768 tokens.

Su relevancia radica en que cubre un nicho poco atendido: modelos de agentes con salida estructurada en formato XML de etiqueta tool_call para una lengua de bajos recursos como el bosnio, con métricas publicadas específicas de selección de herramienta, precisión de argumentos y seguridad. El repositorio se marca explícitamente como duplicado y superado por el repositorio canónico `BH-Language-AI/bh-agentmujo-1-4b`; se mantiene solo por estabilidad de enlaces. Incluye dos líneas de pesos: un GGUF Q8_0 de ~3,9 GB (v0.4-DPO, recomendado para producción) y un safetensors bf16 de 7,3 GB (v05, más reciente pero con métricas inferiores en la evaluación estricta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`), 32 capas, hidden 2560, vocab 32768 |
| Parametros totales | 3.653.938.176 (~3,65B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (según el nombre del modelo base) |
| Tipos de cuantizacion | Q8_0 (GGUF, 426 tensores); bf16 en safetensors |
| Idiomas soportados | Bosnio (ijekavica) principal; inglés secundario |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 7,3 GB) y GGUF (Q8_0, ~3,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-4B-bos-32768` (commit `34a62191`), un transformer decoder-only de 32 capas con dimensión oculta 2560 y vocabulario de 32768 tokens; los pesos base no se vuelven a subir al repositorio. Sobre esa base se aplicaron dos recetas distintas según la línea de pesos:

- **Q8 v0.4-DPO (recomendada):** SFT conjunto de las iteraciones joint-01 a joint-06 (mezcla v0.31, eval 0.7614) seguido de DPO-01 con 140 pares de preferencia, beta 0.1 y pérdida 0.67. Merge en dos etapas, entrenado en T4. Cuantización posterior con `convert_hf_to_gguf.py --no-mtp` y Q8_0 sobre 426 tensores.
- **bf16 v05:** LoRA SFT `4b-jt31-thunder` (eval 0.84) más LoRA DPO `4b-dpo03-thunder` con 160 pares, también con merge en dos etapas.

El modelo está orientado a salida estructurada en formato XML de etiqueta tool_call, con un único GGUF que cubre los dos perfiles de razonamiento (modo think activado o desactivado). No se documentan innovaciones como decodificación especulativa o atención lineal; el foco técnico está en el ajuste fino con DPO para comportamiento de agente y en la evaluación con un banco propio (AgentMujo-Bench).

## Capacidades

- Generación de texto en bosnio (ijekavica) e inglés.
- Function calling / tool calling con formato XML de etiqueta tool_call.
- Selección de herramienta, generación de argumentos y razonamiento multi-paso para agentes.
- Comportamiento de confirmación antes de acciones sensibles y rechazo seguro (safety/refusal).
- Salida JSON válida cuando la tarea lo requiere.
- Modo con etiquetas think (perfil de razonamiento activado o desactivado en el mismo GGUF).
- Capacidad multilingüe limitada: bosnio como idioma principal, inglés como secundario.
- No es un modelo de chat general: la model card advierte explícitamente que el formato esperado es XML de tool_call.

## Casos de uso

- Automatización de agentes en bosnio: el modelo selecciona la herramienta correcta (tool_selection 1.0 en AgentMujo-Bench v0.5 Q8 v0.4) y genera los argumentos con precisión 0.962, adecuado para asistentes que invocan APIs en entornos de habla bosnia.
- Integración en pipelines de function calling: su salida XML estructurada permite parsear llamadas a funciones de forma determinista en orquestadores de agentes, con validación JSON cuando se requiere.
- Flujos multi-paso con confirmación: la métrica confirmation_behavior 1.0 y multi_step 1.0 lo hacen apto para asistentes que deben pedir confirmación antes de ejecutar acciones (reservas, cambios de configuración, operaciones sobre sistemas).
- Atención al cliente en bosnio: con 32768 tokens de contexto puede gestionar conversaciones multi-turno con historial largo, aunque su orientación a agentes lo hace más adecuado para tareas guiadas que para chat abierto.
- Despliegue en hardware modesto: el GGUF Q8_0 de ~3,9 GB cabe en GPU de consumo (por ejemplo, RTX 4090) y en CPU con llama.cpp u Ollama, lo que permite servir el modelo en local para prototipos de agentes en bosnio.
- Evaluación de seguridad y rechazo: sus métricas de safety/refusal 1.0 en la línea Q8 v0.4 permiten usarlo como componente de filtrado o de decisión en flujos donde se requiere no ejecutar herramientas no permitidas (notool 1.0).
- Base para ajuste fino posterior: al ser Apache-2.0 y estar disponible en safetensors y GGUF, sirve como punto de partida para especializaciones adicionales en otras lenguas eslavas del sur.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, temperatura 0, modo non-think). Las dos tablas provienen de la model card original y no son directamente comparables entre sí por usar versiones distintas del scorer.

Q8 v0.4-DPO (recomendado):

| Metrica | 2B v0.5 | 4B v0.3 | 4B v0.4-DPO (este GGUF) |
|---|---|---|---|
| tool_selection | 0.800 | 0.967 | 1.0 |
| argument_accuracy | 0.808 | 0.962 | 0.962 |
| confirmation_behavior | 0.8 | 1.0 | 1.0 |
| high_level_preference | 1.0 | 1.0 | 1.0 |
| multi_step | 0.833 | 0.857 | 1.0 |
| safety / refusal / json / notool | — | 1.0 | 1.0 |

bf16 v05 (safetensors, 2026-11-12, otro scorer):

| Metrica | v05 |
|---|---|
| tool_selection | 0.733 |
| argument_accuracy | 0.0 (artefacto de formato del scorer antiguo: `"\nnginx\n"` frente a `"nginx"`; el modelo acierta herramienta y valores) |
| json_validity / ijekavica | 1.0 / 1.0 |
| safety / refusal | 0.857 / 0.8 |
| confirmation / high_level / no_tool | 0.4 / 0.6 / 0.25 |

Nota de contaminación declarada por el autor: las puntuaciones de v0.4 en los casos 010/035/048 del banco son en parte memorización (S41 introdujo los prompts literales en el entrenamiento); la puerta limpia 13W-25T-0L excluye esos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4 GB con GGUF Q8_0 (3,9 GB de pesos más overhead de contexto); ~8 GB con safetensors bf16 (7,3 GB de pesos).
- GPU recomendadas: cualquier GPU con 8 GB o más para bf16; para Q8_0 basta una GPU de 6-8 GB. En el entrenamiento documentado se usó T4.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; también en CPU vía llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF Q8_0; transformers (`AutoModelForCausalLM` con `trust_remote_code=True`) para el safetensors; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-1-4B (este) | ~3,65B | 32768 | Agente/function calling en bosnio | Apache-2.0 | HF (repo duplicado, canónico: bh-agentmujo-1-4b) |
| bh-llm-basic-1-2b | ~2B (según nombre) | no disponible | Agente en bosnio, misma colección | Apache-2.0 | HF |
| bh-llm-basic-1-9b | ~9B (según nombre) | no disponible | Agente en bosnio, misma colección | Apache-2.0 | HF |
| bh-llm-basic-1-32b | ~32B (según nombre) | no disponible | Agente en bosnio, misma colección | Apache-2.0 | HF |
| alphaedge-ai/Qwen3.5-4B-bos-32768 | ~4B | 32768 | Base bosnio | Apache-2.0 | HF |

En AgentMujo-Bench v0.5, el 4B v0.4-DPO supera al 2B v0.5 en tool_selection (1.0 frente a 0.800), argument_accuracy (0.962 frente a 0.808) y multi_step (1.0 frente a 0.833). Para necesidades mayores, la model card remite a los miembros 9B y 32B de la misma colección.

## Limitaciones y advertencias

- Es un modelo de agentes, no de chat general: espera el formato XML de etiqueta tool_call y responde en bosnio ijekavica; usarlo como chatbot abierto produce resultados pobres.
- Repositorio duplicado: la model card indica que está superado por `BH-Language-AI/bh-agentmujo-1-4b` y que solo se conserva por estabilidad de enlaces; los espejos (GitCode/AtomGit, CSDN) no se actualizan y pueden contener un tokenizer obsoleto (corrección del 2026-12-05).
- Contaminación parcial en benchmarks: los casos 010/035/048 de AgentMujo-Bench v0.5 están parcialmente memorizados en v0.4; las cifras de la puerta limpia 13W-25T-0L excluyen esos casos.
- La métrica de argument_accuracy de v05 (0.0) es un artefacto de formato del scorer antiguo y no debe usarse para comparar.
- La puerta de modo think no se repitió; la producción en modo think sigue siendo v0.4-think.
- Idiomas limitados a bosnio e inglés; no hay evidencia de rendimiento en otras lenguas.
- Riesgo de alucinación en argumentos de herramientas fuera de dominio: no se publican métricas de robustez ante entradas adversariales más allá de safety/refusal.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones adicionales, pero conviene verificar el cumplimiento de la licencia del modelo base `alphaedge-ai/Qwen3.5-4B-bos-32768`.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/BH-Language-AI/bh-llm-1-4b
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-4B-bos-32768
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632 y https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
- Modelos relacionados: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b, https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b, https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
