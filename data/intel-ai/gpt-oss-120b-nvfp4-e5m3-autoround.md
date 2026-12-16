# intel-ai/gpt-oss-120b-NVFP4-E5M3-AutoRound

## Resumen

`intel-ai/gpt-oss-120b-NVFP4-E5M3-AutoRound` es una cuantización NVFP4_E5M3 del modelo abierto `openai/gpt-oss-120b` de OpenAI, producida por Intel Neural Compressor mediante AutoRound y exportada al formato `compressed-tensors`. El checkpoint parte de la versión BF16 de Unsloth (`unsloth/gpt-oss-120b-BF16`) y reduce el tamaño de 233,69 GB a 68,84 GB (unas 3,4 veces menos) cuantizando únicamente las matrices de proyección de los expertos enrutados a FP4 E2M1.

La arquitectura original se mantiene intacta: es un transformer MoE de 36 capas decodificadoras con 128 expertos enrutados por capa y routing top-4, tamaño oculto 2880, vocabulario de 201.088 tokens y una ventana de contexto máxima de 131.072 tokens. La relevancia de este checkpoint es que demuestra una ruta de cuantización de 4 bits con escalas de bloque UE5M3 sin escala global, que preserva prácticamente el rendimiento del modelo original (recuperación media del 99,84 % en los benchmarks evaluados) y cabe en 4 GPUs con paralelismo tensorial TP=4.

Es un artefacto orientado a investigación y despliegue técnico: requiere parches específicos sobre vLLM y un plugin QDQ, por lo que no es un checkpoint listo para usar sin preparación del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (36 capas decodificadoras, 128 expertos enrutados por capa, top-4 routing) |
| Parametros totales | 120B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4_E5M3: pesos FP4 E2M1, activaciones FP4 E2M1 con QDQ dinámico por bloque, group size 16, escala de bloque UE5M3 (5 bits exponente + 3 bits mantisa), sin escala global |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-e5m3-pack-quantized`); 14 shards, 41.943 tensores |

Elementos que permanecen sin cuantizar: proyecciones `self_attn` (q/k/v/o), router del MoE (`mlp.router`), `embed_tokens` y `lm_head` en BF16; los sesgos gate/up/down de los expertos en FP16.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo GPT-OSS con 36 capas decodificadoras, tamaño oculto 2880, tamaño intermedio 2880, 128 expertos enrutados por capa con routing top-4 y vocabulario de 201.088 tokens. Este checkpoint no añade entrenamiento nuevo: es una cuantización post-entrenamiento (PTQ) generada con AutoRound / `inc-quant` de Intel Neural Compressor, con `--iters 0`, `--nsamples 128`, `--seqlen 2048`, `--batch_size 8` y `scale_dtype fp16`.

La innovación técnica principal es el esquema NVFP4_E5M3 aplicado a las 13.824 matrices de proyección de expertos (`gate_proj`, `up_proj`, `down_proj` en las 36 capas y los 128 expertos). A diferencia del NVFP4 estándar, que usa escalas de bloque E4M3 y escalas globales, este esquema emplea escalas de bloque UE5M3 sin escala global, lo que elimina los tensores `weight_global_scale` e `input_global_scale` y reduce el número de tensores del checkpoint. El proceso es una simulación QDQ de W4A4, no una ejecución con kernels nativos NVFP4 W4A4.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento de varios pasos con modo de esfuerzo de razonamiento configurable (`reasoning_effort=high` en la evaluación).
- Razonamiento matemático y resolución de problemas (evaluado en `aime25` y `gsm8k`).
- Conocimiento general y respuesta a preguntas de nivel avanzado (evaluado en `mmlu` y `gpqa_diamond`).
- Arquitectura MoE con routing top-4 sobre 128 expertos por capa, que permite activar solo una fracción de los parámetros por token.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento con etiquetas think: la evaluación usa `reasoning_effort=high`, lo que indica soporte de razonamiento extendido.

## Casos de uso

- Evaluación de cuantización de 4 bits en producción: este checkpoint sirve como referencia para medir la pérdida de precisión de NVFP4_E5M3 frente a BF16 y MXFP4 en tareas de razonamiento, con una recuperación media del 99,84 % documentada.
- Despliegue de un MoE de 120B en clústeres de 4 GPUs: con TP=4 y 68,84 GB de pesos, el modelo cabe en 4 × NVIDIA RTX 6000D (sm120) con `gpu-memory-utilization 0.9`, lo que permite servir un modelo de esta escala sin infraestructura de 8 GPUs.
- Investigación sobre formatos de escala de bloque: el esquema UE5M3 sin escala global es un caso de estudio para quienes diseñan kernels de cuantización FP4 y quieren comparar escalas por bloque de 5 bits de exponente frente a E4M3.
- Razonamiento matemático de alta dificultad: con 93,33 % en `aime25` y 96,51 % en `gsm8k`, es adecuado para pipelines de resolución de problemas matemáticos donde se necesita contexto largo (131.072 tokens) para incluir enunciados y derivaciones extensas.
- Preguntas y respuestas de nivel experto: el 78,79 % en `gpqa_diamond` lo hace utilizable en asistentes de dominio científico donde se requiere razonamiento profundo y no solo recuperación de conocimiento.
- Benchmarking de plugins QDQ en vLLM: el checkpoint incluye parches (`vllm_qdq_plugin_gpt_oss_e5m3.patch`, entre otros) que sirven como referencia para validar rutas de carga de expertos GPT-OSS en `compressed-tensors`.
- Generación de código: no hay datos de benchmarks de código en la información disponible, por lo que su idoneidad en este escenario no está verificada.

## Benchmarks y rendimiento

Evaluación con EvalScope 1.15.1 a través de la API compatible con OpenAI de vLLM, `reasoning_effort=high`, `temperature=1.0`, `top_p=1.0`, `max_tokens=65536`, `max_model_len=131072`, `eval_batch_size=64`, `num_runs=1`, TP=4. Baseline: `openai/gpt-oss-120b` MXFP4.

| Benchmark | MXFP4 baseline | Este modelo | Delta | Recuperación |
|---|---:|---:|---:|---:|
| `aime25` | 93,33 % | 93,33 % | 0,00 pp | 100,00 % |
| `gpqa_diamond` | 78,79 % | 78,79 % | 0,00 pp | 100,00 % |
| `gsm8k` | 96,59 % | 96,51 % | −0,08 pp | 99,92 % |
| `mmlu` | 89,42 % | 88,91 % | −0,51 pp | 99,43 % |
| **Media** | **89,5325 %** | **89,385 %** | **−0,15 pp** | **99,84 %** |

Pérdida relativa media: 0,1647 % (`tolerable_loss=0.02`, gate PASS).

Advertencias de la evaluación: una sola ejecución a `temperature=1.0`; `aime25` solo tiene 30 muestras; es una simulación QDQ de W4A4 y no un resultado de kernel nativo NVFP4 W4A4; el baseline es el checkpoint MXFP4 original y el candidato deriva de una versión BF16 del mismo modelo.

## Requisitos de hardware

- Tamaño del checkpoint: 68,84 GB en 14 shards (frente a 233,69 GB del BF16 fuente).
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de pesos más la caché KV para 131.072 tokens determina el requisito real.
- Configuración probada: 4 × NVIDIA RTX 6000D (sm120) con TP=4 y `gpu-memory-utilization 0.9`.
- TP=4 es obligatorio: con TP=8 el tamaño intermedio por partición sería 360, no divisible por el group size 16.
- GPU recomendadas: no disponible más allá de la configuración RTX 6000D probada.
- ¿Cabe en GPU de consumo? No disponible; el tamaño de 68,84 GB excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1011+g0a35d3d8c (nightly) con PyTorch 2.14.0+cu130, transformers 5.27.1 y compressed-tensors 0.20.1, más los parches `vllm_all_nvfp4_gpt_oss.patch`, `vllm_qdq_plugin_gpt_oss_bias.patch` y `vllm_qdq_plugin_gpt_oss_e5m3.patch`. Requiere `VLLM_QDQ=1` y `VLLM_QDQ_CUTE=1`.
- Latencia y throughput: no disponibles.
- Prueba de humo documentada: `2+2 -> 4.` en el entorno probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `openai/gpt-oss-120b` (MXFP4) | 120B | 131.072 | MXFP4 | Baseline: media 89,5325 % | apache-2.0 (según este repo) | Hugging Face |
| `unsloth/gpt-oss-120b-BF16` | 120B | 131.072 | BF16 (233,69 GB) | no disponible | no disponible | Hugging Face |
| `intel-ai/gpt-oss-120b-NVFP4-E5M3-AutoRound` | 120B | 131.072 | NVFP4_E5M3 (68,84 GB) | Media 89,385 % (99,84 % de recuperación) | apache-2.0 | Hugging Face |

Frente al baseline MXFP4, este checkpoint reduce el tamaño a menos de un tercio del BF16 con una pérdida media de 0,15 puntos porcentuales. La comparación con otras alternativas de cuantización de 4 bits (AWQ, GPTQ, NVFP4 estándar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Requiere parches específicos sobre `site-packages` de vLLM y un plugin QDQ; sin `vllm_qdq_plugin_gpt_oss_e5m3.patch`, compressed-tensors selecciona la ruta NVFP4 estándar y falla porque espera tensores E4M3 y escalas globales que este checkpoint no tiene.
- Los parches usan rutas absolutas del entorno donde se generaron, por lo que hay que adaptarlos al entorno de destino.
- TP=4 es obligatorio; TP=8 rompe la divisibilidad por el group size 16.
- Solo soporta inglés según la model card.
- La evaluación es una simulación QDQ de W4A4, no una ejecución con kernels nativos NVFP4 W4A4; el rendimiento real en producción puede diferir.
- Evaluación de una sola ejecución a `temperature=1.0` y con solo 30 muestras en `aime25`, por lo que los deltas tienen ruido estadístico.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los parches de vLLM deben verificarse por separado.
- El checkpoint tiene 2 descargas y 0 likes en el momento de la ficha, lo que indica un artefacto muy reciente y poco validado por la comunidad.
- El recuento de parámetros no está verificado; no se debe inferir VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/gpt-oss-120b-NVFP4-E5M3-AutoRound
- Modelo base BF16: https://huggingface.co/unsloth/gpt-oss-120b-BF16
- Modelo original: https://huggingface.co/openai/gpt-oss-120b
- Paper AutoRound (referencia arXiv): https://arxiv.org/abs/2309.05516
