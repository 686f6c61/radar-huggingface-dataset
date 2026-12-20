# Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5

## Resumen

Wan2.2-I2V-A14B-WarpBit-T2.5 es una versión cuantizada del modelo de generación de vídeo a partir de imagen (image-to-video) Wan2.2-I2V-A14B-Diffusers, desarrollado originalmente por Wan-AI y cuantizado por el usuario Jugan1996 mediante la técnica WarpBit v0.6 F2-X10. El modelo base es un DiT (Diffusion Transformer) con arquitectura MoE de dos expertos de 14B parámetros cada uno (High-Noise y Low-Noise), que en su versión BF16 original ocupa aproximadamente 57 GiB. Esta versión comprimida reduce ambos expertos a 8.978 GiB totales (4.489 GiB por experto), lo que supone una reducción de 6,35×.

La relevancia principal de esta ficha radica en que permite ejecutar un modelo de generación de vídeo de 14B parámetros en GPUs de consumo como la RTX 3060 de 12 GB sin necesidad de offload, con un consumo de VRAM residente de 4,56 GiB y un pico de 8,11 GiB. La cuantización es 100% data-free (sin calibración ni destilación), lo que simplifica el proceso de compresión. El modelo está orientado a la generación de vídeo a partir de una imagen de entrada y mantiene una paridad de coseno de velocidad de 0,9999 respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con MoE de dos expertos (High-Noise y Low-Noise) |
| Parametros totales | ~28B (dos expertos de 14B cada uno) |
| Parametros activos | 14B (un experto activo por paso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 F2-X10 (100% data-free, sin calibracion ni destilacion) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit con licencia dual AGPL-3.0 / comercial |
| Formato de pesos | WarpBit (checkpoint cuantizado compatible con diffusers) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-I2V-A14B-Diffusers emplea una arquitectura DiT (Diffusion Transformer) con dos expertos MoE de 14B parámetros cada uno: `transformer` (High-Noise) y `transformer_2` (Low-Noise). Cada experto contiene 400 capas lineales cuantizadas (98,33% del total). La cuantización WarpBit v0.6 F2-X10 comprime ambos expertos de ~57 GiB en BF16 a 8.978 GiB totales, con 4.489 GiB por experto, sin requerir datos de calibración ni destilación.

La innovación técnica principal es el esquema de cuantización data-free que preserva la fidelidad funcional del modelo: la paridad de coseno de velocidad es de 0,999866 para el experto High-Noise y 0,999919 para el Low-Noise. El runtime WarpBit incluye aceleración FP16 y SageAttention (80/80 hits), lo que reduce el tiempo por paso de 28,29 s a 25,67 s en el experto High-Noise. El VAE (`AutoencoderKLWan`) y el codificador de texto (`UMT5-XXL`) se mantienen sin cuantizar y deben cargarse desde el modelo base original.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con resolución de 832×480 y 33 fotogramas en la configuración probada.
- Generación de vídeo con dos expertos MoE que se activan secuencialmente (High-Noise → Low-Noise) para el proceso de difusión.
- Soporte de cuantización data-free que permite ejecución en GPUs de 8–12 GB sin offload.
- Compatibilidad con el ecosistema diffusers mediante `WanTransformer3DModel`.
- Aceleración mediante SageAttention y FP16 accumulation.
- Soporte multiidioma para prompts en inglés (en) y chino (zh).
- Compatibilidad con GPUs NVIDIA (Ampere, Ada, Hopper, Blackwell, sm_80–sm_120) y AMD ROCm/HIP (RX 7900 XTX, W7900D, RX 9070 XT).
- No se dispone de información sobre soporte de tool calling, agentes o razonamiento multi-paso, ya que se trata de un modelo de difusión para vídeo, no de un LLM.

## Casos de uso

- Generación de vídeo en GPUs de consumo: el modelo permite crear clips de vídeo de 832×480×33f en una RTX 3060 de 12 GB con 4,56 GiB de VRAM residente y 8,11 GiB de pico, lo que lo hace adecuado para estudios independientes y creadores con hardware limitado.
- Prototipado rápido de image-to-video: al eliminar la necesidad de offload y reducir el peso a 8.978 GiB, se pueden iterar prompts y configuraciones de difusión en cuestión de minutos (25,7 s por paso) sin infraestructura de servidor.
- Integración en pipelines de diffusers: el modelo se carga mediante `WanTransformer3DModel` y `load_warpbit_dit_into_module`, lo que permite integrarlo en flujos existentes de generación de vídeo con Python y PyTorch.
- Despliegue en AMD ROCm: el checkpoint es compatible con GPUs AMD RX 7900 XTX y RX 9070 XT mediante el build HIP de WarpBit, lo que amplía las opciones de hardware para entornos sin NVIDIA.
- Investigación en cuantización de modelos de difusión: el modelo sirve como caso de estudio de cuantización data-free con paridad de coseno de 0,9999, útil para validar técnicas de compresión en modelos generativos de vídeo.
- Generación de vídeo en entornos con restricciones de memoria: al mantener el VAE y el codificador de texto sin cuantizar pero con los expertos comprimidos, se puede ejecutar el pipeline completo en GPUs de 12 GB, algo inviable con el modelo BF16 original de 57 GiB.
- Evaluación comparativa de precisión de cuantización: la existencia de una variante H4 (4,125 bits, 7,20 GiB por experto) permite comparar el compromiso entre precisión y tamaño en un mismo modelo base.

## Benchmarks y rendimiento

| Metrica | High-Noise 14B | Low-Noise 14B | Total dual-experto |
|---|---|---|---|
| Capas lineales cuantizadas | 400 (98,33%) | 400 (98,33%) | 800 |
| Tamano en disco | 4,489 GiB | 4,489 GiB | 8,978 GiB |
| VRAM residente | 4,56 GiB | 4,57 GiB | 4,56 GiB activo |
| VRAM pico | 8,11 GiB | 8,11 GiB | 8,11 GiB |
| Tiempo por paso (BF16-opt) | 28,29 s | 28,18 s | 28,2 s |
| Tiempo por paso (Full-Turbo) | 25,67 s (1,10×) | 25,71 s (1,10×) | 25,7 s |
| SageAttention hits | 80/80 | 80/80 | 80/80 |
| Coseno de velocidad | 0,999866 | 0,999919 | finite=True |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de generación de vídeo y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,56 GiB residente y 8,11 GiB pico por experto activo en la configuración probada (832×480×33f).
- GPU recomendadas: NVIDIA RTX 3060 12 GB (verificado), GPUs NVIDIA Ampere/Ada/Hopper/Blackwell (sm_80–sm_120), AMD RX 7900 XTX / W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201) mediante ROCm/HIP.
- Cabe en GPU de consumo: sí, en GPUs de 8–12 GB sin offload (verificado en RTX 3060 12 GB).
- Opciones de despliegue: runtime WarpBit (build con `warpbit build` o `bash csrc/build_hip.sh`), integración con diffusers mediante `WanTransformer3DModel`, y carga con `load_warpbit_dit_into_module`. El VAE y el codificador de texto se cargan desde el modelo base original.
- Latencia y throughput estimados: 25,67 s por paso (High-Noise) y 25,71 s por paso (Low-Noise) con Full-Turbo (FP16-acc + SageAttention) en RTX 3060 12 GB; 28,29 s y 28,18 s respectivamente con BF16-opt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-WarpBit-T2.5 | ~28B (MoE, 14B activos) | no disponible | 25,7 s/paso, coseno 0,9999, 8,11 GiB pico | Apache-2.0 (pesos) / AGPL-3.0 o comercial (runtime) | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B-Diffusers (BF16) | ~28B (MoE, 14B activos) | no disponible | ~57 GiB BF16, requiere GPU de alta memoria | Apache-2.0 | Hugging Face |
| Wan2.2-I2V-A14B-WarpBit-H4 | ~28B (MoE, 14B activos) | no disponible | 4,125 bits, 7,20 GiB por experto, 12 GB GPU zero-offload | Apache-2.0 (pesos) / AGPL-3.0 o comercial (runtime) | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de información sobre otros modelos de image-to-video comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos específicos del modelo en la documentación proporcionada.
- Riesgo de alucinación: al ser un modelo de difusión para vídeo, el riesgo se manifiesta como artefactos visuales o incoherencias temporales, no como alucinación textual. La paridad de coseno de 0,9999 sugiere una fidelidad alta respecto al modelo original, pero no se han documentado evaluaciones cualitativas exhaustivas.
- Limitaciones de contexto o idioma: el modelo solo soporta prompts en inglés y chino; no se ha documentado soporte para otros idiomas. La longitud de contexto no está disponible.
- Restricciones de licencia: los pesos son Apache-2.0, pero el runtime WarpBit y los kernels CUDA tienen licencia dual AGPL-3.0 y comercial. El uso comercial del runtime requiere adquirir la licencia comercial correspondiente.
- Caveats para producción: el modelo requiere el runtime WarpBit para cargar los pesos cuantizados; no es compatible directamente con diffusers estándar sin este runtime. El VAE y el codificador de texto deben obtenerse del modelo base original. La verificación de rendimiento se realizó en una RTX 3060 12 GB; el rendimiento en otras GPUs puede variar. El soporte ROCm/HIP está verificado a nivel de kernel, pero las métricas de rendimiento end-to-end se midieron en NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría Raw JSON: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-I2V-A14B-WarpBit-T2.5
- Variante H4: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-H4
