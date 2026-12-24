# FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp

## Resumen
Qwen4-35B-A3B-Unbound-oQ4e-mtp es una conversion cuantizada en formato MLX (oMLX) del modelo nokeepai/Qwen4-35B-A3B-Unbound v2.0, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. El autor de la conversion es FoxSleeper y el modelo mantiene la arquitectura MoE original con 35B parametros totales y 3B activos, ademas de una cabeza MTP (multi-token prediction) y un encoder de vision en BF16.

La pieza diferencial es la cuantizacion mixta oQ4e: precision adaptativa de 4 y 8 bits con refinamiento Hessian MACaQ, mas una tabla PLE n-gram de 4 bits que puede quedar en SSD mediante SSD N-gram Offload en oMLX. Los 334 tensores de hyper-connections (mHC, 355,70M de parametros) se conservan en BF16 sin perdida en un shard propio (711,39 MB), lo que permite intercambiarlos por versiones oQ8, oQ6 u oQ4 sin duplicar el resto de pesos.

Es relevante porque permite ejecutar un modelo multimodal MoE de 35B en Apple Silicon con un peso en memoria de 35,7 GB (o 22,9 GB con offload de la tabla n-gram a SSD), manteniendo vision, MTP y embeddings bit-exactos respecto al modelo base, y con la variante "uncensored" del fine-tune upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con hyper-connections (mHC), cabeza MTP y encoder de vision |
| Parametros totales | 35B (denominacion del modelo; recuento sin verificar) |
| Parametros activos | 3B (denominacion del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (mixta 4/8 bits, grupo 32 en la tabla PLE n-gram), oQ8, oQ6, oQ4 para mHC; mHC BF16 sin perdida por defecto; BF16 en vision, MTP, embeddings y mHC base |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), multiples shards con index JSON |

## Arquitectura y entrenamiento
El modelo es un MoE de 40 capas con 334 tensores de hyper-connections (attn_hyper_connection, mlp_hyper_connection y hyper_connection_mixer) repartidos entre las 40 capas del backbone y la cabeza MTP. Incluye un encoder de vision en BF16, una tabla PLE n-gram de embeddings compuesta por 128 shards (385 tensores, cuantizacion affine 4-bit grupo 32) y una cabeza MTP para decodificacion especulativa. La arquitectura base corresponde a Qwen4-35B-A3B, sobre la que nokeepai realizo el fine-tune "Unbound" v2.0.

La cuantizacion se ha realizado con pipeline oMLX: barrido de sensibilidad por capas (streaming, 40 capas), matriz de importancia oQe de 384 x 512 con cobertura del 99,952% de expertos activos (788 entradas capturadas, 497 aplicadas), y refinamiento MACaQ sobre los 483 tensores cuantizados del backbone, mixer y lm_head, con una reduccion del 8,63% en el error Hessian. El fine-tune upstream v2.0, segun la model card, reporta mejoras en chat multilingue held-out (Jev 79,6% frente a 72,5%; Bison 79,0% frente a 71,6%; +83 victorias netas en comparacion ciega por pares), 2,7 veces menos respuestas vacias, 36% menos cortes y un 94,0% de disposicion en unboundBench v3. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades
- Generacion de texto multilingue (ingles, chino y otros idiomas) con mejoras especificas en chat multilingue.
- Razonamiento multilingue y competitivo, segun los benchmark de la model card.
- Programacion competitiva y tool calling, con resultados reportados de LiveCodeBench 44/90 y BFCL-100 95/100.
- Vision: el pipeline es image-text-to-text y el encoder de vision se conserva en BF16 sin perdida.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Escritura sin capa de rechazo (variante uncensored del fine-tune Unbound), con 94,0% de disposicion en unboundBench v3 y 0,0% de bucles.
- Ejecucion en Apple Silicon con kernels Metal especificos de oMLX (hc_fused.dense_forward para mHC BF16).

## Casos de uso
- Inferencia local multimodal en Mac con chip Apple Silicon: cargar el modelo con oMLX, usar el offload de la tabla n-gram a SSD (22,9 GB en memoria) y enviar imagenes junto con texto para analisis y descripcion sin depender de un servidor.
- Asistentes de chat multilingue en produccion sobre hardware Apple: el fine-tune upstream reporta mejoras en conversacion multilingue held-out (Jev 79,6%, Bison 79,0%), lo que encaja con despliegues de atencion al usuario multilingue.
- Generacion de codigo asistida por modelo con tool calling: integrar el modelo en flujos de agentes usando BFCL-100 (95/100 reportado) y LiveCodeBench (44/90) como indicadores de fiabilidad en llamadas a herramientas y codigo competitivo.
- Agentes con razonamiento multi-paso y decodificacion especulativa: la cabeza MTP permite acelerar la generacion en entornos oMLX, adecuado para pipelines de agentes con latencia sensible.
- Prototipado de aplicaciones de vision-lenguaje con privacidad local: mantener encoder de vision en BF16 evita perdida de calidad respecto al modelo original en tareas de imagen-texto.
- Ajuste de huella de memoria segun presupuesto: intercambiar el shard mHC BF16 por oQ8, oQ6 u oQ4 (hasta 201,1 MB en oQ4) mediante enlaces simbolicos sin duplicar los 35 GB de pesos, para optimizar uso de VRAM o memoria unificada.
- Investigacion sobre cuantizacion MoE y hyper-connections: el repositorio incluye utilidades de reproduccion (repro/swap_mhc.py) y packs mHC cuantizados, util para estudiar el impacto del refinamiento MACaQ.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| Jev (chat multilingue held-out) | 79,6% (v2.0 frente a 72,5% anterior) |
| Bison (chat multilingue held-out) | 79,0% (frente a 71,6% anterior) |
| LiveCodeBench | 44/90 |
| BFCL-100 | 95/100 |
| unboundBench v3 | 94,0% de disposicion, 0,0% de bucles |
| Victorias netas en comparacion ciega por pares | +83 |
| Reduccion de respuestas vacias | 2,7 veces menos |
| Reduccion de cortes | 36% menos |
| Error Hessian tras MACaQ | -8,63% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Peso en memoria del modelo: 35,7 GB (33,2 GiB) con la tabla n-gram cargada en memoria por defecto; 22,9 GB (21,3 GiB) con SSD N-gram Offload activado en oMLX. El cache KV y los buffers de ejecucion se suman aparte.
- Desglose de shards: backbone + vision + MTP 22,164 GB; mHC BF16 0,711 GB; tabla PLE n-gram 12,800 GB. El repo completo ocupa 118,1 GB en disco.
- GPU: no se indican GPUs NVIDIA especificas; el formato MLX esta orientado a Apple Silicon. No hay datos sobre compatibilidad con A100, H100 o RTX 4090.
- Encaje en GPU consumer: no disponible en la informacion proporcionada; en Apple Silicon cabe si el chip dispone de al menos 24-36 GB de memoria unificada (segun si se usa offload de n-gram).
- Despliegue: oMLX, mlx-vlm y mlx-lm; segun la model card, el prefijo model- de los shards permite carga nativa en LM Studio. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp | 35B totales / 3B activos (recuento sin verificar) | no disponible | Jev 79,6%, Bison 79,0%, LiveCodeBench 44/90, BFCL-100 95/100 | Apache 2.0 | MLX safetensors oQ4e + BF16 mHC |
| nokeepai/Qwen4-35B-A3B-Unbound (v2.0) | 35B totales / 3B activos (recuento sin verificar) | no disponible | mismos resultados que el modelo cuantizado (modelo base de la cuantizacion) | Apache 2.0 (segun modelo derivado) | BF16 safetensors |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (denominacion) | no disponible | no disponible | Apache 2.0 (segun modelo derivado) | safetensors |

No se dispone de datos suficientes para comparar con otros modelos cuantizados de la misma categoria (por ejemplo, variantes GGUF o AWQ del mismo backbone).

## Limitaciones y advertencias
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio (tokenization_qwen4.py, processing_qwen4.py, encoding_qwen4.py); hay que activar trust_remote_code al cargar.
- Modelo uncensored: como el upstream, no incorpora capa de rechazo, lo que implica riesgo de contenido sensible y responsabilidad del desplegador.
- Riesgo de alucinacion no documentado en la informacion disponible; conviene validacion en aplicaciones de produccion.
- Longitud de contexto no disponible en la informacion proporcionada; no se debe asumir una ventana concreta.
- Todos los datos de rendimiento provienen de la model card del autor y no se han verificado de forma independiente.
- El recuento de parametros esta marcado en Hugging Face como sin verificar; no infieras tamano de pesos ni VRAM a partir de el.
- Compatibilidad limitada al ecosistema MLX (oMLX, mlx-vlm, mlx-lm, LM Studio); no hay informacion de soporte en llama.cpp, vLLM o TGI.
- El SSD N-gram Offload depende de oMLX; en otros entornos la tabla n-gram (12,8 GB) ocupara memoria.
- La licencia Apache 2.0 no impone restricciones de uso comercial, pero el comportamiento del modelo sin filtros de seguridad puede requerir moderacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Changelog del upstream: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/CHANGELOG.md
- oMLX (repositorio): https://github.com/jundot/omlx
- Packs mHC cuantizados: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp/tree/main/mhc
- Script de intercambio de mHC: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp/blob/main/repro/swap_mhc.py
