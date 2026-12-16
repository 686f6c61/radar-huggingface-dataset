# Harsha001/flux-3-image-klein-ROCmFPX

## Resumen

FLUX.3 Image Klein es un modelo de difusion texto-a-imagen desarrollado por Black Forest Labs, distribuido como transformer de difusion (DiT) para generar imagenes a partir de descripciones textuales. Esta ficha documenta una cuantizacion no oficial del transformer de difusion a formatos ROCmFPX/ROCmFP4 en GGUF, publicada por el usuario Harsha001 para su uso con stable-diffusion.cpp.

La cuantizacion reduce el transformer de difusion de 11,1 GB en BF16 a tamanos entre 2,5 GB (3 bits) y 5,5 GB (8 bits), pensada para ejecutar el modelo en GPUs AMD mediante kernels ROCm y en entornos con VRAM limitada. El repositorio incluye seis variantes cuantizadas con metricas de calidad PSNR, SSIM y LPIPS frente a la referencia BF16, ademas de un parche de 29 lineas necesario para compilar stable-diffusion.cpp contra el fork ROCmFPX de ggml.

Es relevante ahora porque los formatos ROCmFPX/ROCmFP4 buscan acelerar la inferencia de modelos de difusion en hardware AMD, un nicho con menos soporte de cuantizacion optimizada que NVIDIA. No obstante, el propio autor advierte de que los archivos no se han probado en hardware AMD y de que los kernels nativos del fork no se usaron para medir la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de FLUX.3 Image Klein, cuantizado a GGUF ROCmFPX/ROCmFP4 |
| Parametros totales | 5.548.681.984 (metadatos del Hub; transformer de difusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits, escalas UE4M3), Q6_0_ROCMFPX (6 bits, listado como Q6_K), Q4_0_ROCMFP4 (4 bits), Q4_0_ROCMFP4_FAST (4 bits, una escala por bloque), Q4_0_ROCMI4 (enteros con signo de 4 bits con escala UE4M3), Q3_0_ROCMFPX (3 bits, formato preview) |
| Idiomas soportados | no disponible |
| Licencia | FLUX Kommunity License (no comercial, licencia "other") |
| Formato de pesos | GGUF (ROCmFPX/ROCmFP4); transformer de difusion en BF16 de 11,1 GB como base; VAE en `ae.safetensors` |
| Tamano del repo | 22,5 GB |
| Libreria | gguf |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo base es FLUX.3 Image Klein de Black Forest Labs, un transformer de difusion que genera imagenes a partir de texto. En esta publicacion solo se cuantiza el transformer de difusion; las capas que stable-diffusion.cpp mantiene en precision completa para FLUX (proyecciones de entrada/salida, time embedding, biases y normas) permanecen en BF16. El encoder de texto recomendado es Qwen3-VL-4B-Instruct (GGUF) y el VAE es `ae.safetensors` del repositorio original.

El proceso de cuantizacion consistio en compilar stable-diffusion.cpp (commit b13a482) sobre el fork ROCmFPX de ggml (commit fb08d7c) con el parche `sdcpp-rocmfpx.patch`, calcular una importance matrix sobre 16 prompts de calibracion distintos de los de test (1024x1024, 16 pasos) y convertir con `sd-cli -M convert --type <tipo> --imat-in imatrix.dat`. La calidad se midio en GPU expandiendo cada peso cuantizado de vuelta a F32 en carga, de modo que las metricas reflejan los pesos almacenados y no los kernels nativos del fork (que segun el autor son incorrectos en NVIDIA). No se dispone de datos de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen con el transformer de difusion FLUX.3 Image Klein.
- Inferencia con 16 pasos, sampler Euler y cfg-scale 1.0 segun el ejemplo de la model card.
- Cuantizacion con importancia (imatrix) para preservar calidad en precisiones bajas.
- Variantes desde 8 bits (5,5 GB) hasta 3 bits (2,5 GB) para distintos presupuestos de VRAM.
- Compatibilidad con stable-diffusion.cpp mediante el fork ROCmFPX de ggml y el parche incluido.
- Soporte previsto de kernels ROCm/AMD (no medido ni probado aun en hardware AMD).
- Soporte de tool calling, agentes, vision o audio: no disponible (es un modelo de generacion de imagen).
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de imagenes en GPUs AMD con VRAM limitada: usar la variante Q4_0_ROCMFP4_FAST (2,9 GB) o Q4_0_ROCMFP4 (3,1 GB) para ejecutar el transformer de difusion en tarjetas de gama media sin cargar los 11,1 GB en BF16.
- Prototipado rapido de prompts en local: la variante Q3_0_ROCMFPX (2,5 GB) permite iterar sobre prompts a 1024x1024 con 16 pasos aunque con perdida de calidad visible (LPIPS 0,280).
- Evaluacion de cuantizaciones para investigacion: el repositorio publica metricas PSNR/SSIM/LPIPS por variante frente a BF16, util para estudiar el impacto de la cuantizacion en modelos de difusion.
- Integracion en pipelines de stable-diffusion.cpp: el parche `sdcpp-rocmfpx.patch` y los comandos de compilacion permiten reproducir el entorno de inferencia en CI o entornos de desarrollo.
- Generacion de imagenes a 1024x1024 con 16 pasos Euler: el ejemplo de la model card usa exactamente esa configuracion con cfg-scale 1.0, adecuada para pruebas reproducibles con la misma semilla.
- Comparativa de formatos de cuantizacion (ROCmFPX vs stock ggml Q8_0/Q4_K/Q4_0): los datos publicados permiten decidir entre formatos segun el compromiso tamano/calidad (por ejemplo, Q8_0_ROCMFPX con PSNR 30,4 frente a Q8_0 stock con 34,6).
- Despliegue en entornos sin NVIDIA: orientado a hardware AMD con ROCm, aunque pendiente de validacion en esas GPUs.

## Benchmarks y rendimiento

Metricas de calidad publicadas por el autor: 8 prompts, 1024x1024, 16 pasos, Euler, misma semilla por prompt, comparadas con la imagen BF16 de la misma semilla. Referencia de escala: BF16 ejecutado en BF16 en lugar de F32 da PSNR 42,3, SSIM 0,994 y LPIPS 0,004.

| Archivo | Tamano | PSNR (dB) | SSIM | LPIPS | Notas |
|---|---:|---:|---:|---:|---|
| `flux-3-image-klein-Q8_0_ROCMFPX.gguf` | 5,5 GB | 30,4 | 0,969 | 0,025 | ROCmFPX 8 bits (escalas de bloque UE4M3) |
| `flux-3-image-klein-Q6_K_ROCMFPX.gguf` | 4,4 GB | 26,2 | 0,922 | 0,070 | ROCmFPX 6 bits (tipo Q6_0_ROCMFPX) |
| `flux-3-image-klein-Q4_0_ROCMFP4.gguf` | 3,1 GB | 19,4 | 0,783 | 0,177 | ROCmFP4 4 bits |
| `flux-3-image-klein-Q4_0_ROCMFP4_FAST.gguf` | 2,9 GB | 20,2 | 0,794 | 0,175 | ROCmFP4 4 bits, una escala por bloque (layout rapido) |
| `flux-3-image-klein-Q4_0_ROCMI4.gguf` | 2,9 GB | 19,6 | 0,777 | 0,188 | Enteros con signo de 4 bits con escala UE4M3 |
| `flux-3-image-klein-Q3_0_ROCMFPX.gguf` | 2,5 GB | 17,6 | 0,693 | 0,280 | ROCmFP3 3 bits (formato preview), perdida visible |
| Q8_0 (stock ggml, solo baseline) | 5,6 GB | 34,6 | 0,984 | 0,011 | Baseline |
| Q4_K (stock ggml, solo baseline) | 3,1 GB | 20,7 | 0,816 | 0,154 | Baseline |
| Q4_0 (stock ggml, solo baseline) | 3,1 GB | 19,1 | 0,787 | 0,171 | Baseline |

No se publica `Q2_0_ROCMFPX` porque con LPIPS 0,72 las imagenes dejan de seguir la referencia. El autor reconoce que en este modelo Q8_0_ROCMFPX puntua por debajo de Q8_0 stock de tamano similar, y Q4_0_ROCMFP4 por debajo de Q4_K stock de tamano similar.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer de difusion cuantizado ocupa entre 2,5 GB (3 bits) y 5,5 GB (8 bits); hay que sumar el encoder de texto Qwen3-VL-4B-Instruct en GGUF (variante Q8_0 en el ejemplo), el VAE `ae.safetensors` y las capas que sd.cpp mantiene en BF16 (proyecciones de entrada/salida, time embedding, biases, normas). No se publica una cifra total de VRAM.
- GPU recomendadas: el formato esta orientado a GPUs AMD con ROCm; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU consumer: las variantes de 2,5 a 3,1 GB son compatibles con GPUs de 8 GB o mas en teoria, pero no se han probado en hardware AMD y el autor advierte de que los kernels nativos pueden redondear de forma distinta.
- Opciones de despliegue: stable-diffusion.cpp (commit b13a482) compilado contra el fork ROCmFPX de ggml (commit fb08d7c) con `sdcpp-rocmfpx.patch`; flags `-DSD_USE_UPSTREAM_GGML=ON -DSD_GGML_SOURCE_DIR=<ROCmFPX>/ggml -DSD_ROCMFPX=ON -DSD_VULKAN=ON`. Stock sd.cpp, ComfyUI-GGUF y otros runners no reconocen estos tipos.
- Latencia y throughput: no disponibles; la velocidad de los formatos ROCmFPX en modelos de imagen sobre AMD no se ha medido.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. La unica comparativa interna disponible es frente a cuantizaciones stock de ggml del mismo modelo base:

| Variante | Tamano | PSNR | SSIM | LPIPS | Licencia |
|---|---:|---:|---:|---:|---|
| Q8_0_ROCMFPX | 5,5 GB | 30,4 | 0,969 | 0,025 | FLUX Kommunity (no comercial) |
| Q8_0 stock ggml | 5,6 GB | 34,6 | 0,984 | 0,011 | FLUX Kommunity (no comercial) |
| Q4_0_ROCMFP4 | 3,1 GB | 19,4 | 0,783 | 0,177 | FLUX Kommunity (no comercial) |
| Q4_K stock ggml | 3,1 GB | 20,7 | 0,816 | 0,154 | FLUX Kommunity (no comercial) |
| Q4_0 stock ggml | 3,1 GB | 19,1 | 0,787 | 0,171 | FLUX Kommunity (no comercial) |

## Limitaciones y advertencias

- Aviso del autor (13 de diciembre de 2026): los archivos del repositorio se eliminaran en una o dos semanas para dejar espacio a modelos mas nuevos; el README permanecera como documentacion. Descargar antes de esa fecha.
- No es una publicacion oficial de Black Forest Labs.
- Licencia FLUX Kommunity: uso no comercial; revisar `LICENSE.md` y `NOTICE.md` antes de cualquier uso en produccion.
- Los archivos no se han probado en hardware AMD; los kernels nativos del fork ROCmFPX pueden redondear de forma distinta a la medicion publicada (que se hizo expandiendo pesos a F32 en carga).
- Los kernels ROCmFPX del fork son incorrectos en NVIDIA, segun el autor.
- Requiere el fork ROCmFPX de ggml y el parche `sdcpp-rocmfpx.patch`; stock sd.cpp, ComfyUI-GGUF y otros runners no son compatibles.
- En este modelo, Q8_0_ROCMFPX rinde por debajo de Q8_0 stock y Q4_0_ROCMFP4 por debajo de Q4_K stock de tamano similar.
- La cuantizacion a 3 bits (Q3_0_ROCMFPX) produce perdida de calidad visible (LPIPS 0,280); Q2_0 no se publica por perdida de fidelidad al prompt.
- La difusion amplifica pequenos cambios de pesos a lo largo de los pasos: las imagenes cuantizadas conservan prompt y composicion pero difieren en detalle.
- Riesgo de sesgos y alucinacion del modelo base FLUX.3 Image Klein: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/flux-3-image-klein-ROCmFPX
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Fork ROCmFPX de ggml: https://github.com/charlie12345/ROCmFPX
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Encoder de texto Qwen3-VL-4B-Instruct GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Otro modelo del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
