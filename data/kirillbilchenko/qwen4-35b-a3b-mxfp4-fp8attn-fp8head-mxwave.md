# kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-FP8Head-MxWave

## Resumen

Qwen4-35B-A3B-MXFP4-FP8Attn-FP8Head-MxWave es una conversión experimental de precisión mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el desarrollador independiente kirillbilchenko mediante su herramienta MxWave. No se trata de un modelo nuevo ni de una release oficial de Qwen o Alibaba, sino de una re-cuantización orientada a maximizar el rendimiento de decodificación en hardware Blackwell de consumo y estaciones DGX Spark (GB10/SM121).

El modelo conserva la arquitectura MoE del original (35B de parámetros lógicos con aproximadamente 3B activos por token, según la nomenclatura A3B) y añade una mezcla de precisión selectiva: los expertos enrutados se almacenan en MXFP4 (W4A16), mientras que las capas leídas en cada paso de decodificación (proyecciones Gated DeltaNet, atención completa, expertos compartidos y la cabeza de salida `lm_head`) pasan a FP8 E4M3. El checkpoint ocupa 60 GiB de datos indexados frente a los 113,65 GB en BF16 del modelo base.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización concreta (búsqueda de escala MSE por bloque en MXFP4) y, por otro, cuantifica su coste en calidad (GSM8K 95,1 % frente a 96,4 % del FP8 oficial) a cambio de un throughput notablemente superior en un único DGX Spark (unos 79 tok/s en un stream y 203 tok/s en cuatro, frente a 43 y 151 del FP8 oficial). Requiere vLLM nightly posterior a la PR #71999 para cargar la cabeza FP8 con decodificación especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con capas Gated DeltaNet, atención completa, expertos compartidos, MTP y tabla de embeddings n-gram (PLE/Engram) |
| Parametros totales | 40.717.134.483 (safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 65.536 tokens en la configuración de lanzamiento documentada (`--max-model-len 65536`) |
| Tipos de cuantizacion | MXFP4 E2M1 con escalas E8M0 por bloque de 32 (expertos enrutados, W4A16); FP8 E4M3 con escalas por canal y activaciones dinámicas por token (lineales de atención, GDN, expertos compartidos y `lm_head`); BF16 exacto en routers, indexer QSA, hyper-connections, embeddings, norms, torre de visión y cabeza MTP |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con `compressed-tensors`; runtime vLLM (MarlinExperts para MXFP4, CutlassFP8ScaledMMLinearKernel para FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con torre de visión y pipeline image-text-to-text. La conversión no entrena ni ajusta pesos: parte de la revisión `849378c8db0d4537b7c6731738147378729d8920` del modelo original y aplica cuantización post-entrenamiento. Los expertos enrutados de las 40 capas (30.720 matrices lógicas de experto, 61.440 tensores empaquetados con sus escalas) se convierten a MXFP4, y las capas críticas para la latencia de decodificación se recomponen a FP8 mediante la herramienta `mxwave-compose`.

La innovación técnica principal reside en el método de escalas: en lugar de tomar el máximo de cada bloque de 32 valores, MxWave ejecuta una búsqueda de escala por error cuadrático medio de reconstrucción de pesos, probando exponentes desde `floor(log2(p99.5/6)) - 4` hasta `floor(log2(p99.5/6)) + 1` más el menor exponente que evite clipping, y conserva el de menor MSE. No emplea calibración de activaciones, routing ni Hessianos. El SQNR resultante es de 18,90 dB de media (mínimo 17,39 dB) en los expertos y de 31,69 dB de media en las 250 matrices FP8, con 31,56 dB en la cabeza de salida. La motivación declarada para cuantizar el `lm_head` (248.320 × 2.048) es que se lee completo dos veces por paso de decodificación MTP (verificación y borrador), lo que en BF16 supone unos 2 GB de lecturas por paso, aproximadamente un cuarto del tiempo de decodificación en un DGX Spark.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text (pipeline `image-text-to-text`, torre de visión preservada en BF16).
- Razonamiento matemático: la model card reporta GSM8K del 95,1 % (media de dos ejecuciones).
- Tool calling y function calling: el lanzamiento documentado habilita `--enable-auto-tool-choice` con `--tool-call-parser qwen4`.
- Modo de razonamiento con parser dedicado (`--reasoning-parser qwen4`), con etiquetas think gestionadas por vLLM.
- Decodificación especulativa MTP (multi-token prediction) con `num_speculative_tokens: 1` e `index_share_for_mtp_iteration`.
- Soporte de caché de prefijos (`--enable-prefix-caching`) y caché KV en FP8.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en estación única DGX Spark: el checkpoint está dimensionado para caber y rendir en un GB10 con `--gpu-memory-utilization 0.62` y `--max-num-seqs 8`, lo que permite servir un MoE de 35B en hardware de sobremesa profesional sin clúster.
- Servicio de chat multiusuario de baja concurrencia: con 203 tok/s agregados en cuatro streams, es adecuado para asistentes internos con pocos usuarios simultáneos donde interesa baja latencia por stream (79 tok/s) más que throughput masivo.
- Automatización con agentes y herramientas: el soporte de tool calling con parser `qwen4` y decodificación especulativa MTP permite cadenas de razonamiento multi-paso con llamadas a funciones en pipelines de automatización.
- Procesamiento de documentos con imagen: al conservar la torre de visión y el pipeline image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas en flujos de digitalización.
- Evaluación de técnicas de cuantización: los manifiestos `mxwave-manifest.json`, `mxwave-fp8-attention.json` y `mxwave-fp8-linears.json` con SQNR por matriz lo convierten en un banco de pruebas reproducible para investigar el impacto de MXFP4 frente a FP8 en MoE.
- Razonamiento matemático y resolución de problemas: con GSM8K del 95,1 %, es utilizable en asistentes educativos o de validación de cálculos donde se acepta una pérdida de ~1,3 puntos frente al FP8 oficial a cambio de mayor velocidad.
- Offload de la tabla de embeddings n-gram: con `--engram-config '{"disk_offload":true}'`, unos 41 GB del checkpoint (la tabla PLE/Engram en BF16) pueden mantenerse en disco, liberando memoria para caché KV en entornos con VRAM ajustada.

## Benchmarks y rendimiento

| Metrica | Este checkpoint (MXFP4 + FP8) | Qwen4-35B-A3B FP8 oficial |
|---|---|---|
| Throughput 1 stream (DGX Spark) | ~79 tok/s | 43 tok/s |
| Throughput 4 streams (DGX Spark) | 203 tok/s | 151 tok/s |
| GSM8K | 95,1 % (media de dos ejecuciones) | 96,4 % |
| SQNR pesos expertos (MXFP4) | 18,90 dB de media, 17,39 dB mínimo | No aplica |
| SQNR lineales FP8 | 31,69 dB de media | No aplica |
| SQNR `lm_head` FP8 | 31,56 dB | No aplica |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: el checkpoint indexa 60 GiB de datos; con `--gpu-memory-utilization 0.62` en un DGX Spark (GB10, memoria unificada de 128 GB) y offload en disco de la tabla Engram (~41 GB), el resto queda para pesos en memoria y caché KV FP8.
- GPU recomendadas: DGX Spark (GB10 / SM121) es el hardware de referencia probado; arquitectura Blackwell en general. No se documenta soporte en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el modelo no está pensado para GPUs de consumo convencionales dado el tamaño del checkpoint y la dependencia de kernels Blackwell.
- Opciones de despliegue: exclusivamente vLLM nightly posterior a v0.34.0 (la PR vllm-project/vllm#71999, fusionada el 2026-12-05, es necesaria para cargar `lm_head` en FP8 con MTP). La imagen `vllm/vllm-openai:qwen4` y vLLM ≤ 0.34.0 no pueden cargar este checkpoint. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Backends de cómputo: `--moe-backend marlin` (MarlinExperts para MXFP4 W4A16) y `CutlassFP8ScaledMMLinearKernel` para FP8.
- Latencia y throughput: ~79 tok/s en un stream y 203 tok/s en cuatro streams en un único DGX Spark, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Throughput (DGX Spark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (MXFP4 + FP8) | 40,7B totales / ~3B activos | 65.536 | 95,1 % | ~79 tok/s (1 stream), 203 tok/s (4) | Apache 2.0 | Hugging Face, requiere vLLM nightly |
| Qwen4-35B-A3B FP8 oficial | 35B / ~3B activos | No disponible | 96,4 % | 43 tok/s (1 stream), 151 tok/s (4) | Apache 2.0 (modelo base) | Hugging Face, vLLM estable |
| Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave | 35B / ~3B activos | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, compatible con vLLM ≤ 0.34.0 |
| Qwen4-35B-A3B en BF16 | 35B / ~3B activos | No disponible | No disponible | No disponible (113,65 GB de pesos) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es una release oficial de Qwen ni Alibaba; es una conversión experimental de un tercero, sin garantías de mantenimiento ni soporte.
- Dependencia estricta de vLLM nightly posterior a v0.34.0; las versiones estables e imágenes publicadas anteriores no cargan el checkpoint.
- Pérdida medible de calidad: GSM8K cae ~1,3 puntos frente al FP8 oficial, atribuida a los expertos MXFP4 y la atención FP8, no a la cabeza FP8.
- La cuantización no usa calibración de activaciones, routing ni Hessianos; el comportamiento en dominios alejados de la distribución de pesos puede degradarse más de lo que sugiere el SQNR.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Idiomas soportados no documentados en esta ficha; conviene validar el rendimiento en castellano antes de producción.
- El checkpoint ocupa 60 GiB y depende de kernels Blackwell (MarlinExperts, Cutlass FP8); no hay evidencia de funcionamiento en Ampere o Ada.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base de terceros conviene verificar los términos del Qwen4-35B-A3B original.
- El offload en disco de la tabla Engram (~41 GB) introduce dependencia de E/S; sin él, el modelo puede no caber con caché KV suficiente en un GB10.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-FP8Head-MxWave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante compatible con vLLM ≤ 0.34.0: https://huggingface.co/kirillbilchenko/Qwen4-35B-A3B-MXFP4-FP8Attn-MxWave
- Herramienta MxWave: https://github.com/kirillbilchenko/MxWave
- PR de vLLM para `lm_head` FP8 con MTP: https://github.com/vllm-project/vllm/pull/71999
