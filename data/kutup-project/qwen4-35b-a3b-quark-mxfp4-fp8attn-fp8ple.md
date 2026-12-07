# kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE

## Resumen

Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE es una cuantizacion hibrida del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el proyecto kutup-project. Combina expertos MoE en MXFP4 (OCP microscaling, grupo de 32 con escala e8m0), proyecciones de atencion en FP8 E4M3 por canal con activaciones dinamicas, escalas de KV cache calibradas para las capas QSA y los 128 shards de embeddings n-gram PLE en FP8 E4M3 nativo. El resultado es un checkpoint de 44,4 GB que reduce el peso en disco un 31,6 % frente a la variante BF16-PLE (64,9 GB) y el uso de RAM de host fijada por worker de ~40 GB a ~19 GiB.

El modelo base es un transformer hibrido con 40 capas que alterna 30 capas GatedDeltaNet (atencion lineal) con 10 capas Qwen Sparse Attention (QSA), e incorpora un router MoE con 256 expertos enrutados mas uno compartido por capa, torre de vision, HyperConnection mixers y un modulo de prediccion multi-token (MTP). El checkpoint declara 40.654.219.923 parametros totales en safetensors, aunque el nombre comercial del modelo base es 35B-A3B.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion agresiva pero verificada (coseno medio de fila 0,99966 en PLE, relL2 medio 0,0261 en atencion) y, por otro, esta afinada especificamente para servir contextos largos en GPUs AMD RDNA4 (gfx1201, Radeon AI PRO R9700), un ecosistema con mucha menos cobertura de herramientas que CUDA. El autor reporta 221,5 tok/s de decodificacion en TP=2 y recuperacion exacta tipo needle en 50K, 118K y 208K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 30 capas GatedDeltaNet + 10 capas Qwen Sparse Attention, torre de vision y modulo MTP |
| Parametros totales | 40.654.219.923 (segun safetensors) |
| Parametros activos | no disponible en la informacion proporcionada (el nombre del modelo base indica A3B) |
| Longitud de contexto | 262K tokens (8,94x de factor KV a 262K segun la model card); validado hasta 208K |
| Tipos de cuantizacion | MXFP4 (expertos MoE), FP8 E4M3 por canal (atencion), FP8 E4M3 nativo (PLE), BF16 exacto en gates, indexer, router, vision tower, MTP y lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido que combina mecanismos de atencion lineal y atencion dispersa. Concretamente, 30 de las 40 capas usan GatedDeltaNet con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`, mientras que las 10 restantes emplean Qwen Sparse Attention con un indexer dedicado (`self_attn.indexer.index_qk_proj`). Cada capa incluye un bloque MoE con 256 expertos enrutados mas un experto compartido, gestionado por un router y un gate de experto compartido que se mantienen en BF16 exacto. El modelo incorpora ademas HyperConnection mixers, una torre de vision (`model.visual.*`) para entrada image-text-to-text y un modulo de prediccion multi-token.

Esta publicacion es exclusivamente una cuantizacion: no se ha reentrenado ni hecho RLHF/DPO adicional. La receta aplicada por kutup-project es la siguiente: los expertos MoE se cuantizan a MXFP4 con `group_size=32` y escala `e8m0` (pesos estaticos, activaciones dinamicas); las 130 capas lineales de atencion (30 GatedDeltaNet x 3 proyecciones + 10 QSA x 4 proyecciones) pasan a FP8 E4M3 por canal con escala FP32 `[N]` y activaciones dinamicas por token; las escalas de KV cache de las 10 capas QSA se calibran por capa (campo `output_scale` en `k_proj`/`v_proj` con `kv_cache_post_rope=true`), recuperando hasta 64x de rango dinamico FP8 en capas tempranas frente a escala 1,0. Los 128 shards PLE se almacenan en `float8_e4m3fn` nativo con una unica escala global FP32 de 0,00512695 (amax global 2,297, coseno medio 0,99966, underflow 0,0012 %). Se preservan en BF16 exacto los gates de decaimiento/beta de GDN, el indexer QSA, los mixers HyperConnection, el router y gate compartido del MoE, la torre de vision, el modulo MTP y `lm_head`.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto largo (hasta 262K tokens, validado a 208K).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision mantenida en BF16.
- Tool calling y function calling: la model card indica que `functest.py` pasa con `ALL PASS` en tools, vision, JSON schema, reasoning y thinking off.
- Soporte de agentes y razonamiento multi-paso mediante el modulo MTP y el modo thinking (etiquetas think), que puede desactivarse.
- Generacion de codigo y matematicas: no hay benchmarks publicados en la informacion disponible, pero el modelo base es de proposito general.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa compatible con el draft `Qwen4-35B-A3B-Dflash2-FP8` (K=7, KV cache del draft en BF16).
- Recuperacion exacta tipo needle en contextos de 50K, 118K y 208K tokens (3/3 PASS segun la model card).

## Casos de uso

- Servicio de chat multimodal en GPUs AMD RDNA4: el checkpoint esta afinado para `gfx1201` con kernels `radiance_qsa.so` y `radiance_fp8_gemm.so`, lo que permite desplegar un modelo de 40B con vision en una o dos Radeon AI PRO R9700 sin depender de CUDA.
- Analisis de documentos largos: con 262K tokens de contexto y recuperacion exacta verificada a 208K, es adecuado para resumir contratos, informes o expedientes completos en una sola pasada.
- Agentes con tool calling en produccion: el modelo pasa las pruebas de tools y JSON schema, por lo que puede integrarse en pipelines que requieran llamadas estructuradas a APIs o funciones.
- RAG de alta densidad: la combinacion de contexto largo y KV pool de 1,44M tokens por defecto (2,34M con `KV_MEM`) permite mantener muchas conversaciones concurrentes con historial extenso sin recompilar el contexto.
- Asistencia de codigo en IDE: el modelo base es de proposito general y el checkpoint preserva `lm_head` y router en BF16, lo que mantiene la calidad de generacion de codigo del original con un coste de VRAM mucho menor.
- Despliegue en una sola GPU de consumo profesional: la configuracion TP=1 (`serve-tp1.sh`) usa ~19 GiB de RAM fijada y una KV pool de 215.578 tokens en 3,1 GiB, lo que permite servir en una unica R9700 con 200K de contexto.
- Evaluacion de tecnicas de cuantizacion: util como referencia reproducible de una receta MXFP4 + FP8 hibrida con escalas calibradas, para investigadores que estudien el impacto de la cuantizacion en modelos MoE multimodales.

## Benchmarks y rendimiento

Rendimiento de servicio reportado por el autor en AMD Radeon AI PRO R9700 (`gfx1201`), con kutup-inference y draft Dflash2-FP8 (K=7):

| Configuracion | Decode T=0 / T=1 | Prefill en frio (50K) | TTFT cacheado (50K / 208K) | KV pool | RAM de host |
|---|---:|---:|---:|---:|---:|
| 2x R9700 (TP=2) | 221,5 / 192,1 tok/s | 13,1K tok/s (3,80 s) | 0,11 s / 0,14 s | 1,44M por defecto / 2,34M con KV_MEM | ~40 GiB total |
| 1x R9700 (TP=1) | 142,3 / 128,7 tok/s | no disponible | no disponible | 215.578 tokens (3,1 GiB) | ~19 GiB fijada |

Validacion funcional: `functest.py` ALL PASS (tools, vision, JSON schema, reasoning, thinking off), `cachecorrect.py` 3/3 PASS a 11,8K tokens y 3/3 de recuperacion exacta tipo needle a 50K, 118K y 208K tokens. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 44,4 GB en disco; en TP=2 cabe en 2x Radeon AI PRO R9700 (32 GB cada una) con margen para KV pool de 1,44M tokens. En TP=1 el autor reporta ~19 GiB de RAM de host fijada y 3,1 GiB de KV pool para 215.578 tokens.
- GPUs recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) en configuracion 1x o 2x. No se documenta soporte en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en una Radeon AI PRO R9700 (32 GB) con contexto de 200K. No hay datos para GPUs de consumo de 24 GB o menos.
- Opciones de despliegue: kutup-inference (`serve.sh` para TP=2, `serve-tp1.sh` para TP=1), con vLLM como backend para cargar el PLE FP8 mediante `Qwen4ExpPLEFp8EmbeddingMethod`. La model card menciona `PYTORCH_ALLOC_CONF=pinned_max_round_threshold_mb:1024` para gestionar la RAM fijada.
- Latencia y throughput: 221,5 tok/s de decode en TP=2 y 142,3 tok/s en TP=1 (T=0); TTFT cacheado de 0,11 s a 50K y 0,14 s a 208K en TP=2; prefill en frio de 13,1K tok/s a 50K.
- Nota: los kernels `radiance_qsa.so` y `radiance_fp8_gemm.so` son necesarios para las escalas KV FP8 no unitarias y para decode FP8 de M pequeno (W8A16) en ROCm/gfx1201.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 40,65B (segun safetensors) | 262K | BF16 | Apache 2.0 | GPUs de datacenter |
| Qwen4-35B-A3B-Quark-MXFP4-FP8Attn (BF16-PLE) | 40,65B | 262K | MXFP4 + FP8 atencion, PLE en BF16 | Apache 2.0 | RDNA4, 64,9 GB en disco |
| Este modelo (FP8PLE) | 40,65B | 262K | MXFP4 + FP8 atencion + FP8 PLE | Apache 2.0 | RDNA4, 44,4 GB en disco |
| Qwen4-35B-A3B-Dflash2-FP8 (draft) | no disponible | no disponible | FP8 | Apache 2.0 | Draft para decodificacion especulativa |

La comparativa directa con alternativas de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y riesgos de alucinacion del Qwen4-35B-A3B original, que no se documentan en la informacion disponible.
- La cuantizacion introduce perdida numerica medible: coseno medio de fila 0,99966 y minimo 0,99930 en PLE, relL2 medio 0,0261 en atencion y 0,0012 % de underflow en PLE. Aunque pequena, puede acumularse en tareas de alta precision.
- Dependencia fuerte de hardware AMD RDNA4: los kernels `radiance_qsa.so` y `radiance_fp8_gemm.so` son necesarios para el rendimiento y la correccion de las escalas KV calibradas. En otras GPUs el modelo puede no cargar o degradar su calidad.
- La model card no documenta el rendimiento en CUDA ni en GPUs de otros fabricantes; no se puede asumir portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el checkpoint tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica poca validacion externa.
- El contexto maximo validado es 208K, no 262K; el autor reporta factor KV de 8,94x a 262K, pero la verificacion needle solo llega a 208K.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar calidad multilingue.
- El despliegue requiere clonar kutup-inference y usar scripts especificos (`serve.sh`, `serve-tp1.sh`); no es un checkpoint plug-and-play con transformers estandar a pesar de declarar esa libreria.
- El modelo depende de un draft externo (Dflash2-FP8) para la decodificacion especulativa; sin el, el throughput de decode puede ser menor.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint intermedio (BF16-PLE): https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn
- Draft para decodificacion especulativa: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Dflash2-FP8
- Repositorio de inferencia: https://github.com/kutup-project/kutup-inference
