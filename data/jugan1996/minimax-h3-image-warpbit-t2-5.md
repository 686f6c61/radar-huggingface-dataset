# Jugan1996/MiniMax-H3-Image-WarpBit-T2.5

## Resumen

MiniMax-H3-Image-WarpBit-T2.5 es una versión cuantizada del modelo de difusión de imágenes MiniMax-H3-Image (33,1B parámetros, arquitectura DiT con muestreo PDD de 6 pasos) publicado por el usuario Jugan1996 usando la herramienta WarpBit v0.6 de Lishu Technologies. El objetivo es reducir el peso del checkpoint BF16 original de 61,74 GiB a 9,446 GiB (una compresión de 6,53×) sin calibración ni destilación, de modo que el modelo quepa y se ejecute íntegramente en una GPU de consumo de 12 GB como la RTX 3060.

La cuantización cubre 362 capas lineales (99,75 % de los parámetros, 33,04B de 33,13B), incluidas las matrices `adaln_proj` de 96768×2688 por bloque, manteniendo los bloques 0 y 1 en precisión H4-Chirp. El modelo resultante ocupa 9,54 GiB residentes en GPU y alcanza un pico de 10,58 GiB en generación 1024×1024, con 13,25 s por pasada y unos 79,5 s para la generación completa de 6 pasos en una RTX 3060 12 GB, con una similitud coseno de 0,999834 frente al BF16 original.

Es relevante porque demuestra que un DiT de 33B para texto-a-imagen puede desplegarse en hardware de consumo sin offload, con soporte tanto para NVIDIA (Ampere/Ada/Hopper/Blackwell) como para AMD ROCm/HIP (RX 7900 XTX, RX 9070 XT), lo que amplía el acceso a modelos de generación de imágenes de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), 50 bloques transformer + 2 bloques refiner, muestreo PDD de 6 pasos |
| Parametros totales | 33,1B (33,13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 F2-X10 (2,25 bits por peso efectivos, 4,125 b/w en la variante H4); cuantización de 362 capas lineales (99,75 %) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | Shards WarpBit (repo de 10,1 GB; 9,446 GiB en disco) cargados vía `warpbit.dit.load_warpbit_dit_into_module` con `diffusers` |

## Arquitectura y entrenamiento

El modelo base es MiniMax-H3-Image, un Diffusion Transformer (DiT) de 33,1B parámetros con 50 bloques transformer y 2 bloques refiner, diseñado para generación texto-a-imagen con muestreo PDD (probablemente un esquema de destilación de pasos) en 6 pasos. El text encoder y el VAE (`AutoencoderKLMiniMaxH3Image`) se mantienen sin cuantizar y deben cargarse desde el repositorio upstream `MiniMaxAI/MiniMax-H3-Image`.

La cuantización aplicada es WarpBit v0.6 en configuración F2-X10, descrita como "data-free" (sin datos de calibración) y "zero-distillation" (sin destilación). Se cuantizan 362 capas lineales, incluidas las matrices `adaln_proj` de 96768×2688 por bloque, mientras que los bloques 0 y 1 se mantienen en precisión H4-Chirp. El resultado es un checkpoint de 9,446 GiB frente a los 61,74 GiB del BF16 original. La precisión de acumulación FP16 (`set_dit_fast_fp16_acc(True)`) permite alcanzar 13,25 s por pasada en RTX 3060 12 GB con una similitud coseno de 0,999834 respecto al BF16. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 6 pasos de muestreo PDD.
- Ejecución en GPU de consumo de 12 GB sin offload (9,54 GiB residentes, 10,58 GiB de pico).
- Soporte multilingüe de prompts en inglés y chino (en, zh).
- Compatibilidad con el pipeline `diffusers` `MiniMaxH3ImagePipeline`.
- Ejecución nativa en NVIDIA (Ampere/Ada/Hopper/Blackwell, sm_80–sm_120) y AMD ROCm/HIP (gfx1100, gfx1201).
- No se mencionan capacidades de tool calling, agentes, visión de entrada ni audio; el pipeline es exclusivamente text-to-image.

## Casos de uso

- Generación de imágenes en equipos de consumo: un desarrollador con una RTX 3060 12 GB puede ejecutar un DiT de 33B sin offload, obteniendo imágenes 1024×1024 en unos 79,5 s por generación completa de 6 pasos.
- Prototipado de pipelines text-to-image en local: al cargarse con `diffusers` mediante `load_warpbit_dit_into_module`, se integra en flujos de experimentación sin necesidad de GPU de 80 GB.
- Investigación sobre cuantización de DiT: sirve como referencia reproducible de compresión data-free de 6,53× con métricas de fidelidad (coseno 0,999834) y telemetría publicada.
- Despliegue en estaciones AMD ROCm: el mismo checkpoint funciona en RX 7900 XTX o RX 9070 XT mediante el build HIP de WarpBit, útil en entornos sin NVIDIA.
- Evaluación de compromiso calidad/memoria: la variante H4 (4,125 b/w, 16,02 GiB, 10,188 % RMSE) y esta T2.5 (2,25 b/w, 9,446 GiB) permiten comparar fidelidad frente a huella de VRAM en un mismo modelo base.
- Generación de imágenes con prompts en inglés y chino en entornos de investigación con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

| Metrica | BF16 upstream (33,1B) | WarpBit-H4 (4,125 b/w) | WarpBit-T2.5 (v6_f2_x10) |
|---|---|---|---|
| Tamano del checkpoint | 61,74 GiB | 16,020 GiB (3,85×) | 9,446 GiB (6,53×) |
| VRAM residente / pico (RTX 3060) | OOM | requiere 24 GB | 9,54 GiB / 10,58 GiB |
| Pasada unica 1024×1024 | OOM | no disponible | 13,25 s/pasada |
| Generacion completa 6 pasos (estimada) | OOM | no disponible | ~79,5 s |
| Coseno FP16-acc vs BF16 | — | no disponible | 0,999834 |
| Capas cuantizadas / cobertura | — | 362 (99,75 %) | 362 (99,75 %, 33,04B/33,13B) |
| Calibracion / destilacion | — | ninguna | ninguna |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,54 GiB residentes y 10,58 GiB de pico en generación 1024×1024 con la configuración T2.5.
- GPU de referencia verificada: NVIDIA RTX 3060 12 GB, con 13,25 s por pasada y ~79,5 s por generación completa de 6 pasos.
- Cabe en GPU de consumo de 12 GB; para 24 GB (RTX 4090, RTX 3090) existe la variante H4 de mayor fidelidad (16,02 GiB).
- El BF16 original requiere una GPU de 80 GB (H100).
- Soporte de despliegue: runtime WarpBit (build CUDA o HIP) sobre `diffusers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT).
- AMD: verificado en RX 7900 XTX / W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201) mediante `csrc/build_hip.sh`.
- Latencia y throughput: 13,25 s/pasada en RTX 3060 12 GB con `set_dit_fast_fp16_acc(True)`; no se publican cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-WarpBit-T2.5 | 33,1B (cuantizado a 9,446 GiB) | no disponible | 13,25 s/pasada en RTX 3060 12 GB; coseno 0,999834 vs BF16 | apache-2.0 (pesos); runtime AGPL-3.0/comercial | Hugging Face, ModelScope |
| MiniMax-H3-Image-WarpBit-H4 | 33,1B (16,020 GiB) | no disponible | 10,188 % RMSE; requiere 24 GB | apache-2.0 (pesos); runtime AGPL-3.0/comercial | Hugging Face |
| MiniMax-H3-Image (BF16 upstream) | 33,1B (61,74 GiB) | no disponible | requiere GPU de 80 GB | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos DiT comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,25 bits por peso introduce pérdida de fidelidad frente al BF16; la métrica publicada es coseno 0,999834, pero no hay evaluación perceptual (FID, CLIP) que la respalde.
- El runtime WarpBit está bajo AGPL-3.0 o licencia comercial; el uso comercial del runtime requiere licencia comercial de Lishu Technologies, aunque los pesos sean apache-2.0.
- El text encoder y el VAE no están incluidos cuantizados y deben cargarse desde el repositorio upstream, lo que añade VRAM y dependencias.
- Solo se documentan prompts en inglés y chino; no hay evidencia de soporte para otros idiomas.
- Las cifras de rendimiento se han medido en una RTX 3060 12 GB; el rendimiento en otras GPU (incluidas las AMD verificadas) no se detalla por modelo.
- El modelo es text-to-image exclusivamente; no soporta tool calling, agentes ni entradas multimodales.
- Riesgo de alucinación visual y sesgos heredados del modelo base no evaluados en esta ficha.
- El repositorio tiene pocas descargas (62) y likes (1), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-T2.5
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Variante H4: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- ModelScope: https://modelscope.cn/models/jugan96/MiniMax-H3-Image-WarpBit-T2.5
