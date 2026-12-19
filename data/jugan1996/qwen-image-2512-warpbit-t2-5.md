# Jugan1996/Qwen-Image-2512-WarpBit-T2.5

## Resumen

Qwen-Image-2512-WarpBit-T2.5 es una cuantización de 2 bits del modelo de generación de imágenes Qwen-Image-2512 (20 000 millones de parámetros, arquitectura MMDiT de 60 bloques) realizada por el usuario Jugan1996 mediante el método WarpBit v0.6 F2-X10. El objetivo es reducir el transformer de 38,06 GiB en BF16 a 6,33 GiB en disco (6,40 GiB residentes y 7,00 GiB de pico de VRAM), lo que permite ejecutar un modelo de 20B en GPU de consumo de 8 GB sin offload a CPU.

La cuantización es 100 % data-free (sin calibración ni destilación) y se apoya en una pre-rotación ortogonal F2-Chirp junto con un trellis de 1024 estados con clave de 384 bytes, a 2,50 bits por peso. Las capas sensibles de la trayectoria (AdaLN, time_text_embed, img_in, txt_in, proj_out) se mantienen en BF16 sin pérdida. El modelo está pensado para text-to-image en inglés y chino, con soporte para diffusers, ComfyUI y ROCm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MMDiT (Diffusion Transformer multimodal) de 60 bloques |
| Parámetros totales | 20 000 millones (modelo base Qwen-Image-2512) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits (2,50 b/w) mediante WarpBit v0.6 F2-X10; capas sensibles en BF16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit AGPL-3.0 / comercial |
| Formato de pesos | safetensors (2 shards, 6,33 GiB en disco) |
| Tamaño del repositorio | 14,6 GB |
| Pipeline | text-to-image |
| Librería | diffusers |
| Modelo base | Qwen/Qwen-Image-2512 |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2512 es un Diffusion Transformer multimodal (MMDiT) de 60 bloques y 20 000 millones de parámetros, con un transformer de 38,06 GiB en BF16. La versión WarpBit-T2.5 no reentrena el modelo: aplica una cuantización post-entrenamiento 100 % data-free. El método F2-X10 sustituye el redondeo escalar INT4/INT2 por una pre-rotación ortogonal F2-Chirp (H_128 D_F2 H_128) combinada con un trellis de 1024 estados con clave de 384 bytes (VaultKey nativa de 64 bits, archivo vault_key_384b.json), lo que da 2,50 bits por peso sin necesidad de dataset de calibración ni destilación.

Durante la inferencia, un kernel CUDA fusionado de desquantización se combina con el modo Full-Turbo: matmul en Tensor Core con acumulación FP16 y SageAttention INT8 en Triton aplicada a los 60 bloques MMDiT (60/60). Las capas sensibles de la trayectoria de denoising (AdaLN, time_text_embed, img_in, txt_in, proj_out) permanecen en BF16 sin pérdida. El resultado declarado es una cosine de velocidad de 0,999961 frente a BF16, sin NaN.

## Capacidades

- Generación de imágenes text-to-image a 1024×1024 de forma nativa, con 30 pasos de denoising y CFG.
- Soporte bilingüe de prompts en inglés y chino.
- Ejecución sin offload a CPU en GPU de 8 GB de VRAM (7,00 GiB de pico).
- Compatibilidad con diffusers y ComfyUI.
- Aceleración Full-Turbo: matmul FP16-acc y SageAttention INT8 en Triton sobre los 60 bloques.
- Soporte de ROCm/HIP para GPU AMD (verificado en RX 7900 XTX/W7900D gfx1100 y RX 9070 XT gfx1201), además de NVIDIA sm_80–sm_120.
- No dispone de tool calling, agentes ni capacidades de visión o audio: es un modelo exclusivamente de generación de imágenes.

## Casos de uso

- Generación de imágenes en equipos de consumo: el modelo cabe en una RTX 3060 de 12 GB (7,00 GiB de pico) y en GPU de 8 GB sin offload, lo que permite generar imágenes 1024×1024 localmente en portátiles y estaciones de trabajo modestas.
- Prototipado de pipelines text-to-image en ComfyUI: al estar cuantizado a 6,33 GiB y ser compatible con ComfyUI, se puede integrar en flujos de trabajo de nodos para experimentar con prompts y semillas sin necesidad de GPU de datacenter.
- Despliegue en entornos con restricciones de memoria: en servidores con GPU de 8 GB o en contenedores con límite de VRAM, el modelo evita el OOM que sufre el BF16 (38,06 GiB) y el offload a CPU, manteniendo una latencia de 4,45 s por pasada.
- Evaluación de técnicas de cuantización extrema: investigadores que estudian cuantización 2-bit data-free pueden usar este checkpoint como referencia reproducible (cosine 0,999961 frente a BF16, PSNR 15,96 dB a 30 pasos).
- Generación bilingüe inglés/chino: útil para aplicaciones de creación de contenido que requieren prompts en ambos idiomas sin cambiar de modelo.
- Inferencia en hardware AMD: gracias al soporte ROCm/HIP, se puede desplegar en GPU AMD (RX 7900 XTX, RX 9070 XT) para entornos que no disponen de NVIDIA.
- Comparación de fidelidad tipográfica: el autor ofrece una variante H4 de 4 bits (10,08 GiB) para casos que requieren mayor fidelidad de texto en imágenes; T2.5 sirve como opción de menor huella.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (1024×1024, 30 pasos, RTX 3060 12 GB):

| Métrica | BF16 original | WarpBit v0.2 T2.5 | WarpBit v0.6 F2-X10 Full-Turbo (este repo) |
|---|---|---|---|
| Tamaño del transformer en disco | 38,06 GiB | ~6,7 GiB | 6,33 GiB (2 shards, reducción 6,01×) |
| VRAM residente / pico | 38,06 GiB (OOM) | ~6,8 GiB | 6,40 GiB / 7,00 GiB |
| Latencia por pasada / paso CFG | OOM | 12,05 s/paso | 4,45 s/pasada (~8,90 s/paso CFG, 1,35× más rápido) |
| Cosine de velocidad frente a BF16 | 1,0000 | no disponible | 0,999961 (60/60 bloques SageAttn, 0 NaN) |
| PSNR de imagen a 30 pasos frente a H4 | no disponible | 13,65 dB | 15,96 dB (+2,31 dB) |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,40 GiB residentes y 7,00 GiB de pico (sin offload a CPU) para el transformer cuantizado; el repositorio completo ocupa 14,6 GB en disco.
- GPU recomendadas: RTX 3060 12 GB (mediciones del autor), cualquier NVIDIA con sm_80/sm_86/sm_89/sm_90 y al menos 8 GB de VRAM; también AMD ROCm/HIP (RX 7900 XTX/W7900D gfx1100, RX 9070 XT gfx1201).
- Cabe en GPU de consumo de 8 GB (RTX 3060 Ti, 3070, 4060, 4060 Laptop) según el autor.
- Opciones de despliegue: diffusers, ComfyUI y el runtime WarpBit (build CUDA o HIP mediante `warpbit build` o `csrc/build_hip.sh`).
- Requisitos de software: Linux o WSL2, CUDA Toolkit (nvcc), PyTorch ≥ 2.3, Triton ≥ 3.0.
- Latencia y throughput: 4,45 s por pasada (~8,90 s por paso con CFG) en RTX 3060 12 GB; no se dispone de throughput en otras GPU.
- La variante H4 de 4 bits requiere 10,08 GiB residentes y 10,75 GiB de pico (GPU de 12 GB o más).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | VRAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-2512-WarpBit-T2.5 (este) | 20B | no disponible | 2 bits (2,50 b/w) | 7,00 GiB | Apache-2.0 (pesos) | Hugging Face, ModelScope |
| Qwen-Image-2512-WarpBit-H4 | 20B | no disponible | 4 bits (4,125 b/w) | 10,75 GiB | Apache-2.0 (pesos) | Hugging Face |
| Qwen/Qwen-Image-2512 (BF16) | 20B | no disponible | BF16 | 38,06 GiB | Apache-2.0 | Hugging Face |
| Qwen-Image-2512-WarpBit v0.2 T2.5 | 20B | no disponible | 2 bits | ~6,8 GiB | Apache-2.0 (pesos) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generación de imágenes (p. ej. FLUX, SDXL) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,50 b/w introduce pérdida de fidelidad frente a BF16: el PSNR frente a la referencia H4 es de 15,96 dB, y el autor recomienda la variante H4 de 4 bits para máxima fidelidad tipográfica.
- El método está diseñado para evitar el colapso de textura y los artefactos de tablero de ajedrez propios de cuantizadores escalares a 2 bits, pero no se ofrecen métricas perceptuales estándar (FID, CLIP) que lo confirmen.
- Restricción de licencia: los pesos son Apache-2.0, pero el runtime WarpBit es AGPL-3.0 con licencia comercial separada; el uso en producción del runtime puede requerir licencia comercial.
- Soporte de idiomas limitado a inglés y chino; no se declara soporte de otros idiomas.
- Solo text-to-image: no tiene capacidades de tool calling, agentes, visión ni audio.
- Los benchmarks de latencia y VRAM se midieron en una RTX 3060 12 GB; el rendimiento en otras GPU (incluidas AMD ROCm) no está cuantificado en la model card.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación independiente de la comunidad.
- Requiere Linux o WSL2 y compilación de kernels CUDA/HIP; no es un despliegue directo en Windows nativo ni en macOS.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen-Image-2512-WarpBit-T2.5
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- Variante H4: https://huggingface.co/Jugan1996/Qwen-Image-2512-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría de resultados v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Qwen-Image-2512-WarpBit-T2.5
