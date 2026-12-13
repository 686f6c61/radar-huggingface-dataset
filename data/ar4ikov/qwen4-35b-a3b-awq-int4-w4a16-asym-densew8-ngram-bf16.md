# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16

## Resumen

Esta ficha describe una cuantizacion comunitaria del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. El autor de esta variante, Ar4ikov, ha empaquetado los pesos del modelo base en una combinacion de cuantizaciones (AWQ INT4 asimetrica para los expertos enrutados e INT8 simetrica para las capas densas) con el objetivo de que el transformer completo, incluidos sus 256 expertos por capa en 40 capas, quepa en una unica GPU de 24 GB (RTX 3090 o RTX 4090) sin necesidad de descargar expertos a la RAM del sistema. La relevancia practica es alta: permite servir un modelo de gran tamano en hardware de consumo.

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion completa con capas Gated DeltaNet (un tipo de atencion lineal/SSM), y dispone de una tabla de n-gramas PLE (probablemente "Parallel Lookup Embedding" o similar) de 20.500 millones de parametros que se mantiene en RAM de host, no en VRAM. La cuantizacion preserva esa tabla en BF16 y deja en BF16 las proyecciones de router, normas, hyper-connections y la torre de vision.

El resultado es un checkpoint orientado a despliegue con vLLM, con licencia Apache 2.0, soporte de imagen-a-texto (pipeline image-text-to-text) e idiomas ingles y ruso declarados. El autor recomienda servir con `--mamba-ssm-cache-dtype bfloat16` para casi duplicar el throughput bajo carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion completa + Gated DeltaNet) con tabla de n-gramas PLE |
| Parametros totales | 58.258.762.387 (~58,3 B, segun safetensors) |
| Parametros activos | ~3 B (denominacion A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | Expertos enrutados: AWQ W4A16 asimetrica grupo 128; capas densas (q/k/v/o, Gated DeltaNet, expertos compartidos): INT8 simetrica grupo 128; MTP: expertos INT4 asimetrica g128; embed_tokens y lm_head en BF16; routers, normas, conv, indexer de atencion dispersa, torre de vision en BF16 |
| Idiomas soportados | Ingles, ruso (segun tags del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, que combina atencion completa con capas Gated DeltaNet (atencion lineal con estado recurrente). Incluye una capa MTP (multi-token prediction) y una tabla de n-gramas PLE de 20.500 millones de parametros. Esta variante cuantizada no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO); esos datos corresponden a la model card del modelo base, no incluida en la informacion disponible.

La innovacion tecnica de esta ficha es la estrategia de cuantizacion mixta: los expertos enrutados (15,6 GiB) se almacenan en AWQ W4A16 asimetrica con grupo 128, mientras que las capas densas de atencion y Gated DeltaNet se guardan en INT8 simetrica con grupo 128. El autor justifica la simetria en las capas densas porque el kernel Marlin solo dispone de ruta de zero-point para 4 bits, y a 8 bits la asimetria no aporta calidad medible. El script `build_dense.py` incluido en el repo reproduce la construccion desde el checkpoint AWQ-ASYM. La tabla PLE se mantiene en BF16 y vLLM la aloja en RAM de host, no en VRAM.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM generalista; esta variante conserva las capacidades del original salvo las perdidas por cuantizacion.
- Procesamiento de imagen a texto: el pipeline declarado es image-text-to-text y la torre de vision se mantiene en BF16.
- Razonamiento multi-paso: el autor incluye `--reasoning-parser qwen4` en el comando de servicio, lo que indica soporte de modo de razonamiento con etiquetas think.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente: no confirmado explicitamente en la informacion disponible.
- Multilingue: ingles y ruso declarados en los tags del repositorio.
- Decodificacion especulativa: la capa MTP cuantizada (expertos INT4 asimetrica) sugiere soporte de prediccion multi-token, aunque su uso como decodificacion especulativa no se detalla.
- Servicio con vLLM: compatible con prefix caching, KV cache en fp8 y CUDA graphs.

## Casos de uso

- Servicio de LLM en una unica GPU de consumo: el caso central del checkpoint es desplegar un MoE de ~58 B de parametros totales en una RTX 3090 o 4090 de 24 GB sin offload de expertos a RAM, usando la imagen `vllm/vllm-openai:qwen4` y los comandos documentados.
- Razonamiento con contexto largo en produccion: con `--max-model-len 32768` y prefix caching, adecuado para tareas de analisis de documentos largos o conversaciones multi-turno extensas, siempre que se respeten los limites de KV cache documentados.
- Descripcion y comprension de imagenes: al conservar la torre de vision en BF16 y el pipeline image-text-to-text, puede usarse para generar descripciones o responder preguntas sobre imagenes en ingles y ruso.
- Atencion al cliente automatizada en ingles y ruso: el modelo puede gestionar conversaciones multi-turno con 32k de contexto; el throughput bajo carga mejora casi al doble con el estado Gated DeltaNet en bf16.
- Prototipado e investigacion con presupuesto de hardware limitado: permite experimentar con un MoE grande en un solo equipo, comparando perplejidad y calidad frente al modelo base sin cuantizar.
- Evaluacion de tecnicas de cuantizacion: el repo incluye el script de construccion y mediciones de perplejidad en wikitext-2, util para estudiar el impacto de AWQ INT4 asimetrica frente a INT8 simetrica en capas densas.
- Despliegue de agentes con razonamiento: el parser de razonamiento qwen4 permite separar el modo de pensamiento en las respuestas, util para pipelines que necesitan trazabilidad del razonamiento.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad en wikitext-2 (test), no benchmarks estandar como MMLU o HumanEval:

| Build | Estado GDN | Perplejidad | Perplejidad contexto largo |
|---|---|---|---|
| AWQ-INT4-W4A16-ASYM (solo expertos) | no disponible | no disponible | no disponible |
| AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16 (esta ficha) | bf16 | dentro del ruido run-to-run respecto al quant solo de expertos (segun el autor) | no disponible |

El autor indica que la perplejidad de esta build esta dentro del ruido entre ejecuciones de la cuantizacion solo de expertos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el transformer completo cabe en 24 GB (los expertos ocupan 15,6 GiB); el repo pesa 63,4 GB porque incluye la tabla PLE en BF16, que vLLM mantiene en RAM de host.
- RAM de host: ~64 GB para la tabla n-gram BF16 (PyTorch redondea sus 128 shards a potencias de dos; la variante FP8 requiere ~32 GB).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB). El autor menciona la imagen `vllm/vllm-openai:qwen4` y un servidor con una sola GPU (`--gpus '"device=0"'`).
- Caben en GPU de consumo: si, en RTX 3090 y RTX 4090.
- Despliegue: vLLM (unica opcion documentada). No se mencionan llama.cpp, Ollama ni TGI.
- KV cache: `--kv-cache-dtype fp8`, con `--kv-cache-memory-bytes 1459617792` (1,36 GiB) como ajuste opcional; `--gpu-memory-utilization` debe quedar por debajo de 1.0 en ese caso.
- Throughput: 1.056 tok/s con 32 peticiones usando un tamano de KV cache de 1,71 GiB (configuracion que el autor no recomienda por riesgo de OOM). El estado GDN en bf16 casi duplica el throughput total bajo carga frente al estado fp32 por defecto.
- Configuracion recomendada: `--max-model-len 32768 --max-num-seqs 64 --max-num-batched-tokens 2048`, lista de CUDA graphs `[1,2,4,8,16,24,32,48,64,96,128]`, `--enable-prefix-caching`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta ficha (Qwen4-35B-A3B AWQ INT4 + DenseW8) | ~58,3 B totales, ~3 B activos | 32k en servicio | AWQ INT4 asim + INT8 sim | 24 GB | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B (modelo base) | ~58,3 B totales, ~3 B activos | no disponible | BF16 | no disponible (superior a 24 GB) | Apache 2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM | ~58,3 B totales | no disponible | AWQ INT4 asim solo expertos | 24 GB | Apache 2.0 | Hugging Face |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8 (variante FP8 PLE) | ~58,3 B totales | no disponible | AWQ INT4 + INT8, PLE FP8 | 24 GB, ~32 GB RAM host | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: los expertos estan en 4 bits y las capas densas en 8 bits; el autor solo verifica que la perplejidad esta dentro del ruido respecto al quant de solo expertos, sin benchmarks de tareas.
- Requiere `--trust-remote-code` y la imagen especifica `vllm/vllm-openai:qwen4`; no es un checkpoint generico compatible con cualquier version de vLLM.
- La tabla PLE en BF16 exige ~64 GB de RAM de host; en equipos con menos memoria hay que usar la variante FP8 (~32 GB).
- Las variantes BF16 no fueron servidas en el equipo de pruebas del autor (no tenia 64 GB de RAM libre); solo se verifico su estructura.
- El tamano de KV cache depende de `--max-num-seqs`, la lista de CUDA graphs, `--max-num-batched-tokens` y `--max-model-len`; cambiarlos puede provocar OOM. El autor documenta un caso de OOM con prefix caching desactivado y 48 secuencias en un prefill de 4k.
- Idiomas limitados a ingles y ruso segun los tags; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los heredados del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- El modelo tiene 0 likes y 59 descargas en el momento de la consulta: es una publicacion reciente con poca validacion de la comunidad.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante solo expertos AWQ INT4: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Variante DenseW8 (rama main, PLE FP8): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8/tree/main
- Variante DenseW8 (rama bf16-ple): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8/tree/bf16-ple
- Variante n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-FP8/tree/main
- Variante n-gram BF16 (esta ficha): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-DenseW8-ngram-BF16/tree/main
