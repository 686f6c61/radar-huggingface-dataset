# georgeis55/Qwen4-35B-A3B-Concise-Hermes-LoRA

## Resumen

Qwen4-35B-A3B-Concise-Hermes-LoRA es un adaptador LoRA de atención (attention-only) de 14 MB entrenado por el usuario georgeis55 sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador modifica únicamente las 40 proyecciones de atención completa (q_proj, k_proj, v_proj, o_proj) con rango r=16 y alpha=16, lo que supone 3,44 millones de parámetros entrenables, aproximadamente el 0,01% de los pesos del modelo.

El objetivo es hacer que el modelo sea más conciso y decisivo en flujos de agentes (concretamente Hermes Agent), reduciendo el número de tokens de razonamiento y el tiempo de pared sin degradar —de hecho, mejorando ligeramente— la precisión en generación de código. Se entrenó en aproximadamente 3,4 horas sobre una única NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada.

Su relevancia práctica radica en que, al atacar solo las proyecciones de atención que NVIDIA mantiene en BF16 sin cuantizar dentro del checkpoint NVFP4 oficial (nvidia/Qwen4-35B-A3B-NVFP4), el adaptador se puede fusionar de forma sin pérdida directamente en ese checkpoint sin recuantización, y el autor publica además el modelo fusionado listo para servir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; solo proyecciones de atención (q_proj, k_proj, v_proj, o_proj) |
| Parametros totales | 3,44 M entrenables en el adaptador (r=16, alpha=16); modelo base: 35B totales |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | Hasta 16.384 tokens en las evaluaciones (max_seq_len de entrenamiento: 12.288) |
| Tipos de cuantizacion | Adaptador en safetensors; checkpoint fusionado disponible en NVFP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); checkpoint fusionado NVFP4 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (alpha 16, dropout 0.0) aplicado exclusivamente a las cuatro proyecciones de atención completa del modelo base Qwen4-35B-A3B, que es un modelo MoE de 35B totales con 3B activos. Se entrenó con Unsloth QLoRA sobre el checkpoint danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram, dentro de la imagen nvcr.io/nvidia/pytorch:26.07-py3, usando lr=1e-5 con schedule coseno, grad_accum=8, max_seq_len=12288 y assistant_only_loss sobre la etiqueta de inicio de turno de asistente. El entrenamiento duró una época (159 pasos) con un pico de unos 46 GiB de RAM en una DGX Spark (GB10).

El dataset de entrenamiento es georgeis55/hermes-sft-mix-curated (configuración concise: 1.272 ejemplos de train y 102 de validación, 100% Apache-2.0 y MIT). Un hallazgo clave del autor es que entrenar solo con trazas de tool-calling (alpha=32, lr=2e-5) reducía un 20% los tokens de Hermes pero desestabilizaba el paro de las etiquetas think en prompts de Python sin herramientas (+110% de caracteres de razonamiento y 7 salidas vacías en HumanEval+). Añadir aproximadamente un 17% de replay on-policy de Python sin herramientas (222 completions MIT) con alpha=16 y lr=1e-5 resolvió la regresión. La pérdida de validación convergió de 0,5941 a 0,5539 sin sobreajuste.

La fusión en el checkpoint NVFP4 oficial es sin pérdida porque solo actualiza las 40 tensores BF16 de self_attn repartidos en 5 shards, dejando intactos los expertos enrutados NVFP4, la tabla PLE FP8, la visión y los tensores MTP.

## Capacidades

- Generación de texto y razonamiento con modo conciso (etiquetas think más breves).
- Generación de código en Python con alta precisión (HumanEval 97,0% pass@1).
- Soporte de tool calling / function calling, validado en el conjunto Hermes OpenAI Tools (20 tareas).
- Integración en flujos de agentes multi-paso, específicamente Hermes Agent.
- Reducción de tokens de razonamiento y latencia frente al modelo base.
- Capacidades multilingües limitadas al inglés.
- Capacidad de visión y MTP heredadas del modelo base (no modificadas por el adaptador).

## Casos de uso

- Agentes de código en producción: el adaptador reduce un 13,5% los tokens y un 11,7% el tiempo de pared en EvalPlus, lo que abarata y acelera pipelines de generación de código con verificación automática.
- Integración en Hermes Agent: reduce un 9,8% los tokens y un 19,9% la latencia en las 20 tareas de herramientas, manteniendo 17/20 aciertos, ideal para agentes con muchas llamadas a herramientas.
- Servicio de código en GPU con NVFP4: al fusionarse sin pérdida en el checkpoint NVFP4 oficial, se puede desplegar directamente en GPUs Blackwell o DGX Spark con cuantización de 4 bits.
- Asistentes de programación en IDE: HumanEval+ del 92,7% pass@1 lo hace apto para autocompletado y generación de funciones Python con verificación de tests.
- Evaluación de modelos derivados: el autor documenta que los adaptadores de atención deben entrenarse sobre el derivado objetivo, útil como referencia metodológica para equipos que hacen ablaciones direccionales.
- Investigación en eficiencia de razonamiento: el adaptador sirve como caso de estudio reproducible (recetas, scripts y recibos JSON incluidos) para reducir tokens de cadena de pensamiento sin perder precisión.
- Despliegue en entornos con memoria unificada: entrenado y evaluado en DGX Spark (GB10, 128 GB), encaja en estaciones de trabajo con memoria unificada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), comparando el checkpoint fusionado NVFP4 frente al base oficial nvidia/Qwen4-35B-A3B-NVFP4 con las mismas flags de servicio (--fp8-dense, 4 batch lanes, max_seq_len=16384, temperatura 0.0):

| Benchmark | Base NVFP4 | Concise-Hermes NVFP4 | Delta |
|---|---:|---:|---:|
| HumanEval (164) | 95,1% | 97,0% | +1,9% |
| HumanEval+ (164) | 90,2% | 92,7% | +2,5% |
| MBPP (378) | 88,1% | 89,2% | +1,1% |
| MBPP+ (378) | 73,0% | 72,8% | -0,2% (empate) |
| Tokens EvalPlus combinados (542 tareas) | 486.301 | 420.561 | -13,5% |
| Caracteres de razonamiento combinados | 859.264 | 710.186 | -17,4% |
| Tiempo de pared combinado | 120,1 min | 106,0 min | -11,7% |
| Hermes OpenAI Tools (20 tareas) | 17/20 · 2.754 tok · 69,5 s | 17/20 · 2.483 tok · 55,7 s | -9,8% tok · -19,9% más rápido |

Hallazgos adicionales del autor: en LiveCodeBench (test6, 100 problemas posteriores a enero de 2025, max_tokens=4096) el base obtiene 42/100 frente a 38/100 del adaptador, con 54 y 55 ejecuciones respectivamente que alcanzan el límite de 4.096 tokens; el adaptador sacrifica algo de margen en problemas competitivos de horizonte largo a cambio de eficiencia y precisión en código estándar y uso de herramientas. En transferencia cruzada sobre un derivado con ablación direccional (Dark-Frost-35B-NVIDIA-NVFP4 + DFlash2) el adaptador empeora HumanEval+ (87,8% a 86,6%) y aumenta el razonamiento un 51%.

## Requisitos de hardware

- El adaptador LoRA ocupa 14 MB y se fusiona sin pérdida en el checkpoint NVFP4 del modelo base.
- VRAM estimada: no disponible de forma explícita; el entrenamiento usó un pico de unos 46 GiB de RAM en DGX Spark (GB10, 128 GB de memoria unificada).
- GPU recomendadas: NVIDIA DGX Spark (GB10) para el checkpoint NVFP4; el modelo base de 35B en BF16 completo requeriría GPUs de clase A100/H100 de 80 GB.
- Cabe en GPU de consumo: no disponible; el checkpoint NVFP4 está pensado para hardware Blackwell/GB10.
- Opciones de despliegue: vLLM o motor de servicio compatible con NVFP4 con flags --fp8-dense; el adaptador se aplica mediante el script recipe/merge_into_nvfp4.py.
- Latencia y throughput: en las evaluaciones, 106,0 min para 542 tareas EvalPlus con 4 batch lanes y max_seq_len=16384; 55,7 s para 20 tareas de herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Concise-Hermes-LoRA (este) | 3,44 M adaptador sobre 35B MoE (3B activos) | 16.384 en eval | HumanEval 97,0% / HumanEval+ 92,7% | Apache-2.0 | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 (base oficial) | 35B MoE (3B activos) | 16.384 en eval | HumanEval 95,1% / HumanEval+ 90,2% | no disponible | Hugging Face |
| georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4 (fusionado) | 35B MoE (3B activos) | 16.384 en eval | HumanEval 97,0% / HumanEval+ 92,7% | Apache-2.0 | Hugging Face |
| Dark-Frost-35B-NVIDIA-NVFP4 + DFlash2 (derivado con ablación) | 35B MoE (3B activos) | no disponible | HumanEval+ 87,8% con adaptador aplicado (86,6%) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado solo en inglés; no hay soporte multilingüe validado.
- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- En LiveCodeBench (problemas competitivos de horizonte largo) el adaptador rinde peor que el base (38/100 frente a 42/100) y más ejecuciones alcanzan el límite de generación.
- La transferencia cruzada a derivados con ablación direccional degrada el rendimiento; no se debe apilar el adaptador sobre modelos derivados sin reentrenar.
- Riesgo de alucinación no evaluado de forma específica en la información disponible.
- El adaptador solo modifica la atención; no altera los expertos enrutados, la visión ni la tabla PLE.
- La licencia Apache-2.0 del adaptador no cubre necesariamente los términos del modelo base, que no se detallan en la información disponible.
- El tamaño del repo aparece como 0,0 GB en la ficha de Hugging Face, aunque el autor indica 14 MB para el adaptador.
- Sesgos conocidos: no disponibles.

## Enlaces

- Adaptador LoRA: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-LoRA
- Checkpoint fusionado NVFP4: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4 oficial: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/georgeis55/hermes-sft-mix-curated
- Checkpoint Unsloth: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram
- Hermes Agent: https://github.com/NousResearch/hermes-agent
