# asf0/NemoChonk-Nano-95B-Strix-W4

## Resumen

NemoChonk-Nano-95B-Strix-W4 es una cuantizacion mixta OCP MXFP4/MXFP8 calibrada con GPTQ del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano), un transformer MoE de 95,2 mil millones de parametros totales con 6,7 mil millones activos y 1 millon de tokens de contexto, con entrada de texto e imagen. La ficha la publica el usuario asf0 y esta pensada especificamente para ejecutarse en hardware AMD Strix Halo (gfx1151) mediante el stack propietario libstrix y su imagen Docker strix-vllm 0.3.5.

El checkpoint reduce el peso en disco a unos 55 GiB repartidos en 3 shards de safetensors, aplicando GPTQ MXFP4 a las proyecciones densas, expertos compartidos y atencion GDN/GDP, y MXFP8 a las proyecciones latentes del MoE enrutado. Los expertos enrutados conservan su formato MXFP4 original, mientras que lm_head, la torre de vision, w_beta/w_decay y la cabeza MTP permanecen en BF16. El objetivo es maximizar el rendimiento de decodificacion en un equipo con memoria unificada limitada, a costa de una perdida de calidad medible en KLD frente al BF16 de referencia.

Su relevancia es acotada pero concreta: es una de las pocas cuantizaciones publicas de un MoE de 95B orientada a Strix Halo con kernels HIP y NPU XDNA2, y no funciona en vLLM estandar con CUDA ni con ROCm upstream. Para desarrolladores que quieran servir este modelo en ese hardware concreto, ofrece una receta reproducible y metricas de throughput publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion GDN/GDP, proyecciones latentes MoE, torre de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | GPTQ MXFP4 (e2m1 empaquetado en uint8 + escalas e8m0 de bloque 32), GPTQ MXFP8 (float8_e4m3fn + qscale_weight e8m0 de bloque 32), MXFP4 original en expertos enrutados, BF16 en lm_head, torre de vision, w_beta/w_decay y cabeza MTP |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (3 shards, ~55 GiB en disco) con quant_diagnostics.json |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral 5 Nano con 95,2 B de parametros totales y 6,7 B activos por token. Incorpora proyecciones de atencion denominadas GDN/GDP, proyecciones latentes para el MoE enrutado, una torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa con MTP=2. El contexto declarado alcanza 1 millon de tokens.

Esta variante Strix-W4 no reentrena el modelo, sino que aplica una cuantizacion post-entrenamiento calibrada mediante GPTQ con barrido OBS completo (gptq_damp=0.01, group_size=32) y busqueda de escalas e8m0 ponderada por activaciones sobre el conjunto {e0-2, e0-1, e0, e0+1}. Se cuantizan 280 tensores: FFN densas (mlp.w1, mlp.w2), expertos compartidos (shared_experts.w1, shared_experts.w2) y atencion GDN/GDP (attention.wq, wk, wv, wo_gate, wo) a MXFP4; proyecciones latentes MoE (routed_expert_down_proj, routed_expert_up_proj) a MXFP8. La calibracion se realizo sobre WikiText-2 raw. El script de reproduccion es bench/model/quant_mistral5.py del repositorio libstrix. No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens vistos ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1 millon de tokens.
- Razonamiento en modo thinking, con parser de razonamiento mistral configurable en vLLM (--reasoning-parser=mistral).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante torre de vision en BF16.
- Tool calling y function calling con --tool-call-parser=mistral.
- Agentes multi-paso y razonamiento encadenado, apoyado por MTP=2 para decodificacion especulativa.
- Capacidades multilingues en 50 idiomas, incluidos espanol, catalan no listado, arabe, hindi, tailandes, hebreo y varias lenguas indias.
- Decodificacion especulativa nativa con cabeza MTP.
- Compatible con KV cache en formato fp8_ds_mla.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy largo gracias a su ventana de 1M tokens, lo que permite incluir manuales completos o historiales de cliente sin truncar; el tool calling con parser mistral facilita la consulta a sistemas de ticketing y CRM.
- Generacion de codigo en produccion: con soporte de tool calling y parser de razonamiento, puede integrarse en pipelines de CI/CD para revision de diffs, generacion de tests o explicacion de errores de compilacion, siempre que el backend sea strix-vllm sobre Strix Halo.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para extraer informacion de facturas, capturas de pantalla, diagramas tecnicos o PDFs renderizados, combinando la torre de vision con el contexto largo para procesar lotes de paginas.
- Asistente de investigacion multilingue: los 50 idiomas soportados permiten resumir y comparar articulos en distintos idiomas dentro de una misma conversacion, con 1M tokens de contexto para incluir varios papers completos.
- Despliegue en estaciones de trabajo AMD Strix Halo: el checkpoint esta calibrado para gfx1151 con kernels HIP y NPU XDNA2, de modo que un equipo con memoria unificada de 128 GiB puede servir el modelo con 55,2 GiB de pesos cargados y 37,1 GiB libres para KV cache a 131k tokens.
- Agentes autonomos con razonamiento extendido: el modo thinking y la cabeza MTP permiten cadenas de razonamiento largas con decodificacion especulativa (hasta 139,6 tok/s con MTP=2 y b=8 en Strix Halo), adecuado para tareas de planificacion y uso de herramientas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye quant_diagnostics.json con el error relativo por tensor y metricas KLD frente a BF16, util para decidir entre Strix-W4 y Strix-W8 en funcion del presupuesto de memoria y la tolerancia a perdida de calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en AMD Strix Halo gfx1151, GPU_UTIL=0.80, auto-NPU activado y KV fp8_ds_mla:

| Metrica | Preview original | Strix-W8 | Strix-W4 (este repo) |
|---|---|---|---|
| Pesos cargados / KV libre (0.80) | 60,7 / 31,8 GiB (37,5x @ 131k) | 56,5 / 35,8 GiB (42,2x @ 131k) | 55,2 / 37,1 GiB (43,8x @ 131k) |
| Decodificacion servida con MTP=2 (1 / 4 / 8) | 47,8 / 106,9 / 134,7 tok/s | 47,5 / 106,0 / 126,3 tok/s | 56,7 / 122,0 / 139,6 tok/s |
| Decodificacion sin draft (2k / 32k / 64k) | 37,3 / 37,0 / 36,7 tok/s | 36,9 / 36,6 / 36,3 tok/s | 51,6 / 50,9 / 50,4 tok/s |
| Batch b=16 @ 8k sin draft | 269 tok/s | 270 tok/s | 285 tok/s |
| Prefill con auto-NPU (2k / 8k / 32k / 64k) | 2.612 / 3.121 / 3.034 / 2.929 tok/s | 2.560 / 3.100 / 3.015 / 2.918 tok/s | 2.632 / 3.173 / 3.060 / 2.959 tok/s |
| Profundidad 131k sin draft, NPU on | no disponible | no disponible | 2.783 prefill / 49,2 decode tok/s |
| KLD WikiText-2 vs BF16 (2k / 32k, GPU) | 0,00176 / 0,00177 | 2k: 0,00320 | 0,02496 / 0,02381 |
| KLD WikiText-2 vs BF16 (2k / 32k, NPU) | 0,00355 / 0,00190 | 2k: 0,00413 | 0,02623 / 0,02408 |
| Concordancia top-1 vs BF16 | 98,0-98,3 % | 97,4-97,8 % | 92,0-93,5 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 55,2 GiB de pesos cargados con GPU_UTIL=0.80; en Strix Halo con 128 GiB de memoria unificada quedan 37,1 GiB libres para KV cache, suficiente para 131k tokens con KV fp8_ds_mla.
- GPU objetivo: AMD Strix Halo (gfx1151) con kernels HIP y NPU XDNA2 habilitada (/dev/accel/accel0). No funciona en CUDA estandar ni en ROCm upstream vLLM.
- No cabe en GPUs de consumo convencionales (RTX 4090 24 GB, RTX 3090 24 GB) por el tamano de pesos; requiere un sistema con al menos 64 GiB de memoria unificada o varias GPUs de datacenter.
- Opciones de despliegue: exclusivamente strix-vllm (imagen ghcr.io/asf0/strix-vllm:0.3.5 o :latest) mediante la receta docker/recipes/nemochonk-nano-95b-w4.yaml del repositorio libstrix. No hay soporte declarado para llama.cpp, Ollama, TGI ni vLLM estandar.
- Flags recomendados: --tokenizer-mode=mistral, --config-format=mistral, --load-format=mistral, --safetensors-load-strategy=lazy, MTP=2, STRIX_LM_HEAD_W8=w4rescore (o w2rescore), --kv-cache-dtype=auto, --max-num-batched-tokens=8192, --max-num-seqs=8, --tool-call-parser=mistral, --reasoning-parser=mistral, --gpu-memory-utilization=0.80.
- Muestreo recomendado: temperature=1.0, top_p=1.0, min_p=0.005.
- Rendimiento estimado en Strix Halo: 56,7 tok/s en decodificacion con MTP=2 y batch 1, 139,6 tok/s con batch 8; 51,6 tok/s sin draft a 2k; 2.632 tok/s de prefill a 2k con auto-NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Strix-W4 (este) | 95,2 B totales / 6,7 B activos | 1M | GPTQ MXFP4 + MXFP8 | KLD vs BF16 0,02496 (2k GPU); 56,7 tok/s decode MTP=2 b=1 en Strix Halo | mistral-5-ecosystem-open-weight-license | Hugging Face, solo strix-vllm |
| NemoChonk-Nano-95B-Strix-W8 | 95,2 B / 6,7 B | 1M | GPTQ 8-bit en GDN/GDP y proyecciones latentes | KLD vs BF16 0,00320 (2k); 47,5 tok/s decode MTP=2 b=1 | mistral-5-ecosystem-open-weight-license | Hugging Face, solo strix-vllm |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95,2 B / 6,7 B | 1M | BF16 | KLD vs BF16 0,00176 (2k); 47,8 tok/s decode MTP=2 b=1 | licencia del modelo base | Hugging Face |
| Otros modelos comparables de ~95B MoE | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: el checkpoint usa modulos mxfp4_dense_modules declarados en params.json y kernels HIP/XDNA2 propios; no arranca en vLLM con CUDA ni con ROCm upstream. Depende de la imagen strix-vllm de asf0/libstrix.
- Perdida de calidad medible: el KLD frente a BF16 sube de 0,00176 a 0,02496 en GPU a 2k, y la concordancia top-1 baja al 92,0-93,5 %, frente al 98,0-98,3 % del original. Para tareas sensibles a la precision conviene evaluar Strix-W8.
- Riesgo de alucinacion: al ser una cuantizacion agresiva a 4 bits en proyecciones densas y de atencion, el riesgo de deriva aumenta respecto al modelo base, especialmente en contextos largos.
- Licencia: mistral-5-ecosystem-open-weight-license; es una licencia "other" con condiciones especificas que deben revisarse en LICENSE.md antes de uso comercial.
- Contexto: aunque se declara 1M tokens, las mediciones publicadas llegan a 131k; no hay datos de rendimiento ni de calidad por encima de esa profundidad.
- Idiomas: 50 idiomas listados, pero no se han publicado evaluaciones por idioma; el espanol esta incluido pero sin metricas especificas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad.
- La calibracion GPTQ se hizo unicamente sobre WikiText-2 raw, lo que puede sesgar la precision hacia dominios de texto generico y no hacia codigo o dominios tecnicos.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/NemoChonk-Nano-95B-Strix-W4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante W8: https://huggingface.co/asf0/NemoChonk-Nano-95B-Strix-W8
- Repositorio libstrix: https://github.com/asf0/libstrix
- Script de cuantizacion: https://github.com/asf0/libstrix/blob/main/bench/model/quant_mistral5.py
- Imagen Docker: ghcr.io/asf0/strix-vllm:0.3.5 (o :latest)
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo
