# kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE

## Resumen

Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE es una cuantización híbrida del modelo multimodal Qwen4-35B-A3B, publicado por el usuario kutup-project en Hugging Face. Sobre la base de una cuantización MXFP4 previa, el autor aplica FP8 por canal a las proyecciones de atención y decodifica en FP8 las incrustaciones PLE (embeddings n-gram por capa), reduciendo el tamaño del repositorio de 64,9 GB a 44,4 GB y la RAM host fijada por worker de unos 40 GB a unos 19 GiB.

El modelo base es un MoE de la familia Qwen4 con 35.000 millones de parámetros nominales y 3.000 millones activos, arquitectura que combina capas GatedDeltaNet y Qwen Sparse Attention, además de una torre visual. La variante está orientada específicamente a servir contextos largos en GPUs AMD RDNA4 (gfx1201), en concreto una o dos Radeon AI PRO R9700, mediante el stack kutup-inference sobre vLLM.

Es relevante porque demuestra una vía de despliegue de modelos MoE multimodales de gran contexto en hardware AMD de gama profesional con cuantización OCP MXFP4 y FP8 nativa, con resultados verificados de hasta 208K tokens de contexto y decodificación de 221,5 tok/s en configuración de dos GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con GatedDeltaNet (30 capas) y Qwen Sparse Attention (10 capas), más torre visual y PLE n-gram |
| Parametros totales | 35B (denominación del modelo base; recuento sin verificar según Hugging Face) |
| Parametros activos | 3B (denominación del modelo base, aproximado) |
| Longitud de contexto | Hasta 262K tokens según el recetario de inferencia; validado con recuperación exacta a 50K, 118K y 208K tokens |
| Tipos de cuantizacion | Expertos MoE en OCP MXFP4 (grupo de 32, escala e8m0); proyecciones de atención en FP8 E4M3 por canal con activaciones FP8 dinámicas; KV cache QSA en FP8 con escalas calibradas; PLE en float8_e4m3fn; gates, indexer, router, torre visual, lm_head y mtp en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE que alterna 30 capas de GatedDeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention (QSA) con indexador. Cada capa MoE dispone de 256 expertos enrutados más un experto compartido, repartidos en 40 capas. El modelo incluye además una torre visual para entrada imagen-texto, embeddings PLE (Per-Layer Embeddings) desplegados en 128 shards, conexiones hiperlineales (HyperConnection mixers) y un módulo mtp. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni métodos de alineación (RLHF/DPO) del modelo base.

La cuantización realizada por kutup-project mantiene en BF16 las partes sensibles (gates de GDN, indexer QSA, mixers HyperConnection, router MoE, gates del experto compartido, torre visual, lm_head y mtp), mientras que cuantiza los expertos a MXFP4 estático con activaciones dinámicas y las 130 proyecciones lineales de atención a FP8 por canal (30 capas GatedDeltaNet con in_proj_qkv, in_proj_z y out_proj; 10 capas QSA con q_proj, k_proj, v_proj y o_proj). Las escalas de KV cache FP8 de las 10 capas QSA están calibradas (kv_cache_post_rope = true), lo que según el autor recupera hasta 64× de rango dinámico FP8 en capas iniciales frente a scale = 1.0. Los 128 shards PLE se almacenan en float8_e4m3fn con una escala global FP32 de 0,00512695 (amax global 2,297; similitud coseno media de filas 0,99966; underflow 0,0012 %).

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text): acepta imágenes y texto como entrada.
- Soporte de tool calling y function calling: la configuración de servicio usa los parsers qwen4 de tool call y auto tool choice.
- Razonamiento iterativo y modo thinking: la validación functest.py cubre reasoning con thinking desactivado; el parser de razonamiento qwen4 está habilitado en el ejemplo de servicio.
- Salida estructurada: la validación incluye JSON schema.
- Capacidad de contexto largo: recuperación exacta (needle) verificada a 50K, 118K y 208K tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa compatible con el borrador Qwen4-35B-A3B-Dflash2-FP8 (K=7).
- Separación de estado recurrente (caché mamba) y KV cache QSA en FP8 con escalas calibradas.

## Casos de uso

- Servicio de chat multimodal de contexto largo en infraestructura AMD: el modelo puede atender conversaciones con imágenes y hasta 208K tokens verificados sobre una o dos Radeon AI PRO R9700, con TTFT en caché de 0,11–0,14 s a 50K–208K tokens.
- Procesado de documentos extensos con recuperación: la validación de needle a 50K, 118K y 208K tokens lo hace apto para preguntas sobre contratos, informes o expedientes que superan la ventana típica de modelos de 32K–128K.
- Agentes con tool calling: el soporte de auto tool choice y parser qwen4 permite integrarlo en flujos de agentes que invocan APIs y devuelven JSON validado contra esquema.
- Generación de salida estructurada en pipelines de datos: el soporte de JSON schema y el parser de razonamiento permiten extraer campos de imágenes y texto de forma reproducible para ingestas ETL.
- Inferencia de bajo coste por token en MoE: al activar solo 3B parámetros de 35B nominales, la decodificación alcanza 221,5 tok/s en dos GPU y 142,3 tok/s en una, adecuada para cargas interactivas con presupuesto de latencia ajustado.
- Despliegue con ahorro de memoria host: al reducir los shards PLE a FP8 se pasa de unos 40 GB a unos 19 GiB de RAM host fijada por worker, lo que permite servir en nodos con menos memoria del sistema.
- Evaluación de cuantizaciones MXFP4/FP8 sobre hardware gfx1201: sirve como referencia reproducible (functest.py ALL PASS, cachecorrect.py 3/3 PASS a 11,8K tokens) para validar kernels radiance_qsa.so y radiance_fp8_gemm.so.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de servicio verificadas en Radeon AI PRO R9700 (gfx1201) con kutup-inference y el borrador Dflash2-FP8 (K=7, KV cache del borrador en BF16):

| Configuración | Decodificación (T=0 / T=1) | Prefill en frío (50K) | TTFT en caché (50K / 208K) | Pool KV | RAM host |
|---|---:|---:|---:|---:|---:|
| 2× R9700 (TP=2) | 221,5 / 192,1 tok/s | 13,1K tok/s (3,80 s) | 0,11 s / 0,14 s | 1,44M por defecto / 2,34M con KV_MEM | ~40 GiB total |
| 1× R9700 (TP=1) | 142,3 / 128,7 tok/s | no disponible | no disponible | 215.578 tokens (3,1 GiB) | ~19 GiB fijada |

Métricas de cuantización declaradas por el autor:

| Componente | Métrica | Valor |
|---|---|---|
| Proyecciones de atención (130 capas) | relL2 medio de activaciones dinámicas FP8 | 0,0261 |
| PLE (128 shards) | similitud coseno media de filas | 0,99966 (mín. 0,99930) |
| PLE (128 shards) | relL2 | 2,67 % |
| PLE (128 shards) | underflow | 0,0012 % |

## Requisitos de hardware

- El repositorio ocupa 44,4 GB en disco y descarga; el modelo está pensado para GPUs AMD RDNA4 (gfx1201), en concreto 1× o 2× Radeon AI PRO R9700.
- Con 1× R9700 en TP=1 el servicio usa unos 19 GiB de RAM host fijada y requiere ≤34 GB de RAM host para contexto de 200K según las instrucciones del autor.
- Con 2× R9700 en TP=2 el consumo total de RAM host es de ~40 GiB y se habilita el offload de KV a memoria (KV_MEM) para ampliar el pool a 2,34M tokens.
- El pool KV por defecto en TP=2 es de 1,44M tokens; el KV_MEM lo amplía a 2,34M tokens (8,94× a 262K).
- No se declara compatibilidad con GPU de consumo ni CUDA; el stack de kernels (radiance_qsa.so, radiance_fp8_gemm.so, radiance_mxfp4_moe.so, r4d.so) está compilado para gfx1201 sobre ROCm y vLLM v0.36.0.
- Opciones de despliegue: la imagen Docker ghcr.io/kutup-project/kutup-inference-rocm:v0.36.0-gfx1201 con vLLM serve, o el repositorio kutup-inference con serve.sh (TP=2) y serve-tp1.sh (TP=1).
- Ajustes recomendados por el autor: --tensor-parallel-size 2, --gpu-memory-utilization 0.90, --max-num-seqs 8, --max-num-batched-tokens 8192, --kv-cache-dtype fp8, --attention-config.indexer_kv_dtype fp8, --mamba-cache-dtype bfloat16, --mamba-ssm-cache-dtype float16, --enable-prefix-caching, --kv-offloading-backend native, --kv-offloading-size 32.
- Latencia y rendimiento: decodificación de 221,5 tok/s (T=0) y prefill en frío de 13,1K tok/s con TP=2; 142,3 tok/s de decodificación con TP=1. Para reducir la RAM fijada se sugiere PYTORCH_ALLOC_CONF=pinned_max_round_threshold_mb:1024.

## Comparativa con modelos similares

Solo se dispone de los dos artefactos relacionados citados por el autor; no se aportan datos comparativos de otros modelos.

| Modelo | Parámetros | Contexto | Decodificación | Licencia | Tamaño en disco |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE | 35B totales / ~3B activos (base) | hasta 262K | 221,5 tok/s (2× R9700) | apache-2.0 | 44,4 GB |
| kutup-project/Qwen4-35B-A3B-Quark-MXFP4 (versión previa, PLE en BF16) | 35B totales / ~3B activos (base) | no disponible | no disponible | apache-2.0 (según base) | 64,9 GB |
| Qwen/Qwen4-35B-A3B (base sin cuantizar) | 35B totales / ~3B activos | no disponible | no disponible | apache-2.0 (según licencia del repo citado) | no disponible |

La diferencia medible entre las dos versiones de kutup-project es de 20,5 GB menos en disco (65 GB → 44,4 GB) y de ~40 GB → ~19 GiB de RAM host fijada, a costa de cuantizar los shards PLE a float8_e4m3fn con similitud coseno media de 0,99966 y relL2 del 2,67 %.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: inherente a modelos de 35B con 3B activos; no se aportan evaluaciones de veracidad. La validación de needle a 208K no garantiza fidelidad en tareas abiertas.
- Restricción de hardware: la cuantización requiere kernels específicos para gfx1201 (radiance_qsa.so, radiance_fp8_gemm.so); las escalas KV FP8 no unitarias y la decodificación FP8 rápida W8A16 no funcionan sin ellos. No se documenta soporte fuera de ROCm/RDNA4.
- El recuento de parámetros de 35B aparece sin verificar en Hugging Face; no debe inferirse VRAM a partir de ese dato.
- Los idiomas soportados no están declarados en la información disponible; no es posible validar cobertura multilingüe.
- El KV cache QSA usa escalas calibradas con kv_cache_post_rope = true; usar el modelo con configuraciones de KV cache distintas puede degradar la precisión.
- La deployment detallada depende de vLLM v0.36.0 con overlay y de Python/pyTorch configurados con PYTORCH_ALLOC_CONF; las versiones distintas del stack no están validadas.
- La licencia es apache-2.0 según el repo, pero no se incluyen los términos completos del modelo base Qwen4-35B-A3B, que conviene revisar antes de uso comercial.
- La cuantización PLE introduce un error relativo L2 del 2,67 % y 0,0012 % de underflow, con impacto no evaluado en tareas sensibles a recuperación léxica fina.
- Con 1× R9700 (TP=1) no se publican métricas de prefill en frío ni TTFT en caché; solo se confirma soporte de contexto de 200K y 215.578 tokens de pool KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización previa MXFP4: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4
- Borrador de decodificación especulativa: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Dflash2-FP8
- Repositorio de inferencia: https://github.com/kutup-project/kutup-inference
- Recetario de inferencia: https://inference.kutup.dev/recipes/qwen4-35b-a3b-mxfp4/
- Imagen Docker: ghcr.io/kutup-project/kutup-inference-rocm:v0.36.0-gfx1201
