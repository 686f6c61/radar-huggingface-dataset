# Jugan1996/MiniMax-H3-Image-WarpBit-T2.5

## Resumen

MiniMax-H3-Image-WarpBit-T2.5 es una versión cuantizada del modelo de generación de imágenes MiniMax-H3-Image de MiniMax, publicado por el usuario Jugan1996 en colaboración con Lishu Technologies. Se trata de un transformer de difusión (DiT) de 33,1 mil millones de parámetros y 6 pasos de muestreo PDD, comprimido mediante la técnica WarpBit v0.6 (variante F2-X10) hasta un checkpoint de 9,446 GiB, lo que supone una reducción de 6,53 veces respecto a los 61,74 GiB en BF16 del modelo original. La cuantización se realiza sin calibración ni destilación (data-free), cubriendo el 99,75 % de los parámetros en los 50 bloques del transformer y 2 bloques de refinado.

La relevancia de esta ficha radica en que permite ejecutar un modelo de imagen de 33B en una única GPU de consumo de 12 GB (RTX 3060) con cero offload, logrando 10,58 GiB de VRAM pico y 13,25 s por pasada (aproximadamente 79,5 s para una generación completa de 1024×1024 en 6 pasos). El modelo está orientado a text-to-image con soporte para inglés y chino, y se distribuye bajo licencia Apache-2.0 para los pesos, aunque el runtime WarpBit tiene licencia dual AGPL-3.0/comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con 50 bloques de transformer y 2 bloques de refinado, muestreo PDD de 6 pasos |
| Parametros totales | 33,1B (33,13B segun la model card; 33,04B cuantizados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WarpBit v0.6 F2-X10, 2,25 bits por peso efectivos; 99,75 % de los lineales cuantizados (362 lineales) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit: AGPL-3.0 o licencia comercial |
| Formato de pesos | Shards compatibles con diffusers (9,446 GiB en disco); runtime WarpBit para carga |
| Tamano del repo | 10,1 GB |
| Modelo base | MiniMaxAI/MiniMax-H3-Image |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo subyacente es un Diffusion Transformer (DiT) de MiniMax con 33,1B de parámetros, diseñado para generación de imágenes en 6 pasos mediante muestreo PDD. La arquitectura incluye 50 bloques de transformer más 2 bloques de refinado, con matrices `adaln_proj` de gran tamaño (96768×2688 por bloque). Los bloques 0 y 1 se mantienen anclados en el formato H4-Chirp del esquema WarpBit para preservar estabilidad numérica.

La cuantización WarpBit v0.6 F2-X10 se aplica de forma data-free: no requiere conjunto de calibración ni destilación del modelo original. Se cuantizan 362 capas lineales que representan el 99,75 % de los parámetros (33,04B de 33,13B), reduciendo el checkpoint de 61,74 GiB en BF16 a 9,446 GiB. La fidelidad numérica se valida con una similitud coseno de 0,999834 frente al modelo BF16 en precisión FP16-acc. El text encoder y el VAE (`AutoencoderKLMiniMaxH3Image`) se mantienen sin cuantizar y deben cargarse desde el repositorio del modelo base.

## Capacidades

- Generación de imágenes text-to-image en resolución 1024×1024 con muestreo PDD de 6 pasos.
- Soporte multilingüe de prompts en inglés y chino.
- Ejecución en GPU de consumo de 12 GB sin offload (zero-offload).
- Compatibilidad con la librería diffusers mediante `MiniMaxH3ImageTransformer2DModel` y el pipeline `MiniMaxH3ImagePipeline`.
- Carga mediante runtime WarpBit (`load_warpbit_dit_into_module`) con aceleración FP16 (`set_dit_fast_fp16_acc`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido, al tratarse de un modelo de generación de imágenes.

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de 12 GB: el modelo permite ejecutar un DiT de 33B en una RTX 3060 con 10,58 GiB de VRAM pico, algo inviable con el checkpoint BF16 original que requiere 80 GB.
- Prototipado de pipelines text-to-image en entornos con presupuesto de hardware limitado: la reducción de 6,53× en tamaño de checkpoint facilita el despliegue en máquinas de desarrollo sin GPU de datacenter.
- Generación de ilustraciones y assets para aplicaciones en inglés y chino: el soporte bilingüe permite prompts en ambos idiomas sin cambiar de modelo.
- Investigación en cuantización de modelos de difusión: el modelo sirve como caso de estudio reproducible de cuantización data-free con métricas de fidelidad publicadas (coseno 0,999834).
- Integración en pipelines de diffusers: al ser compatible con `MiniMaxH3ImagePipeline`, se puede incorporar en flujos existentes de generación de imágenes basados en diffusers.
- Evaluación comparativa de calidad frente al modelo BF16: la telemetría publicada (13,25 s/pasada, ~79,5 s por generación completa) permite medir el coste de la cuantización en calidad y latencia.
- Despliegue en entornos con requisitos de licencia permisiva para los pesos (Apache-2.0), teniendo en cuenta las condiciones del runtime WarpBit.

## Benchmarks y rendimiento

| Metrica | BF16 original (33,1B) | WarpBit-H4 (4,125 b/w) | WarpBit-T2.5 (v6_f2_x10) |
|---|---|---|---|
| Tamano de checkpoint | 61,74 GiB | 16,020 GiB (3,85×) | 9,446 GiB (6,53×) |
| VRAM residente / pico (RTX 3060) | OOM | Requiere GPU de 24 GB | 9,54 GiB / 10,58 GiB |
| Pasada unica 1024×1024 | OOM | No disponible | 13,25 s/pasada |
| Generacion completa 6 pasos PDD | OOM | No disponible | ~79,5 s |
| Similitud coseno FP16-acc vs BF16 | — | No disponible | 0,999834 |
| Lineales cuantizados / cobertura | — | 362 (99,75 %) | 362 (99,75 %) |
| Calibracion / destilacion | — | Ninguna (data-free) | Ninguna (data-free) |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,54 GiB residente y 10,58 GiB pico en RTX 3060 12 GB con precisión FP16-acc y zero-offload.
- GPU recomendadas: NVIDIA RTX 3060 12 GB (verificado); el checkpoint BF16 original requiere 80 GB (H100). La variante WarpBit-H4 de 16,02 GiB está pensada para GPU de 24 GB (RTX 4090, RTX 3090).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores con al menos 12 GB de VRAM.
- Opciones de despliegue: runtime WarpBit (repositorio Lishu-Technologies/WarpBit) con integración en diffusers; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI al tratarse de un modelo de difusión.
- Latencia y throughput estimados: 13,25 s por pasada de 1024×1024 y aproximadamente 79,5 s para la generación completa de 6 pasos PDD en una RTX 3060 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano checkpoint | VRAM minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image (BF16) | 33,1B | 61,74 GiB | 80 GB (H100) | Apache-2.0 | Hugging Face (MiniMaxAI) |
| MiniMax-H3-Image-WarpBit-H4 | 33,1B | 16,020 GiB | 24 GB | Apache-2.0 (pesos) | Hugging Face (Jugan1996) |
| MiniMax-H3-Image-WarpBit-T2.5 | 33,1B | 9,446 GiB | 12 GB | Apache-2.0 (pesos) | Hugging Face (Jugan1996) |

No se dispone de datos de benchmarks de calidad de imagen para comparar frente a otros modelos de la misma categoría; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización a 2,25 bits por peso introduce pérdida de calidad frente al BF16 original; la similitud coseno de 0,999834 es una métrica de fidelidad numérica, no una garantía de calidad visual equivalente.
- No se han publicado evaluaciones de calidad de imagen (FID, CLIP score, evaluaciones humanas) en la información disponible.
- El modelo base está orientado a prompts en inglés y chino; el rendimiento en otros idiomas no está documentado.
- Los pesos heredan la licencia Apache-2.0 del modelo base, pero el runtime WarpBit y sus kernels CUDA tienen licencia dual AGPL-3.0 o comercial; el uso en producción puede requerir licencia comercial de Lishu Technologies.
- El text encoder y el VAE no están incluidos en el checkpoint cuantizado y deben cargarse desde el repositorio del modelo base, lo que añade dependencias y VRAM adicional no contabilizada en las cifras de la model card.
- Es una cuantización de terceros no afiliada ni respaldada por MiniMax.
- No se documentan sesgos conocidos del modelo base en la información proporcionada.
- El modelo está diseñado para 6 pasos PDD; cambiar el número de pasos o el muestreador puede degradar la calidad de forma no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-T2.5
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Variante WarpBit-H4: https://huggingface.co/Jugan1996/MiniMax-H3-Image-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/MiniMax-H3-Image-WarpBit-T2.5
