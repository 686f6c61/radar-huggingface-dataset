# banyohavlusu23/Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF es un ajuste fino por destilación del modelo Qwen4-35B-A3B, publicado por el usuario banyohavlusu23 en Hugging Face. El modelo parte del backbone nativo en BF16 de Qwen4-35B-A3B (arquitectura MoE con 35.896 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B) y se entrena sobre 400 trayectorias curadas del dataset Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill, empleando DeepSeek-V4.1-Flash como modelo profesor. El objetivo es transferir capacidades de programación competitiva y razonamiento en cadena de pensamiento (raw-CoT) al modelo base.

La receta es un LoRA nativo en BF16 de una sola época (r=32, alpha=32, lr=5e-5, cosine decay, batch efectivo 8), con los routers del MoE congelados y objetivos en atención, GatedDeltaNet y shared_expert. El merge se realiza shard a shard con acumulación en FP32 hacia safetensors BF16. La pérdida evoluciona de 1,0468 a 0,9951 en 50 pasos de optimizador. El resultado se exporta a GGUF en tres cuantizaciones (Q4_K_M, IQ4_XS, Q3_K_M) más el adaptador LoRA BF16 original.

Es relevante ahora porque ofrece una vía lista para producción (llama.cpp, agentes tipo OpenCode/Cline) de un modelo de código destilado de un profesor frontera, con licencia Apache 2.0 y un esquema de cuantización que separa la tabla PLE (engram) del backbone para reutilizarla entre modelos de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención y GatedDeltaNet (hibrida, según targets del LoRA); tabla PLE (per-layer embedding / engram) separada |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~3B (denominación A3B del nombre; valor exacto no disponible) |
| Longitud de contexto | 65.536 tokens (configurado en el quickstart con `-c 65536`; máximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M (backbone); PLE en Q8_0 (~20,8 GB) o IQ4_NL (~11,5 GB); LoRA BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone y PLE) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) que combina capas de atención con capas GatedDeltaNet, e incorpora una tabla de per-layer embedding (PLE, también llamada engram) de 20.500 millones de parámetros en la capa 2. Esta tabla no se modifica durante el ajuste fino, por lo que los GGUF del backbone se exportan con `--no-ple` y se emparejan con un shard PLE independiente reutilizable entre modelos de la misma base.

El entrenamiento consiste en un LoRA de rango 32 en BF16 (alpha=32, lr=5e-5, decaimiento coseno, batch efectivo 8) durante una época sobre 400 trayectorias curadas con `max_seq=4096` y enmascaramiento de pérdida solo en tokens del asistente. Los routers del MoE permanecen congelados; los objetivos del LoRA son atención, GatedDeltaNet y shared_expert. El merge se hace shard a shard con acumulación FP32 hacia BF16. La pérdida pasa de 1,0468 a 0,9951 en 50 pasos. No se documentan fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento en cadena de pensamiento (raw-CoT) destilado del profesor DeepSeek-V4.1-Flash.
- Programación competitiva: resolución de problemas algorítmicos y síntesis de código.
- Depuración y corrección de código (según el foco declarado de la familia).
- Tool calling nativo con formato XML `<tool_call><function=...>` de Qwen4, habilitado con `--jinja` en llama.cpp.
- Uso en agentes de codificación multi-paso (OpenCode, Cline, Roo).
- Control de esfuerzo de razonamiento mediante `reasoning_effort` (p. ej. `"low"` para turnos más rápidos con menos VRAM).
- Capacidades multilingües: no disponible (no se declaran idiomas).

## Casos de uso

- Asistencia en programación competitiva: el modelo se emplea para resolver problemas algorítmicos y generar soluciones con razonamiento explícito, aprovechando la destilación específica sobre trayectorias de competitive coding.
- Agente de codificación en el IDE: integrado en OpenCode, Cline o Roo mediante `llama-server` con `--jinja`, el modelo puede invocar herramientas (lectura de ficheros, ejecución de tests) en flujos multi-paso.
- Depuración automatizada: dado un fallo y el código relevante, el modelo razona sobre la causa y propone parches, apoyándose en el modo CoT destilado.
- Generación de tests unitarios: a partir de una firma de función o un módulo, produce casos de prueba, adecuado por su entrenamiento en código y su contexto de 65.536 tokens.
- Revisión de código en pipelines de CI: desplegado con llama.cpp en un servidor interno, puede analizar diffs y señalar problemas antes del merge.
- Prototipado local en estaciones de trabajo: al caber en GPUs de consumo con cuantización Q4_K_M más PLE Q8_0, permite iterar sin depender de APIs externas.
- Automatización de tareas de refactorización: con contexto largo puede procesar varios ficheros y aplicar cambios coherentes en un solo turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la progresión de pérdida de entrenamiento (1,0468 → 0,9951 en 50 pasos), que no constituye una evaluación de capacidades.

## Requisitos de hardware

- VRAM estimada: el repo completo pesa 59,1 GB; el backbone Q4_K_M más el PLE Q8_0 (~20,8 GB) requiere del orden de 25-30 GB en total, dependiendo de la caché KV. El PLE IQ4_NL (~11,5 GB) reduce el requisito.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para configuraciones ajustadas con PLE IQ4_NL y contexto reducido.
- GPU de consumo: viable en RTX 4090 con cuantización Q3_K_M o IQ4_XS y PLE IQ4_NL; en GPUs de 16 GB probablemente no quepa con contexto largo.
- Despliegue: llama.cpp (`llama-server`), con `--jinja`, `--ngl 999`, caché K/V en q8_0 y `--ple` apuntando al shard PLE. Compatible con endpoints tipo OpenAI (`endpoints_compatible`).
- Latencia y throughput: no disponibles. El uso de `reasoning_effort: low` o `--no-reasoning-preserve` reduce el coste por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled (este) | 35,9B totales / ~3B activos | 65.536 (configurado) | Programación competitiva, CoT destilado | Apache 2.0 | GGUF + LoRA BF16 |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled | 35,9B totales / ~3B activos | no disponible | Coding y depuración (profesor Fable 5) | Apache 2.0 | GGUF (Q8_0 a IQ2_XXS) |
| Qwen4-35B-A3B-GLM-5.2-Coding-Distilled | 35,9B totales / ~3B activos | no disponible | Coding y depuración (profesor GLM-5.2) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Kimi-K3-Coding-Distilled | 35,9B totales / ~3B activos | no disponible | Coding y depuración (profesor Kimi K3) | Apache 2.0 | GGUF |

Los tres comparables comparten base y receta, diferenciándose solo en el profesor de destilación; no hay datos de benchmarks que permitan ordenarlos por rendimiento.

## Limitaciones y advertencias

- Entrenamiento muy reducido: solo 400 trayectorias y 50 pasos de optimizador, lo que limita la generalización y puede provocar olvido catastrófico de capacidades del modelo base.
- Riesgo de alucinación en código: al ser un ajuste fino pequeño sobre datos sintéticos de un profesor, puede generar APIs o funciones inexistentes.
- Idiomas soportados no declarados; el comportamiento multilingüe no está garantizado.
- Dependencia de dos ficheros (backbone + shard PLE): un emparejamiento incorrecto o una versión PLE incompatible puede degradar la calidad.
- El contexto máximo nativo no está documentado; 65.536 es solo la configuración del quickstart.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen4-35B-A3B y del dataset de destilación.
- No hay benchmarks publicados; no se recomienda su adopción en producción sin evaluación propia en el dominio objetivo.
- El autor es un particular (banyohavlusu23), no el equipo de Qwen; no hay garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-DeepSeek-V4.1-Flash-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill
- Shard PLE Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Colección Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Hermano Fable 5: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Hermano GLM-5.2: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-GLM-5.2-Coding-Distilled-GGUF
- Hermano Kimi K3: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Kimi-K3-Coding-Distilled-GGUF
- Hermano Unbound-Lucid: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Unbound-Lucid-GGUF
