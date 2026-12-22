# intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound

## Resumen

Qwen4-35B-A3B-MXFP4-AutoRound es una version cuantizada a MXFP4 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por intel-ai mediante la herramienta AutoRound. El checkpoint reduce el peso de los pesos de 113,65 GB en BF16 a 46,49 GB (33 shards safetensors, 63.720 tensores), lo que supone una compresion de aproximadamente 2,4x, manteniendo el pipeline image-text-to-text del modelo original.

La cuantizacion es mixta: las proyecciones de los expertos enrutados de las 40 capas del decodificador se almacenan en MXFP4 (pesos E2M1 de 4 bits, grupo 32, escalas E8M0), mientras que la tabla de embeddings n-gram PLE (128 tablas de 20,48B parametros) se guarda en MXFP8. El resto de componentes criticos (capa MTP, atencion lineal Gated DeltaNet, atencion dispersa Qwen con indexer, experto compartido, router MoE, hyper-connection, torre de vision, embeddings y LM head) permanecen en BF16.

Su relevancia radica en que permite desplegar un MoE multimodal de gran tamano en hardware con memoria limitada usando kernels nativos MXFP4 en Blackwell (SM100+) y fallback Marlin en Hopper, con una recuperacion media del 99,36% frente al BF16 original en los benchmarks medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (Qwen4Moe) con atencion lineal Gated DeltaNet, atencion dispersa Qwen con indexer, hyper-connection, capa MTP y torre de vision |
| Parametros totales | 40.717.134.483 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la evaluacion se realizo con max_model_len=4096 |
| Tipos de cuantizacion | MXFP4 (W4A4, grupo 32, E8M0) en expertos enrutados; MXFP8 (grupo 32, E8M0) en tabla PLE n-gram; BF16 en el resto |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, mixed-precision), 33 shards |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de decodificador que combina atencion lineal Gated DeltaNet, atencion dispersa Qwen con indexador, mecanismo de hyper-connection y una capa MTP (multi-token prediction). Incluye ademas una torre de vision, lo que habilita el pipeline image-text-to-text, y una tabla de embeddings n-gram PLE de 128 shards de dimension [1250028, 128] que suma 20,48B parametros.

El proceso de cuantizacion se realizo con intel/auto-round en modo model-free RTN (round-to-nearest), exportado a compressed-tensors en formato mixed-precision. El alcance de modulos sigue al checkpoint RadixArk/Qwen4-35B-A3B-NVFP4, sustituyendo NVFP4/FP8 por MXFP4/MXFP8. Las capas ignoradas en la cuantizacion (mantenidas en BF16) son: mtp, self_attn, linear_attn, shared_expert, mlp.gate, shared_expert_gate, hyper_connection, ple.conv1d, ple.key_proj, ple.value_proj, ple.norm_, visual, embed_tokens y lm_head. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 40,7B parametros totales.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Razonamiento matematico: GSM8K strict 5-shot alcanza 92,80 en la version cuantizada.
- Conocimiento general y sentido comun: MMLU 80,80 y HellaSwag 64,08.
- Capacidad multimodal de entrada imagen-texto, con torre de vision preservada en BF16.
- La capa MTP (multi-token prediction) esta presente en BF16, aunque la decodificacion especulativa no fue validada segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue de un MoE multimodal en nodos con GPU Blackwell (B200, SM100+): el checkpoint activa los kernels nativos MXFP4 CutlassExperts, reduciendo el peso de 113,65 GB a 46,49 GB y permitiendo servir el modelo con vLLM 0.34 en TP=1.
- Evaluacion comparativa de cuantizacion MXFP4 frente a BF16: util como referencia para medir la perdida de precision (delta medio -0,52 pp, recuperacion 99,36%) antes de adoptar cuantizacion de 4 bits en produccion.
- Inferencia multimodal imagen-texto en entornos con memoria de GPU restringida: la torre de vision en BF16 y el pipeline image-text-to-text permiten tareas de descripcion de imagenes o VQA con un footprint de 46,49 GB.
- Servicio de generacion de texto con contexto moderado (hasta 4096 tokens en la configuracion validada) mediante vLLM con `--language-model-only`, util para chatbots o asistentes de texto donde no se necesita la torre de vision.
- Razonamiento matematico y resolucion de problemas: GSM8K 92,80 en 5-shot lo hace adecuado para pipelines de calculo simbolico o tutorizacion matematica, con precision equivalente o superior al BF16 en esa tarea.
- Investigacion en cuantizacion de MoE: el checkpoint sirve como caso de estudio de cuantizacion mixta (MXFP4 en expertos, MXFP8 en PLE, BF16 en atencion y router) y de las diferencias entre kernels Cutlass y Marlin.

## Benchmarks y rendimiento

Evaluacion con lm-evaluation-harness 0.4.13 via vLLM 0.34 en nodo B200 (TP=1, kernels nativos MXFP4 CutlassExperts), thinking off, datasets completos, seed 42, language_model_only=true, max_model_len=4096, max_num_seqs=24. Baseline BF16 medido en el mismo nodo.

| Benchmark | BF16 | MXFP4 + MXFP8 PLE | Delta | Recuperacion |
|---|---:|---:|---:|---:|
| PIQA (acc) | 79,98 | 79,71 | -0,27 pp | 99,66% |
| HellaSwag (acc) | 65,31 | 64,08 | -1,23 pp | 98,12% |
| MMLU (acc) | 81,74 | 80,80 | -0,94 pp | 98,85% |
| GSM8K (strict, 5-shot) | 92,42 | 92,80 | +0,38 pp | 100,41% |
| Media | 79,86 | 79,35 | -0,52 pp | 99,36% |

Gate con max_accuracy_drop=0.01 por tarea: NO-GO, porque HellaSwag cae 1,23 pp y MMLU 0,94 pp, aunque PIQA queda dentro del ruido y GSM8K mejora ligeramente.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 46,49 GB en disco; con overhead de activaciones y KV cache se recomienda al menos 48-64 GB de VRAM para TP=1.
- GPU recomendadas: Blackwell (B200, SM100+) para kernels nativos MXFP4 CutlassExperts; Hopper con fallback MarlinExperts (los dos backends no puntuan igual, hay que re-evaluar en el backend de despliegue).
- No cabe en GPU de consumo (RTX 4090 con 24 GB queda muy por debajo de los 46,49 GB del checkpoint).
- Opciones de despliegue: vLLM 0.34.0 con dos parches de compatibilidad locales (alias Qwen4Moe a Qwen4Exp, shim de padding de hyper-connection y loader MXFP8 PLE). Comando de referencia: `vllm serve <repo> --language-model-only --max-model-len 4096 --dtype bfloat16 --enforce-eager --no-enable-prefix-caching`. Dejar `--moe-backend` en auto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4-AutoRound (este) | 40,7B totales | no disponible (evaluado a 4096) | MXFP4 + MXFP8 PLE, BF16 resto | apache-2.0 | Hugging Face, vLLM 0.34 con parches |
| Qwen/Qwen4-35B-A3B (BF16 original) | 40,7B totales | no disponible | BF16 (113,65 GB) | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4/FP8 | no disponible | Hugging Face |

La diferencia clave frente al BF16 original es el footprint (46,49 GB frente a 113,65 GB) con una recuperacion media del 99,36%. Frente al checkpoint NVFP4 de RadixArk, la model card advierte que MXFP4 no es intercambiable con NVFP4: escalas mas gruesas (grupo 32 + E8M0, sin escala global F32) y distinto escalado de activaciones producen precision distinta.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente que el modelo puede producir salida factualmente incorrecta y no debe usarse como fuente de informacion fiable.
- Sesgos: el modelo puede generar salidas obscenas, sesgadas u ofensivas por las limitaciones del modelo preentrenado y los datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- MXFP4 no es intercambiable con NVFP4: escalas mas gruesas y distinto escalado de activaciones implican precision diferente.
- La capa MTP esta en BF16 y la decodificacion especulativa no fue validada; ademas, auto-round divide los expertos MTP fusionados en lineales BF16 por experto, por lo que el layout MTP difiere del checkpoint NVFP4 de referencia (31 tensores alli frente a 797 aqui).
- PLE MXFP8 mantiene filas F8 y escalas E8M0 residentes en GPU y desquantiza las filas seleccionadas; solo se valida PLE residente en dispositivo (pinned=False).
- La precision depende del kernel: CutlassExperts nativo y MarlinExperts en Hopper no puntuan igual, hay que re-evaluar en el backend real de despliegue.
- Gate NO-GO: HellaSwag cae 1,23 pp y MMLU 0,94 pp, por encima del umbral de 1 pp por tarea.
- Requiere vLLM 0.34.0 con dos parches locales de compatibilidad; el checkpoint no es plug-and-play en versiones estandar.
- Restricciones de licencia: apache-2.0, pero la model card indica que la licencia no constituye asesoramiento legal y recomienda consultar a un abogado antes de uso comercial.
- Idiomas soportados no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-MXFP4-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- AutoRound (repositorio): https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper de AutoRound (arxiv:2309.05516): https://arxiv.org/abs/2309.05516
