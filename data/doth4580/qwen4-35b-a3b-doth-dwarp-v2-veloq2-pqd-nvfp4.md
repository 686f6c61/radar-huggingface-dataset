# doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2-PQD-NVFP4

## Resumen

`doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2-PQD-NVFP4` no es un modelo base, sino un borrador (*draft model*) cuantizado para decodificación especulativa construido sobre `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario independiente doth4580 y se publica bajo licencia Apache 2.0. Su funcion es acelerar la inferencia de los paquetes cuantizados `VeloQ2` del modelo Qwen4-35B-A3B en GPU NVIDIA Blackwell (sm_121a, DGX Spark GB10 y RTX Blackwell) mediante el runtime `velo_inference`.

El borrador emplea la arquitectura `Qwen4DWarpV1ForCausalLM` (variante DWarp-v2) con 5 capas causales GQA, ventana deslizante de 2048 tokens, hidden de 2048, 16 cabezas de consulta y 2 de clave/valor, y toma lecturas ocultas de 5 capas del modelo objetivo (19, 23, 27, 31 y 35) concatenadas de 10240 a 2048 dimensiones. Se distribuye en 448 MiB (0,47 GB), con 46 proyecciones lineales en NVFP4 y 62 tensores preservados en BF16 exacto, y ofrece decodificación especulativa matemáticamente sin pérdida (muestreo de rechazo Leviathan / Pivot-Tree exacto para T > 0 y greedy bit a bit idéntico para T = 0).

Su relevancia práctica es directa: según las mediciones del autor en GB10 con `VeloQ2-4.00bpw`, mejora el rendimiento de 82,9 a 88,6 tokens/s (+6,9 %) con 2,81 tokens por ronda y un 44,9 % de aceptación, y multiplica por 2,1 la tasa de rescate Branch-B frente al borrador estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4DWarpV1ForCausalLM` (DWarp-v2), transformer causal con 5 capas GQA, sliding window 2048, hidden 2048, 16 Q / 2 KV heads (hd=128), RoPE NeoX theta=1e7, SwiGLU inter=6144, max_block_size=16, selector_top_k=64, delta_rank=256 |
| Parametros totales | 159.534.385 (metadatos del Hub); el borrador en si ocupa 448 MiB en disco |
| Parametros activos | No disponible (el borrador no es MoE; el modelo objetivo Qwen4-35B-A3B si lo es) |
| Longitud de contexto | No disponible de forma explicita; ventana deslizante de 2048 tokens por capa y max_block_size de 16 en el borrador |
| Tipos de cuantizacion | NVFP4 para 46 proyecciones lineales (`nvfp4.safetensors`, 143,5 MiB) + BF16 exacto para 62 tensores (`model.safetensors`, 304,3 MiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: `model.safetensors` y `nvfp4.safetensors`); libreria `custom` |

## Arquitectura y entrenamiento

El borrador es un modelo auxiliar de 5 capas causales con atencion GQA y ventana deslizante de 2048 tokens. Se alimenta de lecturas ocultas mixtas HC-4 de cinco capas del objetivo (19, 23, 27, 31 y 35), concatenadas de 10240 a 2048 dimensiones, y reutiliza los `embed_tokens` y `lm_head` del modelo objetivo con vocabulario de 248.320 tokens. Incorpora cabezas y modulos auxiliares especificos: `conf_head`, `sampler_cond`, `edit_gate`/`edit_proj`, `commit_embed`, `delta_proj` y tensores de selector, todos mantenidos en BF16, ademas de un token de mascara `<|MASK|>` con id 248077.

El entrenamiento se realizo en dos fases. La primera (P2, Direct-Leviathan) parte de `Qwen4-35B-A3B-DotH-DWarp-v2` y se ajusta durante 1.800 pasos sobre 1,05 millones de tokens de calibracion VeloQ2 en vivo, con perdida Direct-Leviathan `tau` de vocabulario completo (logsumexp de 248.320 clases), un ancla de profesor de 0,20 y supervision calibrada de `conf_head` (`val_tau_b8`: 3,544 -> 3,652). La segunda fase aplica la receta OPQSpec `PQD-NVFP4` (arXiv:2612.16478): refina las 46 proyecciones NVFP4 durante 4 epocas con `teacher_weight = 0.65` bajo el mismo objetivo Leviathan de vocabulario completo, elevando `tau@B8` en validacion de 3,0933 a 3,1586 (+0,0653), por encima del origen BF16 (3,1317), y calibrando `conf_head` hasta 0,003 de ECE (`a0_real = 0,703` frente a `p0_pred = 0,706` en vivo). La compuerta de verificacion sin perdida obtiene 6/6 PASS (`DISTRIBUTION_OK`) en `--bench-df2-sample-realq`.

## Capacidades

- Decodificacion especulativa sin perdida matematica: muestreo de rechazo Leviathan / Pivot-Tree de dos etapas sin reemplazo para T > 0 y greedy bit a bit identico para T = 0.
- Aceleracion de inferencia de los paquetes cuantizados `VeloQ2` de `Qwen4-35B-A3B` en GPU NVIDIA Blackwell (sm_121a / DGX Spark GB10 y RTX Blackwell).
- Integracion directa con `velo_inference v0.9.0+` mediante `--draft-dir`, sin flags adicionales ni paso de conversion.
- Funciones DWarp-v2 activadas automaticamente: `edit=Auto`, `adapt=on`, `tree=on`, `pass2=on`, `dual_block=on` y `Screen2Bit` paralelo por vocabulario con TP >= 2.
- Modelo borrador especifico para text-generation; no es un modelo generativo autonomo de proposito general.
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Servicio de generacion de texto de baja latencia en DGX Spark GB10: desplegar el borrador junto a `Qwen4-35B-A3B-VeloQ2-4.00bpw` con `--draft-dir` para elevar el rendimiento de 82,9 a 88,6 tokens/s (+6,9 %) en T = 1,0 con top_p 0,95 y top_k 20.
- Inferencia interactiva en estaciones RTX Blackwell: usar el borrador para reducir la latencia percibida en chat multi-turno, con decodificacion greedy bit a bit identica a la del objetivo en T = 0.
- Generacion de codigo asistida: el autor reporta 82,3 tokens/s en la categoria `code` con el borrador emparejado, adecuado para autocompletado en IDE con presupuesto de latencia estricto.
- Razonamiento matematico de cadena larga: 122,4 tokens/s medidos en la categoria `math` (frente a 111,5 del borrador estandar), util para pipelines de resolucion de problemas con generacion extensa.
- Flujos de agentes multi-paso: 81,7 tokens/s en la categoria `agent` con 39/121 rescates Branch-B (32,2 %), lo que reduce el coste por paso en bucles de planificacion y llamada a herramientas.
- Generacion de prosa y contenido largo: 79,5 tokens/s medidos en `prose`, apropiado para resumenes y redaccion con 768 tokens de salida por peticion.
- Evaluacion comparativa de tecnicas de cuantizacion: usar el par de paquetes `PQD-NVFP4` y `4/6-MSE` para medir el efecto de la cuantizacion del borrador sobre la tasa de aceptacion (44,9 % frente a 40,5 %).

## Benchmarks y rendimiento

Mediciones en vivo del autor sobre `VeloQ2-4.00bpw` con TP=1, `--dense-dtype auto`, T = 1,0, top_p = 0,95, top_k = 20, 20 prompts x 768 tokens = 15.360 tokens, en NVIDIA GB10 con `velo_inference v0.9.0`:

| Borrador (448 MiB) | tok/s agg | Delta vs stock | tok/r | Aceptacion | a0_real / p0_pred | Rescate Branch-B (b/p2) | code | math | prose | agent |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock DWarp-v2-NVFP4 (4/6-MSE) | 82,9 | baseline | 2,62 | 40,5 % | 0,667 / 0,700 | 17/111 (15,3 %) | 83,3 | 111,5 | 70,6 | 76,2 |
| DWarp-v2-PQD-NVFP4 (Gold-teacher) | 83,7 | +1,0 % | 2,67 | 41,1 % | 0,682 / 0,714 | 20/105 (19,0 %) | 85,9 | 117,4 | 71,8 | 72,9 |
| DWarp-v2-VeloQ2-PQD-NVFP4 (P2 + PQD) | 88,6 | +6,9 % | 2,81 | 44,9 % | 0,703 / 0,706 | 39/121 (32,2 %) | 82,3 | 122,4 | 79,5 | 81,7 |

Datos adicionales de la receta: `tau@B8` en validacion 3,1586 tras PQD (frente a 3,0933 antes y 3,1317 del origen BF16); `val_tau_b8` tras la fase 1: 3,652 (desde 3,544); ECE de `conf_head` de 0,003. El autor menciona un emparejamiento alternativo para `4.50bpw-bf16ple` y BF16 stock con el hermano `DWarp-v2-PQD-NVFP4` (+2,2 % en T = 1,0 y +1,4 % en T = 0,0). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: 448 MiB en disco; la huella en VRAM depende del runtime y de si comparte `embed_tokens` y `lm_head` con el objetivo.
- GPU objetivo: NVIDIA Blackwell sm_121a, DGX Spark GB10 y RTX Blackwell; el runtime `velo_inference` v0.9.0+ es requisito.
- No es un modelo autonomo: debe ejecutarse junto al objetivo cuantizado (`Qwen4-35B-A3B-VeloQ2-4.00bpw` recomendado) y su presupuesto de memoria.
- Despliegue: `velo_inference` con `--draft-dir`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 88,6 tokens/s agregados en GB10 con TP=1, 2,81 tokens por ronda y 44,9 % de aceptacion; no hay datos de latencia por peticion.
- Con TP >= 2 se activa `Screen2Bit` paralelo por vocabulario; no se proporcionan cifras de escalado.

## Comparativa con modelos similares

| Borrador | Tamano en disco | Cuantizacion | tok/s (GB10) | Delta vs stock | Aceptacion | Licencia |
|---|---|---:|---:|---:|---:|---|
| DWarp-v2-NVFP4 (stock, 4/6-MSE) | 448 MiB | NVFP4 | 82,9 | baseline | 40,5 % | Apache 2.0 |
| DWarp-v2-PQD-NVFP4 (Gold-teacher) | 448 MiB | NVFP4 + PQD | 83,7 | +1,0 % | 41,1 % | Apache 2.0 |
| DWarp-v2-VeloQ2-PQD-NVFP4 (este) | 448 MiB | NVFP4 + P2 + PQD | 88,6 | +6,9 % | 44,9 % | Apache 2.0 |

El origen sin cuantizar `Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2` (BF16) sirve como referencia de calidad con `tau@B8` de 3,1317, inferior al 3,1586 de este paquete. No se dispone de comparativas con borradores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de plataforma: solo funciona en NVIDIA Blackwell (sm_121a) con `velo_inference v0.9.0+`; no hay soporte documentado para CUDA anterior, ROCm ni CPU.
- No es un modelo autonomo: requiere el objetivo `Qwen4-35B-A3B` cuantizado en `VeloQ2` y comparte su vocabulario y cabezas de embedding.
- El rendimiento depende del emparejamiento: el autor solo recomienda este borrador para `4.00bpw` y paquetes compactos por debajo de 4 bpw; con `4.50bpw-bf16ple` o BF16 stock hay que usar el hermano `DWarp-v2-PQD-NVFP4`.
- La calibracion de `conf_head` es sensible: el propio autor advierte que sustituirla por la `conf_head` Gold-BF16 estandar degrada el rendimiento.
- No hay datos de idiomas soportados ni de sesgos; las capacidades multilingues dependen integramente del modelo objetivo.
- La garantia de "sin perdida" se refiere a la distribucion de muestreo respecto al objetivo cuantizado, no a la calidad del objetivo frente al modelo original en BF16.
- Licencia Apache 2.0 permite uso comercial, pero el runtime `velo_inference` y las condiciones del modelo base deben verificarse por separado.
- Uso muy reducido en el Hub (75 descargas, 0 likes) y publicacion reciente (diciembre de 2026): validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2-PQD-NVFP4
- Origen BF16 del borrador: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-VeloQ2
- Borrador previo DWarp-v2: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Objetivo recomendado: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.00bpw
- Objetivo alternativo (4.50bpw-bf16ple): https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple
- Borrador hermano para BF16 stock: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-PQD-NVFP4
- Paper OPQSpec: arXiv:2612.16478
