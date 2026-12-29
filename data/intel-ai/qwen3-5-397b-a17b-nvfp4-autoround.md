# intel-ai/Qwen3.5-397B-A17B-NVFP4-AutoRound

## Resumen

Intel AI publica `Qwen3.5-397B-A17B-NVFP4-AutoRound`, una version cuantizada en NVFP4 del modelo multimodal Qwen3.5-397B-A17B de Qwen (Alibaba). La cuantizacion se ha generado con la herramienta auto-round de Intel (version 0.18.0, receta RTN con `--disable_model_free`) y se exporta en formato compressed-tensors (`nvfp4-pack-quantized`). El checkpoint resultante ocupa 234 GB frente a los 792 GB del original en BF16, con 371.474 tensores repartidos en 61 shards de pesos mas un fichero `model_extra_tensors.safetensors`.

El modelo base es un MoE hibrido de 397.000 millones de parametros totales con 17.000 millones activos, que combina capas de atencion lineal (Gated DeltaNet) y atencion completa (Gated Attention) cada cuatro capas, con un tower de vision de 27 capas y una ventana nativa de 262.144 tokens. La cuantizacion es selectiva: solo las proyecciones de los expertos enrutados (92.160 capas Linear) pasan a NVFP4 W4A4 con group size 16, mientras que el resto del modelo, incluido el encoder de vision, el router, el experto compartido y `lm_head`, permanece en BF16. Ademas se fija una cache KV estatica en FP8 E4M3 para las 15 capas de atencion completa.

Su relevancia actual es practica: permite desplegar un modelo de frontera multimodal de casi 400.000 millones de parametros en infraestructura de 8 GPUs con 85 GB de VRAM cada una (RTX 6000D, sm120), usando el kernel nativo NVFP4 W4A4 de vLLM y FlashInfer. El checkpoint se publica bajo licencia Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model multimodal con vision encoder; MoE hibrido (45 capas linear_attention / Gated DeltaNet + 15 capas full_attention / Gated Attention) |
| Parametros totales | 397B |
| Parametros activos | 17B |
| Longitud de contexto | 262.144 tokens nativos (`max_position_embeddings`); en la evaluacion se sirvio con `--max-model-len 131072` |
| Tipos de cuantizacion | NVFP4 W4A4 (FP4 E2M1, group size 16) en proyecciones de expertos enrutados; escalas de bloque FP8 E4M3; cache KV FP8 E4M3 estatica; resto del modelo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (`nvfp4-pack-quantized`), 61 shards + `model_extra_tensors.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformador MoE hibrido con 60 capas de decoder: 45 usan atencion lineal tipo Gated DeltaNet y 15 usan atencion completa tipo Gated Attention, intercaladas de modo que la atencion completa aparece cada cuarta capa. El bloque MoE tiene 512 expertos enrutados con top-10 routing, `moe_intermediate_size=1024` y un experto compartido de `intermediate_size=1024`. La dimension oculta es 4096, con 32 cabezas de atencion, 2 cabezas KV, dimension de cabeza 256 y vocabulario de 248.320 tokens. Incluye una capa MTP (multi-token prediction) y un tower de vision de 27 capas. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de entrenamiento del modelo base.

La aportacion de este checkpoint es la cuantizacion. Auto-round 0.18.0 aplica una receta RTN (round-to-nearest) sobre las proyecciones `gate_proj`, `up_proj` y `down_proj` de los 512 expertos enrutados en las 60 capas, lo que suma 92.160 capas Linear cuantizadas a FP4 E2M1 con group size 16. Cada proyeccion lleva escalas de bloque FP8 E4M3, una `weight_global_scale` F32 y una `input_global_scale` F32 estatica; las escalas de activacion por grupo se calculan en tiempo de ejecucion (`input_activations.dynamic="local"`, `observer="static_minmax"`). El alcance de cuantizacion coincide con el del checkpoint `nvidia/Qwen3.5-397B-A17B-NVFP4`. Quedan en BF16 `lm_head`, `embed_tokens`, todo el tower de vision, la capa MTP, los modulos de atencion lineal, las proyecciones de atencion completa, el experto compartido, el router y las normas. La cache KV de las 15 capas de atencion completa se fija en FP8 E4M3 simetrico con estrategia tensor y escalas `k_scale`/`v_scale` estaticas (30 escalares FP32).

## Capacidades

- Generacion de texto y razonamiento multi-paso con ventana nativa de 262.144 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante el tower de vision de 27 capas, que se mantiene en BF16.
- Razonamiento matematico y de sentido comun evaluado en los benchmarks publicados (MMLU, GSM8K, AIME26, GPQA Diamond).
- Capacidad de prediccion multi-token gracias a la capa MTP incluida en el checkpoint.
- Atencion hibrida que combina estado recurrente (Gated DeltaNet) con atencion completa, lo que reduce el coste de contexto largo en 45 de las 60 capas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: informes, contratos o expedientes de cientos de miles de tokens acompanados de diagramas o capturas, aprovechando la ventana nativa de 262.144 tokens y el encoder de vision en BF16 sin cuantizar.
- Procesamiento de lenguaje natural a escala en produccion: clasificacion, extraccion y resumen sobre lotes grandes de texto, donde los 17B de parametros activos por token reducen el coste de inferencia frente a un modelo denso equivalente.
- Razonamiento matematico y cientifico asistido: resolucion de problemas de competicion y preguntas de nivel experto (GSM8K, AIME26, GPQA Diamond) en pipelines de evaluacion o tutoria automatizada.
- Despliegue on-premise en infraestructura NVFP4: el checkpoint encaja en 8 GPUs de 85 GB con tensor parallel 8, lo que permite servir el modelo en centros de datos propios sin acceso a la version BF16 de 792 GB.
- Extraccion de informacion de documentos escaneados o capturas: combinacion de vision y generacion de texto para digitalizar formularios, facturas o tablas en un unico modelo en lugar de encadenar OCR y un LLM separado.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia reproducible para comparar la precision de NVFP4 W4A4 con escalas FP8 y cache KV FP8 frente al modelo base BF16 y al checkpoint NVFP4 de NVIDIA, con la misma configuracion de evaluacion.
- Generacion asistida con contexto muy largo: analisis de repositorios, historiales o corpus tecnicos completos donde el coste cuadratico de la atencion completa se amortigua con las 45 capas de atencion lineal.

## Benchmarks y rendimiento

La model card declara la configuracion de evaluacion (EvalScope con `gsm8k`, `mmlu`, `aime26` y `gpqa_diamond`, conjuntos de test completos, `num_runs=1`, `temperature=0.6`, `top_p=0.95`, `top_k=20`), pero no incluye en la informacion disponible los valores numericos obtenidos.

| Benchmark | Resultado | Configuracion |
|---|---|---|
| GSM8K (1319 ejemplos) | no disponible | 8x RTX 6000D, TP=8, KV FP8, kernel FlashInferExperts NVFP4 W4A4 |
| MMLU (14042 ejemplos) | no disponible | misma configuracion |
| AIME26 (30 ejemplos) | no disponible | misma configuracion |
| GPQA Diamond (198 ejemplos) | no disponible | misma configuracion |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 234 GB en disco en NVFP4, por lo que no cabe en una unica GPU consumer. El entorno validado por el autor es de 8 x NVIDIA RTX 6000D con 85.651 MiB por GPU (sm120, tensor parallel 8) y `--gpu-memory-utilization 0.9`.
- GPU recomendadas: 8 x RTX 6000D segun la configuracion probada; se requiere soporte de compute capability sm120 para el kernel NVFP4 nativo de vLLM/FlashInfer.
- GPU consumer: no cabe en GPUs consumer individuales; con 234 GB de pesos harian falta al menos 3 GPU de 80-96 GB, y la ruta NVFP4 nativa exige hardware sm120.
- Opciones de despliegue: vLLM 0.35.0rc1.dev1011+g0a35d3d8c con el plugin `compressed-tensors` nativo, `VLLM_ATTENTION_BACKEND=FLASHINFER`, `VLLM_FLASHINFER_DISABLE_Q_QUANTIZATION=1` y `--kv-cache-dtype fp8`. Entorno probado: PyTorch 2.14.0+cu130, transformers 5.27.1, compressed-tensors 0.20.1. Soporte en llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles. En la configuracion probada, vLLM selecciona el kernel nativo NVFP4 W4A4 para las 60 capas (`FlashInferExperts [w=nvfp4, a=nvfp4]`).
- Nota importante: la precision puede variar en otras GPU o si se usa un kernel NVFP4 o una ruta de fallback distinta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| intel-ai/Qwen3.5-397B-A17B-NVFP4-AutoRound | 397B totales / 17B activos | 262.144 | NVFP4 W4A4 en expertos enrutados, KV FP8, resto BF16 | apache-2.0 | safetensors compressed-tensors |
| Qwen/Qwen3.5-397B-A17B (base) | 397B totales / 17B activos | 262.144 | BF16 | apache-2.0 (segun el checkpoint) | safetensors, 94 shards, 792 GB |
| nvidia/Qwen3.5-397B-A17B-NVFP4 | 397B totales / 17B activos | 262.144 | NVFP4 con el mismo alcance de cuantizacion | apache-2.0 (segun el checkpoint) | safetensors compressed-tensors |

La diferencia entre ambos checkpoints NVFP4 es la herramienta de produccion: Intel usa auto-round con receta RTN, NVIDIA publica su propia version. No se han encontrado en la informacion disponible resultados comparativos de precision entre ambos.

## Limitaciones y advertencias

- La cuantizacion solo afecta a los expertos enrutados; el resto del checkpoint en BF16 mantiene el peso a 234 GB, de modo que no se reduce a un tamano desplegable en hardware consumer.
- La precision reportada depende del kernel NVFP4 nativo de vLLM con FlashInfer y de hardware sm120; en otras GPU o con rutas de fallback la precision puede degradarse respecto a la evaluada.
- La cache KV estatica FP8 exige el flag `--kv-cache-dtype fp8`; obviarlo produce una configuracion distinta a la validada.
- La evaluacion se hizo con `--language-model-only`, por lo que no hay datos publicados sobre el rendimiento de la parte de vision tras la cuantizacion (que se mantiene en BF16).
- Se han ejecutado las evaluaciones con `num_runs=1`, lo que limita la fiabilidad estadistica, especialmente en `aime26` (30 ejemplos) y `gpqa_diamond` (198 ejemplos).
- Los grados de libertad de la cuantizacion RTN sin calibracion de datos (`--disable_model_free`) pueden introducir un error mayor que tecnicas con calibracion en tareas sensibles.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; deben asumirse los del modelo base Qwen3.5-397B-A17B.
- Idiomas soportados: no documentados en la informacion proporcionada; el campo de idiomas de Hugging Face no esta disponible.
- La licencia es Apache 2.0, pero la model card remite explicitamente a la licencia y condiciones del modelo original.
- El checkpoint se publico el 28 de diciembre de 2026 con 0 descargas y 0 likes; no hay validacion de la comunidad sobre su comportamiento en produccion.

## Enlaces

- [intel-ai/Qwen3.5-397B-A17B-NVFP4-AutoRound](https://huggingface.co/intel-ai/Qwen3.5-397B-A17B-NVFP4-AutoRound)
- [Qwen/Qwen3.5-397B-A17B](https://huggingface.co/Qwen/Qwen3.5-397B-A17B)
- [nvidia/Qwen3.5-397B-A17B-NVFP4](https://huggingface.co/nvidia/Qwen3.5-397B-A17B-NVFP4)
- [intel/auto-round (GitHub)](https://github.com/intel/auto-round)
- [Paper de AutoRound (arXiv:2309.05516)](https://arxiv.org/abs/2309.05516)
