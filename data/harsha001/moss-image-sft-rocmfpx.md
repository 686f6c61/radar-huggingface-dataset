# Harsha001/MOSS-Image-SFT-ROCmFPX

## Resumen

MOSS-Image-SFT-ROCmFPX es una cuantizacion en formato GGUF del modelo de difusion MOSS-Image-SFT desarrollado por el equipo OpenMOSS, publicada por el usuario Harsha001. Se trata de la version `Q8_0_ROCMFPX`, un formato de 8 bits especifico para GPUs AMD bajo ROCm, pensado para su uso con stable-diffusion.cpp compilado contra el fork ROCmFPX de ggml. El modelo base es un transformer de difusion de aproximadamente 5.082 millones de parametros (5B) orientado a generacion de imagenes texto-a-imagen.

El problema que aborda esta publicacion es la falta de kernels optimizados para AMD en el ecosistema de difusion cuantizada: la mayoria de los formatos GGUF de 8 bits estan pensados para CUDA o CPU. ROCmFPX propone una ruta alternativa de cuantizacion para hardware AMD, y este repositorio empaqueta los pesos del transformer de difusion en ese formato. El archivo ocupa 5,56 GB y solo contiene el transformer; el codificador de texto (Qwen3.5 9B), el VAE (FLUX.2) y el tokenizer se obtienen del repositorio original de MOSS.

Es relevante ahora porque ilustra el estado incipiente del soporte AMD en pipelines de difusion: el propio autor advierte que el archivo no se ha probado en hardware AMD, que las metricas de calidad se midieron en una GPU NVIDIA expandiendo los pesos a precision completa, y que un `Q8_0` estandar es mas fiel al BF16. Ademas, el autor anuncia que los archivos se eliminaran en las proximas semanas, por lo que el repositorio queda como documentacion mas que como distribucion estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para texto-a-imagen |
| Parametros totales | 5.082.308.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0_ROCMFPX` (8 bits, formato ROCmFPX); el autor menciona tambien `Q6_0_ROCMFPX`, `Q4_0_ROCMFP4`, `Q4_0_ROCMFP4_FAST` y `Q4_0_ROCMI4` como variantes no publicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo `MOSS-Image-SFT-Q8_0_ROCMFPX.gguf`, 5,56 GB) |

## Arquitectura y entrenamiento

El modelo base MOSS-Image-SFT es un transformer de difusion (DiT) de aproximadamente 5B parametros que genera imagenes a partir de texto, utilizando un codificador de texto Qwen3.5 9B y un VAE FLUX.2. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; esa informacion corresponde al repositorio original de OpenMOSS-Team/MOSS-Image-SFT y no se incluye aqui.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el proceso de cuantizacion: se aplica una matriz de importancia (importance matrix) calculada sobre el transformer BF16 con 16 prompts de calibracion, y se cuantizan solo las 252 proyecciones principales (attention q/k/v/o, `ffn_up_gate` y `ffn_down` de cada bloque). Embedders, norms, modulacion, time conditioning y capa de salida permanecen en BF16, siguiendo la referencia de los GGUF oficiales de MOSS. El resultado es un archivo que requiere stable-diffusion.cpp compilado contra el fork ROCmFPX de ggml (commit `fb08d7c`) y un parche (`sdcpp-rocmfpx.patch`) incluido en el repositorio; ni el sd.cpp estandar ni ComfyUI-GGUF reconocen este tipo de tensor.

## Capacidades

- Generacion de imagenes texto-a-imagen a resoluciones como 1024x1024 (el autor indica usar tamanos divisibles por 16).
- Renderizado de texto legible dentro de la imagen (la model card menciona prompts de prueba con texto escrito).
- Estilos variados: fotografias e ilustracion, segun los 8 prompts de evaluacion del autor.
- Control de generacion mediante CFG (cfg-scale 3.0 en los ejemplos), pasos (30) y flow shift (5).
- Reproducibilidad con semilla fija (el autor usa una semilla fija por prompt en sus pruebas).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento; es un modelo puramente generativo de imagen.

## Casos de uso

- Prototipado de pipelines de difusion en AMD: el archivo permite experimentar con kernels ROCmFPX en stable-diffusion.cpp sobre GPUs AMD, comparando el resultado con un `Q8_0` estandar para decidir que ruta conviene en produccion.
- Generacion de ilustraciones para documentacion tecnica: con 1024x1024 y texto legible en imagen, sirve para crear graficos de portada o diagramas simples a partir de descripciones textuales.
- Creacion de material visual para blogs y presentaciones: el modelo base de 5B es lo bastante pequeno para iterar rapido en una sola GPU, y la cuantizacion de 5,56 GB reduce el espacio en disco frente al BF16 de 10,2 GB.
- Evaluacion comparativa de formatos de cuantizacion: el repositorio incluye metricas PSNR, SSIM y LPIPS frente a BF16 y a `Q8_0` estandar, utiles para investigar el impacto de la cuantizacion en modelos de difusion pequenos.
- Pruebas de regresion visual en CI: fijando semilla y prompt, se pueden comparar imagenes entre versiones del runtime (sd.cpp, ROCmFPX) para detectar cambios de comportamiento en los kernels.
- Generacion de imagenes con texto integrado (carteles, rotulos): los prompts de prueba del autor incluyen texto escrito, y el modelo puede producir palabras legibles aunque, como advierte la model card, la cuantizacion puede alterar el texto exacto sin perdida aparente de calidad.
- Investigacion sobre cuantizacion de DiT: la tabla de calidad por formato (Q8, Q6, Q4) permite estudiar el umbral por debajo del cual la composicion de la imagen cambia demasiado en modelos de este tamano.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a BF16 sobre 8 prompts, 1024x1024, Euler, 30 pasos, CFG 3.0, flow shift 5 y semilla fija. PSNR y SSIM mas altos son mejores; LPIPS mas bajo es mejor. Las mediciones se hicieron en GPU NVIDIA expandiendo los pesos a precision completa, no con los kernels ROCmFPX.

| Pesos | Tamano | PSNR | SSIM | LPIPS |
|---|---:|---:|---:|---:|
| BF16 directo (referencia) | 10,2 GB | 33,4 | 0,974 | 0,022 |
| `Q8_0_ROCMFPX` (este repo) | 5,56 GB | 26,6 | 0,916 | 0,074 |
| `Q8_0` estandar (mismos tensores) | 5,71 GB | 28,9 | 0,949 | 0,043 |
| `Q6_0_ROCMFPX` | 4,52 GB | 22,1 | 0,850 | 0,126 |
| `Q4_0_ROCMFP4` | 3,33 GB | 16,5 | 0,665 | 0,294 |
| `Q4_0_ROCMFP4_FAST` | 3,18 GB | 15,5 | 0,655 | 0,323 |
| `Q4_0_ROCMI4` | 3,18 GB | 16,1 | 0,639 | 0,326 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es de generacion de imagen y no de texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El transformer cuantizado ocupa 5,56 GB en disco; a ello hay que sumar el codificador de texto Qwen3.5 9B (en Q8_0, del orden de 9-10 GB) y el VAE FLUX.2, por lo que el conjunto completo requiere bastante mas que los 5,56 GB del transformer.
- GPU recomendadas: el formato esta disenado para GPUs AMD con ROCm (kernels ROCmFPX). El autor no especifica modelos concretos de AMD.
- Cabe en GPU de consumo: no confirmado. El transformer solo podria caber en GPUs de 8 GB o mas, pero el codificador de texto de 9B y el VAE elevan el requisito total; no hay datos publicados.
- Opciones de despliegue: stable-diffusion.cpp compilado contra el fork ROCmFPX de ggml (commit `fb08d7c`) con el parche `sdcpp-rocmfpx.patch`, usando `sd-cli`. No es compatible con sd.cpp estandar, ComfyUI-GGUF ni otros runners.
- Latencia y throughput: no disponibles. El autor no publica tiempos de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT-ROCmFPX (este repo) | 5,08B | GGUF `Q8_0_ROCMFPX` | 1024x1024 (divisible por 16) | Apache-2.0 | Hugging Face, archivos a eliminar en semanas |
| MOSS-Image-SFT (base, OpenMOSS) | 5,08B | safetensors BF16 | 1024x1024 | Apache-2.0 | Hugging Face (repo oficial) |
| MOSS-Image-SFT-GGUF (leejet) | 5,08B | GGUF `Q8_0` estandar | 1024x1024 | Apache-2.0 | Hugging Face, compatible con sd.cpp estandar |

No se dispone de datos de otros modelos de difusion comparables en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El archivo no se ha probado en hardware AMD: el autor lo indica explicitamente. Las metricas se midieron en NVIDIA expandiendo los pesos, no con los kernels ROCmFPX.
- Los kernels ROCmFPX del fork son incorrectos en NVIDIA, segun la model card; solo deben usarse en AMD.
- Requiere un build especifico de stable-diffusion.cpp con el fork ROCmFPX y el parche incluido; no funciona con sd.cpp estandar ni ComfyUI-GGUF.
- Un `Q8_0` estandar es mas fiel al BF16 (PSNR 28,9 frente a 26,6; SSIM 0,949 frente a 0,916) y solo 0,15 GB mas grande; este archivo es para experimentar con ROCmFPX en AMD, no la opcion de mayor calidad.
- Las cuantizaciones de 6 y 4 bits cambian demasiado las imagenes (composiciones distintas y texto alterado) para un modelo de este tamano, segun el autor.
- La difusion amplifica pequenos cambios de pesos a lo largo de los pasos: una imagen cuantizada puede diferir en contenido (por ejemplo, palabras distintas en un cartel) sin perdida aparente de calidad.
- Riesgo de alucinacion visual y de texto mal formado en la imagen, comun en modelos de difusion; no hay evaluacion sistematica publicada.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el codificador de texto es Qwen3.5 9B, pero no se detalla cobertura multilingue.
- Los archivos del repositorio se eliminaran en una o dos semanas desde el 13 de diciembre de 2026; el repositorio y el README quedan como documentacion.
- No es una release oficial de OpenMOSS; el credito del modelo corresponde al equipo OpenMOSS.
- Licencia Apache-2.0, igual que el modelo base; permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/MOSS-Image-SFT-ROCmFPX
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- GGUF estandar alternativo: https://huggingface.co/leejet/MOSS-Image-SFT-GGUF
- Fork ROCmFPX de ggml: https://github.com/charlie12345/ROCmFPX
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Guia de MOSS-Image en sd.cpp: https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/moss_image.md
