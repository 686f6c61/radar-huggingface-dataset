# jstarks/Wan2.2-T2V-14B-4070Ti-Weight-Space-Programming

## Resumen

Wan2.2-T2V-14B-4070Ti-Weight-Space-Programming es una redistribución en formato GGUF del modelo de generación de vídeo texto-a-vídeo Wan 2.2 T2V 14B, publicada por el usuario jstarks sobre los pesos de Wan-AI/Wan2.2-T2V-A14B y el repackaging de Comfy-Org/Wan-2.2. El objetivo es permitir la inferencia completa en GPU de 12 GB de VRAM (RTX 4070 Ti) mediante cuantización mixta Q4_K/Q5_K guiada por matriz de importancia (imatrix) y técnicas de programación en espacio de pesos (WSP), sin necesidad de cargar LoRAs en tiempo de ejecución.

El modelo mantiene la arquitectura MoE de dos expertos (HighNoise y LowNoise) del Wan 2.2 original, pero con los LoRA de destilación LightX2V v1.1 de 4 pasos fusionados en FP32 antes de cuantizar, lo que reduce la generación de 40 pasos a 4 pasos con CFG 1.0. Cada experto ocupa 8,1391 GiB en disco, lo que permite tener ambos residentes en GPU con un pico medido de 10.087 MiB para clips de 832x480 y 21 fotogramas.

Es relevante ahora porque demuestra que es posible ejecutar modelos de vídeo de 14B parámetros en GPUs de consumo de gama media-alta mediante una combinación de cuantización sensible a la importancia, fusión de LoRA y ajustes de atención cruzada, con métricas de calidad (VBench-64) publicadas y reproducibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) MoE con dos expertos (HighNoise y LowNoise), bloques de atención cruzada y modulación adaLN |
| Parámetros totales | 14B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (modelo texto-a-vídeo, no de contexto textual) |
| Tipos de cuantización | GGUF Q4_K_M mixto con proyecciones sensibles en Q5_K (110/400) y capas críticas en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: HighNoise y LowNoise) |

## Arquitectura y entrenamiento

El modelo parte de Wan 2.2 T2V A14B, un diffusion transformer con dos expertos MoE (HighNoise y LowNoise) que se reparten el proceso de denoising según el nivel de ruido (sigma >= 0.875 para HighNoise, sigma < 0.875 para LowNoise). Sobre esa base, jstarks aplica tres transformaciones: fusión en FP32 de los LoRA LightX2V v1.1 de destilación a 4 pasos (r=64, 400 capas lineales por experto), cuantización mixta Q4_K/Q5_K guiada por imatrix y sensibilidad de 40 bloques, y programación en espacio de pesos (WSP) con actualizaciones de forma cerrada Woodbury en las proyecciones k y v de atención cruzada de los bloques 0 a 39.

La WSP suprime 16 conceptos de artefactos, desenfoque y congelación manteniendo 64 prompts neutros en el subespacio nulo derecho, con ratios de fuga máximos de 0,001956 (HighNoise) y 0,002121 (LowNoise). Además, se ajusta la modulación adaLN (gate_msa x1.06 en High, gate_msa x1.02 y gate_mlp x1.06 en Low) mediante un barrido de desarrollo con 4 prompts. El resultado son dos ficheros GGUF de 8,1391 GiB cada uno que caben íntegros en 12 GB de VRAM.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en resolución 832x480 y 21 fotogramas a 16 fps.
- Generación en 4 pasos de denoising con CFG 1.0, shift 5.0 y sampler euler/simple.
- Reparto automático entre expertos HighNoise (pasos 0-2) y LowNoise (pasos 2-4) según el nivel de sigma.
- Sin necesidad de LoRAs externos en tiempo de ejecución (LightX2V ya fusionado).
- Compatible con ComfyUI mediante el nodo Unet Loader (GGUF) del proyecto ComfyUI-GGUF.
- Soporte de prompts de texto libres (no se documenta tool calling, agentes ni capacidades multimodales adicionales).
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Generación de vídeo en estaciones de trabajo con RTX 4070 Ti: el modelo cabe completo en 12 GB de VRAM (pico de 10.087 MiB), lo que permite generar clips de 21 fotogramas a 832x480 en aproximadamente 32 segundos por clip sin recurrir a offloading a CPU.
- Prototipado rápido de ideas audiovisuales: al reducir la inferencia a 4 pasos con CFG 1.0, se pueden iterar decenas de prompts en pocos minutos para explorar conceptos antes de pasar a un modelo de mayor calidad o a un render final.
- Integración en pipelines de ComfyUI: al ser ficheros GGUF compatibles con ComfyUI-GGUF, se pueden encadenar con nodos de upscaling, interpolación o postprocesado dentro de un flujo de trabajo existente.
- Creación de contenido para redes sociales: la combinación de 21 fotogramas a 16 fps y 832x480 encaja con clips cortos verticales u horizontales para plataformas sociales, con coste de cómputo bajo por clip.
- Evaluación comparativa de técnicas de cuantización: el repositorio publica métricas de tres brazos (baseline, imatrix+Q5_K y WSP final), lo que lo convierte en una referencia útil para investigar el impacto de la cuantización mixta en modelos de difusión.
- Docencia y experimentación en GPUs de consumo: permite a investigadores sin acceso a A100/H100 reproducir experimentos de generación de vídeo con un modelo de 14B y métricas VBench publicadas.
- Generación de clips de previsualización en pipelines de producción: como paso intermedio de bajo coste antes de renderizar con un modelo de mayor resolución o más pasos.

## Benchmarks y rendimiento

Resultados del brazo final (Arm 2: WSP + ModB) frente a los brazos intermedios, medidos en RTX 4070 Ti con 832x480, 21 fotogramas y 4 pasos:

| Métrica | Arm 0: Baseline Q4_K | Arm 1: imatrix + Q5_K | Arm 2: Final (WSP + ModB) |
|---|---|---|---|
| Tamaño GGUF por experto | 7,8034 GiB | 8,1391 GiB | 8,1391 GiB |
| VRAM pico (832x480, 21f) | 9.743 MiB | 10.087 MiB | 10.087 MiB |
| Velocidad (s/clip) | 31,22 s | 32,10 s | 32,89 s |
| CLIP Text-Video Alignment | 0,3532 | 0,3501 | 0,3519 |
| Consistencia temporal | 0,9805 | 0,9820 | 0,9816 |
| Amplitud de movimiento | 0,0329 | 0,0318 | 0,0318 |
| Nitidez Laplaciana | 0,007175 | 0,006711 | 0,007638 |

Evaluación VBench-64 (split estratificado limit=64, 832x480, 21 fotogramas a 16 fps, 4 pasos, CFG 1.0, shift 5.0, seed 42, 30,83 s/clip, 10.087 MiB VRAM pico):

| Dimensión | Puntuación |
|---|---|
| VBench-64 Quality Score (media de 7 dimensiones) | 82,63 % |
| Overall Consistency | 22,86 % |
| subject_consistency | 97,82 % |
| background_consistency | 97,35 % |
| temporal_flickering | 96,78 % |
| motion_smoothness | 98,45 % |
| dynamic_degree | 40,62 % |
| aesthetic_quality | 67,18 % |
| imaging_quality | 68,89 % |

Nota del autor: el split limit=64 es estratificado y no debe extrapolarse al leaderboard completo de VBench (946 prompts).

## Requisitos de hardware

- VRAM estimada para inferencia: 10.087 MiB de pico medidos en RTX 4070 Ti para 832x480 y 21 fotogramas con ambos expertos cargados.
- GPU recomendadas: RTX 4070 Ti (12 GB) como objetivo de diseño; GPUs con 12 GB o más de VRAM deberían poder ejecutarlo; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti (12 GB) según las mediciones del autor.
- Opciones de despliegue: ComfyUI con el nodo Unet Loader (GGUF) del proyecto ComfyUI-GGUF; requiere además umt5_xxl_fp8_e4m3fn_scaled.safetensors como text encoder y wan_2.1_vae.safetensors como VAE.
- Latencia y throughput estimados: 32,89 s/clip en el brazo final y 30,83 s/clip en la evaluación VBench-64, ambos en RTX 4070 Ti con 4 pasos.
- Tamaño en disco: 17,5 GB para el repositorio completo (dos ficheros GGUF de 8,1391 GiB más assets).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-14B-4070Ti-WSP (este) | 14B (MoE 2 expertos) | 832x480, 21 fotogramas | GGUF Q4_K/Q5_K mixto | Apache-2.0 | Hugging Face, 669 descargas |
| Wan-AI/Wan2.2-T2V-A14B | 14B | No disponible en la información | Pesos originales | Apache-2.0 | Hugging Face (modelo base) |
| Comfy-Org/Wan-2.2 | 14B | No disponible en la información | fp8_scaled + LoRA LightX2V | Apache-2.0 | Hugging Face (repackaging) |

No se dispone de datos comparativos con otros modelos de texto-a-vídeo de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al derivar de Wan 2.2, hereda los sesgos del modelo base.
- Riesgo de alucinación: como modelo generativo de vídeo, puede producir contenido visual incoherente con el prompt; la puntuación de Overall Consistency en VBench-64 es de 22,86 %, lo que indica una alineación semántica limitada.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; el text encoder es umt5_xxl, pero no se especifica cobertura lingüística.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución; deben respetarse las licencias de los modelos base (Wan-AI y Comfy-Org).
- Caveats para producción: las métricas VBench-64 provienen de un split estratificado de 64 prompts y no son extrapolables al leaderboard completo; la calidad de imagen (aesthetic_quality 67,18 %, imaging_quality 68,89 %) es moderada; el modelo está optimizado para 4 pasos, por lo que no se recomienda aumentar pasos sin reajustar.
- No adjuntar los LoRA LightX2V de nuevo: ya están fusionados en los pesos; hacerlo degradaría la generación.
- El recuento de parámetros de 14B no está verificado según la propia información de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/Wan2.2-T2V-14B-4070Ti-Weight-Space-Programming
- Modelo base Wan-AI/Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repackaging Comfy-Org/Wan-2.2: https://huggingface.co/Comfy-Org/Wan-2.2
- ComfyUI-GGUF (city96): https://github.com/city96/ComfyUI-GGUF
