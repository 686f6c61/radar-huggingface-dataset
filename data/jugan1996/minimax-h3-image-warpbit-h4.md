# Jugan1996/MiniMax-H3-Image-WarpBit-H4

## Resumen

MiniMax-H3-Image-WarpBit-H4 es una versión cuantizada a 4 bits del modelo de difusión de imágenes MiniMax-H3-Image (33,13B parámetros, arquitectura DiT) desarrollada por MiniMax. La cuantización la ha realizado el usuario Jugan1996 mediante el runtime WarpBit v0.6 de Lishu Technologies, en modo H4-Chirp (4,125 bits por peso nominal), sin datos de calibración ni destilación.

El objetivo es reducir los 61,74 GiB del checkpoint original en BF16 a 16,02 GiB (factor de compresión de 3,85×) manteniendo el 99,75% de los parámetros cubiertos y un RMSE ponderado del 10,188% (aproximadamente 20 dB de SQNR). Con ello, el modelo cabe completamente en una única GPU de 24 GB (RTX 4090, RTX 3090, L4) sin offload, con 17,12 GiB de pico de VRAM medidos.

Es relevante porque permite ejecutar un modelo de generación de imágenes de escala 33B en hardware de consumo, algo inviable con el checkpoint BF16 original. El modelo base está orientado a text-to-image y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) |
| Parametros totales | 33,13B (33,04B cuantizados, 99,75% de cobertura) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit H4-Chirp, 4,125 b/w nominal (4,154 b/w efectivo) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit: AGPL-3.0 o licencia comercial |
| Formato de pesos | safetensors (4 shards, 16,020 GiB) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image emplea una arquitectura DiT (Diffusion Transformer) de 33,13B parámetros, orientada a generación de imágenes a partir de texto. La versión WarpBit-H4 no modifica la arquitectura: aplica cuantización post-entrenamiento sobre 362 capas lineales, cubriendo el 99,75% de los parámetros, con un esquema de 4,125 bits por peso (H4-Chirp).

La cuantización se realizó en modo "zero-calibration" y "zero-distillation", es decir, sin dataset de calibración ni proceso de destilación, lo que según el autor produce un RMSE ponderado del 10,188% (~20 dB SQNR) y una similitud coseno de 0,999806 frente al modelo BF16 en la verificación publicada. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image, clase `MiniMaxH3ImagePipeline` de diffusers).
- Resolución de trabajo verificada: 1024×1024.
- Generación en pocos pasos: el autor reporta 6 pasos PDD (aproximadamente 4,72 s en RTX 4090).
- Soporte multilingüe para inglés y chino en los prompts.
- Ejecución en GPU NVIDIA (Ampere, Ada, Hopper, Blackwell, sm_80–sm_120) y AMD ROCm/HIP (gfx1100, gfx1201 verificados).
- Aceleración opcional con SageAttn (50/52 capas verificadas) en modo Full-Turbo.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo de razonamiento, al tratarse de un modelo de difusión de imágenes.

## Casos de uso

- Generación de ilustraciones en estación de trabajo con una sola RTX 4090: el modelo cabe en 17,12 GiB de VRAM pico sin offload, permitiendo generar imágenes 1024×1024 en aproximadamente 4,7 s con 6 pasos.
- Prototipado de pipelines text-to-image en local: al usar la clase `MiniMaxH3ImagePipeline` de diffusers, se integra en flujos existentes de la librería sin reescribir el código de inferencia.
- Servicios de generación de imágenes en GPUs L4 o RTX 3090: el consumo de 16 GiB residentes permite desplegar en GPUs de 24 GB de gama profesional o consumer con margen de 6,87 GiB.
- Evaluación de cuantización en investigación: el checkpoint sirve como caso de estudio de cuantización data-free a 4 bits sobre un DiT de 33B, con telemetría pública en JSON.
- Despliegue en clústeres AMD ROCm: el mismo checkpoint funciona en RX 7900 XTX y W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201) mediante el build HIP de WarpBit.
- Generación de material gráfico bilingüe (en/zh): adecuado para prompts en inglés o chino en contextos de marketing o documentación.
- Fine-tuning o experimentación con modelos de difusión grandes en hardware limitado: al reducir el peso a 16 GiB, deja espacio para adaptadores o experimentos en una única GPU de 24 GB.

## Benchmarks y rendimiento

Datos de telemetría publicados por el autor en una RTX 4090 24 GB (sm_89, CUDA 12.6, PyTorch 2.6), resolución 1024×1024, zero offload:

| Metrica | Resultado |
|---|---|
| Tiempo de carga / lineales conmutadas | 9,47 s (362 lineales, 99,75% cuantizado) |
| VRAM residente / pico | 16,056 GiB / 17,120 GiB |
| Latencia BF16-Acc + SDPA | 0,787 s/paso (6 pasos PDD ≈ 4,72 s) |
| Latencia Full-Turbo (FP16-acc + SageAttn 50/52) | 0,915 s/paso |
| Similitud coseno vs BF16 (Full-Turbo) | 0,999806 |
| RMSE ponderado | 10,188% (~20 dB SQNR) |
| NaN detectados | 0 |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 16,056 GiB residentes y 17,120 GiB de pico en el build H4 (zero offload).
- GPU recomendadas: NVIDIA RTX 4090 24 GB (verificada), RTX 3090 24 GB, L4 24 GB; arquitecturas Ampere, Ada, Hopper y Blackwell (sm_80–sm_120).
- GPU AMD compatibles: RX 7900 XTX y W7900D 48 GB (gfx1100), RX 9070 XT (gfx1201), vía build HIP.
- Cabe en GPU consumer: sí, en cualquier GPU de 24 GB o más. Para GPUs de 12 GB (RTX 3060, RTX 4070) el autor recomienda el build T2.5 de 9,45 GiB.
- Opciones de despliegue: diffusers con `MiniMaxH3ImagePipeline` y el runtime WarpBit (compilación con `warpbit build` o `bash csrc/build_hip.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imágenes).
- Latencia y throughput: 0,787 s/paso en BF16-Acc+SDPA y 0,915 s/paso en Full-Turbo; 6 pasos PDD en aproximadamente 4,72 s a 1024×1024 en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-WarpBit-H4 | 33,13B (cuantizado 4,125 b/w) | no disponible | safetensors, 16,02 GiB | Apache-2.0 (pesos) | HF (Jugan1996) |
| MiniMax-H3-Image (base BF16) | 33,13B | no disponible | safetensors, 61,74 GiB | Apache-2.0 | HF (MiniMaxAI) |
| MiniMax-H3-Image-WarpBit-T2.5 | 33,13B (cuantizado, 6,53× shrink) | no disponible | safetensors, 9,45 GiB | Apache-2.0 (pesos) | HF (Jugan1996) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generación de imágenes (por ejemplo, FLUX o SDXL) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4,125 b/w introduce una pérdida de fidelidad medida en 10,188% de RMSE ponderado (~20 dB SQNR); la similitud coseno de 0,999806 es alta pero no idéntica al BF16.
- Los datos de rendimiento proceden de una única GPU (RTX 4090) y de una suite de verificación del propio autor; no hay evaluación independiente publicada.
- El runtime WarpBit está bajo AGPL-3.0 o licencia comercial: el uso comercial del runtime requiere licencia comercial de Lishu Technologies, aunque los pesos derivados son Apache-2.0.
- El modelo es de generación de imágenes, no de texto: no soporta tool calling, agentes ni razonamiento multi-paso.
- Idiomas limitados a inglés y chino; el rendimiento con prompts en otros idiomas no está documentado.
- No se documentan sesgos del modelo base ni tasas de alucinación visual en la información disponible.
- El checkpoint es una cuantización de terceros no afiliada ni respaldada por MiniMax.
- No hay información sobre la longitud de contexto ni sobre los datos de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-H4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Build T2.5 para 12 GB: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría JSON (RTX 4090 24 GB): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_24gb_h4_rtx4090_part2.json
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/MiniMax-H3-Image-WarpBit-H4
