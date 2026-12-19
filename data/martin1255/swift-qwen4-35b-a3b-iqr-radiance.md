# Martin1255/Swift-Qwen4-35B-A3B-IQR-Radiance

## Resumen

Swift-Qwen4-35B-A3B-IQR-Radiance es un híbrido derivado de Qwen4-35B-A3B (modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos) empaquetado en contenedores nativos `.rad` para el motor Radiance sobre AMD ROCm/RDNA4. No es un checkpoint de `transformers`: el autor, Martin1255, combina cinco donantes (el tronco de razonamiento Swift de UkisAI, la cuantización IQR-V4 de StillDeadcode, el LoRA Multilingual Fix v3.1 de LPFchan, el drafter DFlash2-Agent de quant-mind y la variante Radiance de dbstraffin) en dos variantes: IQ3R-V4 (37,95 GiB) e IQ4R-V4 (40,52 GiB).

El objetivo es ejecutar un MoE multimodal de 35B con decodificación especulativa DFlash2 en GPUs AMD RDNA4 de consumo, algo que los checkpoints estándar de `transformers` no permiten. La variante IQ3R cabe en una tarjeta de 16 GB (RX 9060 XT) mediante `expert_tiered` con 32 GB de RAM y NVMe; la IQ4R está pensada para GPUs de 24-32 GB como la Radeon AI PRO R9700.

Es relevante porque demuestra un flujo de cuantización y fusión específico para ROCm/RDNA4 (gfx1200/gfx1201) con cuantización de expertos por bloques (`u3`/`u4`/`u5` trellis), 32 outliers en BF16 y un drafter especulativo cuantizado en MXFP4, con métricas publicadas sobre una suite de 465 ejecuciones vía API OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con decodificación especulativa DFlash2 |
| Parámetros totales | 35B (según nombre del modelo base) |
| Parámetros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQR-V4: IQ3R-V4 (`u3` gate/up, `u4` down, 32 outliers BF16, tronco `u5` trellis + INT8) e IQ4R-V4 (expertos `u4`, 32 outliers BF16, tronco INT8 rotado); drafter DFlash2 en MXFP4 |
| Idiomas soportados | en, ru, uk, bg, kk, el, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor nativo `.rad` (Radiance 2.9.0+); no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 35B parámetros totales y 3B activos. Sobre esa base se aplica una cadena de cinco donantes: el tronco de razonamiento Swift (ukisai/Swift-Qwen4-35B-A3B), la cuantización IQR-V4 de StillDeadcode (expertos por bloques más una "shell" de 32 outliers en BF16), el LoRA Multilingual Fix v3.1 de LPFchan aplicado sobre `output.weight`, el drafter DFlash2-Agent de quant-mind (76 de 77 tensores `dflash.*` en MXFP4 con valores exactos) y la variante Radiance de dbstraffin. Los scripts de transplantación están en el repositorio (`scripts/transplant_*.py`).

La innovación técnica principal es la decodificación especulativa DFlash2 con `spec=7` adaptativo acoplado, junto con una tabla PLE (probablemente embeddings posicionales o de capa) de 19,07 GiB que se transmite desde NVMe en modo `expert_tiered` para GPUs de 16 GB. El tronco usa cuantización trellis `u5` más INT8 en IQ3R y INT8 rotado completo en IQ4R. Se incluye un perfil de enrutamiento de expertos (`expert-profile.json`) que fija el 5 % superior de expertos "calientes" en decodificación. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento (tronco Swift).
- Capacidades multimodales de imagen a texto (`pipeline_tag: image-text-to-text`).
- Decodificación especulativa con drafter DFlash2 (hasta `spec=7`).
- Soporte multilingüe: inglés, ruso, ucraniano, búlgaro, kazajo, griego, chino y multilingüe general.
- Modo de supresión de tokens CJK (`no-cjk.generation.json`) para uso estricto sin caracteres chinos en contextos cross-lingual.
- Enrutamiento de expertos con perfil de "calientes" para reducir latencia en GPUs con VRAM limitada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el drafter se denomina "Agent", lo que sugiere orientación a agentes, pero no hay detalles explícitos.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU AMD RDNA4 de 16 GB: la variante IQ3R con `expert_tiered` permite ejecutar un MoE de 35B en una RX 9060 XT con 32 GB de RAM y NVMe, algo inviable con checkpoints estándar.
- Servicio de chat multilingüe en ruso, ucraniano, búlgaro, kazajo y griego: el LoRA Multilingual Fix v3.1 corrige el rendimiento en estos idiomas, y el modo `no-cjk` evita fugas de caracteres chinos en respuestas.
- Despliegue en estaciones de trabajo con Radeon AI PRO R9700 (32 GB): la variante IQ4R permanece 100 % residente en VRAM con ~10 GiB de margen, adecuada para cargas sostenidas sin streaming desde NVMe.
- Evaluación de pipelines de decodificación especulativa: el drafter DFlash2 en MXFP4 y los benchmarks incluidos (`run_evalplus_openai.py`, `api_suite_bench.py`) permiten medir throughput y TTFT sobre la API OpenAI-compatible de Radiance.
- Procesamiento de imagen y texto en local: el pipeline `image-text-to-text` sirve para tareas de descripción de imágenes o VQA en entornos sin acceso a la nube.
- Investigación sobre cuantización de MoE: los scripts de transplantación y las dos variantes IQ3R/IQ4R permiten comparar precisión y velocidad con el mismo tronco.
- Automatización de despliegue con el instalador beta: `setup_radiance_qwen4.py` audita el hardware, planifica el YAML y descarga de forma reanudable, útil para reproducir entornos.

## Benchmarks y rendimiento

Datos publicados por el autor sobre una suite de 465 ejecuciones vía API en una RX 9060 XT de 16 GB:

| Métrica | IQ3R-V4 | IQ4R-V4 |
|---|---|---|
| Precisión (suite de 93) | 83/93 | 83/93 |
| Precisión estricta (suite de 31) | 27/31 | 25/31 |
| Velocidad de decodificación | 198,9 tok/s | 168,9 tok/s |
| TTFT | 70 ms | 130 ms |

IQ3R es ~18 % más rápido en decodificación y tiene ~46 % menos TTFT que IQ4R, con precisión global equivalente y ligeramente superior en la métrica estricta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ3R ~18,88 GiB de pesos en tronco (más 19,07 GiB de tabla PLE transmitida desde NVMe) para 16 GB de VRAM con `expert_tiered`; IQ4R ~21,45 GiB de pesos para 24-32 GB de VRAM.
- GPU recomendadas: AMD RDNA4 (gfx1200/gfx1201). Probado en RX 9060 XT (16 GB). La Radeon AI PRO R9700 (32 GB) está soportada por configuración pero no se ha benchmarkeado en esa tarjeta.
- No cabe en GPUs consumer NVIDIA: el formato `.rad` y el motor Radiance son exclusivos de ROCm/RDNA4.
- Opciones de despliegue: motor Radiance 2.9.0+ (binario compilado desde StillDeadcode/radiance) con parches upstream #1125, #1134, #1189, #1193, #1220, #1224, #1226. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 198,9 tok/s (IQ3R) y 168,9 tok/s (IQ4R) en RX 9060 XT; TTFT de 70 ms y 130 ms respectivamente.
- Requisitos adicionales: Linux + ROCm, ~42 GiB de disco libre, 32 GB de RAM del sistema para el modo tiered de 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQR-Radiance (IQ3R/IQ4R) | 35B totales / 3B activos | no disponible | `.rad` (Radiance) | Apache 2.0 | AMD RDNA4, ROCm |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | safetensors | Apache 2.0 | Multiplataforma |
| StillDeadcode/qwen4-35b-a3b-iqr-v4 | 35B / 3B activos | no disponible | `.rad` (IQR-V4) | no disponible | AMD RDNA4 |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B activos | no disponible | safetensors | no disponible | Multiplataforma |

La diferencia clave frente a los donantes es la fusión de cinco componentes (Swift + IQR-V4 + LPFchan v3.1 + DFlash2-Agent + Radiance) y la inclusión del drafter especulativo MXFP4, que no está presente en los modelos base individuales.

## Limitaciones y advertencias

- No es un checkpoint de `transformers`: requiere el motor Radiance 2.9.0+ y parches upstream concretos. No funciona con vLLM, llama.cpp, Ollama ni TGI.
- Exclusivo para AMD ROCm/RDNA4 (gfx1200/gfx1201). No hay soporte para NVIDIA ni Apple Silicon.
- La variante IQ3R depende de streaming desde NVMe (19,07 GiB de PLE), lo que añade latencia y requiere disco rápido y 32 GB de RAM.
- La variante IQ4R en Radeon AI PRO R9700 (32 GB) no está benchmarkeada; la residencia 100 % en VRAM es una expectativa del autor, no un dato medido.
- El modelo es un híbrido de cinco donantes con scripts de transplantación; la reproducibilidad exacta depende de los parches de Radiance y de las versiones de los donantes.
- Riesgo de alucinación y sesgos: no hay evaluación publicada más allá de la suite de 465 ejecuciones del autor.
- El LoRA Multilingual Fix v3.1 se aplica sobre `output.weight`; su efecto sobre idiomas fuera de la lista (en, ru, uk, bg, kk, el, zh) no está documentado.
- El modo `no-cjk` requiere un parche adicional (`sampler-suppress-mask-cache.patch`) para evitar sobrecoste de CPU en el sampler (0,558 → 0,004 ms/step).
- Licencia Apache 2.0: uso comercial permitido, pero los donantes individuales pueden tener condiciones propias no detalladas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Martin1255/Swift-Qwen4-35B-A3B-IQR-Radiance
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Issue #1125 de Radiance: https://codeberg.org/StillDeadcode/radiance/issues/1125
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donante Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Donante IQR-V4: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Donante Radiance: https://huggingface.co/dbstraffin/Swift-Qwen4-35B-A3B-Radiance
- Donante DFlash2 IQ8R: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ8R-V4-DFlash2
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Donante DFlash2-Agent: https://huggingface.co/quant-mind/Swift-Qwen4-35B-A3B-Dflash2-Agent
- Donante RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
