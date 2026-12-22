# doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-PQD-NVFP4

## Resumen

`doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-PQD-NVFP4` es un modelo borrador (*draft model*) para decodificación especulativa, desarrollado por el usuario doth4580. No es un modelo generativo completo, sino un borrador compacto de 5 capas que acelera la inferencia de `Qwen/Qwen4-35B-A3B` mediante muestreo de rechazo tipo Leviathan y árbol de pivotes (*Pivot-Tree*) sin reemplazo, con verificación de pérdida nula a nivel matemático tanto en modo estocástico (`T > 0`) como en modo voraz (`T = 0`).

La versión publicada aplica destilación posterior a la cuantización (`PQD-NVFP4`, descrita en `arXiv:2612.16478`) sobre las 46 capas lineales cuantizadas a NVFP4, optimizando la tasa de aceptación esperada directamente contra el profesor BF16 con normalización exacta de `logsumexp` sobre el vocabulario completo de 248.320 tokens. El resultado ocupa 448 MiB en disco y está pensado para ejecutarse en hardware NVIDIA Blackwell (`sm_121a`, DGX Spark GB10 y RTX Blackwell) a través de `veloGB10` (`velo_inference`).

Su relevancia radica en que mejora la tasa de aceptación y el rescate Branch-B frente al cuantizado estático `4/6-MSE` manteniendo el mismo tamaño de 448 MiB y sin cambios en los flags de despliegue (`--draft-dir`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4DWarpV1ForCausalLM` (DWarp-v2): 5 capas causales GQA con `sliding_window = 2048`, hidden 2048, 16 cabezas Q / 2 cabezas KV (`hd = 128`), RoPE NeoX `theta = 1e7`, SwiGLU `inter = 6144` |
| Parametros totales | 159.534.385 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana deslizante por capa de 2048 tokens) |
| Tipos de cuantizacion | NVFP4 en 46 proyecciones lineales (`nvfp4.safetensors`, 143,5 MiB) + 62 tensores preservados en BF16 exacto (`model.safetensors`, 304,3 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: `nvfp4.safetensors` y `model.safetensors`); tamaño total en disco 448 MiB |

## Arquitectura y entrenamiento

El borrador es un transformer causal de 5 capas GQA con ventana deslizante de 2048 tokens, 16 cabezas de consulta y 2 de clave/valor (`hd = 128`), RoPE NeoX con `theta = 1e7` y FFN SwiGLU con dimensión intermedia 6144. Incluye componentes específicos de DWarp-v2: `max_block_size = 16`, `selector_top_k = 64`, `delta_rank = 256`, cabecera de confianza `conf_head`, `sampler_cond`, `edit_gate`/`edit_proj`, `commit_embed` y token máscara `248077` (`<|MASK|>`). Toma lecturas ocultas de 5 capas del modelo objetivo `[19, 23, 27, 31, 35]` con lectura mixta `HC-4`, concatenadas de 10240 a 2048, y reutiliza `embed_tokens` y `lm_head` del objetivo (`vocab = 248.320`).

El entrenamiento de esta variante consiste en una destilación posterior a la cuantización (`PQD-NVFP4`) con 4 épocas y `teacher_weight = 0.65` sobre el profesor BF16 `doth4580/Qwen4-35B-A3B-DotH-DWarp-v2`. Se optimizan las 46 proyecciones NVFP4 usando normalización exacta de `logsumexp` sobre el vocabulario completo y una función objetivo diferenciable de tokens aceptados esperados (`tau`) bajo el régimen `T = 1.0, top_p = 0.95, top_k = 20` anclada al profesor congelado. En validación `opqspec`, `tau@B8` sube de 3,0703 (pre-PQD `4/6-MSE`) a 3,1272 (+0,0569), superando incluso al borrador BF16 sin cuantizar (3,0778), con `top1_match` de 40,63 % a 41,63 % y `a0` de 0,7031 a 0,7100.

## Capacidades

- Decodificación especulativa con verificación de pérdida nula: muestreo de rechazo exacto Leviathan / Pivot-Tree sin reemplazo para `T > 0` y modo voraz bit a bit idéntico para `T = 0`.
- Funciona como borrador de `Qwen/Qwen4-35B-A3B`, reutilizando `embed_tokens` y `lm_head` del modelo objetivo.
- Soporte de árbol de especulación (`tree=on`), segunda pasada (`pass2=on`), bloque dual (`dual_block=on`), edición automática (`edit=Auto`) y adaptación (`adapt=on`).
- `Screen2Bit` con paralelismo de vocabulario para `TP >= 2`.
- No es un modelo de propósito general: no genera texto de forma autónoma ni ofrece tool calling, agentes, visión o audio.
- Idiomas soportados: no disponible (heredados del modelo objetivo, no documentados en la ficha).

## Casos de uso

- Aceleración de inferencia de `Qwen/Qwen4-35B-A3B` en DGX Spark GB10 o RTX Blackwell: se carga con `--draft-dir` en `velo_inference` sin flags adicionales ni paso de conversión, reduciendo la latencia por token gracias a la aceptación especulativa.
- Servicio de código en producción: en el régimen `T = 1.0, top_p = 0.95, top_k = 20` el borrador alcanza 78,3 tok/s en la categoría `code` frente a 76,1 tok/s del cuantizado estático, adecuado para asistentes de autocompletado con baja latencia.
- Razonamiento matemático de alto rendimiento: 118,4 tok/s en `math` (frente a 119,2 del stock), útil en pipelines de resolución de problemas con generación larga.
- Redacción y prosa técnica: 70,0 tok/s en `prose` frente a 68,4 del stock, para resúmenes y generación de documentación.
- Flujos agénticos multi-paso: 76,1 tok/s en `agent` frente a 73,6 del stock, con rescate Branch-B del 27,6 % que reduce el coste de rechazos en cadenas de tool calling.
- Despliegue dual-box con `TP=2` y RoCEv2: el modo `Screen2Bit` con vocabulario paralelo permite escalar el borrador junto al objetivo en configuraciones de dos nodos.
- Sustitución directa (*drop-in*) del borrador `DWarp-v2-NVFP4` en instalaciones existentes: mismo tamaño de 448 MiB y misma interfaz, con +2,2 % de rendimiento agregado a `T = 1.0` y +1,4 % a `T = 0.0`.

## Benchmarks y rendimiento

Mediciones en GB10 con `velo_inference v0.9.0`, objetivo `VeloQ2-4.50bpw-bf16ple` (`--dense-dtype auto`), 20 prompts × 768 tokens = 15.360 tokens.

| Régimen y borrador | agg tok/s | Δ vs stock | tok/r | acc % | a0_real / p0_pred | Branch-B rescue (b/p2) | code | math | prose | agent |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `T=1.0, top_p=0.95, top_k=20` · stock `DWarp-v2-NVFP4` | 80,4 | baseline | 2,70 | 43,5 % | 0,682 / 0,704 | 8/55 (14,5 %) | 76,1 | 119,2 | 68,4 | 73,6 |
| `T=1.0, top_p=0.95, top_k=20` · `DWarp-v2-PQD-NVFP4` | 82,2 | +2,2 % | 2,79 | 44,5 % | 0,696 / 0,726 | 16/58 (27,6 %) | 78,3 | 118,4 | 70,0 | 76,1 |
| `T=0.0` voraz (9.216 tokens idénticos) · stock `DWarp-v2-NVFP4` | 83,3 | baseline | 2,63 | 56,7 % | 0,681 / 0,713 | — | — | — | — | — |
| `T=0.0` voraz (9.216 tokens idénticos) · `DWarp-v2-PQD-NVFP4` | 84,5 | +1,4 % | 2,64 | 56,8 % | 0,682 / 0,725 | — | — | — | — | — |

Validación `opqspec` (held-out): `tau@B8` de 3,0703 (pre-PQD) a 3,1272 (+0,0569), frente a 3,0778 del borrador BF16 sin cuantizar; `top1_match` de 40,63 % a 41,63 %; `a0` de 0,7031 a 0,7100. Gate de verificación sin pérdida: 6/6 PASS (`DISTRIBUTION_OK`) en `--bench-df2-sample-realq`.

## Requisitos de hardware

- VRAM estimada: 448 MiB de pesos en disco; el consumo en memoria en tiempo de ejecución no está documentado en la ficha.
- GPU soportadas: NVIDIA Blackwell `sm_121a`, DGX Spark GB10 y RTX Blackwell. No se documenta soporte para arquitecturas anteriores.
- No cabe en GPU consumer no Blackwell (Ampere/Ada) según los requisitos de `nvfp4` y `veloGB10`; no se indican modelos concretos de RTX Blackwell compatibles.
- Despliegue: `velo_inference` (`veloGB10`) con `--draft-dir`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 82,2 tok/s agregados a `T = 1.0` en `TP=1` y 84,5 tok/s a `T = 0.0`; 2,79 tokens por ronda con 44,5 % de aceptación a `T = 1.0`. La sección de `TP=2` con RoCEv2 y `Screen2Bit` aparece en la ficha pero sin cifras completas en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `DWarp-v2-PQD-NVFP4` (este) | Borrador NVFP4 (5 capas) | 448 MiB | ventana 2048 por capa | 82,2 tok/s (`T=1.0`), 84,5 tok/s (`T=0.0`), 44,5 % acc | Apache 2.0 |
| `DWarp-v2-NVFP4` (stock `4/6-MSE`) | Borrador NVFP4 (5 capas) | 448 MiB | ventana 2048 por capa | 80,4 tok/s (`T=1.0`), 83,3 tok/s (`T=0.0`), 43,5 % acc | Apache 2.0 |
| `Qwen4-35B-A3B-DotH-DWarp-v2` (BF16) | Borrador BF16 (5 capas) | no disponible | ventana 2048 por capa | `tau@B8` 3,0778 | Apache 2.0 |
| `DWarp-v2-VeloQ2-PQD-NVFP4` | Borrador NVFP4 emparejado a `4.00bpw` | no disponible | ventana 2048 por capa | +6,9 % `T=1.0` sobre `4.00bpw` | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo de propósito general: solo sirve como borrador especulativo emparejado con `Qwen/Qwen4-35B-A3B`; su salida no debe usarse directamente como respuesta.
- Dependencia de hardware: requiere NVIDIA Blackwell (`sm_121a`) y el runtime `veloGB10`; no hay soporte documentado para otras GPU ni para runtimes estándar.
- El rendimiento depende del modelo objetivo: las cifras de +2,2 % y +1,4 % corresponden a `VeloQ2-4.50bpw-bf16ple`; para el objetivo `4.00bpw` el autor recomienda el hermano `VeloQ2-PQD-NVFP4`.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del modelo objetivo.
- Sesgos y riesgo de alucinación no documentados en la ficha; al ser un borrador verificado por muestreo de rechazo, la distribución de salida coincide con la del objetivo, por lo que hereda sus sesgos.
- El repositorio tiene 72 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 21 de diciembre de 2026) con ecosistema de validación limitado.
- La referencia `arXiv:2612.16478` y el soporte `sm_121a`/GB10 no se han verificado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-PQD-NVFP4
- Modelo base (borrador BF16): https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador stock NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Objetivo recomendado: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple
- Borrador hermano para `4.00bpw`: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2-PQD-NVFP4
- Objetivo compacto `4.00bpw`: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.00bpw
- Paper de referencia: `arXiv:2612.16478` (no se proporciona URL directa)
