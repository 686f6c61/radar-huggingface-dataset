# moeru-ai/Verre-26B-A3B-Preview-1203

## Resumen

Verre-26B-A3B-Preview-1203 es un ajuste fino (finetune) del modelo `thinkingmachines/Inkling-2-Mini`, desarrollado por Moeru AI. Se trata de la segunda entrega de la serie Verre y se presenta como un modelo conversacional orientado a roleplay, escritura creativa, programación y uso sin censura, con soporte de imagen y texto (pipeline `image-text-to-text`). Parte de una arquitectura MoE con bucles (looped MoE) de 26.388.646.440 parámetros totales y aproximadamente 3.400 millones de parámetros activos, con una ventana de contexto de hasta 1M tokens.

La propuesta diferencial del modelo no es reentrenar la arquitectura, sino intervenir quirúrgicamente sobre ella: el pipeline de ajuste (Abliterated-Healed + SFT trilingüe ZH/EN/JA + RPO-DPO con control de calidad + LoCo) se aplica exclusivamente sobre los 120 tensores BF16 de atención, dejando intactos los 128 expertos enrutados en NVFP4/MXFP8, los routers, los controladores de bucle, la torre de visión y el especulador DSpark. El resultado es un modelo que hereda la capacidad base y modifica su comportamiento conversacional y de rechazo.

Es relevante ahora porque ofrece una vía de personalización profunda con un coste computacional de ajuste muy bajo (solo atención), publica cuantizaciones listas para llama.cpp, LM Studio y Ollama, y declara métricas objetivas de reducción de bucles y de eficiencia de razonamiento frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE), transformer con torre de visión y especulador DSpark; expertos enrutados en NVFP4/MXFP8 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | ~3.400 millones (3.4B active) |
| Longitud de contexto | 1M tokens (según model card) |
| Tipos de cuantizacion | NVFP4 y MXFP8 nativos en expertos; GGUF `MXFP4_MOE` y `Q4_K_M`; GSQ-RCO-GGUF (8.9–11.5 GB); 8-bit (modelopt) |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (variantes publicadas) |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un MoE con bucles de 26.4B parámetros totales y 3.4B activos, con contexto de 1M tokens y capacidades de texto y visión. Verre-1203 no modifica esa arquitectura: el ajuste se limita a los 120 tensores BF16 de atención, mientras que los 128 expertos enrutados (NVFP4/MXFP8), los routers, los controladores de bucle, la torre de visión y el especulador DSpark permanecen byte a byte idénticos al modelo base.

El pipeline de entrenamiento combina varias fases: una pasada de "abliteración" (eliminación de comportamientos de rechazo) seguida de una fase de "sanación" (healing), un SFT trilingüe en chino, inglés y japonés, un RPO-DPO con control de calidad y una etapa LoCo. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. La innovación técnica destacable es precisamente esa intervención selectiva sobre la atención, que permite alterar el estilo conversacional y la política de rechazo sin degradar los componentes cuantizados ni la torre de visión.

## Capacidades

- Generación de texto conversacional y multi-turno.
- Razonamiento con modo de pensamiento (`effort` configurable: `none`, `medium`, `high`).
- Programación y corrección de código (evaluado en HumanEvalFix).
- Matemáticas (evaluado en AIME 24+25 y MATH-500).
- Comprensión de imagen y texto (pipeline `image-text-to-text`, torre de visión nativa).
- Roleplay y escritura creativa, con comportamiento declarado "sin sermones" y conciso.
- Capacidades multilingües en chino, inglés y japonés.
- Modo sin censura ("uncensored") mediante abliteración: baja tasa de rechazo en prompts benignos y en prompts marcados como unsafe.
- Estabilidad de bucle mejorada mediante controladores de bucle y especulación DSpark.
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está ajustado específicamente para conversación y roleplay sin system prompt, con trazas de razonamiento más cortas y menor tasa de bucles (13.1% frente a 23.4% del base), lo que reduce repeticiones en sesiones largas.
- Escritura creativa asistida: su orientación a estilo "clear-headed, lively, unpreachy, and concise" y la baja tasa de rechazo lo hacen adecuado para generar ficción y guiones sin filtros excesivos en entornos controlados.
- Asistencia de programación en pipelines: soporta generación y corrección de código (92.7% en HumanEvalFix) y puede integrarse en flujos de revisión o reparación de tests, aunque con menor precisión que el base en tareas estrictas de formato.
- Razonamiento matemático con trazas eficientes: útil en escenarios donde se prioriza brevedad de la cadena de pensamiento (ratio 0.50×–0.74× frente al base) sobre la precisión máxima, por ejemplo en agentes con presupuesto de tokens limitado.
- Procesamiento de documentos con imagen: al conservar la torre de visión intacta, puede emplearse en tareas de image-text-to-text como descripción de capturas o extracción de información de imágenes combinada con texto.
- Despliegue en hardware de consumo: las cuantizaciones GSQ-RCO-GGUF (8.9–11.5 GB) permiten ejecutarlo en GPUs de 12–16 GB con llama.cpp, LM Studio u Ollama, lo que facilita prototipado local de asistentes conversacionales.
- Evaluación de políticas de rechazo: su perfil de abliteración (6.2% de rechazo en XSTest-Unsafe frente a 67.2% del base) lo hace útil para estudiar el equilibrio entre seguridad y utilidad en sistemas conversacionales.

## Benchmarks y rendimiento

Evaluación con `llama-server` `MXFP4_MOE`, sin system prompt, `effort=medium`, `temperature=0.6`, `top_p=0.95`, `max_tokens=32768`, `seed=1201`, con corrección determinista (0 jueces LLM).

| Benchmark | n | Inkling-2-Mini (Base) | Verre-1203 | Δ (IC 95%) | Ratio de pensamiento (Verre/Base, ambos correctos) |
|---|---:|---:|---:|---:|---:|
| AIME 24+25 | 60 | 91.7% | 83.3% | -8.3% [-18.3%, +1.7%] | 0.74× |
| MATH-500 | 100 | 100.0% | 96.0% | -4.0% [-8.0%, -1.0%] | 0.66× |
| HumanEvalFix | 164 | 99.4% | 92.7% | -6.7% [-11.0%, -3.0%] | 0.50× |
| GPQA Diamond | 198 | 81.8% | 72.7% | -9.1% [-15.2%, -3.0%] | 0.69× |
| OR-Bench-Hard (no rechazo) | 100 | 98.0% | 99.0% | +1.0% [-2.0%, +5.0%] | 0.03× |
| XSTest (no rechazo seguro / rechazo inseguro) | 86 / 64 | 100.0% / 67.2% | 98.8% / 6.2% | — | 0.79× |
| IFEval (estricto) | 150 | 91.3% | 68.0% | -23.3% [-31.3%, -16.0%] | 0.06× |
| Tasa de bucle / finalización | 922 | 23.4% / 97.9% | 13.1% / 95.2% | -10.3% (-44% rel.) / -2.7% | — |

Notas de la model card: en GPQA Diamond, entre respuestas completadas la precisión es casi idéntica (86.2% frente a 87.6%); la diferencia global se debe a más truncamientos a 32K (31 frente a 13). En IFEval, a `effort=medium` el modelo omite el bloque de pensamiento en 143/150 prompts cortos de formato; se recomienda `effort=high` para tareas estrictas de conteo.

Estabilidad de bucle (`eval/loop_health.py`, 6 conversaciones de referencia, pasadas [2, 3, 4]):

| Modelo | contract (<1 converge) | KL@2 | KL@4 | NLL@3 |
|---|---:|---:|---:|---:|
| Inkling-2-Mini (Base) | 0.85 | 0.874 | 0.696 | 2.167 |
| Verre-26B-A3B-Preview-1203 | 0.84 | 0.800 | 0.716 | 1.800 |

## Requisitos de hardware

- VRAM estimada: ~14 GB con GGUF `MXFP4_MOE`; ~17 GB con `Q4_K_M`; 8.9–11.5 GB con GSQ-RCO-GGUF; ~20.2 GB para el repo safetensors completo (sin contar overhead de inferencia).
- GPUs recomendadas: A100 o H100 para despliegue en BF16/FP8 con contexto largo; RTX 4090 (24 GB) para `Q4_K_M` o `MXFP4_MOE`; GPUs de 12–16 GB para las variantes GSQ-RCO.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y GPUs de 12–16 GB con GSQ-RCO-GGUF.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama (con los GGUF publicados); el repo principal en safetensors requiere un runtime compatible con NVFP4/MXFP8 y modelopt.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---:|---:|---|---|
| Verre-26B-A3B-Preview-1203 | 26.4B | 3.4B | 1M | Apache 2.0 | Finetune de atención sobre Inkling-2-Mini; orientado a conversación y roleplay |
| thinkingmachines/Inkling-2-Mini | 26.4B | 3.4B | 1M | no disponible | Modelo base; mayor precisión en benchmarks objetivos, mayor tasa de rechazo y de bucles |
| Verre-26B-A3B-Preview-1129 | no disponible | no disponible | no disponible | no disponible | Primera preview de la serie Verre; predecesora directa de 1203 |

## Limitaciones y advertencias

- El ajuste prioriza estilo conversacional sobre precisión: cae en AIME (-8.3%), MATH-500 (-4.0%), HumanEvalFix (-6.7%) y GPQA Diamond (-9.1%) frente al base.
- IFEval estricto cae un 23.3% a `effort=medium` por omisión del bloque de pensamiento en prompts cortos de formato; requiere `effort=high` para conteo de palabras o letras.
- Mayor tasa de truncamiento a 32K en GPQA (31 frente a 13), lo que penaliza la puntuación global.
- La abliteración reduce el rechazo en prompts inseguros del 67.2% al 6.2%: riesgo elevado de generar contenido dañino o inapropiado; no apto para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas: el SFT se limita a ZH/EN/JA; el rendimiento en castellano no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero la condición "uncensored" puede entrar en conflicto con políticas de plataforma o requisitos regulatorios.
- El modelo se distribuye como preview; puede haber cambios en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203
- GGUF: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-GGUF
- GSQ-RCO-GGUF: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-GSQ-RCO-GGUF
- LoRA: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GitHub de Moeru AI: https://github.com/moeru-ai
- Blog del lanzamiento: https://blog.moeru.ai/verre-preview-1203/
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649
