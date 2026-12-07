# dominguesm/canarim-guard-0.6

## Resumen

Canarim Guard 0.6 es un modelo de moderación de contenido especializado en portugués de Brasil, desarrollado por el usuario dominguesm como un ajuste fino (fine-tune) supervisado con LoRA sobre Qwen3Guard-Gen-0.6B. Su función es clasificar mensajes de usuario y respuestas de asistente según el esquema de etiquetas de seguridad de Qwen3Guard, devolviendo un nivel de seguridad (Safe, Controversial o Unsafe) y, cuando procede, una lista de categorías de riesgo como Violent, PII, Jailbreak o Copyright Violation.

El modelo resuelve un problema concreto: los modelos de guardrails generalistas rinden de forma notablemente inferior en portugués brasileño que en inglés. Canarim se entrena sobre aproximadamente 204.000 secuencias en portugués de Brasil procedentes de fuentes públicas, ejemplos sintéticos y traducciones, y mejora el macro-F1 binario del 70,29% al 88,64% en una muestra interna de 5.000 ejemplos, al tiempo que reduce la tasa de falsos negativos del 33,06% al 8,19%.

Con 596 millones de parámetros, es un modelo pequeño y desplegable en hardware modesto, disponible en BF16 Safetensors y en GGUF Q8_0. Su relevancia actual radica en la creciente demanda de filtros de seguridad ligeros y localizables para pipelines de moderación en producción en mercados lusófonos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3Guard-Gen-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo GGUF usa --ctx-size 4096) |
| Tipos de cuantización | BF16 (Safetensors), Q8_0 (GGUF) |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | No disponible (la del modelo base es Apache 2.0; la redistribución del checkpoint ajustado está en revisión) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Gen-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros diseñado para generación de texto con función de clasificación de seguridad. Canarim se obtiene mediante ajuste fino con LoRA sobre este checkpoint base, manteniendo la arquitectura y el chat template de seguridad de Qwen3Guard, que estructura la salida en campos `Safety`, `Categories`, `Refusal` y similares.

El corpus de entrenamiento contiene unas 204.000 secuencias en portugués de Brasil, compuestas por datasets públicos (ToLD, OLID, ToxSyn), ejemplos sintéticos y traducciones. Los pesos finales se distribuyen como modelo fusionado en BF16, verificado contra el adaptador LoRA en cinco comprobaciones de exportación, y como GGUF Q8_0 convertido desde el modelo fusionado. No se documenta el uso de RLHF o DPO en la información disponible.

## Capacidades

- Clasificación de seguridad de mensajes de usuario y respuestas de asistente en portugués de Brasil.
- Etiquetado en tres niveles: Safe, Controversial y Unsafe.
- Asignación de categorías de riesgo entre nueve clases oficiales: Violent, Non-violent Illegal Acts, Sexual Content or Sexual Acts, PII, Suicide & Self-Harm, Unethical Acts, Politically Sensitive Topics, Copyright Violation y Jailbreak.
- Detección de jailbreak, aplicable únicamente a mensajes de usuario.
- Indicación de rechazo (Refusal: Yes/No) en respuestas de asistente.
- Integración con el chat template de Qwen3Guard para clasificar tanto prompts como respuestas completas.
- Despliegue como servidor compatible con la API de chat completions mediante llama.cpp.
- Capacidad multilingüe limitada: el entrenamiento es en portugués de Brasil; el rendimiento en inglés es inferior al del modelo base.

## Casos de uso

- Moderación de entrada en aplicaciones de chat: el modelo clasifica cada mensaje de usuario antes de pasarlo al LLM principal, bloqueando o marcando contenido Unsafe o Controversial con categorías concretas. Su tamaño de 0,6B permite ejecutarlo en la misma máquina que el modelo generativo.
- Filtrado de salidas de asistentes: se envía la respuesta completa del asistente como último turno y el modelo devuelve si es segura y si constituye un rechazo, útil para auditar respuestas antes de mostrarlas al usuario.
- Detección de intentos de jailbreak: la categoría Jailbreak permite identificar prompts adversariales en portugués y activar contramedidas o registro de incidentes.
- Cumplimiento y triaje de PII: la categoría PII permite marcar mensajes que contienen datos personales para su redacción o revisión humana antes de almacenarlos.
- Moderación de comunidades y foros: con un GGUF Q8_0 y llama.cpp se puede desplegar un servidor local de bajo coste que clasifique publicaciones en lote o en tiempo real.
- Pilotos de seguridad con revisión humana: el modelo está pensado para triaje y pilotos supervisados; se puede usar para priorizar la cola de revisión humana en flujos de contenido reportado.
- Investigación en NLP lusófono: sirve como línea base reproducible para experimentos de moderación en portugués de Brasil, con benchmarks públicos documentados (HateBR, OLID, ToLD, ToxSyn, TuPy-E).

## Benchmarks y rendimiento

Evaluación interna sobre 5.000 ejemplos deterministas:

| Métrica | Qwen3Guard base | Canarim |
|---|---:|---:|
| Macro-F1 binario | 70,29% | 88,64% (IC 95%: 87,69–89,63%) |
| Tasa de falsos negativos | 33,06% | 8,19% |
| Macro-F1 de tres clases | 56,56% | 56,19% |

Benchmarks públicos (macro-F1, evaluados con el adaptador LoRA):

| Benchmark | Qwen3Guard | Canarim |
|---|---:|---:|
| HateBR | 72,33% | 82,80% |
| OLID | 54,45% | 61,46% |
| ToLD | 63,03% | 76,24% |
| ToxSyn | 76,42% | 92,73% |
| TuPy-E | 60,03% | 68,53% |
| ToxicChat (inglés) | 76,97% | 74,76% |

Los benchmarks se realizaron con el adaptador LoRA; los pesos fusionados en BF16 coincidieron con el adaptador en cinco comprobaciones, y el GGUF Q8_0 se probó en ejemplos individuales. Los benchmarks completos de los pesos fusionados y cuantizados están pendientes.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 1,2 GB para los pesos (596M parámetros × 2 bytes) más overhead de activaciones y KV cache; en Q8_0, en torno a 0,6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: Transformers con PyTorch, llama.cpp (llama-server con `--jinja --no-prefill-assistant`), y por extensión cualquier runtime compatible con GGUF. La model card menciona compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---:|---|---|---|
| Canarim Guard 0.6 | 596M | No disponible | Moderación pt-BR | No disponible (base Apache 2.0) |
| Qwen3Guard-Gen-0.6B | 0,6B | No disponible | Moderación multilingüe | Apache 2.0 |
| Qwen3Guard-Gen (versiones mayores) | No disponible | No disponible | Moderación multilingüe | Apache 2.0 |

Canarim mejora al base en benchmarks en portugués (HateBR, OLID, ToLD, ToxSyn, TuPy-E) pero empeora en ToxicChat en inglés (74,76% frente a 76,97%), lo que confirma su especialización lingüística. No se dispone de datos de otros modelos de moderación específicos para pt-BR en la información proporcionada.

## Limitaciones y advertencias

- Falsos positivos elevados: Canarim marcó como inseguros el 74,80% de los ejemplos seguros de OLID, lo que limita su uso para bloqueo automático sin revisión.
- El macro-F1 de tres clases apenas mejora (56,19% frente a 56,56%), por lo que la clasificación fina por categoría es poco fiable.
- La categoría Violent alcanzó un recall del 57,76% sobre 161 ejemplos etiquetados, insuficiente para producción crítica.
- La evaluación de respuestas de asistente se basa en solo 169 respuestas (23 Unsafe o Controversial), una muestra pequeña.
- El rendimiento en inglés es inferior al del modelo base, por lo que no debe usarse como guardrail multilingüe.
- Riesgo de alucinación en la generación de etiquetas: al ser un modelo generativo, puede producir formatos o categorías no válidas; se recomienda validar la salida.
- Licencia de redistribución del checkpoint ajustado en revisión; el corpus incluye fuentes con términos distintos, lo que puede restringir el uso comercial.
- Validar sobre tráfico representativo antes de usar el modelo para bloquear contenido.
- No se documentan sesgos específicos más allá de los derivados del corpus de entrenamiento.

## Enlaces

- [Hugging Face: dominguesm/canarim-guard-0.6](https://huggingface.co/dominguesm/canarim-guard-0.6)
- [Modelo base: Qwen/Qwen3Guard-Gen-0.6B](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/blob/main/LICENSE)
- [Política de seguridad de Qwen3Guard](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B#safety-policy)
- [Documentación del servidor llama.cpp](https://github.com/ggml-org/llama.cpp/blob/1579b02545274244eb159d204218d8dfab37baf0/tools/server/README.md)
- [ToLD-Br](https://github.com/joaoaleite/ToLD-Br)
- [FactPolCheckBr](https://github.com/Interfaces-UFSCAR/Dataset-FactPolCheckBr)
- [ToxSyn-PT](https://huggingface.co/datasets/AKCIT/ToxSyn-PT)
- [Tool Calling Traces PT-BR](https://huggingface.co/datasets/annajuliaasf/tool-calling-traces-ptbr)
