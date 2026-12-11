# LoNebula/Nebula-2-mqa

## Resumen

Nebula-2-mqa es un checkpoint candidato de Nebula 2.0, un modelo de lenguaje base de aproximadamente 79 millones de parámetros desarrollado por LoNebula (Nebou Rocket) y entrenado desde cero para japonés e inglés. Se trata de un decoder de estilo Qwen3 con QK-norm, 24 capas, dimensión oculta de 448 y un vocabulario de 64.000 tokens, entrenado sobre unos 8.000 millones de tokens en una única pasada. Es uno de los candidatos de arquitectura entrenados bajo el plan pre-registrado en `docs/n2-plan.md`, y su selección como release final depende de la regla definida en ese plan tras la evaluación de 14 tareas.

El modelo está pensado como base (no instruct) para investigación en modelos pequeños multilingües, con un sesgo claro hacia el japonés: el 65% del corpus es japonés y el 35% restante inglés. Su relevancia radica en la transparencia metodológica (plan pre-registrado, evaluación con lm-evaluation-harness bajo una configuración fija) y en que compite directamente con modelos pequeños consolidados como SmolLM2-135M, MobileLLM-R1-140M, llm-jp-3-150m o gemma-3-270m, manteniendo un tamaño notablemente inferior.

La variante "mqa" hace referencia al uso de multi-query attention (7 cabezas de consulta y 1 cabeza de clave/valor), una elección que reduce el coste de memoria de la caché KV frente a la atención multi-cabeza convencional en este rango de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Qwen3 con QK-norm, RMSNorm, activación SiLU |
| Parametros totales | 78.930.368 (≈79M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el repo publica safetensors en precisión original; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Capas | 24 |
| Dimension oculta (d_model) | 448 |
| Cabezas de atencion | 7 de consulta, 1 de clave/valor (MQA) |
| Dimension por cabeza | 64 |
| Tamano de FFN | 1.216 |
| Vocabulario | 64.000 (embeddings atados) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

Nebula-2-mqa es un transformer decoder denso de 24 capas con dimensión oculta 448, FFN de 1.216 y vocabulario de 64.000 tokens con embeddings atados. Incorpora RMSNorm con QK-norm y activación SiLU, siguiendo el diseño de Qwen3. La atención es multi-query (7 cabezas de consulta y una única cabeza de clave/valor), lo que reduce la huella de la caché KV durante la inferencia. El contexto máximo es de 2.048 tokens.

El entrenamiento se realizó desde cero sobre la mezcla Nebula-1.5 D2 (`data/sources-jaheavy.yaml`, con predominio de japonés), una sola pasada de 8.000 millones de tokens en 15.265 pasos con batch de 256 y 2.048 tokens por muestra. Se usó AdamW con LR pico de 0,003, schedule WSD (1% warmup, 20% decay) y weight decay 0,1. La función objetivo combina entropía cruzada de siguiente token con destilación de logits desde v15_jaheavy (alpha 0,5, temperatura 2,0). La composición del corpus es: fineweb-edu sample-10BT (30%, inglés), finemath-4plus (2%, inglés), Wikipedia en inglés (2%), fineweb-2-edu-japanese sample_10BT (55%, japonés) y Wikipedia en japonés (10%). La pérdida de validación sobre 40.260.174 tokens retenidos fue de 2,981 global, 3,114 en inglés y 2,909 en japonés.

## Capacidades

- Generación de texto autoregresiva en japonés e inglés como modelo base (no ajustado para instrucciones).
- Razonamiento básico y conocimiento general de nivel bajo, coherente con su tamaño de 79M.
- Capacidades matemáticas muy limitadas (GSM8K en torno al 0,4%).
- Comprensión lectora y sentido común elementales (ARC-e ≈42%, HellaSwag ≈29%, PIQA ≈58%).
- Manejo de tareas de inferencia lingüística y analogías en japonés (JNLI ≈43%, JComQA ≈61%).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking).
- Capacidad multilingüe limitada a los dos idiomas de entrenamiento; no se garantiza comportamiento en otros idiomas.

## Casos de uso

- Investigación en modelos pequeños desde cero: sirve como referencia reproducible para estudiar el efecto de decisiones de arquitectura (MQA frente a MHA, profundidad frente a anchura) en el régimen de 79M de parámetros, dado que el plan de entrenamiento está pre-registrado y documentado.
- Clasificación y etiquetado de texto en japonés: con contexto de 2.048 tokens y buen rendimiento relativo en JComQA y JNLI, puede usarse como extractor de características o para fine-tuning en tareas de clasificación de frases cortas.
- Generación de texto auxiliar en aplicaciones japonesas de bajo coste: borradores, autocompletado o expansión de plantillas donde el despliegue en CPU o en GPU modesta es un requisito.
- Fine-tuning específico de dominio: al ser un modelo base pequeño con licencia Apache 2.0, es adecuado para ajuste supervisado en dominios acotados (atención al cliente, documentación técnica) con presupuestos de cómputo reducidos.
- Educación e investigación lingüística: permite experimentar con destilación de logits y schedules WSD en modelos de menos de 100M de parámetros.
- Prototipado rápido en entornos con recursos limitados: su tamaño (0,3 GB en safetensors) permite cargarlo en memoria de GPU consumer e iterar rápidamente sobre pipelines de generación.
- Evaluación comparativa de modelos pequeños: sirve como baseline en estudios que comparen arquitecturas en el rango 70M-150M con métricas en inglés y japonés.

## Benchmarks y rendimiento

Resultados medidos por el autor con lm-evaluation-harness 0.4.13 bajo una configuración fija (misma semilla, dtype y batch size). Valores en porcentaje.

| Modelo | Params | MMLU | ARC-e | ARC-c | HellaSwag | WinoGrande | PIQA | LAMBADA | GSM8K | MMLU-ja | JComQA | JNLI | XWinograd-ja | Belebele-ja | MGSM-ja | Avg (en) | Avg (ja) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nebula-2-deep | 76M | 26,0 | 41,5 | 23,5 | 28,7 | 48,4 | 59,6 | 22,5 | 0,6 | 26,2 | 52,1 | 40,6 | 54,2 | 22,7 | 1,2 | 31,3 | 32,8 |
| Nebula-2-wide | 78M | 27,0 | 41,2 | 23,3 | 28,5 | 50,4 | 57,9 | 21,6 | 0,5 | 26,8 | 47,4 | 42,0 | 53,2 | 24,3 | 1,2 | 31,3 | 32,5 |
| **Nebula-2-mqa** | 79M | 26,3 | 41,9 | 22,7 | 28,6 | 51,5 | 58,4 | 20,7 | 0,4 | 25,5 | 60,6 | 42,6 | 55,3 | 22,9 | 0,8 | 31,3 | 34,6 |
| Nebula A0 | 122M | 25,0 | 38,4 | 23,6 | 27,5 | 51,0 | 58,2 | 17,7 | 0,2 | 24,8 | 42,9 | 45,5 | 54,7 | 22,7 | 1,6 | 30,2 | 32,0 |
| Nebula A0' | 122M | 26,3 | 40,3 | 22,9 | 27,9 | 50,9 | 57,7 | 19,1 | 0,5 | 26,4 | 43,5 | 41,7 | 52,6 | 23,1 | 1,6 | 30,7 | 31,5 |
| Nebula A1 | 122M | 25,9 | 39,3 | 23,4 | 27,9 | 50,3 | 57,1 | 17,8 | 0,7 | 26,7 | 39,6 | 46,9 | 54,5 | 23,3 | 1,2 | 30,3 | 32,0 |
| Nebula A2 | 122M | 26,4 | 39,4 | 23,2 | 28,1 | 51,6 | 58,2 | 18,7 | 0,6 | 25,8 | 47,7 | 41,0 | 52,9 | 22,8 | 1,6 | 30,8 | 32,0 |
| Nebula-1.5 a0ext | 122M | 26,5 | 43,6 | 24,4 | 30,5 | 50,7 | 60,3 | 25,6 | 0,7 | 26,4 | 57,1 | 44,2 | 54,7 | 22,9 | 2,0 | 32,8 | 34,6 |
| Nebula-1.5 jaheavy | 122M | 26,8 | 43,3 | 24,1 | 30,0 | 50,4 | 58,8 | 24,6 | 0,2 | 26,7 | 59,2 | 41,2 | 54,7 | 28,0 | 1,2 | 32,3 | 35,2 |
| SmolLM2-135M | 135M | 25,2 | 58,4 | 30,0 | 43,0 | 53,0 | 68,3 | 42,9 | 1,4 | 26,4 | 23,1 | 44,7 | 51,6 | 22,9 | 1,2 | 40,3 | 28,3 |
| MobileLLM-R1-140M-base | 140M | 23,8 | 50,0 | 24,7 | 34,1 | 50,7 | 62,9 | 31,2 | 19,0 | 25,3 | 22,0 | 49,9 | 52,2 | 21,4 | 1,6 | 37,1 | 28,7 |
| llm-jp-3-150m | 152M | 25,8 | 38,3 | 24,7 | 31,6 | 50,0 | 60,9 | 28,2 | 0,2 | 25,9 | 56,7 | 46,7 | 55,0 | 24,2 | 1,2 | 32,5 | 35,0 |
| gemma-3-270m | 268M | 26,5 | 57,2 | 28,1 | 41,4 | 53,6 | 67,8 | 42,9 | 1,3 | 27,3 | 46,1 | 38,4 | 55,2 | 23,1 | 1,2 | 39,8 | 31,9 |
| LFM2-350M | 354M | 43,1 | 66,7 | 39,6 | 49,0 | 56,7 | 69,0 | 39,8 | 34,0 | 36,8 | 54,6 | 36,8 | 54,8 | 39,8 | 0,0 | 49,8 | 37,1 |
| MobileLLM-R1-360M-base | 359M | 26,5 | 61,2 | 34,4 | 44,1 | 55,2 | 69,0 | 39,4 | 41,6 | 24,0 | 29,2 | **55,0** | 53,4 | 27,6 | 0,0 | 46,4 | 31,5 |
| SmolLM2-360M | 362M | 25,1 | 68,1 | 38,1 | 56,2 | **59,7** | **72,0** | **53,2** | 4,2 | 26,0 | 26,6 | 49,3 | 51,5 | 28,2 | 2,0 | 47,1 | 30,6 |
| pythia-410m | 405M | 26,6 | 45,2 | 24,3 | 40,4 | 53,0 | 67,0 | 47,5 | 1,2 | 26,3 | 26,1 | 37,4 | 52,8 | 23,1 | 0,8 | 38,2 | 27,8 |
| llm-jp-3-440m | 447M | 24,8 | 45,1 | 24,3 | 42,5 | 52,0 | 66,7 | 39,5 | 1,3 | 24,9 | 59,8 | 40,3 | 58,3 | 22,1 | 0,8 | 37,0 | 34,4 |
| Qwen2.5-0.5B | 494M | 47,6 | 58,8 | 31,9 | 52,1 | 56,7 | 70,0 | 52,0 | 34,1 | 37,5 | 35,8 | 39,8 | 58,3 | 33,4 | 0,0 | 50,4 | 34,1 |
| LFM2-700M | 742M | **49,4** | **71,0** | **46,9** | **57,5** | 59,1 | 71,0 | 45,1 | **46,4** | **42,6** | 65,1 | 29,8 | 58,9 | **44,2** | 12,4 | **55,8** | **42,2** |
| sarashina2.2-0.5b | 793M | 27,3 | 37,0 | 26,7 | 35,8 | 54,8 | 58,1 | 35,1 | 19,4 | 27,8 | **72,7** | 30,3 | **66,0** | 27,3 | **23,6** | 36,8 | 41,3 |

El autor indica que no se midieron Qwen3-0.6B-Base ni otros modelos de la lista (la tabla de la model card queda truncada en ese punto). La media en inglés de Nebula-2-mqa es 31,3 y la media en japonés 34,6, la mejor de la familia Nebula 2.0 y competitiva con llm-jp-3-150m en tareas japonesas pese a tener la mitad de parámetros. Frente a modelos de 350M-800M, queda por debajo en tareas de inglés (ARC, HellaSwag, LAMBADA, GSM8K), pero se mantiene en rango en varias tareas japonesas (JComQA 60,6, XWinograd-ja 55,3).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp32, aproximadamente 0,32 GB; en fp16/bf16, unos 0,16 GB; en cuantización de 8 bits, unos 0,08 GB. La caché KV con contexto de 2.048 tokens y una sola cabeza KV es muy reducida.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente. Una RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan sin problema; también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer de los últimos años, e incluso en iGPU y Raspberry Pi con llama.cpp en cuantización Q4.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el repo está marcado como endpoints_compatible), llama.cpp y Ollama previa conversión a GGUF (no se publican GGUF oficiales), y vLLM (soporte de arquitectura Qwen3-style, verificar compatibilidad exacta con la variante MQA).
- Latencia y throughput estimados: no disponibles. Por tamaño, en una RTX 4090 en fp16 se espera un throughput muy alto (varios miles de tokens por segundo con batching), pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Avg (en) | Avg (ja) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Nebula-2-mqa | 79M | 2.048 | 31,3 | 34,6 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8.192 (según model card pública) | 40,3 | 28,3 | Apache 2.0 | Hugging Face |
| llm-jp-3-150m | 152M | 4.096 (según model card pública) | 32,5 | 35,0 | Apache 2.0 | Hugging Face |
| gemma-3-270m | 268M | 32.768 (según model card pública) | 39,8 | 31,9 | Gemma Terms | Hugging Face |
| sarashina2.2-0.5b | 793M | 4.096 (según model card pública) | 36,8 | 41,3 | Apache 2.0 | Hugging Face |

Nebula-2-mqa destaca por ofrecer el mejor promedio en japonés de su familia y un rendimiento en tareas japonesas cercano a llm-jp-3-150m con la mitad de parámetros, a costa de un rendimiento claramente inferior en tareas de inglés y matemáticas frente a SmolLM2-135M o gemma-3-270m. Los datos de contexto de los modelos comparables provienen de sus model cards públicas y no de la información proporcionada por el autor; verificar antes de usar en producción.

## Limitaciones y advertencias

- Es un modelo base, no ajustado para instrucciones ni para diálogo; no debe esperarse comportamiento de asistente sin fine-tuning.
- Riesgo alto de alucinación y de generar texto incoherente en tareas de razonamiento o matemáticas (GSM8K 0,4%, MGSM-ja 0,8%).
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a japonés e inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Sesgos potenciales derivados del corpus (fineweb-edu, finemath, Wikipedia y fineweb-2-edu-japanese), no auditados por el autor.
- La model card advierte explícitamente de que la pérdida de validación no es un benchmark; los resultados de benchmarks deben interpretarse con cautela por el tamaño reducido del modelo.
- Es un checkpoint candidato: la release final se decide según la regla del plan pre-registrado tras la evaluación de 14 tareas, por lo que podría no ser la versión definitiva de Nebula 2.0.
- La licencia Apache 2.0 permite uso comercial, pero el modelo, al ser base y pequeño, no es adecuado para producción sin ajuste y validación previos.
- No se publican pesos cuantizados oficiales ni GGUF; la conversión corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LoNebula/Nebula-2-mqa
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Wikipedia (inglés): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Plan de entrenamiento: `docs/n2-plan.md` (referenciado en la model card, no enlazado)
