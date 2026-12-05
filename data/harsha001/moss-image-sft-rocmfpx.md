# Harsha001/MOSS-Image-SFT-ROCmFPX

## Resumen

MOSS-Image-SFT-ROCmFPX es una cuantizacion en formato GGUF del transformer de difusion de OpenMOSS-Team/MOSS-Image-SFT, un modelo de generacion de imagenes texto-a-imagen de aproximadamente 5.000 millones de parametros. La publica el usuario Harsha001, no el equipo original de OpenMOSS, y su proposito concreto es ofrecer los pesos en `Q8_0_ROCMFPX`, un formato de 8 bits disenado por el proyecto ROCmFPX para ejecutar kernels optimizados en GPUs AMD con ROCm a traves de stable-diffusion.cpp.

El modelo no es un transformer autoregresivo de lenguaje, sino un diffusion transformer que genera imagenes a partir de prompts de texto. Incluye solo el transformer de difusion: el codificador de texto (Qwen3.5 9B), el VAE (FLUX.2) y el tokenizador se toman del repositorio original. El archivo publicado ocupa 5,56 GB frente a los 10,2 GB de los pesos BF16.

Su relevancia es acotada y muy tecnica: sirve para experimentar con los kernels ROCmFPX en hardware AMD, aunque el propio autor advierte que un `Q8_0` estandar de ggml es mas fiel al BF16 original (PSNR 28,9 frente a 26,6) y solo 0,15 GB mas grande. El archivo no se ha probado aun en hardware AMD real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (generacion texto-a-imagen) |
| Parametros totales | 5.082.308.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits, formato ROCmFPX); el autor menciona tambien pruebas con Q6_0_ROCMFPX, Q4_0_ROCMFP4, Q4_0_ROCMFP4_FAST y Q4_0_ROCMI4 no publicadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5,56 GB, solo transformer de difusion) |

## Arquitectura y entrenamiento

El modelo base es un diffusion transformer de unos 5.000 millones de parametros que opera en el espacio latente de un VAE FLUX.2 y condiciona la generacion mediante un codificador de texto Qwen3.5 9B. La generacion se realiza con muestreo Euler, flow shift 5, CFG 3.0 y 30 pasos en las pruebas del autor, con resoluciones multiplos de 16 (1024x1024 en los tests).

Esta publicacion concreta no reentrena el modelo: solo cuantiza los pesos. Se cuantizan unicamente las 252 proyecciones principales (q, k, v, o, `ffn_up_gate` y `ffn_down` de cada bloque); embedders, normas, modulacion, condicionamiento temporal y capa de salida permanecen en BF16. El proceso usa una importance matrix calculada sobre 16 prompts de calibracion distintos de los de prueba y la herramienta `sd-cli -M convert` de stable-diffusion.cpp. La medicion de calidad se hizo en una GPU NVIDIA expandiendo los pesos a precision completa, ya que los kernels ROCmFPX del fork no funcionan correctamente en NVIDIA. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts descriptivos, en resoluciones de 1024x1024 y multiplos de 16.
- Fotografia realista, ilustracion y generacion de texto escrito dentro de la imagen (el autor incluye dos prompts con texto en su evaluacion).
- Control fino del muestreo mediante CFG, pasos y flow shift, propio de los modelos de difusion.
- Ejecucion en GPUs AMD mediante kernels ROCmFPX integrados en una compilacion parcheada de stable-diffusion.cpp.
- Compatibilidad con el ecosistema stable-diffusion.cpp para inferencia local.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pruebas de kernels ROCmFPX en AMD: el escenario principal para el que existe este archivo; permite validar el rendimiento y la correccion de los kernels de 8 bits del fork de ggml en GPUs AMD con ROCm.
- Generacion de imagenes local en equipos con GPU AMD: al ocupar 5,56 GB, el transformer cabe en GPUs de consumo con 8 GB o mas de VRAM, usando el codificador de texto y el VAE por separado.
- Prototipado de pipelines texto-a-imagen con stable-diffusion.cpp: integrable en scripts `sd-cli` para generar lotes de imagenes con parametros fijos de muestreo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir PSNR, SSIM y LPIPS frente a BF16 y a `Q8_0` estandar en un modelo de difusion pequeno.
- Generacion de ilustraciones y material grafico con texto incrustado: los prompts de prueba incluyen carteles con texto, aunque el propio autor advierte que la cuantizacion puede alterar las palabras generadas.
- Investigacion sobre el impacto de la cuantizacion en modelos de difusion: el repositorio documenta una tabla completa de calidad por formato, util para estudiar como degrada cada nivel de bits la composicion de la imagen.

## Benchmarks y rendimiento

Calidad medida por el autor sobre 8 prompts, 1024x1024, Euler, 30 pasos, CFG 3.0, flow shift 5, semilla fija por prompt, comparando cada imagen con la BF16 equivalente:

| Pesos | Tamano | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|---:|
| BF16 directo (referencia) | 10,2 GB | 33,4 | 0,974 | 0,022 |
| Q8_0_ROCMFPX (este repo) | 5,56 GB | 26,6 | 0,916 | 0,074 |
| Q8_0 estandar ggml | 5,71 GB | 28,9 | 0,949 | 0,043 |
| Q6_0_ROCMFPX | 4,52 GB | 22,1 | 0,850 | 0,126 |
| Q4_0_ROCMFP4 | 3,33 GB | 16,5 | 0,665 | 0,294 |
| Q4_0_ROCMFP4_FAST | 3,18 GB | 15,5 | 0,655 | 0,323 |
| Q4_0_ROCMI4 | 3,18 GB | 16,1 | 0,639 | 0,326 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de generacion de imagenes. No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: 5,56 GB solo para el transformer de difusion; hay que sumar el codificador de texto Qwen3.5 9B (en Q8_0, varios GB adicionales) y el VAE FLUX.2.
- GPU recomendadas: GPUs AMD con ROCm para aprovechar los kernels ROCmFPX; el autor no especifica modelos concretos. Para el `Q8_0` estandar, cualquier GPU con suficiente VRAM.
- GPU de consumo: el transformer cabe en tarjetas de 8 GB o mas, pero el conjunto completo (text encoder incluido) requiere planificacion de memoria o ejecucion por etapas.
- Despliegue: exclusivamente stable-diffusion.cpp compilado contra el fork ROCmFPX de ggml con el parche `sdcpp-rocmfpx.patch`. Stock sd.cpp, ComfyUI-GGUF y otros runners no reconocen el tipo de tensor.
- Latencia y throughput: no disponibles. El archivo no se ha probado en hardware AMD todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT-ROCmFPX (este) | ~5,08 B | GGUF Q8_0_ROCMFPX | PSNR 26,6 / SSIM 0,916 | Apache-2.0 | Hugging Face, requiere fork ROCmFPX |
| MOSS-Image-SFT Q8_0 estandar (leejet) | ~5,08 B | GGUF Q8_0 | PSNR 28,9 / SSIM 0,949 | Apache-2.0 | Hugging Face, sd.cpp estandar |
| MOSS-Image-SFT BF16 (OpenMOSS-Team) | ~5,08 B | safetensors | referencia | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos de difusion comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El archivo no se ha probado en hardware AMD; los resultados de calidad se midieron en NVIDIA con pesos expandidos a precision completa, no con los kernels ROCmFPX reales.
- Requiere una compilacion parcheada de stable-diffusion.cpp; no funciona en stock sd.cpp, ComfyUI-GGUF ni otros runners.
- Peor fidelidad al BF16 que un `Q8_0` estandar (PSNR 26,6 frente a 28,9) y ligeramente mas pequeno (0,15 GB menos); el autor recomienda el `Q8_0` estandar salvo que se quieran probar los kernels ROCmFPX.
- La cuantizacion puede alterar la composicion de la imagen y el texto escrito en ella, aunque no implique perdida de calidad perceptible.
- No es una publicacion oficial de OpenMOSS; el credito del modelo corresponde al equipo original.
- Solo incluye el transformer de difusion: hay que obtener el codificador de texto, el VAE y el tokenizador del repositorio original.
- Riesgo de sesgos y alucinacion visual heredado del modelo base; no hay documentacion especifica en la informacion disponible.
- Licencia Apache-2.0, permisiva para uso comercial, igual que el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/MOSS-Image-SFT-ROCmFPX
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- GGUF Q8_0 estandar: https://huggingface.co/leejet/MOSS-Image-SFT-GGUF
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Guia MOSS-Image en sd.cpp: https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/moss_image.md
