# Jugan1996/Wan2.2-I2V-A14B-WarpBit-H4

## Resumen

Wan2.2-I2V-A14B-WarpBit-H4 es una cuantización de alta fidelidad (4,125 bits por peso, esquema H4-Chirp de WarpBit v0.6) del modelo Wan-AI/Wan2.2-I2V-A14B-Diffusers, un generador de vídeo a partir de imagen (image-to-video) basado en un transformer de difusión (DiT) con arquitectura MoE de doble experto de 14B parámetros cada uno (27B totales). Lo publica el usuario Jugan1996 en colaboración con Lishu Technologies, autores del runtime WarpBit.

El problema que resuelve es el elevado coste de memoria del modelo original: los dos expertos de 14B en BF16 ocupan unos 57 GiB, lo que impide su ejecución en GPU de consumo. Esta versión reduce el peso total a 14,40 GiB (7,20 GiB por experto activo, una reducción de 3,96×) sin datos de calibración ni destilación, con un RMSE ponderado del 10,125 % (~20 dB de SQNR). Como Wan2.2 activa un solo experto por fase de denoising (High-Noise para t ≥ 900, Low-Noise para t < 900), cada experto activo cabe en una GPU de 12 GB como la RTX 3060 o la RTX 4070.

Es relevante porque demuestra que es posible ejecutar un modelo de vídeo de última generación en hardware de consumo con aceleración SageAttention y acumulación FP16, y porque incluye soporte nativo para AMD ROCm/HIP (verificado en RX 7900 XTX y RX 9070 XT) además de CUDA en arquitecturas sm_80 a sm_120.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) 3D con MoE de doble experto (High-Noise / Low-Noise) |
| Parámetros totales | 27B (dos expertos de 14B) |
| Parámetros activos | 14B (un experto por fase de denoising) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | WarpBit v0.6 H4-Chirp, 4,125 bits nominales / 4,328 bits efectivos por peso |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | Checkpoint WarpBit (carpetas `transformer` y `transformer_2`), cargable con `warpbit.dit.load_warpbit_dit_into_module` sobre `WanTransformer3DModel` de Diffusers |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión para vídeo con dos submodelos expertos de 14B parámetros cada uno. El experto High-Noise (`transformer`) procesa los pasos de denoising con t ≥ 900 y el Low-Noise (`transformer_2`) los pasos con t < 900. Cada experto tiene 400 capas lineales cuantizadas, lo que supone una cobertura del 98,33 % de los pesos. La cuantización WarpBit v0.6 H4-Chirp se aplica sin datos de calibración y sin destilación (zero-calibration, zero-distillation), con un RMSE ponderado del 10,124 % en el experto High-Noise y del 10,126 % en el Low-Noise.

La innovación técnica principal es el esquema de cuantización H4-Chirp de 4,125 bits por peso combinado con kernels WarpBit que permiten acumulación FP16 y atención SageAttention. El runtime es de código único con compilación HIP para AMD ROCm (verificado en gfx1100 y gfx1201) y CUDA para NVIDIA sm_80–sm_120. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO, ya que esta ficha cubre una cuantización, no un entrenamiento nuevo.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (pipeline image-to-video).
- Generación de vídeo con resolución de 832×480 y 33 fotogramas en el benchmark publicado.
- Denoising en dos fases mediante los expertos High-Noise y Low-Noise.
- Aceleración con SageAttention (modo Full-Turbo con 80/80 capas).
- Ejecución en CUDA (NVIDIA Ampere, Ada, Hopper, Blackwell) y ROCm/HIP (AMD RX 7900 XTX, W7900D, RX 9070 XT).
- Soporte multilingüe de prompts en inglés y chino.
- No se dispone de información sobre tool calling, agentes, modo thinking ni otras capacidades adicionales.

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen de producto: el modelo anima una foto fija de un producto en un clip de 832×480×33f, ejecutable en una RTX 4090 en unos 5,4 segundos por paso de denoising, lo que permite iterar creativamente en local.
- Prototipado de vídeo en estaciones de trabajo con GPU de consumo: al caber cada experto activo en 12 GB de VRAM, se puede usar en una RTX 3060 o RTX 4070 para pruebas de concepto sin alquilar GPU en la nube.
- Producción de clips para redes sociales: el modelo genera vídeo a partir de una imagen fija con prompts en inglés o chino, adecuado para contenido de formato corto.
- Investigación en cuantización de modelos de difusión: el checkpoint sirve como referencia reproducible de cuantización data-free a 4,125 bits con telemetría pública (JSON de verificación en el repositorio de WarpBit).
- Despliegue en hardware AMD: el soporte ROCm/HIP verificado en RX 7900 XTX y RX 9070 XT permite usar el modelo en entornos sin GPU NVIDIA.
- Integración en pipelines de Diffusers: el modelo se carga con `WanTransformer3DModel` y el módulo `warpbit.dit`, lo que facilita su incorporación en flujos existentes de generación de vídeo.
- Evaluación de calidad de cuantización en producción: la similitud coseno de 0,999833 frente al BF16 permite usar esta versión como sustituto del modelo original en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Benchmark en vivo en una NVIDIA RTX 4090 de 24 GB (sm_89, CUDA 12.6, PyTorch 2.6, Diffusers `WanTransformer3DModel`), entrada 832×480×33f:

| Etapa del experto | VRAM residente / pico | BF16-SDPA | Full-Turbo (80/80 SageAttn) | Coseno vs BF16 | Finito |
|---|---|---|---|---|---|
| High-Noise (`transformer`, 400L) | 7,256 / 10,794 GiB | 5,637 s/paso | 5,358 s/paso (1,05×) | 0,999833 | True |
| Low-Noise (`transformer_2`, 400L) | 7,256 / 10,794 GiB | 5,65 s/paso (dato parcial) | no disponible | no disponible | no disponible |

Métricas de compresión:

| Experto | Lineales cuantizadas | Cobertura | Bits nominales / efectivos | Tamaño | RMSE ponderado |
|---|---|---|---|---|---|
| `transformer` (High-Noise 14B) | 400 | 98,33 % | 4,125 / 4,328 b/w | 7,200 GiB | 10,124 % |
| `transformer_2` (Low-Noise 14B) | 400 | 98,33 % | 4,125 / 4,328 b/w | 7,200 GiB | 10,126 % |
| Total dual-experto | 800 | 98,33 % | 4,125 / 4,328 b/w | 14,400 GiB | 10,125 % |

## Requisitos de hardware

- VRAM estimada: 7,20 GiB por experto activo; pico medido de 10,794 GiB en la RTX 4090 durante la inferencia a 832×480×33f.
- GPU recomendadas: RTX 4090 de 24 GB (benchmark verificado); RTX 3060 o RTX 4070 de 12 GB para un experto activo; AMD RX 7900 XTX, W7900D de 48 GB y RX 9070 XT con ROCm/HIP.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (un experto activo de 7,20 GiB), y en 24 GB con holgura para el pico de 10,794 GiB.
- Opciones de despliegue: runtime WarpBit (compilación CUDA o HIP con `warpbit build` o `bash csrc/build_hip.sh`) sobre Diffusers `WanTransformer3DModel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,358 s por paso con Full-Turbo SageAttn y 5,637 s por paso con BF16-SDPA en RTX 4090 para 832×480×33f; el resto de configuraciones no está disponible.
- Existe una variante más pequeña, `Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5`, con 4,56 GiB por experto activo y 8,11 GiB de pico, para GPU de 8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-WarpBit-H4 (este) | 27B totales, 14B activos | no disponible | 5,358 s/paso en RTX 4090; coseno 0,999833 vs BF16 | Apache-2.0 (pesos) | Hugging Face, ModelScope |
| Wan-AI/Wan2.2-I2V-A14B-Diffusers (base) | 27B totales, 14B activos | no disponible | BF16, ~57 GiB de peso | Apache-2.0 | Hugging Face |
| Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5 | 27B totales, 14B activos | no disponible | 4,56 GiB activo, 8,11 GiB pico | Apache-2.0 (pesos) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de image-to-video de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce un RMSE ponderado del 10,125 % (~20 dB de SQNR); la similitud coseno de 0,999833 frente a BF16 indica degradación pequeña pero no nula.
- El runtime WarpBit está bajo AGPL-3.0 o licencia comercial; el uso comercial del runtime requiere licencia comercial de Lishu Technologies (contacto: founder@lishudijun.com).
- Los pesos derivan de Wan2.2-I2V-A14B-Diffusers bajo Apache-2.0, pero el runtime y los kernels CUDA tienen términos distintos.
- Solo se han publicado resultados de benchmark para la RTX 4090; el rendimiento en AMD ROCm está verificado a nivel de kernel y extremo a extremo según la documentación, pero no se incluyen cifras de throughput para esas tarjetas.
- El modelo solo soporta prompts en inglés y chino; no se mencionan otros idiomas.
- No se dispone de información sobre sesgos, riesgos de alucinación visual o restricciones de contenido del modelo base.
- La carga requiere el runtime WarpBit y Diffusers; no es un checkpoint estándar de safetensors cargable directamente con `from_pretrained` sin el módulo `warpbit.dit`.
- El repositorio tiene 15,5 GB y 146 descargas en el momento de la consulta; es un proyecto reciente (creado en diciembre de 2026) con soporte limitado de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-H4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Variante T2.5 (8 GB): https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Licencia AGPL-3.0 de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/LICENSE
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Telemetría de verificación (JSON): https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/verify_24gb_h4_rtx4090_part2.json
- Réplica en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-I2V-A14B-WarpBit-H4
