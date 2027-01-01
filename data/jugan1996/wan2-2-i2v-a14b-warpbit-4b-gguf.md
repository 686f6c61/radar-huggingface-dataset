# Jugan1996/Wan2.2-I2V-A14B-WarpBit-4b-GGUF

## Resumen

Wan2.2-I2V-A14B-WarpBit-4b-GGUF es una cuantización GGUF de ~4 bits (3,82 bpw de media en el backbone) del modelo de generación de vídeo imagen-a-vídeo Wan2.2-I2V-A14B de Wan-AI, publicada por el usuario Jugan1996. El modelo original emplea una arquitectura DiT (Diffusion Transformer) de doble experto: dos expertos de 14B parámetros cada uno, uno de ruido alto (High-Noise) y otro de ruido bajo (Low-Noise), con 14.288.903.308 parámetros totales según los metadatos del Hub.

La relevancia de esta versión reside en la compresión: el par de expertos combinado ocupa 13,41 GiB, lo que permite mantener ambos expertos de 14B y las LoRA de aceleración de 8 pasos residentes simultáneamente en una única GPU de 24 GB, o ejecutar un solo experto en GPUs de consumo de 16 GB. Además, el runtime WarpBit soporta LoRA en tiempo de ejecución sin fusionar (zero-merge), es decir, sin descomprimir ni recombinar los pesos cuantizados.

El repositorio, con 179 descargas y 1 like, está orientado a flujos de trabajo de ComfyUI y Diffusers en GPUs de consumo NVIDIA RTX 20/30/40/50 y AMD Radeon RX 7000/9000. La licencia es Apache-2.0, heredada del modelo upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de doble experto (High-Noise + Low-Noise) |
| Parámetros totales | 14.288.903.308 (dos expertos de 14B) |
| Parámetros activos | No es MoE; se ejecutan ambos expertos en secuencia (ruido alto y ruido bajo) |
| Longitud de contexto | No disponible (modelo de difusión de vídeo, no de texto) |
| Tipos de cuantización | GGUF WarpBit ~4 bits: High-Noise 4,25 bpw (7,40 GiB), Low-Noise 3,40 bpw (6,01 GiB); media 3,82 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (WarpBit) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-I2V-A14B es un Diffusion Transformer para generación de vídeo a partir de una imagen, estructurado en dos expertos de 14B parámetros: un experto de ruido alto que actúa en las primeras fases del proceso de denoising y un experto de ruido bajo que refina las fases finales. Esta release es una cuantización GGUF con el esquema WarpBit, que comprime el backbone a una media medida de 3,82 bits por peso, reduciendo el par de expertos de un tamaño BF16 original a 13,41 GiB combinados.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si el modelo base utilizó RLHF o DPO. La innovación técnica destacable de esta release es el soporte de LoRA en tiempo de ejecución sin fusión (zero-merge runtime LoRA), que permite acoplar LoRA de aceleración de 8 pasos o de estilo directamente sobre los pesos comprimidos, sin de-cuantizar ni recombinar. El runtime WarpBit reporta kernels nativos con un ancho de banda de descompresión STREAM medido del 99,3 % al 102,8 %, `fallback_launches = 0` y `hot_path_mallocs = 0`.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) con resolución configurable, incluyendo 832×480 y 1280×720.
- Generación de clips de 49 y 81 fotogramas con aceleración de 8 pasos mediante LoRA en tiempo de ejecución.
- Ejecución de doble experto simultánea en GPU de 24 GB o de experto único en GPU de 16 GB.
- Soporte de LoRA de estilo y de aceleración sin fusión (zero-merge) en tiempo de ejecución.
- Integración con ComfyUI y Diffusers mediante el runtime WarpBit.
- Ejecución en GPUs de consumo NVIDIA RTX 20/30/40/50 (CUDA 12.x) y AMD Radeon RX 7000/9000 (ROCm 7.2+).
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes; es un modelo puramente generativo de vídeo.

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen fija: el modelo produce clips de 49 fotogramas a 832×480 en unos 215 s de DiT total en una L4, adecuado para prototipado rápido de anuncios y stories.
- Prototipado de efectos visuales en ComfyUI: la integración con ComfyUI y el soporte de LoRA de estilo en tiempo de ejecución permiten iterar estilos sin recomprimir ni fusionar pesos.
- Animación de retratos y fotografías en GPU de consumo: con modo de experto único (12,37 GiB de pico en High-Noise), cabe en GPUs de 16 GB como la RTX 4080 o 5070 Ti para proyectos personales.
- Generación de fondos y transiciones en pipelines de edición: los 49 fotogramas a 1280×720 (18,10 GiB de pico) permiten crear planos de relleno en flujos de postproducción.
- Investigación en cuantización de modelos de difusión: el repositorio incluye un script de autoverificación `warpbit-verify` con comprobación de ancho de banda, útil para validar kernels de descompresión en distintas arquitecturas.
- Despliegue en servidores con GPU L4 o A10 de 24 GB: la ejecución dual-expert residente (18,96 GiB de pico) evita el intercambio por CPU entre expertos, reduciendo la latencia frente a esquemas con offload.
- Evaluación comparativa de calidad frente a BF16: las métricas VBench Core-4 publicadas permiten contrastar la pérdida de calidad de la cuantización frente a la referencia oficial de 20 pasos.

## Benchmarks y rendimiento

Calidad de vídeo (VBench Core-4, 832×480 × 49f), comparando WarpBit 4b + LoRA de 8 pasos frente a la referencia oficial BF16 de 20 pasos:

| Dimensión VBench | BF16 oficial (20 pasos) | WarpBit 4b + LoRA 8 pasos | Delta vs BF16 |
|---|---|---|---|
| Subject Consistency (↑) | 0,9830 | 0,9868 | +0,0038 |
| Motion Smoothness (↑) | 0,9834 | 0,9840 | +0,0006 |
| Aesthetic Quality (↑) | 0,7092 | 0,6980 | -0,0112 |
| Imaging Quality (↑) | 0,7172 | 0,7190 | +0,0018 |

Nota metodológica del autor: la ejecución WarpBit usa el flujo práctico de LoRA de aceleración de 8 pasos mientras la referencia usa 20 pasos BF16, por lo que las trayectorias de fotogramas difieren y se reportan dimensiones perceptuales VBench en lugar de PSNR píxel a píxel. La consistencia de recarga entre cargas repetidas es 0,0.

Rendimiento medido en NVIDIA L4 (24 GB):

| Configuración | Resolución / fotogramas | VRAM pico | Latencia por paso (High / Low) | Notas |
|---|---|---|---|---|
| Doble experto + doble LoRA residente | 832×480 × 49f (8 pasos) | 18,96 GiB (14,87 GiB residente) | 26,66 s / 27,14 s | Sin intercambio CPU entre expertos (215,2 s DiT total) |
| Experto único | 832×480 × 49f | 12,37 GiB (High) / 10,98 GiB (Low) | 26,71 s / 27,31 s | Cabe en GPUs de consumo de 16 GB |
| Experto único | 832×480 × 81f | 15,07 GiB (High) / 13,68 GiB (Low) | 48,59 s / 49,31 s | 391,6 s DiT total (8 pasos) |
| Experto único | 1280×720 × 49f | 18,10 GiB (High) / 16,71 GiB (Low) | 78,32 s / 79,47 s | 631,1 s DiT total (8 pasos) |

## Requisitos de hardware

- VRAM para doble experto residente: 18,96 GiB de pico (14,87 GiB residentes) en 832×480 × 49f; requiere GPU de 24 GB.
- VRAM para experto único: 12,37 GiB de pico en High-Noise para 832×480 × 49f; 15,07 GiB para 81f; 18,10 GiB para 1280×720 × 49f.
- GPU recomendadas: NVIDIA L4 (24 GB, usada en las mediciones), RTX 4090 / RTX 5090 para doble experto; RTX 4080, 5070 Ti o similares de 16 GB para experto único; AMD Radeon RX 7000/9000 con ROCm 7.2+.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores en modo de experto único, y en 24 GB con ambos expertos.
- Opciones de despliegue: runtime WarpBit con binarios nativos precompilados (CUDA 12.x y ROCm 7.2+), integración con ComfyUI y Diffusers; dispone de script `warpbit-verify` para autoverificación.
- Latencia y throughput medidos en L4: 26,66 s por paso de High-Noise y 27,14 s por paso de Low-Noise en doble experto residente; 215,2 s de DiT total para 8 pasos a 832×480 × 49f.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modalidad | Compresión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-WarpBit-4b-GGUF | 14.288.903.308 (doble experto 14B) | Vídeo imagen-a-vídeo, 832×480 a 1280×720 | GGUF WarpBit ~4 bpw (13,41 GiB combinados) | Apache-2.0 | Hugging Face, 179 descargas |
| Wan2.2-I2V-A14B (BF16 oficial) | 14B por experto | Vídeo imagen-a-vídeo, 20 pasos | BF16 sin cuantizar | Apache-2.0 | Hugging Face (Wan-AI) |
| Otras cuantizaciones GGUF de Wan2.2 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información disponible otros modelos cuantizados comparables de Wan2.2 con datos de rendimiento publicados.

## Limitaciones y advertencias

- La comparación VBench se realizó con distinto número de pasos (8 con LoRA frente a 20 en BF16), por lo que las diferencias no son puramente atribuibles a la cuantización.
- La cuantización a 3,82 bpw media puede degradar la calidad de detalle fino en escenas de alta frecuencia; el autor reporta una caída de -0,0112 en Aesthetic Quality frente a BF16.
- El modelo solo genera vídeo a partir de imagen; no soporta texto, razonamiento ni tool calling.
- No se dispone de información sobre sesgos, idiomas ni composición del dataset de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero los binarios nativos del runtime WarpBit se distribuyen gratuitamente solo para ejecutar modelos WarpBit públicos; para adaptaciones privadas el autor remite a servicios de adaptación personalizada.
- El software de ejecución (runtime WarpBit) y el modelo son componentes distintos: el checkpoint es Apache-2.0 y los binarios nativos tienen su propio NOTICE.
- El proyecto depende de un runtime de terceros (Lishu-Technologies/WarpBit) para ejecutar los GGUF WarpBit; no se garantiza compatibilidad con llama.cpp u otros runtimes GGUF genéricos.
- El repositorio tiene un número muy bajo de descargas y likes (179 y 1), lo que limita la validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-4b-GGUF
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Runtime WarpBit (repositorio): https://github.com/Lishu-Technologies/WarpBit
- Matriz de soporte de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE_SUPPORT.md
- Adaptadores LoRA en tiempo de ejecución: https://github.com/Lishu-Technologies/WarpBit/blob/main/python/warpbit_runtime/adapters.py
- Servicios de adaptación personalizada: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/SERVICES.md
- Aviso legal del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/NOTICE
