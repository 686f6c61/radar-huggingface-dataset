# Jugan1996/MiniMax-H3-Image-WarpBit-T2.5

## Resumen

MiniMax-H3-Image-WarpBit-T2.5 es una versión cuantizada del modelo de difusión de imágenes MiniMax-H3-Image (33.1B parámetros, arquitectura DiT) desarrollada por el usuario Jugan1996 mediante la herramienta WarpBit v0.6 de Lishu-Technologies. El objetivo es permitir la inferencia de un modelo de generación de imágenes de gran escala en GPUs de consumo: reduce el checkpoint BF16 de 61.74 GiB a 9.446 GiB, lo que permite ejecutarlo en una única RTX 3060 de 12 GB sin offloading.

La cuantización es de tipo data-free (sin calibración ni destilación), aplicada sobre el 99.75% de los parámetros lineales (362 capas de los 50 bloques transformer y 2 bloques refiner, incluyendo las matrices `adaln_proj` de 96768×2688). El modelo base es un DiT de generación texto-a-imagen con muestreo PDD de 6 pasos, y esta versión mantiene una similitud coseno de 0.999834 frente a la salida BF16 en precisión FP16.

Es relevante porque demuestra que modelos de imagen de más de 30B parámetros pueden desplegarse en hardware de gama media mediante cuantización agresiva (2.25 bits efectivos), a costa de una licencia del runtime (AGPL-3.0 o comercial) que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), 50 bloques transformer + 2 bloques refiner, muestreo PDD de 6 pasos |
| Parametros totales | 33.1B (33.13B), de los cuales 33.04B cuantizados (99.75%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 `v6_f2_x10`, 2.25 bits efectivos, data-free (sin calibración ni destilación); checkpoint de 9.446 GiB desde 61.74 GiB BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 en los pesos (derivados del modelo base); runtime WarpBit dual AGPL-3.0 / comercial |
| Formato de pesos | safetensors (carga mediante `diffusers` y el runtime WarpBit) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un Diffusion Transformer (DiT) de 33.1B parámetros para generación texto-a-imagen, con 50 bloques transformer y 2 bloques refiner, y un esquema de muestreo PDD de 6 pasos. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento con WarpBit v0.6 sobre las capas lineales, incluyendo las matrices `adaln_proj` de 96768×2688 por bloque, manteniendo los bloques 0 y 1 en el formato H4-Chirp. El text encoder y el VAE (`AutoencoderKLMiniMaxH3Image`) se mantienen sin cuantizar y deben cargarse desde el repositorio del modelo base.

La innovación principal es la cuantización data-free: no requiere dataset de calibración ni proceso de destilación, y alcanza una cobertura del 99.75% de los parámetros lineales. La inferencia usa acumulación FP16 (`set_dit_fast_fp16_acc(True)`), con una similitud coseno de 0.999834 frente a la salida BF16. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución 1024×1024 con muestreo PDD de 6 pasos.
- Ejecución en GPUs de consumo de 12 GB (RTX 3060 verificada) sin offloading, con 10.58 GiB de VRAM pico.
- Compresión 6.53× respecto al checkpoint BF16 con cobertura de cuantización del 99.75%.
- Soporte de los idiomas inglés y chino en los prompts.
- Integración con `diffusers` mediante `MiniMaxH3ImageTransformer2DModel` y el runtime WarpBit.
- Compatibilidad con el ecosistema de pesos del modelo base (text encoder y VAE sin cuantizar).
- No se documentan capacidades de tool calling, agentes, visión o audio.

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de 12 GB: el modelo cabe en una RTX 3060 con 10.58 GiB de VRAM pico, lo que permite generar imágenes 1024×1024 en aproximadamente 79.5 segundos por imagen completa de 6 pasos.
- Prototipado de pipelines texto-a-imagen en entornos con presupuesto de hardware limitado: al reducir el checkpoint a 9.446 GiB, se puede desplegar en máquinas de desarrollo sin GPU de 80 GB.
- Evaluación de técnicas de cuantización extrema: sirve como referencia para comparar la pérdida de calidad (coseno 0.999834) frente al modelo BF16 en tareas de investigación sobre compresión de DiT.
- Generación de imágenes en inglés y chino para aplicaciones de marketing o contenido localizado, aprovechando el soporte bilingüe del modelo base.
- Despliegue en entornos de demostración o investigación donde se requiera un modelo de imagen de gran escala sin acceso a clústeres de GPU.
- Integración en flujos de trabajo con `diffusers` para experimentación con el pipeline `MiniMaxH3ImagePipeline`, cargando el transformer cuantizado y el resto de componentes desde el modelo base.

## Benchmarks y rendimiento

| Metrica | Upstream BF16 (33.1B) | WarpBit-H4 (4.125 b/w) | Este build (WarpBit-T2.5) |
|---|---|---|---|
| Tamano del checkpoint | 61.74 GiB (requiere H100 80 GB) | 16.020 GiB (3.85×, cabe en 24 GB) | 9.446 GiB (6.53×, cabe en 12 GB) |
| VRAM residente / pico (RTX 3060) | OOM | requiere GPU de 24 GB | 9.54 GiB / 10.58 GiB (zero-offload) |
| Pasada unica 1024×1024 | OOM | no disponible | 13.25 s/pass (FP16-acc) |
| 6 pasos PDD completos | OOM | no disponible | ~79.5 s en RTX 3060 12 GB |
| Similitud coseno FP16 vs BF16 | — | no disponible | 0.999834 |
| Lineales cuantizados / cobertura | — | 362 (99.75%) | 362 (33.04B / 33.13B = 99.75%) |
| Calibracion / destilacion | — | ninguna (data-free) | ninguna (data-free) |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9.54 GiB residente y 10.58 GiB pico en inferencia con FP16-acc.
- GPU verificada: NVIDIA RTX 3060 de 12 GB, sin offloading.
- GPU recomendadas: RTX 3060 12 GB (mínimo verificado); para la variante H4 de 4.125 b/w se requiere una GPU de 24 GB (RTX 3090, RTX 4090).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores con al menos 12 GB de VRAM.
- Opciones de despliegue: runtime WarpBit (repositorio GitHub de Lishu-Technologies) con `diffusers`; el text encoder y el VAE se cargan desde el modelo base.
- Latencia y throughput: 13.25 s por pasada a 1024×1024; aproximadamente 79.5 s para la generación completa de 6 pasos PDD en RTX 3060 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Image-WarpBit-T2.5 | 33.1B (2.25 bits efectivos) | no disponible | apache-2.0 (pesos) + AGPL-3.0/comercial (runtime) | Hugging Face, ModelScope |
| MiniMax-H3-Image (BF16) | 33.1B | no disponible | según modelo base | Hugging Face |
| MiniMax-H3-Image-WarpBit-H4 | 33.1B (4.125 b/w) | no disponible | apache-2.0 (pesos) + AGPL-3.0/comercial (runtime) | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de generación de imágenes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2.25 bits efectivos puede degradar la calidad de imagen en casos no cubiertos por la métrica de similitud coseno; no se han publicado evaluaciones perceptuales (FID, CLIP) en la información disponible.
- El runtime WarpBit está licenciado bajo AGPL-3.0 o licencia comercial; el uso en producción puede requerir la licencia comercial de Lishu-Technologies.
- Los pesos se derivan del modelo base MiniMax-H3-Image y quedan sujetos a la licencia del upstream, que debe verificarse antes de uso comercial.
- El text encoder y el VAE no están incluidos en este repositorio y deben cargarse desde el modelo base, lo que añade dependencias externas.
- Solo se documentan los idiomas inglés y chino; el rendimiento en otros idiomas no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; se heredan los del modelo base.
- La latencia de ~79.5 s por imagen en RTX 3060 puede ser limitante para aplicaciones interactivas o de alto throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-T2.5
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Variante H4: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-H4
- GitHub WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Arquitectura WarpBit v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Licencia AGPL-3.0: https://github.com/Lishu-Technologies/WarpBit/blob/main/LICENSE
- ModelScope: https://modelscope.cn/models/jugan96/MiniMax-H3-Image-WarpBit-T2.5
