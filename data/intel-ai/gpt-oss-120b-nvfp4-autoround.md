# intel-ai/gpt-oss-120b-NVFP4-AutoRound

## Resumen

`intel-ai/gpt-oss-120b-NVFP4-AutoRound` es un checkpoint cuantizado en NVFP4 del modelo abierto `openai/gpt-oss-120b`, producido por Intel Neural Compressor (`inc-quant`) mediante AutoRound y exportado al formato `compressed-tensors`. El punto de partida es la version BF16 publicada por Unsloth (`unsloth/gpt-oss-120b-BF16`), derivada del checkpoint original de OpenAI. El modelo conserva la arquitectura GPT-OSS: un transformer MoE de 36 capas decodificadoras con 128 expertos enrutados por capa y routing top-4, tamano oculto de 2880, contexto maximo de 131 072 tokens y vocabulario de 201 088 entradas.

La cuantizacion se aplica exclusivamente a las 13 824 matrices de proyeccion de los expertos (`gate_proj`, `up_proj`, `down_proj`), mientras que las proyecciones de atencion (`self_attn`), el router MoE, los embeddings, la LM head y los sesgos de los expertos permanecen en BF16 o FP16. El resultado reduce el peso de 233,69 GB (BF16) a 68,84 GB, aproximadamente 3,4 veces menos, con una perdida media de 1,69 puntos porcentuales en la evaluacion publicada.

Su relevancia actual radica en que permite servir un modelo MoE de 120 000 millones de parametros en GPUs que no disponen de kernel nativo NVFP4 W4A4 para MoE con soporte de sesgo por experto, como las sm120. El checkpoint esta pensado para vLLM con tensor parallelism de 4 y requiere parches locales especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GPT-OSS), 36 capas decodificadoras, 128 expertos enrutados por capa, routing top-4 |
| Parametros totales | 120 000 millones (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 131 072 tokens |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group size 16, escala de bloque FP8 E4M3, escala global FP32), exportado como `nvfp4-pack-quantized` con `compressed-tensors`; pesos no cuantizados en BF16 y FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (13 shards, 69 591 tensores), libreria `vllm`, metodo `compressed-tensors` |

Otros datos tecnicos relevantes: tamano oculto 2880, tamano intermedio 2880, vocabulario 201 088, tamano del repo 68,9 GB.

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura GPT-OSS sin modificaciones estructurales: 36 capas decodificadoras con atencion estandar y un bloque MoE en cada capa que contiene 128 expertos enrutados con seleccion top-4. La cuantizacion NVFP4 se aplica a las 13 824 matrices `gate_proj`, `up_proj` y `down_proj` de los expertos, con pesos FP4 E2M1 agrupados en bloques de 16, escala de bloque FP8 E4M3 y escala global FP32 por experto (tanto para pesos como para entradas estaticas). Las proyecciones q/k/v/o de atencion, el router MoE, los embeddings y la LM head se mantienen en BF16; los sesgos de los expertos se conservan en FP16 sin cuantizar.

La generacion del checkpoint se realizo con AutoRound (`--iters 0`, equivalente a RTN) sobre `NeelNanda/pile-10k` con 128 muestras de calibracion, longitud de secuencia 2048 y batch 8. No se ha realizado reentrenamiento ni ajuste fino: es una cuantizacion post-entrenamiento. Como innovacion tecnica, el checkpoint esta disenado para ejecutarse en vLLM mediante un plugin QDQ (`vllm-qdq-plugin`) que simula activaciones FP4 antes del kernel MoE, combinado con el camino Marlin weight-only NVFP4 para los expertos enrutados. No se dispone de informacion sobre la composicion del dataset de entrenamiento original ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de razonamiento de multiples pasos.
- Razonamiento de alta exigencia mediante `reasoning_effort=high`, con ventana de contexto de 131 072 tokens y hasta 65 536 tokens de generacion.
- Rendimiento destacado en tareas de matematicas (AIME 2025, GSM8K) y conocimiento experto (GPQA Diamond, MMLU) segun la evaluacion publicada.
- Capacidades de codigo y resolucion de problemas tecnicos derivadas del modelo base GPT-OSS.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes, vision ni audio en la informacion disponible.
- Multilingue: no; la model card declara unicamente ingles.
- Etiquetas think: la arquitectura GPT-OSS soporta modo de razonamiento, aunque la model card de esta cuantizacion no detalla su uso.

## Casos de uso

- Razonamiento matematico de alta dificultad: el modelo obtiene 90,00 % en AIME 2025 y 96,51 % en GSM8K, por lo que es adecuado para sistemas de resolucion de problemas matematicos con verificacion posterior, aprovechando la ventana de 131 072 tokens para incluir enunciados largos y contexto de apoyo.
- Evaluacion academica y QA experto: con 76,77 % en GPQA Diamond y 88,09 % en MMLU, puede emplearse como componente de respuesta en pipelines de preguntas-respuestas de dominio cientifico, siempre con revision humana por el riesgo de alucinacion.
- Servicio de inferencia en GPUs sin kernel NVFP4 nativo: el checkpoint esta pensado para GPUs sm120 (como RTX 6000D) con TP=4, donde vLLM ejecuta los expertos con Marlin weight-only NVFP4 y simulacion QDQ; es el caso de uso principal documentado.
- Despliegue con restricciones de memoria: al ocupar 68,84 GB frente a 233,69 GB del BF16, permite servir un MoE de 120 000 millones de parametros en nodos con 4 GPUs de 24-48 GB usando TP=4 y `gpu-memory-utilization 0.9`.
- Generacion de texto conversacional en ingles: el pipeline declarado es `text-generation` con tag `conversational`, adecuado para asistentes de chat en ingles con contexto largo.
- Investigacion sobre cuantizacion NVFP4 en MoE: el checkpoint y los scripts de AutoRound publicados permiten reproducir y comparar la receta RTN NVFP4 frente al checkpoint MXFP4 original, con una recuperacion media del 98,11 %.
- Integracion en pipelines de evaluacion: la configuracion documentada con EvalScope 1.15.1 a traves de la API OpenAI-compatible de vLLM facilita su inclusion en suites de evaluacion automatizadas.

## Benchmarks y rendimiento

Evaluacion publicada con EvalScope 1.15.1 sobre la API OpenAI-compatible de vLLM, `reasoning_effort=high`, `temperature=1.0`, `top_p=1.0`, `max_tokens=65536`, `max_model_len=131072`, `eval_batch_size=64`, `num_runs=1`, TP=4. Baseline: `openai/gpt-oss-120b` MXFP4 original.

| Benchmark | Baseline MXFP4 | Este modelo | Delta | Recuperacion |
|---|---:|---:|---:|---:|
| `aime25` | 93,33 % | 90,00 % | −3,33 pp | 96,43 % |
| `gpqa_diamond` | 78,79 % | 76,77 % | −2,02 pp | 97,44 % |
| `gsm8k` | 96,59 % | 96,51 % | −0,08 pp | 99,92 % |
| `mmlu` | 89,42 % | 88,09 % | −1,33 pp | 98,51 % |
| **Media** | **89,5325 %** | **87,8425 %** | **−1,69 pp** | **98,11 %** |

Perdida relativa media: 1,8876 % (`tolerable_loss=0.02`, gate PASS). Advertencias de la propia model card: ejecucion unica a temperatura 1,0; `aime25` solo tiene 30 muestras, de modo que una pregunta equivale a 3,33 pp; se trata de una simulacion QDQ de W4A4, no de un resultado con kernel NVFP4 W4A4 nativo; el baseline es el checkpoint MXFP4 original y el candidato deriva de una version BF16 del mismo modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 68,84 GB en disco; con TP=4 el reparto es de aproximadamente 17,2 GB de pesos por GPU, mas KV cache y overhead. La model card recomienda `--gpu-memory-utilization 0.9`.
- GPUs recomendadas: 4 x NVIDIA RTX 6000D (sm120) con TP=4 es la configuracion probada. El checkpoint esta orientado a GPUs sin kernel NVFP4 W4A4 MoE nativo con sesgo por experto, incluidas las sm120.
- TP=4 es obligatorio: con TP=8 el tamano intermedio por particion seria 360, no divisible por el group size 16 de NVFP4.
- Cabe en GPU consumer: no disponible; no se documenta una configuracion de una sola GPU ni con GPUs consumer.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1011 (nightly) con PyTorch 2.14.0+cu130, transformers 5.27.1 y compressed-tensors 0.20.1. Requiere aplicar tres parches locales a `site-packages`: `vllm_all_nvfp4_gpt_oss.patch`, `vllm_qdq_plugin_gpt_oss_bias.patch` y, solo para regenerar el checkpoint, `auto_round_gptoss_expert_names.patch`. Variables de entorno necesarias: `VLLM_QDQ=1`, `VLLM_QDQ_CUTE=1`, `VLLM_WORKER_MULTIPROC_METHOD=spawn`. Sin los parches, vLLM estandar puede fallar al cargar el checkpoint por experto o seleccionar una ruta MoE incompatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento evaluado |
|---|---|---|---|---|---|
| `intel-ai/gpt-oss-120b-NVFP4-AutoRound` (este) | 120 000 M (no verificado) | 131 072 | NVFP4 en expertos, BF16 en atencion/router/embeddings | Apache 2.0 | Media 87,84 % en aime25/gpqa_diamond/gsm8k/mmlu |
| `openai/gpt-oss-120b` MXFP4 (baseline) | 120 000 M | 131 072 | MXFP4 | Apache 2.0 | Media 89,53 % en los mismos benchmarks |
| `unsloth/gpt-oss-120b-BF16` | 120 000 M | 131 072 | BF16 (233,69 GB) | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa se limita a las tres variantes del mismo modelo base documentadas en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se declaran otros idiomas.
- La evaluacion es de una sola ejecucion a temperatura 1,0 y `aime25` tiene solo 30 muestras, por lo que la variabilidad estadistica es alta.
- Los resultados corresponden a una simulacion QDQ de W4A4 con Marlin weight-only, no a un kernel NVFP4 W4A4 nativo; el rendimiento real puede diferir.
- Perdida media de 1,69 pp frente al baseline MXFP4, con mayor impacto en tareas de razonamiento matematico (AIME 2025 cae 3,33 pp).
- Requiere vLLM nightly con tres parches locales aplicados a `site-packages`; los archivos `.patch` usan rutas absolutas del entorno donde se generaron.
- TP=4 es obligatorio; TP=8 produce un tamano intermedio (360) no divisible por el group size 16 de NVFP4.
- Sin los parches, vLLM estandar puede fallar al cargar el checkpoint por experto o seleccionar una ruta MoE incompatible.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el checkpoint depende de un modelo base (`openai/gpt-oss-120b`) cuya licencia tambien es Apache 2.0 segun la informacion disponible.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El checkpoint se creo el 16 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/gpt-oss-120b-NVFP4-AutoRound
- Modelo base BF16: https://huggingface.co/unsloth/gpt-oss-120b-BF16
- Modelo original: https://huggingface.co/openai/gpt-oss-120b
- Paper de AutoRound (arXiv:2309.05516): https://arxiv.org/abs/2309.05516
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
