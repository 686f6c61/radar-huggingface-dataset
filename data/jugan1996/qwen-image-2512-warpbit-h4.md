# Jugan1996/Qwen-Image-2512-WarpBit-H4

## Resumen

Qwen-Image-2512-WarpBit-H4 es un checkpoint pre-cuantizado del modelo de generación de imágenes texto-a-imagen Qwen-Image-2512 de Alibaba, publicado por el usuario Jugan1996 (Lishu Technologies). El modelo base es un MMDiT (Multimodal Diffusion Transformer) de aproximadamente 20.000 millones de parámetros, y esta variante aplica la técnica de cuantización WarpBit-H4 de 4,125 bits para reducir el transformer de 38,06 GiB en BF16 a 9,95 GiB, una reducción del 73,9%.

El objetivo del proyecto es hacer viable la inferencia de un modelo de difusión de gran tamaño en una única GPU de consumo de 12 GB (RTX 3060) sin offload de bloques a CPU. Para ello se combina la cuantización de pesos con una intervención quirúrgica sobre el bloque 0 del transformer (un "outlier gate surgery" de +78 MiB) que elimina artefactos de rejilla de 16 píxeles en la piel.

Es relevante porque demuestra que técnicas de cuantización agresivas, combinadas con correcciones específicas de capas críticas, pueden llevar modelos de generación de imágenes de gama alta a hardware de consumo, manteniendo una similitud coseno de 0,9969 frente al BF16 original en el paso fino de denoising.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MMDiT (Multimodal Diffusion Transformer) |
| Parámetros totales | ~20.000 millones (modelo base Qwen-Image-2512) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no aplica ventana de texto) |
| Tipos de cuantización | WarpBit-H4 (4,125 bits); existe variante T2.5-X10 de 8 GB |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | diffusers (transformer pre-cuantizado), compatible con ComfyUI |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2512 emplea una arquitectura MMDiT, un transformer de difusión multimodal con bloques de atención y modulación condicionada por el paso de tiempo (timestep embedding) y por la condición de texto. Esta variante no reentrena el modelo: parte de los pesos BF16 originales y aplica cuantización WarpBit-H4 de 4,125 bits sobre el transformer, manteniendo el resto del pipeline (VAE, text encoder) según el modelo base.

La innovación técnica principal es la "Block-0 outlier gate surgery": se preservan en mayor precisión (+78 MiB, 0,28% del total) los pesos de `transformer_blocks.0.img_mod.1`, porque un pico de 400× en un solo canal de `silu(temb)` (valor 474,0) amplificaba el error de cuantización de `gate1` del bloque 0 en un 620%, generando rejillas de 16×16 píxeles en la piel. Con la corrección, la similitud coseno en t=0,05 pasa de 0,501 a 0,9969. Además, se usa una ruta nativa BF16 FWHT + GEMM que evita el underflow de rango dinámico de FP16 en activaciones profundas del MMDiT y acelera la generación un 21%. No se dispone de información sobre el dataset de entrenamiento del modelo base en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones de hasta 1024×1024 (y presumiblemente superiores, no confirmado).
- Comprensión de prompts en inglés y chino.
- Ejecución en una única GPU de 12 GB sin offload de bloques a CPU.
- Integración con diffusers y con ComfyUI (soporte zero-compile en Windows).
- Variante de 8 GB (T2.5-X10) para GPUs más modestas.
- No se documentan capacidades de edición de imagen, inpainting, tool calling ni agentes; es un modelo puramente de síntesis de imagen.

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de 12 GB: el modelo permite ejecutar un MMDiT de 20B en una RTX 3060 sin offload, ideal para estudios pequeños o desarrolladores individuales que no disponen de A100/H100.
- Prototipado rápido de pipelines de difusión: al caber en 12 GB, se puede iterar sobre prompts y parámetros en local antes de escalar a hardware mayor.
- Creación de contenido gráfico para blogs y documentación técnica: generación de ilustraciones 1024×1024 con prompts en inglés o chino, con latencia de ~259 s por imagen de 28 pasos en RTX 3060.
- Despliegue en ComfyUI para flujos de trabajo nodales: la compatibilidad con ComfyUI sin compilación permite integrar el modelo en pipelines visuales existentes en Windows.
- Evaluación de técnicas de cuantización: sirve como referencia práctica para investigadores que estudien el impacto de cuantización de 4 bits en modelos de difusión y las correcciones de capas outlier.
- Generación bilingüe inglés/chino: útil para equipos que produzcan material gráfico para mercados de habla china e inglesa con un solo modelo.
- Investigación en eficiencia de memoria: el checkpoint y su informe de benchmarks permiten reproducir experimentos de reducción de VRAM en difusión.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 3060 12 GB, sin offload de bloques a CPU):

| Métrica | BF16 original | WarpBit-H4 (12 GB) | WarpBit T2.5-X10 (8 GB) |
|---|---|---|---|
| Tamaño del transformer | 38,06 GiB | 9,95 GiB (-73,9%) | 7,30 GiB (-80,8%) |
| VRAM pico denoise 1024×1024 | OOM (requiere 40 GB+) | 10,70 GiB | 8,06 GiB |
| Similitud coseno paso fino (t=0,05) | 1,0000 | 0,9969 | 0,9960 |
| Ratio FFT rejilla 16px en cara | Baseline | 1,02× (sin rejilla) | 0,83× (sin rejilla) |
| Latencia 28 pasos (RTX 3060) | — | 259,2 s (-21% vs T2.5-X10) | 312,5 s |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,70 GiB en pico para 1024×1024 con 28 pasos (sin offload); el checkpoint ocupa 9,95 GiB en disco.
- GPU recomendadas: RTX 3060 12 GB (verificado), cualquier GPU con ≥12 GB (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo de 12 GB; existe variante de 8 GB (T2.5-X10) para GPUs de 8 GB.
- Opciones de despliegue: diffusers con el runtime WarpBit (requiere instalar Lishu-Technologies/WarpBit), ComfyUI (soporte zero-compile en Windows).
- Latencia: 259,2 s por imagen de 28 pasos a 1024×1024 en RTX 3060. Throughput no disponible para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2512-WarpBit-H4 | ~20B (4,125 bits) | 1024×1024 | Apache-2.0 (pesos) + AGPL-3.0/comercial (runtime) | Hugging Face, ModelScope |
| Qwen-Image-2512 (BF16) | ~20B | 1024×1024 | Apache-2.0 | Hugging Face |
| WarpBit T2.5-X10 | ~20B (8 GB) | 1024×1024 | Apache-2.0 (pesos) + AGPL-3.0/comercial (runtime) | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos de difusión de la misma categoría (por ejemplo, FLUX o Stable Diffusion 3.5); no disponible.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta soporte de castellano.
- La cuantización a 4,125 bits introduce una pérdida de fidelidad medible (similitud coseno 0,9969 frente a 1,0000 en BF16); puede haber degradación en detalles finos no capturados por la métrica.
- El runtime WarpBit está bajo AGPL-3.0 para uso gratuito; el uso comercial en productos propietarios o servicios API requiere licencia comercial de pago.
- La corrección de outliers se limita al bloque 0; no se documenta si otros bloques presentan artefactos similares en prompts distintos.
- Riesgo de alucinación visual y sesgos del modelo base Qwen-Image-2512 no documentados en esta ficha.
- Requiere instalar el paquete WarpBit desde GitHub; no es un checkpoint estándar de diffusers sin ese runtime.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen-Image-2512-WarpBit-H4
- ModelScope: https://modelscope.cn/models/jugan96/Qwen-Image-2512-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2512
- Contacto comercial: founder@lishudijun.com
