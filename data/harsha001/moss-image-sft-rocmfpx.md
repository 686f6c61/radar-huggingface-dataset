# Harsha001/MOSS-Image-SFT-ROCmFPX

## Resumen

MOSS-Image-SFT-ROCmFPX es una cuantización en formato GGUF del transformer de difusión de 5B parámetros de OpenMOSS-Team/MOSS-Image-SFT, publicada por el usuario Harsha001. El archivo emplea el formato `Q8_0_ROCMFPX`, una variante de 8 bits desarrollada por el proyecto ROCmFPX para ejecutar modelos GGUF en GPU AMD mediante kernels propios integrados en un fork de ggml. El modelo resuelve la generación de imágenes texto-a-imagen en entornos AMD con ROCm, un ecosistema donde las cuantizaciones GGUF estándar no aprovechan kernels específicos de la plataforma.

El repositorio contiene únicamente el transformer de difusión (5,56 GB); el codificador de texto (Qwen3.5 9B), el VAE (FLUX.2) y el tokenizador deben obtenerse del repositorio original de MOSS-Image. Requiere una build de stable-diffusion.cpp parcheada con el fork de ROCmFPX, ya que los runners estándar no reconocen el tipo de cuantización. El autor midió la calidad frente a BF16 con PSNR, SSIM y LPIPS sobre 8 prompts, obteniendo resultados inferiores a un `Q8_0` estándar del mismo tamaño, y advierte de que el archivo no se ha probado aún en hardware AMD real. El repositorio está archivado desde el 14 de diciembre de 2026 y los pesos fueron eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (MOSS-Image-SFT), 252 proyecciones principales cuantizadas |
| Parametros totales | 5B (transformer de difusion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q8_0_ROCMFPX` (8 bits, formato ROCmFPX); el autor midio tambien Q6_0_ROCMFPX, Q4_0_ROCMFP4, Q4_0_ROCMFP4_FAST y Q4_0_ROCMI4, no publicados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5,56 GB, solo transformer; codificador de texto, VAE y tokenizador externos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión de 5B parámetros para generación texto-a-imagen. La cuantización afecta únicamente a 252 proyecciones principales: atención (q, k, v, o), `ffn_up_gate` y `ffn_down` en cada bloque. Los embedders, normas, modulación, condicionamiento temporal y capa de salida permanecen en BF16, siguiendo el esquema de las GGUF de referencia de MOSS.

El proceso de cuantización utilizó una matriz de importancia (imatrix) calculada desde el transformer BF16 sobre 16 prompts de calibración distintos de los de evaluación, con las mismas condiciones de muestreo. La conversión se realizó con `sd-cli -M convert` aplicando reglas de tipo de tensor por regex. La calidad se midió en una GPU NVIDIA expandiendo cada peso a precisión completa antes de renderizar con sd.cpp, de modo que los números evalúan los pesos almacenados y no los kernels ROCmFPX (que, según el autor, son incorrectos en NVIDIA). El codificador de texto usado en todas las filas fue el Qwen3.5 9B BF16 original. No se documentan datos de entrenamiento, número de tokens ni técnicas de alineación como RLHF o DPO, porque el repositorio solo distribuye una cuantización del modelo base.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024x1024 (tamaños divisibles por 16), con prompts en lenguaje natural que incluyen texto escrito en la imagen.
- Control fino de muestreo: Euler, 30 pasos, CFG 3.0 y flow shift 5 en las pruebas del autor.
- Integración con stable-diffusion.cpp mediante CLI (`sd-cli`) y con el fork de ggml de ROCmFPX.
- Compatibilidad con el ecosistema MOSS-Image: codificador de texto Qwen3.5 9B, VAE FLUX.2 y tokenizador externo.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües declaradas (el pipeline es exclusivamente text-to-image).
- No hay modo thinking, visión de entrada ni audio.

## Casos de uso

- Generación de ilustraciones y fotografías sintéticas en estaciones de trabajo AMD con ROCm: el formato ROCmFPX está pensado para aprovechar kernels específicos de AMD y reducir el peso del transformer a 5,56 GB frente a los 10,2 GB de BF16.
- Evaluación de kernels ROCmFPX frente a ggml estándar: el repositorio incluye el parche `sdcpp-rocmfpx.patch` y comparativas PSNR/SSIM/LPIPS que sirven como banco de pruebas para desarrolladores que integren el fork.
- Prototipado de pipelines de difusión en entornos con memoria limitada: los 5,56 GB del transformer permiten cargarlo en GPUs de 8-12 GB junto con el codificador y el VAE cuantizados.
- Investigación sobre cuantización de modelos de difusión: los datos de calibración (imatrix sobre 16 prompts) y las métricas frente a BF16 documentan el impacto de la cuantización en la calidad perceptiva.
- Generación de material gráfico con texto integrado (carteles, letreros) en pruebas controladas: el autor incluye prompts con texto escrito en la imagen, aunque advierte de que la cuantización puede alterar las palabras generadas.
- Reproducción de experimentos de cuantización GGUF en sd.cpp: el repositorio documenta el comando exacto de conversión y las reglas de tensor, útil para replicar el flujo con otros modelos de difusión.

## Benchmarks y rendimiento

Calidad medida por el autor sobre 8 prompts (fotografía, ilustración y dos con texto escrito), 1024x1024, Euler, 30 pasos, CFG 3.0, flow shift 5 y una semilla fija por prompt. Cada imagen se compara con la imagen BF16 del mismo prompt y semilla. PSNR y SSIM: más alto es mejor; LPIPS: más bajo es mejor.

| Pesos | Tamano | PSNR (dB) | SSIM | LPIPS | Nota |
|---|---:|---:|---:|---:|---|
| BF16 directo (suelo del test) | 10,2 GB | 33,4 | 0,974 | 0,022 | original |
| `Q8_0_ROCMFPX` | 5,56 GB | 26,6 | 0,916 | 0,074 | este repo |
| `Q8_0` estandar (mismos tensores) | 5,71 GB | 28,9 | 0,949 | 0,043 | baseline, no publicado |
| `Q6_0_ROCMFPX` | 4,52 GB | 22,1 | 0,850 | 0,126 | no publicado |
| `Q4_0_ROCMFP4` | 3,33 GB | 16,5 | 0,665 | 0,294 | no publicado |
| `Q4_0_ROCMFP4_FAST` | 3,18 GB | 15,5 | 0,655 | 0,323 | no publicado |
| `Q4_0_ROCMI4` | 3,18 GB | 16,1 | 0,639 | 0,326 | no publicado |

El autor concluye que las variantes de 6 y 4 bits alteran demasiado las imágenes (composiciones distintas y texto modificado) para publicarse en un modelo de este tamaño. No se han publicado resultados de benchmarks estándar (MMLU, FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer cuantizado ocupa 5,56 GB; hay que sumar el codificador de texto Qwen3.5 9B (en Q8_0 ronda los 9-10 GB, o menos si se cuantiza), el VAE FLUX.2 y los buffers de activaciones para 1024x1024. En total, un presupuesto realista de 16-24 GB según la cuantización del codificador.
- GPU recomendadas: el formato está orientado a GPU AMD con ROCm (kernels ROCmFPX). El autor no especifica modelos concretos de AMD probados.
- Cabe en GPU de consumo si se cuantiza también el codificador de texto; con el codificador en BF16 no cabe en GPUs de 8 GB.
- Opciones de despliegue: stable-diffusion.cpp compilado contra el fork de ggml de ROCmFPX (commit `fb08d7c`) con el parche `sdcpp-rocmfpx.patch`; stock sd.cpp, ComfyUI-GGUF y otros runners no reconocen el tipo `Q8_0_ROCMFPX`. Alternativa: usar un `Q8_0` estándar (por ejemplo, leejet/MOSS-Image-SFT-GGUF).
- Latencia y throughput: no disponibles. El autor indica que el archivo no se ha probado en hardware AMD; las métricas de calidad se obtuvieron en NVIDIA expandiendo los pesos a precisión completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PSNR vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT-ROCmFPX (este repo) | 5B (transformer) | No disponible | 26,6 | Apache-2.0 | Archivado, pesos eliminados |
| MOSS-Image-SFT `Q8_0` estandar | 5B (transformer) | No disponible | 28,9 | Apache-2.0 | Disponible (leejet/MOSS-Image-SFT-GGUF) |
| OpenMOSS-Team/MOSS-Image-SFT (BF16) | 5B (transformer) | No disponible | referencia | Apache-2.0 | Disponible en el repo original |

No se dispone de datos de otros modelos de difusión comparables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio archivado: los pesos se eliminaron el 14 de diciembre de 2026; solo queda la documentación y el parche. No se puede descargar el archivo.
- No probado en hardware AMD: el autor declara explícitamente que el archivo no se ha ejecutado en GPU AMD; los kernels ROCmFPX son incorrectos en NVIDIA y la calidad se midió expandiendo pesos a precisión completa.
- Requiere un fork específico de ggml y de stable-diffusion.cpp; los runners estándar (sd.cpp stock, ComfyUI-GGUF) no cargan el tipo `Q8_0_ROCMFPX`.
- Peor calidad que un `Q8_0` estándar del mismo tamaño: 26,6 dB de PSNR frente a 28,9 dB, con un archivo solo 0,15 GB más pequeño.
- La difusión amplifica pequeños cambios de pesos: según el autor, una cuantización puede generar composiciones distintas o cambiar el texto de un cartel sin pérdida aparente de calidad.
- Dependencias externas obligatorias: codificador de texto Qwen3.5 9B, VAE FLUX.2 y `tokenizer.json` del repositorio MOSS; el tokenizador externo es imprescindible.
- Tamaños de imagen deben ser divisibles por 16.
- No es una release oficial de OpenMOSS; el crédito del modelo corresponde al equipo OpenMOSS.
- No hay información sobre sesgos, idiomas soportados ni restricciones adicionales más allá de la licencia Apache-2.0.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Harsha001/MOSS-Image-SFT-ROCmFPX
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- GGUF estándar alternativo: https://huggingface.co/leejet/MOSS-Image-SFT-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Guía de MOSS-Image en sd.cpp: https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/moss_image.md
- Fork ROCmFPX de ggml: https://github.com/charlie12345/ROCmFPX
