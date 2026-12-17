# georgeis55/Qwen4-35B-A3B-Concise-Hermes-LoRA

## Resumen

Qwen4-35B-A3B-Concise-Hermes-LoRA es un adaptador LoRA de tipo PEFT, de apenas 14 MB y 3,44 millones de parametros entrenables (el 0,01 % de los pesos del modelo base), desarrollado por el usuario georgeis55 sobre el modelo Qwen/Qwen4-35B-A3B. Su objetivo es hacer que el modelo base sea mas conciso, rapido y decidido dentro del agente Hermes Agent de Nous Research, sin sacrificar precision en generacion de codigo.

El adaptador se aplica exclusivamente sobre las 40 proyecciones de atencion completa (q_proj, k_proj, v_proj y o_proj), que NVIDIA mantiene en BF16 sin cuantizar dentro del checkpoint nvidia/Qwen4-35B-A3B-NVFP4. Esta decision de diseno permite fusionarlo de forma sin perdidas directamente sobre el checkpoint NVFP4 oficial, sin re-cuantizacion, y publicar una version lista para servir (georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4).

El entrenamiento se realizo con Unsloth QLoRA sobre una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) en aproximadamente 3,4 horas y una epoca (159 pasos), partiendo del dataset curado georgeis55/hermes-sft-mix-curated. La relevancia actual radica en que demuestra que un ajuste fino muy ligero y bien dirigido puede reducir el consumo de tokens de razonamiento y el tiempo de ejecucion en tareas de codigo y de tool calling manteniendo o mejorando la precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; solo se ajustan las proyecciones de atencion completa (q_proj, k_proj, v_proj, o_proj) |
| Parametros totales | 3,44 M parametros entrenables en el adaptador (0,01 % de los pesos del modelo base); el modelo base Qwen4-35B-A3B tiene 35B totales |
| Parametros activos | No disponible de forma explicita; el sufijo A3B del modelo base indica 3B activos (MoE) |
| Longitud de contexto | 12.288 tokens durante el entrenamiento (max_seq_len=12288); la longitud maxima del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | Adaptador en BF16/FP32 segun PEFT; el checkpoint fusionado asociado usa NVFP4 con proyecciones de atencion en BF16 y expertos enrutados en NVFP4; el entrenamiento uso QLoRA bnb-4bit con fp8ngram |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo fusionado asociado se distribuye en formato NVFP4 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos segun la nomenclatura A3B. El LoRA se limita a las proyecciones de atencion completa (q_proj, k_proj, v_proj, o_proj), lo que lo hace compatible con la estructura del checkpoint NVFP4 de NVIDIA, donde esas capas permanecen en BF16 sin cuantizar mientras los expertos enrutados se almacenan en NVFP4.

El entrenamiento se ejecuto con Unsloth QLoRA (modelo base cuantizado danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram) dentro de la imagen nvcr.io/nvidia/pytorch:26.07-py3, sobre una unica DGX Spark (GB10, 128 GB de memoria unificada) con un pico de unos 46 GiB de RAM. Hiperparametros: r=16, lora_alpha=16, lora_dropout=0.0, lr=1e-5 con schedule coseno, grad_accum=8, max_seq_len=12288 y assistant_only_loss=True sobre el token <|im_start|>assistant. Se realizo una epoca (159 pasos) con el dataset georgeis55/hermes-sft-mix-curated (configuracion concise: 1.272 ejemplos de train y 102 de validacion, 100 % Apache-2.0 y MIT). La perdida de validacion evoluciono de 0,5941 a 0,5539 sin senales de sobreajuste.

Una innovacion destacable es el uso de replay on-policy: una primera iteracion entrenada solo con trazas de tool calling (alpha=32, lr=2e-5) redujo un 20 % los tokens de tool calling pero desestabilizo el cierre de las etiquetas think en tareas de codigo Python sin herramientas (+110 % de caracteres de razonamiento y 7 salidas vacias en HumanEval+). Anadir aproximadamente un 17 % de replay on-policy de Python sin herramientas generado por el modelo base NVFP4 y suavizar el LoRA (alpha=16, lr=1e-5) elimino la regresion y mejoro tanto velocidad como precision.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento conciso (etiquetas think) optimizado para reducir la verbosidad.
- Generacion de codigo Python de alta precision: HumanEval 97,0 % pass@1 y HumanEval+ 92,7 % pass@1 segun el autor.
- Tool calling y function calling en el formato OpenAI Tools de Hermes Agent.
- Uso dentro de agentes con razonamiento multi-paso, orientado a reducir tokens y latencia en bucles de herramientas.
- Razonamiento matematico y de programacion derivado del modelo base Qwen4-35B-A3B (capacidades del base no detalladas en la informacion disponible).
- Capacidades de vision y MTP heredadas del checkpoint NVFP4 del modelo base (los tensores de vision y MTP permanecen intactos tras la fusion).
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Agentes de codigo autonomos: el adaptador reduce un 13,5 % los tokens de razonamiento y un 11,7 % el tiempo de pared en el conjunto combinado de EvalPlus (542 tareas), lo que abarata y acelera bucles largos de generacion y verificacion de codigo.
- Integracion en Hermes Agent: en las 20 tareas de Hermes OpenAI Tools mantiene 17/20 aciertos con un 9,8 % menos de tokens y un 19,9 % menos de tiempo, adecuado para despliegues de agentes con presupuesto de latencia ajustado.
- Asistentes de programacion en produccion: la precision en HumanEval+ (92,7 %) y MBPP (89,2 %) permite usarlo como generador de funciones y parches en pipelines de CI/CD con validacion posterior.
- Servicio de inferencia sobre DGX Spark o GB10: el adaptador se fusiona sin re-cuantizacion en el checkpoint NVFP4 oficial, por lo que puede servirse directamente en hardware Blackwell con memoria unificada de 128 GB.
- Reduccion de coste en APIs de tool calling: al recortar tokens de razonamiento en tareas con herramientas, es adecuado para backends que facturan por token de salida.
- Evaluacion y reproducible research: el repositorio incluye scripts de entrenamiento, generacion de replay, fusion NVFP4 y evaluacion con recibos JSON, util para replicar experimentos de LoRA sobre modelos MoE cuantizados.
- Fine-tuning ligero como plantilla: el recetario (r=16, alpha=16, solo proyecciones de atencion) sirve de referencia para adaptar otros modelos MoE cuantizados en NVFP4 sin tocar los expertos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el checkpoint fusionado georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4 frente al base oficial nvidia/Qwen4-35B-A3B-NVFP4, con decoding greedy (temperature=0.0) y flags identicos (--fp8-dense, 4 lanes de batch, max_seq_len=16384):

| Benchmark | Base NVFP4 | Concise-Hermes NVFP4 | Delta |
|---|---:|---:|---:|
| HumanEval (base, 164 tareas) | 95,1 % | 97,0 % | +1,9 % |
| HumanEval+ (estricto, 164 tareas) | 90,2 % | 92,7 % | +2,5 % |
| MBPP (base, 378 tareas) | 88,1 % | 89,2 % | +1,1 % |
| MBPP+ (estricto, 378 tareas) | 73,0 % | 72,8 % | -0,2 % (empate) |
| Tokens combinados EvalPlus (542 tareas) | 486.301 | 420.561 | -13,5 % |
| Caracteres de razonamiento combinados | 859.264 | 710.186 | -17,4 % |
| Tiempo de pared combinado EvalPlus | 120,1 min | 106,0 min | -11,7 % |
| MBPP+ razonamiento / tokens / tiempo | 668k car. / 368k tok / 93,5 min | 505k car. / 304k tok / 78,8 min | -24,5 % / -17,4 % / -15,7 % |
| Hermes OpenAI Tools (20 tareas) | 17/20, 2.754 tok, 69,5 s | 17/20, 2.483 tok, 55,7 s | -9,8 % tok, -19,9 % tiempo |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint NVFP4 del modelo base de 35B con 3B activos requiere memoria para los pesos cuantizados en NVFP4 mas las proyecciones de atencion en BF16. El autor reporta un pico de unos 46 GiB de RAM durante el entrenamiento QLoRA en memoria unificada.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) es el hardware de referencia del autor; el formato NVFP4 esta orientado a GPUs Blackwell.
- Cabe en consumer GPU: no disponible; el modelo base de 35B en NVFP4 excede la VRAM tipica de GPUs de consumo, aunque el adaptador LoRA en si ocupa 14 MB.
- Opciones de despliegue: el adaptador se sirve con PEFT sobre el modelo base o, preferiblemente, fusionado en el checkpoint NVFP4 (georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4) con los flags --fp8-dense y max_seq_len=16384. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: en EvalPlus combinado, 106,0 min para 542 tareas con 4 lanes de batch en GB10 (frente a 120,1 min del base); en Hermes OpenAI Tools, 55,7 s para 20 tareas (frente a 69,5 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Concise-Hermes-LoRA (adaptador) | 3,44 M entrenables sobre base de 35B (3B activos) | 12.288 en entrenamiento | HumanEval 97,0 %, HumanEval+ 92,7 %, MBPP 89,2 % | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| nvidia/Qwen4-35B-A3B-NVFP4 (base oficial) | 35B (3B activos) | No disponible | HumanEval 95,1 %, HumanEval+ 90,2 %, MBPP 88,1 % | No disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B (base sin cuantizar) | 35B (3B activos) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4 (fusionado) | 35B (3B activos) | No disponible | Mismos resultados que el adaptador fusionado | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (verified: false) en el model-index.
- El adaptador esta entrenado solo en ingles; no hay evidencia de comportamiento en otros idiomas.
- El ajuste se limita a las proyecciones de atencion completa; no modifica los expertos enrutados ni las capas de vision o MTP, por lo que las ganancias se concentran en estilo de razonamiento y tool calling.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible; al heredar el comportamiento del modelo base Qwen4-35B-A3B, arrastra los sesgos y riesgos de este.
- La primera iteracion del entrenamiento mostro inestabilidad en el cierre de las etiquetas think en codigo Python sin herramientas (7 salidas vacias en HumanEval+), corregida con replay on-policy; conviene validar el comportamiento en dominios fuera de la distribucion de entrenamiento.
- El repositorio del adaptador ocupa 0,0 GB y registra 0 descargas y 0 likes; es un artefacto reciente (creado el 17 de diciembre de 2026) sin validacion comunitaria.
- La licencia Apache-2.0 del adaptador no cubre automaticamente el modelo base ni el checkpoint NVFP4 de NVIDIA, cuyas condiciones no se detallan en la informacion disponible; revisar antes de uso comercial.
- El despliegue recomendado depende del formato NVFP4 y de hardware Blackwell; no se documentan rutas alternativas (GGUF, llama.cpp) para GPUs no Blackwell.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 oficial de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Checkpoint fusionado listo para servir: https://huggingface.co/georgeis55/Qwen4-35B-A3B-Concise-Hermes-NVFP4
- Dataset SFT curado (config concise): https://huggingface.co/datasets/georgeis55/hermes-sft-mix-curated
- Indice de tareas RL curadas: https://huggingface.co/datasets/georgeis55/hermes-rl-tasks-curated
- Space explorador de tareas RL: https://huggingface.co/spaces/georgeis55/hermes-rl-tasks-explorer
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- Modelo base cuantizado para Unsloth: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram
