# Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5

## Resumen

Wan2.2-T2V-A14B-WarpBit-T2.5 es una versión cuantizada del modelo de generación de vídeo texto-a-vídeo Wan2.2-T2V-A14B, publicada por el usuario Jugan1996. Se trata de un modelo de difusión basado en arquitectura DiT (Diffusion Transformer) con estructura MoE de doble experto de 14B parámetros cada uno (27B totales en BF16), comprimido mediante la técnica WarpBit-T2.5 a 2.625 bits por peso. El resultado es una reducción de 53,2 GiB en BF16 a 9,47 GiB totales (4,80 GiB por experto), lo que permite ejecutar un modelo de vídeo de 27B en GPUs de consumo con 8 GB de VRAM.

La relevancia de esta ficha radica en que demuestra la viabilidad de desplegar modelos generativos de vídeo de gran escala en hardware de consumo mediante cuantización extrema, con una verificación en vivo sobre una RTX 3060 de 12 GB que alcanza un pico de 7,10 GiB de VRAM sin offload por bloques a CPU. El repositorio ocupa 5,1 GB y se distribuye bajo licencia Apache-2.0, aunque el runtime WarpBit y sus kernels CUDA tienen licencia AGPL-3.0 con doble licencia comercial.

No se dispone de información sobre los idiomas soportados ni de resultados de benchmarks publicados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con MoE de doble experto (dual-14B) |
| Parámetros totales | 27B (BF16, dos expertos de 14B) |
| Parámetros activos | no disponible (estructura dual-expert, no se especifica el enrutamiento) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | WarpBit-T2.5 (2.625 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); runtime WarpBit: AGPL-3.0 + comercial dual |
| Formato de pesos | no disponible (repo de 5,1 GB; se referencia `./transformer` y `./transformer_2`) |

## Arquitectura y entrenamiento

El modelo base es Wan2.2-T2V-A14B, un generador de vídeo texto-a-vídeo construido sobre una arquitectura DiT (Diffusion Transformer) con una estructura Mixture-of-Experts de dos expertos de 14B parámetros cada uno, sumando 27B en precisión BF16. La versión publicada aquí aplica la cuantización WarpBit-T2.5, que reduce los pesos a 2.625 bits, logrando una compresión de 6,0× respecto a BF16 (de 53,2 GiB a 9,47 GiB totales, 4,80 GiB por experto).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la propia cuantización WarpBit-T2.5, que permite ejecutar el modelo sin offload por bloques a CPU y con un pico de 7,10 GiB de VRAM en una RTX 3060 de 12 GB. El runtime WarpBit incluye kernels CUDA propios y se distribuye por separado del repositorio de pesos.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video).
- Generación de vídeo de alta resolución mediante un modelo de difusión DiT de 27B parámetros.
- Ejecución en GPUs de consumo gracias a la cuantización extrema (2.625 bits).
- Integración con ComfyUI (etiqueta `comfyui` y quickstart "Zero-Compile Windows ComfyUI").
- Integración con Diffusers mediante el runtime WarpBit.
- Soporte de doble checkpoint (`--high-ckpt` y `--low-ckpt`) para los dos expertos.
- No se dispone de información sobre tool calling, agentes, modo thinking, visión, audio ni capacidades multilingües.

## Casos de uso

- Generación de vídeo texto-a-vídeo en estaciones de trabajo con GPU de consumo: el modelo permite crear clips a partir de prompts de texto en una RTX 3060 de 12 GB con un pico de 7,10 GiB de VRAM, lo que lo hace adecuado para prototipado y creación de contenido sin acceso a clústeres.
- Prototipado rápido de pipelines de vídeo generativo: al caber en GPUs de 8 GB, se puede iterar sobre prompts y parámetros de muestreo en portátiles, reduciendo el coste de experimentación frente a modelos de vídeo que requieren A100/H100.
- Integración en flujos de ComfyUI: la etiqueta `comfyui` y el quickstart para Windows sin compilación permiten incorporar el modelo a grafos de nodos para generación de vídeo dentro de estudios de creación visual.
- Investigación en cuantización extrema: el modelo sirve como caso de estudio para evaluar la calidad de la generación de vídeo a 2.625 bits frente a BF16, comparando el impacto de la compresión en la fidelidad temporal y espacial.
- Despliegue en entornos con restricciones de memoria: entornos con GPUs de 8-12 GB pueden ejecutar un modelo de 27B sin offload por bloques a CPU, lo que simplifica la infraestructura y reduce la latencia asociada al trasvase de memoria.
- Evaluación comparativa de runtimes: al requerir el runtime WarpBit (AGPL-3.0 + comercial), permite comparar su rendimiento y huella de VRAM frente a otras soluciones de cuantización en la misma tarea de texto-a-vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de compresión y memoria: 6,0× de compresión (53,2 GiB BF16 a 9,47 GiB totales, 4,80 GiB por experto) y un pico de 7,10 GiB de VRAM verificado en vivo en una RTX 3060 de 12 GB, sin offload por bloques a CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,10 GiB de pico verificados en RTX 3060 de 12 GB con la cuantización WarpBit-T2.5; ejecutable en GPUs de 8 GB según el autor.
- GPU recomendadas: RTX 3060 de 12 GB (verificada en vivo); GPUs de 8 GB (portátiles) según el autor; no se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs de 8-12 GB según la model card.
- Opciones de despliegue: runtime WarpBit (repositorio Lishu-Technologies/WarpBit), Diffusers, ComfyUI en Windows sin compilación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B-WarpBit-T2.5 | 27B (MoE dual-14B) | no disponible | WarpBit-T2.5 (2.625 bits) | Apache-2.0 (pesos); runtime AGPL-3.0/comercial | Hugging Face (repo de 5,1 GB) |
| Wan2.2-T2V-A14B (BF16 original) | 27B (MoE dual-14B) | no disponible | BF16 (53,2 GiB) | no disponible en esta información | no disponible en esta información |
| Alternativas de texto-a-vídeo de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 2.625 bits puede degradar la calidad de la generación de vídeo frente al modelo BF16; no se han publicado evaluaciones de calidad en la información disponible.
- No se dispone de información sobre sesgos conocidos del modelo base ni de la versión cuantizada.
- Riesgo de alucinación visual y de inconsistencias temporales inherente a los modelos de difusión de vídeo; no cuantificado en la información disponible.
- No se dispone de información sobre limitaciones de contexto, resolución máxima, duración de vídeo ni idiomas soportados.
- Restricciones de licencia: los pesos son Apache-2.0, pero el runtime WarpBit y sus kernels CUDA son AGPL-3.0 con doble licencia comercial; el uso en producción puede requerir licencia comercial de WarpBit (contacto: founder@lishudijun.com).
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validación comunitaria.
- El modelo requiere el runtime WarpBit para su ejecución, lo que añade una dependencia externa y un posible coste de licencia para uso empresarial.
- No se dispone de información sobre latencia, throughput ni estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5
- Runtime WarpBit (GitHub): https://github.com/Lishu-Technologies/WarpBit
- Contacto comercial WarpBit: founder@lishudijun.com
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos ni repositorios adicionales.
