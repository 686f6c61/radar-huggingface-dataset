# GaelicThunder/DeepSeek-V4.1-Flash-1017-Kalibrated-Loop

## Resumen

Kalibrated Loop es un adaptador de bucle (loop adapter) de 35,4 millones de parámetros en FP32, publicado por GaelicThunder sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`. Su función es habilitar un esquema de profundidad recurrente (`TF_DS_DEPTH=2`) que ejecuta dos veces el núcleo de capas L24–35 del transformer MoE subyacente, seguido de la coda L36–39, con el objetivo de mejorar la calidad de generación sin reentrenar los pesos del modelo base.

El repositorio no contiene pesos completos del modelo (0,4 GB en total), sino el adaptador, binarios nativos precompilados para `aarch64`/`sm_121` (NVIDIA DGX Spark con GB10 y 128 GB de memoria unificada), parches de código fuente en Zig/CUDA y cubins EXL3 recompilados. Está pensado para despliegues concretos sobre 2× DGX Spark con cuantización EXL3 de 2,9 bits por peso y decodificación especulativa DSpark MTP.

Es relevante porque documenta con mediciones reproducibles (paridad de kernels 34/34, reducciones de NLL del 7–12 % en código, italiano, prosa inglesa y tool calls) una técnica poco habitual en modelos abiertos: el bucle de profundidad recurrente aplicado a un MoE de gran tamaño, con persistencia bit-exacta de la caché KV en NVMe. La licencia es Apache-2.0, pero el despliegue está fuertemente acoplado a hardware y toolchain específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con profundidad recurrente (loop adapter sobre DeepSeek-V4.1-Flash-1017); núcleo L24–35 ejecutado dos veces + coda L36–39 |
| Parametros totales | No disponible para el modelo base; el adaptador tiene 35,4 M parámetros (FP32, 136 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible explícitamente; los benchmarks usan un tope de 32k tokens y 16k en GPQA |
| Tipos de cuantizacion | EXL3 2,9 bpw (pesos base); adaptador en FP32 |
| Idiomas soportados | No disponibles (evaluado en inglés, italiano y código) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador en FP32 (mirror de `R5-A@300`, con `SHA256SUMS`); cubins EXL3 `v19`/`v7` para `sm_121`; binarios nativos `aarch64` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek (etiqueta `deepseek_v4`) con decodificación especulativa MTP (DSpark, `d=5`). El adaptador `R5-A@300` (nombre interno `sushi-dsv41-loop-v1`) fue entrenado por Jason Titus durante 300 pasos de SFT sobre datos de inglés y código, y se aplica como LoRA sobre el bucle de profundidad. La innovación principal es la ejecución recurrente de las capas L24–35: con `TF_DS_DEPTH=2`, esas doce capas MoE se procesan dos veces antes de la coda L36–39, donde residen los tres taps objetivo de DSpark (`[37, 38, 39]`), de modo que la aceptación especulativa no se degrada (57,4 % frente a 56,5 % en stock).

La implementación es nativa en Zig + CUDA (`sm_121`, CUDA 13.3/13.4, Zig 0.17.x) mediante TensorFold TP2, con parches de código fuente publicados (`next6-to-next7-loop` y `next7-loop-to-next9-loop`). Incluye volcado de caché KV a NVMe bit-exacto: 12 planos `.pass_ring` añadidos a `spill_state.zig` y una etiqueta `LoopTag {mode, round, core, digest}` en `fingerprint.zig`, con restauración de 8.192 tokens y 12 planos en 2,03 s (7,29 MB por rank, 0 errores CRC). No hay información sobre RLHF, DPO ni composición detallada del dataset de entrenamiento del adaptador.

## Capacidades

- Generación de texto en inglés, italiano y código, con reducciones de NLL del 7,43 % (código), 8,12 % (italiano), 8,35 % (prosa inglesa) y 11,90 % (tool calls Hermes) frente al modelo sin bucle.
- Razonamiento con trazas de pensamiento más cortas: −16,4 % de tokens de pensamiento en LiveCodeBench `r13` (21.295 frente a 25.468) y 4× menos truncamientos por tope de 32k.
- Soporte de tool calling y function calling (evaluado con el formato Hermes).
- Decodificación especulativa MTP (DSpark, `d=5`) con aceptación del 57,4 % y 2,37 tokens por ronda.
- Despliegue nativo en Zig + CUDA con TensorFold TP2 sobre dos DGX Spark, incluyendo persistencia bit-exacta de la caché KV en NVMe entre reinicios.
- Capacidades de visión, audio y agentes multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en producción sobre infraestructura DGX Spark: el bucle mejora la NLL de código un 7,43 % y reduce un 16,4 % los tokens de pensamiento, lo que compensa parcialmente el −26,1 % de velocidad de decodificación y da +16,7 % de tiempo de pared en LiveCodeBench `r13`.
- Generación de tool calls en pipelines de agentes: la NLL en tool calls Hermes cae un 11,90 %, con tool calling nativo y decodificación especulativa que mantiene 2,37 tokens por ronda.
- Servicio multilingüe inglés/italiano: el adaptador reduce la NLL un 8,35 % en prosa inglesa y un 8,12 % en italiano, útil para asistentes de redacción o traducción asistida en esos idiomas.
- Evaluación de razonamiento científico con presupuesto de contexto: GPQA-Diamond se mantiene en 20/25 (80,0 %) con tope de 16k, adecuado para comparar configuraciones de bucle frente a stock en condiciones controladas.
- Despliegue con memoria unificada y offload a NVMe: la restauración bit-exacta de 8.192 tokens y 12 planos en 2,03 s permite reanudar sesiones largas tras reinicio sin recomputar el prefill.
- Investigación en profundidad recurrente: los parches de código fuente y el oráculo en Python permiten reproducir y extender el esquema `TF_DS_DEPTH=2` sobre otros checkpoints del modelo base.
- Inferencia de baja latencia en hardware ARM: los binarios nativos `aarch64`/`sm_121` alcanzan 60,4 tok/s en decodificación Zig (60–75 tok/s de pico), un 39 % más que MTP en Python y 2,4× frente a serial en Python.

## Benchmarks y rendimiento

| Metrica | Stock (`DEPTH=1`) | Kalibrated Loop (`DEPTH=2`) | Delta |
|---|---:|---:|---:|
| Paridad de kernels (`tf-dsv41-loop-check`) | — | 34/34 PASS (0–1 ulp) | `--fmad=false` determinista |
| Gate 0 (`LOOP_ZERO=1` vs `DEPTH=1`) | baseline | 100 % bit-exacto | ΔNLL = 0,00e+00 |
| NLL código (1.606 tok) | 0,5344 | 0,4948 | −7,43 % |
| NLL italiano (1.524 tok) | 0,9005 | 0,8274 | −8,12 % |
| NLL prosa inglesa | 1,7204 | 1,5767 | −8,35 % |
| NLL tool calls Hermes (576 tok) | 0,5402 | 0,4759 | −11,90 % |
| LiveCodeBench v6 `r13` (estricto / laxo) | 9/13 / 9/13 | 9/13 / 10/13 | +1 laxo |
| LiveCodeBench `r13` truncamientos a 32k | 4 | 1 | 4× menos |
| LiveCodeBench `r13` tokens de pensamiento | 25.468 | 21.295 | −16,4 % |
| Aceptación DSpark | 56,5 % (2,35 tok/r) | 57,4 % (2,37 tok/r) | +0,9 pp |
| Velocidad de decodificación | 63,9 tok/s | 47,2 tok/s | −26,1 % (+16,7 % tiempo de pared) |
| Decodificación nativa Zig | — | 60,4 tok/s (60–75 pico) | +39 % vs MTP Python |
| GPQA-Diamond (25 pares, tope 16k) | 20/25 (80,0 %) | 20/25 (80,0 %) | 0 |
| Restauración de caché KV en NVMe | — | 8.192 tok + 12 planos en 2,03 s | bit-exacto |

## Requisitos de hardware

- VRAM/memoria: el modelo base completo no se distribuye en este repositorio; el despliegue de referencia usa 2× NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) con cuantización EXL3 2,9 bpw y cachés de rank de 106 GB. El bucle añade +228 MiB por rank de arena GPU y +310 MiB de RAM activa en el rank 0.
- GPU recomendadas: exclusivamente `sm_121` (DGX Spark, GB10) con CUDA 13.3 o 13.4; los binarios son `aarch64` y no hay compilación publicada para x86 o para GPUs de datacenter.
- GPU de consumo: no disponible; no hay soporte documentado para RTX 4090 u otras arquitecturas.
- Despliegue: TensorFold TP2 nativo en Zig + CUDA con los binarios `tensorfold-native`, `tf-dsv41-lanes` y `tf-dsv41-loop-check`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en 45 s con 4×400k lanes; decodificación nativa Zig de 60,4 tok/s (60–75 tok/s de pico); decodificación con bucle de 47,2 tok/s frente a 63,9 tok/s en stock; prefill mejorado un 14,6 % con los cubins EXL3 recompilados en CUDA 13.4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (stock, `DEPTH=1`) | No disponible | No disponible | NLL código 0,5344; LiveCodeBench 9/13; 63,9 tok/s | No disponible | Base del adaptador |
| Kalibrated Loop (`DEPTH=2`, `R5-A@300`) | 35,4 M (adaptador) | No disponible | NLL código 0,4948; LiveCodeBench 10/13 laxo; 47,2 tok/s | Apache-2.0 | Hugging Face, 0 descargas |
| `jasontitus/dsv41-loop-eval` (`R5-A@300` original) | 35,4 M | No disponible | Mismo adaptador, evaluado en MLX | No disponible | GitHub |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado con 300 pasos de SFT sobre inglés y código; GPQA-Diamond no mejora (20/25 en ambas configuraciones) y el autor atribuye los fallos a truncamientos por tope de contexto, no a la calidad del bucle.
- La velocidad de decodificación cae un 26,1 % por las 12 capas MoE activas adicionales; solo se compensa parcialmente con trazas de pensamiento más cortas.
- El despliegue está acoplado a hardware muy específico: 2× DGX Spark (GB10, `sm_121`), CUDA 13.3/13.4, Zig 0.17.x y TensorFold TP2; no hay rutas de despliegue estándar documentadas.
- El repositorio no contiene los pesos completos del modelo base; requiere descargar `deepseek-ai/DeepSeek-V4.1-Flash-1017` por separado y aplicar los parches de código fuente.
- El adaptador es un mirror de pesos de terceros (Jason Titus); la reproducibilidad depende de los `SHA256SUMS` incluidos.
- Licencia Apache-2.0 en el repositorio, pero la licencia y condiciones de uso del modelo base no están disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no disponibles; no se han publicado evaluaciones de seguridad ni de sesgo.
- El repositorio tiene 0 descargas y 3 likes, con creación y actualización en diciembre de 2026; se trata de un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GaelicThunder/DeepSeek-V4.1-Flash-1017-Kalibrated-Loop
- Repositorio de parches, oráculo Python y harness de evaluación: https://github.com/GaelicThunder/Kalibrated-Loop-DeepSeek-V4.1-2x-DGX-Spark
- Adaptador original de Jason Titus: https://github.com/jasontitus/dsv41-loop-eval
- Entrenador MLX STQ: https://github.com/jasontitus/mlx-stq-trainer
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
