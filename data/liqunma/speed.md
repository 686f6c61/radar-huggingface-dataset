# LiqunMa/speed

## Resumen

GRID W2A4 (NVFP4) es un paquete de cuantizacion post-entrenamiento para los transformadores de generacion de video texto-a-video Wan2.1-T2V-1.3B y CogVideoX-2B, desarrollado por el usuario LiqunMa. Aplica cuantizacion de pesos a 2 bits y activaciones a 4 bits (W2A4) mediante la tecnica GRID, empaquetada para que cada capa lineal cuantizada se ejecute como una GEMM NVFP4 sobre tensor cores Blackwell, junto con un benchmark automatizado de velocidad y memoria GPU frente al modelo BF16.

El repositorio incluye los pesos cuantizados de 300 capas lineales del transformador de Wan2.1-T2V-1.3B y 180 capas de CogVideoX-2B, una variante W4A4 para Wan2.1, los pesos en formato trellis de 2 bits (2,28 bits por peso) y el codigo de runtime (`grid_nvfp4.py`) que sustituye las capas lineales de un transformador de diffusers. El resto de pesos (embeddings, proyeccion de salida, text encoder, VAE) se descargan en BF16 del hub en tiempo de ejecucion.

Es relevante porque demuestra una reduccion agresiva de memoria y latencia en modelos de difusion para video sobre hardware Blackwell (RTX 5090 o superior), un ambito donde el coste de inferencia es elevado. El proyecto tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador DiT (diffusion transformer) de los modelos base, con capas lineales cuantizadas GRID |
| Parametros totales | No disponible (el modelo base Wan2.1-T2V-1.3B tiene 1.300 millones; CogVideoX-2B tiene 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | W2A4 (2 bits pesos, 4 bits activaciones) en formato NVFP4; W4A4 para Wan2.1; trellis de 2 bits (2,28 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`grid_nvfp4.safetensors`, `grid_trellis.safetensors`) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo, sino que aplica cuantizacion post-entrenamiento sobre los transformadores de Wan2.1-T2V-1.3B y CogVideoX-2B. Para cada capa lineal con peso `W [out, in]`, GRID rota la entrada con una transformada de Hadamard aleatorizada `R` y almacena `W R` como `w_gs * w_sf * c`, donde `c` es un valor FP4 E2M1, `w_sf` una escala FP8 E4M3 por cada 16 entradas y `w_gs` una escala FP32 por tensor. Las activaciones se cuantizan a NVFP4 en tiempo de ejecucion con una escala estatica FP32 `a_gs`.

El formato de pesos incluye `w_fp4` (uint8 `[out, in/2]`, codigos E2M1 empaquetados en nibbles), `w_sf` (float8_e4m3fn `[out, in/16]`), `w_gs` y `a_gs` (float32), `bias` (bfloat16) y `rot_signs` (int8, signos aleatorios de la rotacion). Con classifier-free guidance, ambas pasadas de un paso se ejecutan en un solo batch y la entrada condicional de una capa se cuantiza como su diferencia respecto a la incondicional (diferencia inter-rama); `config.json` lista las capas donde esto se desactiva (K/V de cross-attention en Wan2.1).

La variante `grid_trellis.safetensors` almacena los pesos a 2,28 bits por peso mediante simbolos trellis de 2 bits por tile de 16x16, escalas E4M3 por cada 32 pesos y excepciones (`w_exc`/`w_exc_fp4`, aproximadamente el 0,8% de los tiles). El codigo trellis de 2 bits no se decodifica dentro de la GEMM en `grid_nvfp4.safetensors`: el archivo almacena los valores E2M1 ya decodificados, por lo que los pesos ocupan 4,5 bits por peso en memoria. La variante `grid-2bit` del benchmark mantiene solo el archivo trellis en GPU y decodifica cada capa a operandos NVFP4 justo antes de su GEMM (unos 0,12 s para las 300 capas de Wan2.1 en una H200).

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video) sobre los modelos base Wan2.1-T2V-1.3B y CogVideoX-2B.
- Inferencia cuantizada con GEMM NVFP4 sobre tensor cores Blackwell (FlashInfer con backends cutlass, cudnn o trtllm).
- Benchmark integrado de velocidad y memoria GPU comparando BF16, GRID (NVFP4), GRID-2bit (trellis) y GRID-W4A4 (solo Wan2.1).
- Decodificacion de pesos trellis a operandos NVFP4 en tiempo de ejecucion (`decode_trellis` en `grid_nvfp4.py`).
- Modo de emulacion (`--backend emu`) que ejecuta la misma numerica con pesos BF16 de-cuantizados en cualquier GPU, solo para comprobacion.
- Autotest (`grid_nvfp4.self_test`) que verifica el empaquetado FP4 y el layout de escalas de FlashInfer.
- No se documentan capacidades de texto, codigo, razonamiento, tool calling, agentes ni multilingues.

## Casos de uso

- Generacion de video texto-a-video en produccion con restricciones de VRAM: el modelo permite ejecutar Wan2.1-T2V-1.3B o CogVideoX-2B en GPUs Blackwell con menos memoria que la version BF16, gracias a la cuantizacion W2A4 y al formato trellis de 2,28 bits por peso.
- Investigacion en cuantizacion de modelos de difusion: el paquete incluye el runtime, el benchmark y las variantes (GRID, GRID-2bit, GRID-W4A4) para reproducir y comparar numerica y rendimiento frente a BF16.
- Evaluacion de latencia en pipelines de video: `bench.py` mide tiempo por paso de denoising con ambas pasadas de CFG, tiempo total con decodificacion VAE y memoria pico, util para dimensionar infraestructura.
- Prototipado rapido de generacion de video en una sola GPU consumer Blackwell (RTX 5090): el script `run_bench.sh` crea el entorno y ejecuta el benchmark con un solo comando.
- Integracion en pipelines de diffusers: `grid_nvfp4.py` sustituye las capas lineales de un transformador de diffusers, por lo que puede insertarse en flujos existentes de generacion de video.
- Comparacion de esquemas de cuantizacion W2A4 frente a W4A4: la variante W4A4 de Wan2.1 permite medir el impacto de la precision de pesos manteniendo las mismas GEMM y velocidad que la variante GRID.
- Validacion de backend en hardware Blackwell: el autotest de FlashInfer y el modo `--backend emu` permiten verificar la correccion numerica antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe las columnas que producira el benchmark (`results/summary.md`: parametros del transformador, s/step, speedup, total, peak/avg denoise, peak total) y las configuraciones por defecto (Wan2.1: 480x832, 81 frames; CogVideoX: 480x720, 49 frames; 50 pasos), pero no incluye los valores obtenidos.

## Requisitos de hardware

- GPU Blackwell obligatoria para la ruta NVFP4 (RTX 5090 o cualquier GPU Blackwell con tensor cores NVFP4); el benchmark indica explicitamente "RTX 5090 or another Blackwell GPU".
- Driver NVIDIA >= 570, Python >= 3.10, aproximadamente 40 GB de disco para los modelos base.
- Entorno: PyTorch 2.9 + CUDA 12.8, diffusers 0.39 y FlashInfer, creado por `setup_env.sh` en un `.venv`.
- Tamano del repositorio: 3,1 GB (pesos cuantizados).
- Memoria GPU: no disponible en cifras concretas; el benchmark mide memoria pico y media durante denoising y decodificacion VAE.
- Opcion de despliegue alternativo: `--backend emu` con pesos BF16 de-cuantizados en cualquier GPU (lento, solo para comprobacion).
- Latencia y throughput: no disponibles en cifras; el benchmark reporta s/step y speedup frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRID W2A4 (este paquete) | No disponible (base 1.3B y 2B) | No disponible | No disponible (benchmark sin resultados publicados) | Apache 2.0 | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers | 1.300 millones | No disponible | No disponible | No disponible en la informacion | Modelo base en Hugging Face |
| THUDM/CogVideoX-2b | 2.000 millones | No disponible | No disponible | No disponible en la informacion | Modelo base en Hugging Face |

## Limitaciones y advertencias

- Requiere GPU Blackwell para la ruta NVFP4; en GPUs no Blackwell solo funciona el modo de emulacion BF16, que es lento y solo sirve para comprobacion.
- El benchmark se ejecuta con un unico prompt y configuraciones por defecto; no hay resultados publicados que permitan extrapolar a otros casos.
- La cuantizacion a 2 bits de pesos y 4 bits de activaciones implica perdida de precision numerica frente a BF16; el autotest compara una GEMM FP4 con una referencia, pero no se documentan metricas de calidad visual.
- En `grid_nvfp4.safetensors` los pesos ocupan 4,5 bits por peso en memoria pese a ser un codigo de 2 bits, porque se almacenan los valores E2M1 ya decodificados; solo la variante trellis alcanza 2,28 bits por peso.
- El codigo trellis de 2 bits no se decodifica dentro de la GEMM, por lo que la variante `grid-2bit` anade tiempo de decodificacion al paso medido.
- La variante W4A4 solo esta disponible para Wan2.1-T2V-1.3B, no para CogVideoX-2B.
- No se documentan idiomas soportados, sesgos conocidos ni restricciones adicionales de licencia; la licencia es Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso o validacion por terceros.
- El resto de pesos (embeddings, text encoder, VAE) se descargan en BF16 del hub en tiempo de ejecucion, lo que requiere acceso a red y ~40 GB de disco.

## Enlaces

- Hugging Face: https://huggingface.co/LiqunMa/speed
- Modelo base Wan2.1-T2V-1.3B-Diffusers: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Modelo base CogVideoX-2b: https://huggingface.co/THUDM/CogVideoX-2b
