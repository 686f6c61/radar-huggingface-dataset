# georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4

## Resumen

Qwen4-35B-A3B-Concise-Hermes-NVFP4 es un ajuste fino del modelo oficial nvidia/Qwen4-35B-A3B-NVFP4, un transformer MoE de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario georgeis55 y su objetivo es reducir el "sobrepensamiento" (overthinking) del modelo base en tareas de agente y codigo, manteniendo o mejorando la precision. El ajuste se realizo con un LoRA (`r=16`, `alpha=16`, 14 MB) entrenado durante unas 3,4 horas en una unica NVIDIA DGX Spark (GB10), y se fusiono sin recuantizacion sobre las 40 proyecciones de atencion en BF16 del modelo NVFP4.

La relevancia de esta ficha es doble. Por un lado, muestra una tecnica de fusion "lossless" sobre pesos cuantizados en NVFP4: los expertos enrutados en ModelOpt NVFP4, la tabla PLE en FP8, la torre de vision y la cabeza MTP se copian byte a byte, y solo se modifican las proyecciones BF16. Por otro, documenta un caso practico de optimizacion de latencia y consumo de tokens en despliegues locales sobre Blackwell (GB10), con reducciones del 13,5% en tokens y del 11,7% en tiempo de pared en EvalPlus.

El modelo esta orientado a generacion de texto y codigo con soporte de tool calling y modo de razonamiento conciso (etiquetas think), y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 35B (denominacion del modelo; recuento sin verificar) |
| Parametros activos | ~3B (denominacion A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, ModelOpt), FP8 (tabla PLE), BF16 (40 proyecciones de atencion q/k/v/o) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards modificados; resto copiados byte a byte) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B de parametros totales y unos 3B activos, e incluye torre de vision (pipeline image-text-to-text), tabla PLE en FP8 y cabeza MTP (multi-token prediction). Sobre la variante cuantizada oficial de NVIDIA (nvidia/Qwen4-35B-A3B-NVFP4), el autor aplico un QLoRA restringido a las 40 proyecciones de atencion completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`) que el modelo base mantiene en BF16 sin cuantizar. El adaptador tiene `r=16`, `alpha=16`, 14 MB y 3,44 millones de parametros entrenables (0,01% de los pesos). La fusion se realiza con `W_new = W_bf16 + (alpha / r) * (B @ A)` directamente sobre los 5 shards safetensors afectados, sin recuantizar los expertos NVFP4 ni el resto de componentes.

El entrenamiento se ejecuto en aproximadamente 3,4 horas sobre una unica NVIDIA DGX Spark (GB10) con el dataset georgeis55/hermes-sft-mix-curated (configuracion `concise`). El objetivo era reducir el razonamiento excesivo dentro de Hermes Agent y mejorar la precision en codigo. El autor documento un barrido de escala de fusion (1,0x, 1,25x y 1,5x) en el que 1,0x obtiene el mejor equilibrio entre precision y tokens, y un resultado negativo de transferencia cruzada: aplicar este LoRA sobre un derivado de Qwen4 con ablacion direccional (Dark-Frost-35B-NVIDIA-NVFP4 + DFlash2) degrada HumanEval+ de 87,8% a 86,6% e incrementa el razonamiento un 51%, por lo que recomienda entrenar directamente sobre el derivado objetivo.

## Capacidades

- Generacion de texto y codigo en ingles, con modo de razonamiento conciso mediante etiquetas think.
- Soporte de tool calling y function calling, validado con Hermes OpenAI Tools (20 tareas).
- Capacidad multimodal de entrada image-text-to-text (hereda la torre de vision del modelo base, no recuantizada).
- Razonamiento multi-paso y uso en agentes, orientado a Hermes Agent.
- Decodificacion con cabeza MTP (multi-token prediction) heredada del modelo base.
- Ejecucion local en hardware Blackwell (DGX Spark GB10) mediante el motor BARE.
- No se declaran capacidades de audio ni otros idiomas distintos del ingles.

## Casos de uso

- Agentes de codigo en local: el modelo reduce el consumo de tokens de razonamiento un 13,5% y el tiempo de pared un 11,7% en EvalPlus respecto al base, lo que abarata y acelera bucles de agente en una DGX Spark o GPU Blackwell.
- Generacion de codigo en produccion: con 97,0% en HumanEval y 92,7% en HumanEval+ (pass@1), es adecuado para autocompletado y sintesis de funciones en pipelines de CI/CD con verificacion posterior.
- Tool calling en asistentes: soporta el esquema OpenAI Tools con 17/20 aciertos y un 19,9% menos de tiempo que el base, util para integraciones con APIs externas.
- Asistentes con vision: al conservar la torre de vision del modelo base, puede procesar imagenes y texto en tareas de documentacion tecnica o capturas de interfaz.
- Evaluacion y benchmarking local: el autor publica scripts y JSON crudos de evaluacion, por lo que sirve como referencia reproducible para medir overthinking en modelos MoE cuantizados.
- Despliegue en DGX Spark / GB10: el formato NVFP4 con proyecciones BF16 esta pensado para servirse con BARE (`--fp8-dense`) en hardware Blackwell con memoria limitada.
- Razonamiento conciso en entornos con presupuesto de tokens: la reduccion del 17,4% en caracteres de razonamiento ayuda cuando el coste por token o la latencia son criticos.

## Benchmarks y rendimiento

Datos declarados por el autor (562 tareas, greedy `temperature=0.0`, motor BARE en GB10):

| Benchmark | Base NVFP4 | Concise-Hermes NVFP4 | Delta |
|---|---:|---:|---:|
| HumanEval (164) | 95,1% | 97,0% | +1,9% |
| HumanEval+ (164) | 90,2% | 92,7% | +2,5% |
| MBPP (378) | 88,1% | 89,2% | +1,1% |
| MBPP+ (378) | 73,0% | 72,8% | -0,2% (empate) |
| Tokens EvalPlus (542) | 486.301 | 420.561 | -13,5% |
| Caracteres de razonamiento | 859.264 | 710.186 | -17,4% |
| Tiempo de pared EvalPlus | 120,1 min | 106,0 min | -11,7% |
| Hermes OpenAI Tools (20) | 17/20, 2.754 tok, 69,5 s | 17/20, 2.483 tok, 55,7 s | -9,8% tok, -19,9% tiempo |

Resultados adicionales declarados por el autor:

- Barrido de escala de fusion en HumanEval+ (164): 1,0x obtiene 97,0% / 92,7% con 116,7k tokens; 1,25x obtiene 95,7% / 90,9% con 131,9k tokens; 1,5x obtiene 95,7% / 92,1% con 122,9k tokens.
- LiveCodeBench (`test6`, 100 problemas posteriores a enero de 2025, `max_tokens=4096`): base 42/100 (250,3k tokens) frente a Concise 38/100 (248,8k tokens); 54/100 ejecuciones del base y 55/100 del Concise alcanzaron el limite de 4.096 tokens.
- Transferencia cruzada negativa sobre Dark-Frost-35B-NVIDIA-NVFP4 + DFlash2: HumanEval+ cae de 87,8% a 86,6% y el razonamiento sube un 51%.

## Requisitos de hardware

- El repositorio ocupa 46,9 GB, por lo que la inferencia completa requiere al menos esa capacidad de almacenamiento y VRAM equivalente en el formato NVFP4.
- Entrenamiento del LoRA: una unica NVIDIA DGX Spark (GB10), aproximadamente 3,4 horas.
- Inferencia de referencia: DGX Spark GB10 con el motor BARE y la opcion `--fp8-dense`.
- No se dispone de datos sobre ejecucion en GPUs de consumo (RTX 4090, etc.) ni sobre latencia o throughput fuera del entorno GB10.
- Opciones de despliegue documentadas: BARE en Blackwell; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia de referencia declarada: 106,0 min para 542 tareas EvalPlus en GB10 (frente a 120,1 min del base).

## Comparativa con modelos similares

Datos del autor en HumanEval+ (164, greedy `temp=0.0`) en GB10:

| Modelo (motor) | HumanEval | HumanEval+ | Tokens totales | Caracteres de razonamiento |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B Concise-Hermes NVFP4 (BARE) | 97,0% | 92,7% | 116,7k | 178,8k |
| Qwen4-35B-A3B Base NVFP4 (BARE) | 95,1% | 90,2% | 118,5k | 190,8k |
| Mistral 5 Nano NVFP4 (vLLM + MTP=1) | 96,3% | 92,7% | 145,1k | 470,9k |
| Inkling-2-Mini (SGLang + DSpark MTP) | 87,8% | 84,8% | 215,1k | 599,6k |

El autor advierte que HumanEval+ satura cerca del 92% (±1 tarea = 0,6%) y no captura el techo de razonamiento sin saturar de Mistral 5 Nano (AA v5.0.2: 35,7 frente a 24,7 de Qwen4), su capacidad de KV de 1M ni su vision nativa. No se dispone de comparativa de parametros, contexto o licencia para Mistral 5 Nano e Inkling-2-Mini en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- En LiveCodeBench el ajuste empeora el resultado (38/100 frente a 42/100 del base) y ambos modelos alcanzan el limite de 4.096 tokens en mas de la mitad de los problemas.
- El ajuste esta especializado en reducir overthinking en Hermes Agent; en otros dominios puede degradar el rendimiento.
- La fusion del LoRA no es portable a derivados con ablacion direccional: aplicarla sobre Dark-Frost-35B-NVIDIA-NVFP4 + DFlash2 empeora HumanEval+ e incrementa el razonamiento.
- El modelo hereda los sesgos y el riesgo de alucinacion del base Qwen4-35B-A3B, no evaluados en la informacion disponible.
- La licencia Apache-2.0 se hereda de nvidia/Qwen4-35B-A3B-NVFP4 y Qwen/Qwen4-35B-A3B; conviene revisar las condiciones del modelo base antes de uso comercial.
- El despliegue documentado depende del motor BARE y de hardware Blackwell; no hay soporte documentado para otros motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Adaptador LoRA y scripts: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-LoRA
- Evaluaciones crudas del LoRA: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-LoRA/tree/main/evals
- Dataset de entrenamiento: https://huggingface.co/datasets/georgeis55/hermes-sft-mix-curated
- Benchmarks cross-model en GB10: https://huggingface.co/datasets/georgeis55/dgx-spark-gb10-local-llm-benchmarks
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Mistral 5 Nano NVFP4 (referencia comparativa): https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4
