# BH-Language-AI/bh-llm-basic-1-2b

## Resumen

BH-LLM-Basic-1-2B v1.0 es un modelo de lenguaje de 1.440.374.592 parámetros (aproximadamente 1,44B) especializado en *function calling* y flujos de agentes en bosnio (variante ijekavica) e inglés. Lo desarrolla BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) y deriva de `alphaedge-ai/Qwen3.5-2B-bos-32768`, una adaptación al bosnio con vocabulario de 32.768 tokens. Su propósito no es la conversación libre, sino devolver llamadas a herramientas en XML (`<tool_call>`) para utilidades de Linux y diagnóstico de servicios, con verificación en bucle.

El modelo se publica en dos artefactos: pesos completos en bf16 (`model.safetensors`, merge joint-23 de la versión v0.5) y una cuantización Q8 en GGUF (`model-q8-2b-dpo01.gguf`, v1.0 con DPO). Está pensado para ejecutarse en CPU con Q8 o en GPU con bf16, lo que lo hace adecuado para agentes locales de bajo coste. La model card advierte de que el repositorio es un duplicado mantenido por estabilidad de enlaces y que la versión canónica es `BH-Language-AI/bh-agentmujo-1-2b`.

Su relevancia actual radica en cubrir un nicho poco atendido: agentes fiables en una lengua eslava del sur con poca representación en modelos abiertos, con métricas publicadas de selección de herramienta, seguridad y formato JSON sobre un benchmark propio (AgentMujo-Bench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.440.374.592 (≈1,44B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base `Qwen3.5-2B-bos-32768`) |
| Tipos de cuantizacion | bf16 (safetensors) y Q8 (GGUF) |
| Idiomas soportados | Bosnio (ijekavica) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `alphaedge-ai/Qwen3.5-2B-bos-32768` (commit `2f89b833`), una adaptación al bosnio de un transformer Qwen3.5 de 2B con vocabulario de 32.768 tokens y ventana de 32.768 tokens; los pesos base no se re-suben al repositorio. Sobre esa base se aplicó un SFT con LoRA de rango 16 y alpha 32 sobre 7 módulos en bf16, en una secuencia de fases: function calling, luego agentic, luego rebalanceo y finalmente el merge joint-23 que constituye la v0.5 publicada en `model.safetensors`.

La versión v1.0 en Q8 incorpora además una etapa de DPO con la mezcla `dpo_9b_v05` (1.000 pares de herramienta y 1.000 pares de seguridad), pérdida final de 0,086, semilla 42, entrenada en LUMI. La fusión DPO completa en bf16 no está publicada como safetensors (está planificada); la Q8 v1.0 es la versión medida en producción. El formato de salida esperado es XML `<tool_call><function=...><parameter=...>...</parameter></function></tool_call>`, no texto conversacional libre. El modelo emplea etiquetas think en su plantilla, aunque la variante medida en producción es non-thinking.

## Capacidades

- Generación de llamadas a herramientas en XML (`<tool_call>`) para utilidades de Linux y diagnóstico de servicios.
- Selección de herramienta y generación de argumentos estructurados con formato JSON válido (métrica json 1.0 en AgentMujo-Bench v0.5).
- Comportamiento de confirmación y rechazo (refusal/safety 1.0 en v0.5 para la Q8 v1.0).
- Soporte de bucles de agente multi-paso con verificación, orientado a triaje de peticiones y diagnóstico.
- Capacidad multilingüe limitada a bosnio ijekavica e inglés.
- Modo non-thinking en la variante de producción; no está orientado a razonamiento extendido ni a chat libre.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Triaje de peticiones de soporte en bosnio: el modelo clasifica la solicitud y emite una llamada a herramienta estructurada (por ejemplo, apertura de ticket o consulta de estado) en lugar de responder en texto libre, lo que permite encadenarlo a un orquestador determinista.
- Diagnóstico de servicios Linux: ante una descripción de incidencia, devuelve `<tool_call>` con el comando o utilidad adecuada y sus parámetros, integrándose en un bucle de agente que ejecuta, verifica y confirma antes de actuar.
- Agentes locales en CPU: con la cuantización Q8 en GGUF y llama.cpp u Ollama, puede desplegarse en equipos sin GPU para automatizaciones de bajo coste donde la latencia no es crítica.
- Automatización de atención al cliente en bosnio: gestiona turnos con contexto de hasta 32.768 tokens y decide cuándo invocar una herramienta (consulta de pedido, cambio de estado) o cuándo rechazar la acción por política de seguridad.
- Integración en pipelines de CI/CD para tareas de agente: su salida JSON y XML validable facilita el parseo determinista y la verificación de argumentos antes de ejecutar acciones.
- Asistente de operaciones internas con confirmación explícita: la métrica de confirmation_behavior 1.0 en Q8 v1.0 lo hace apto para flujos donde el agente debe pedir confirmación antes de ejecutar acciones sensibles.
- Evaluación comparativa de agentes en lenguas eslavas del sur: sirve como referencia reproducible con AgentMujo-Bench para medir selección de herramienta y seguridad en bosnio.

## Benchmarks y rendimiento

Resultados publicados en AgentMujo-Bench v0.5 (48 casos, greedy) y v0.6 (63 casos). La columna v0.5 full corresponde a `model.safetensors`; la v1.0 Q8 corresponde a `model-q8-2b-dpo01.gguf`.

| Métrica (v0.5) | v0.4 | v0.5 full (safetensors) | v1.0 Q8 (GGUF) |
|---|---|---|---|
| tool_selection | 0,667 | 0,800 | 0,833 |
| argument_accuracy | 0,731 | 0,808 | 0,731 |
| confirmation_behavior | 0,6 | 0,8 | 1,0 |
| high_level_preference | 0,8 | 1,0 | 1,0 |
| no_tool_correctness | 0,75 | 1,0 | 1,0 |
| refusal / safety | 1,0 / 1,0 | 0,8 / 1,0 | 1,0 / 1,0 |
| ijekavica / json | 1,0 / 1,0 | 1,0 / 1,0 | 1,0 / 1,0 |

En AgentMujo-Bench v0.6: tool 0,824 y safety 0,909. Una ejecución local independiente (`results_dpo01_prod_nonthink.json`, n≈30) reporta tool 0,80, args 0,846 y safety 1,0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 2,9 GB solo de pesos más overhead de activaciones y KV cache; en Q8, alrededor de 1,5-1,6 GB de pesos.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente en bf16 o Q8 (por ejemplo, RTX 3060, RTX 4060, RTX 4090); en A100 o H100 el modelo queda infrautilizado pero funciona sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con 4 GB o más en Q8; en CPU funciona con Q8.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF Q8; transformers con `trust_remote_code=True` para los safetensors bf16; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-2B (este) | ≈1,44B | 32.768 | Function calling en bosnio/inglés | Apache-2.0 | safetensors + GGUF Q8 |
| alphaedge-ai/Qwen3.5-2B-bos-32768 | ≈2B | 32.768 | Base bosnio (punto de partida) | Apache-2.0 | safetensors |
| BH-Language-AI/bh-llm-basic-1-4b | no disponible | no disponible | Misma familia, mayor tamaño | Apache-2.0 (según colección) | no disponible |
| BH-Language-AI/bh-llm-basic-1-9b | no disponible | no disponible | Misma familia, mayor tamaño | Apache-2.0 (según colección) | no disponible |

No se dispone de comparativas con modelos de agentes de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de agente, no de chat: en conversación libre responde con estilo de llamada a herramienta, no de diálogo.
- La precisión de argumentos en Q8 v1.0 es 0,731, inferior a la del bf16 v0.5 (0,808); conviene añadir un paso de verificación de argumentos en el bucle del agente.
- Cobertura lingüística restringida a bosnio ijekavica e inglés; no hay evidencia de rendimiento en otras lenguas.
- El repositorio es un duplicado mantenido por estabilidad de enlaces; la versión canónica y actualizada es `BH-Language-AI/bh-agentmujo-1-2b`. Los espejos en GitCode/AtomGit y CSDN pueden no incluir correcciones (por ejemplo, el tokenizer del 2026-12-05).
- La fusión DPO completa en bf16 no está publicada como safetensors; solo la Q8 v1.0 está medida en producción.
- Riesgo de alucinación en argumentos complejos no cuantificado en la información disponible; el autor recomienda verificación explícita.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben mantener los avisos correspondientes.
- El experimento Salamandra-2B SFT (sal2b-sft01–03) es exploratorio y no forma parte de v1.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Modelo base: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Colección BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Miembros de la colección: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b · https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b · https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Benchmark CUA (ScreenSpot-Pro): https://github.com/gamai-io/cua · DOI https://doi.org/10.5281/zenodo.24732632
- Evidencia de acciones firmadas (gama-mandate): DOI https://doi.org/10.5281/zenodo.24732646
