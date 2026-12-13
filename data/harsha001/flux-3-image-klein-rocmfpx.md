# Harsha001/flux-3-image-klein-ROCmFPX

## Resumen

FLUX.3 Image Klein — ROCmFPX GGUF es una cuantización no oficial del modelo de difusión texto-a-imagen `black-forest-labs/flux-3-image-klein`, publicada por el usuario Harsha001. El repositorio contiene el transformer de difusión convertido a formatos ROCmFPX (variantes de 8, 6, 4 y 3 bits basadas en bloques con escalas UE4M3) para su uso con una bifurcación específica de `stable-diffusion.cpp` sobre el fork de ggml de ROCmFPX, orientado a kernels rápidos en GPUs AMD.

El modelo base es un transformer de difusión de aproximadamente 5.550 millones de parámetros (11,1 GB en BF16), que en esta ficha se distribuye cuantizado en archivos GGUF de entre 2,5 GB y 5,5 GB. La relevancia de esta publicación es doble: por un lado, ofrece una vía para ejecutar FLUX.3 en hardware AMD con `stable-diffusion.cpp`; por otro, la propia model card documenta con métricas objetivas (PSNR, SSIM, LPIPS) que los formatos ROCmFPX quedan por debajo de las cuantizaciones estándar de ggml de tamaño comparable en este modelo.

El autor advierte de tres limitaciones críticas: los archivos requieren un parche específico de 29 líneas sobre `stable-diffusion.cpp` (no funcionan con `sd.cpp` estándar ni con ComfyUI-GGUF), no se han probado en hardware AMD real y los archivos del repositorio serán eliminados en las semanas siguientes a la publicación del aviso del 13 de diciembre de 2026. La licencia es la FLUX Kommunity License, de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo base FLUX.3 Image Klein) |
| Parametros totales | 5.548.681.984 (transformer de difusion; 11,1 GB en BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el codificador de texto es Qwen3-VL-4B-Instruct) |
| Tipos de cuantizacion | ROCmFPX 8 bits (Q8_0), 6 bits (Q6_0), ROCmFP4 4 bits (Q4_0 y Q4_0 FAST), ROCmI4 4 bits enteros con signo, ROCmFP3 3 bits (preview) |
| Idiomas soportados | no disponible (prompts en lenguaje natural, sin lista declarada) |
| Licencia | FLUX Kommunity License (uso no comercial) |
| Formato de pesos | GGUF (variantes ROCmFPX / ROCmFP4 / ROCmI4) |
| Tamano del repositorio | 22,5 GB |
| Resolucion de entrenamiento/inferencia | 1024x1024 (en las pruebas documentadas) |
| Pasos de muestreo en pruebas | 16, sampler Euler, cfg-scale 1.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión de FLUX.3, con 5.550 millones de parámetros en el bloque de difusión (11,1 GB en BF16). En esta publicación no se reentrena nada: se cuantizan los pesos del transformer de difusión a formatos ROCmFPX, mientras que las capas que `sd.cpp` mantiene en precisión completa para FLUX (proyecciones de entrada y salida, time embedding, biases y normas) permanecen en BF16. El pipeline completo requiere además un codificador de texto externo (Qwen3-VL-4B-Instruct en GGUF) y el VAE `ae.safetensors` del repositorio original.

El proceso de cuantización documentado consta de cuatro pasos: compilación de `stable-diffusion.cpp` (commit `b13a482`) sobre el fork ROCmFPX de ggml (commit `fb08d7c`) con el parche `sdcpp-rocmfpx.patch`; generación de una importance matrix a partir del modelo BF16 sobre 16 prompts de calibración (distintos de los de prueba) a 1024x1024 y 16 pasos; conversión con `sd-cli -M convert --type <tipo> --imat-in imatrix.dat`; y medición de calidad en GPU expandiendo cada peso cuantizado a F32 en carga, de modo que las métricas reflejan los pesos almacenados y no los kernels nativos del fork. El autor indica que los kernels GPU propios del fork para estos tipos son incorrectos en NVIDIA y que no se han usado; en AMD pueden redondear de forma distinta y los archivos no se han probado en hardware AMD.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image) con el pipeline FLUX.3, a resolución 1024x1024 en las pruebas documentadas.
- Composición y seguimiento del prompt preservados en todas las cuantizaciones evaluadas, con pérdida de detalle creciente a menor número de bits.
- Integración con `stable-diffusion.cpp` mediante `sd-cli`, con soporte de sampler Euler, cfg-scale y número de pasos configurable.
- Uso de un codificador de texto multimodal externo (Qwen3-VL-4B-Instruct), aunque la model card no detalla si el pipeline explota sus capacidades de visión.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingüe explícito ni lista de idiomas.
- No se documentan modos especiales (thinking, audio, vídeo) en la información disponible.

## Casos de uso

- Exploración de FLUX.3 en hardware AMD: el repositorio está pensado para ejecutar el transformer de difusión con kernels ROCmFPX en GPUs AMD mediante `stable-diffusion.cpp`, lo que permite evaluar el modelo base en entornos ROCm sin depender de CUDA.
- Prototipado con requisitos de VRAM reducidos: el archivo Q4_0 ROCmFP4 FAST ocupa 2,9 GB (frente a 11,1 GB en BF16), lo que facilita probar el pipeline en GPUs con poca memoria a costa de una caída medible de calidad (PSNR 20,2, SSIM 0,794, LPIPS 0,175).
- Generación de imágenes de referencia para validación de cuantizaciones: los pares BF16/cuantizado con la misma semilla y prompt permiten construir conjuntos de comparación y medir PSNR, SSIM y LPIPS de nuevas conversiones.
- Investigación sobre formatos de cuantización: los datos publicados (Q8_0, Q6_0, ROCmFP4, ROCmI4, ROCmFP3 y baselines de ggml estándar) sirven como referencia para estudiar el impacto de distintos esquemas de bloques y escalas UE4M3 en modelos de difusión.
- Evaluación de la importance matrix en difusión: el flujo documentado (16 prompts de calibración, 1024x1024, 16 pasos) es reproducible y sirve para analizar cómo afecta la calibración a la fidelidad de los pesos cuantizados.
- Docencia y experimentación con licencia no comercial: dado que la FLUX Kommunity License restringe el uso comercial, el repositorio encaja en entornos académicos y de investigación donde se necesita una versión ligera del modelo sin fines de explotación comercial.
- Integración en pipelines de CI para regresión visual: la combinación de semilla fija, prompt fijo y métricas objetivas permite detectar degradaciones al cambiar de versión de `stable-diffusion.cpp` o del fork ROCmFPX.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la imagen BF16 con la misma semilla y prompt (8 prompts, 1024x1024, 16 pasos, Euler). PSNR y SSIM más altos indican mayor cercanía; LPIPS más bajo indica menor distancia perceptual. Como referencia de escala, los mismos pesos BF16 ejecutados en matemática BF16 en lugar de F32 dan PSNR 42,3, SSIM 0,994 y LPIPS 0,004.

| Archivo | Tamano | PSNR (dB) | SSIM | LPIPS | Notas |
|---|---:|---:|---:|---:|---|
| Q8_0_ROCMFPX | 5,5 GB | 30,4 | 0,969 | 0,025 | ROCmFPX 8 bits, escalas UE4M3 |
| Q6_K_ROCMFPX | 4,4 GB | 26,2 | 0,922 | 0,070 | ROCmFPX 6 bits (tipo Q6_0_ROCMFPX) |
| Q4_0_ROCMFP4 | 3,1 GB | 19,4 | 0,783 | 0,177 | ROCmFP4 4 bits |
| Q4_0_ROCMFP4_FAST | 2,9 GB | 20,2 | 0,794 | 0,175 | ROCmFP4 4 bits, una escala por bloque |
| Q4_0_ROCMI4 | 2,9 GB | 19,6 | 0,777 | 0,188 | Enteros 4 bits con signo y escala UE4M3 |
| Q3_0_ROCMFPX | 2,5 GB | 17,6 | 0,693 | 0,280 | ROCmFP3 3 bits (preview), perdida visible |
| Q8_0 (ggml estandar, baseline) | 5,6 GB | 34,6 | 0,984 | 0,011 | Solo referencia |
| Q4_K (ggml estandar, baseline) | 3,1 GB | 20,7 | 0,816 | 0,154 | Solo referencia |
| Q4_0 (ggml estandar, baseline) | 3,1 GB | 19,1 | 0,787 | 0,171 | Solo referencia |

El propio autor señala que, en este modelo, Q8_0_ROCMFPX queda por debajo del Q8_0 estándar de tamaño similar, y Q4_0_ROCMFP4 por debajo del Q4_K estándar de tamaño similar. No se publican mediciones de velocidad de los kernels ROCmFPX en AMD para modelos de imagen. Tampoco se publica el archivo Q2_0_ROCMFPX (LPIPS 0,72, las imágenes ya no siguen la referencia).

## Requisitos de hardware

- VRAM estimada para el transformer de difusión: entre 2,5 GB (Q3_0) y 5,5 GB (Q8_0) solo para los pesos; hay que sumar el codificador de texto Qwen3-VL-4B-Instruct en Q8_0 y el VAE, además de las activaciones a 1024x1024.
- GPU recomendadas: no disponibles en la información proporcionada; el repositorio está orientado a GPUs AMD con ROCm, pero el autor indica que los archivos no se han probado en hardware AMD.
- Compatibilidad con GPU de consumo: los tamaños de pesos (2,5-5,5 GB) sugieren que caben en GPUs de consumo con suficiente VRAM libre una vez sumados codificador de texto, VAE y activaciones, pero no se aportan cifras medidas.
- Opciones de despliegue: exclusivamente `stable-diffusion.cpp` compilado contra el fork ROCmFPX de ggml con `sdcpp-rocmfpx.patch`. `sd.cpp` estándar, ComfyUI-GGUF y otros runners no reconocen estos tipos.
- Latencia y throughput: no disponibles. El autor indica que la velocidad de los formatos ROCmFPX para modelos de imagen en AMD no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros (transformer) | Contexto / resolucion | Calidad documentada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.3 Image Klein ROCmFPX (esta ficha) | 5.548.681.984 | 1024x1024 en pruebas | PSNR 30,4 (Q8), 19,4 (Q4) | FLUX Kommunity (no comercial) | GGUF en HF; requiere fork de sd.cpp; archivos con borrado anunciado |
| FLUX.3 Image Klein BF16 (original) | 5.548.681.984 | 1024x1024 en pruebas | Referencia (BF16 vs F32: PSNR 42,3) | FLUX Kommunity (no comercial) | Repositorio oficial de Black Forest Labs |
| FLUX.3 Image Klein Q8_0 ggml estandar | 5.548.681.984 | 1024x1024 en pruebas | PSNR 34,6, SSIM 0,984, LPIPS 0,011 | FLUX Kommunity (no comercial) | Cuantizacion ggml estandar, ejecutable en runners convencionales |
| FLUX.3 Image Klein Q4_K ggml estandar | 5.548.681.984 | 1024x1024 en pruebas | PSNR 20,7, SSIM 0,816, LPIPS 0,154 | FLUX Kommunity (no comercial) | Cuantizacion ggml estandar, ejecutable en runners convencionales |

No se dispone de datos de benchmarks frente a otros modelos de difusión (por ejemplo, generaciones anteriores de FLUX u otros text-to-image) en la información proporcionada.

## Limitaciones y advertencias

- Requiere un parche específico (`sdcpp-rocmfpx.patch`, 29 líneas) y el fork ROCmFPX de ggml; no funciona con `stable-diffusion.cpp` estándar ni con ComfyUI-GGUF.
- Los archivos no se han probado en hardware AMD; las métricas se midieron expandiendo los pesos a F32 en carga, no con los kernels nativos del fork.
- El autor reconoce que los kernels GPU del fork para estos tipos son incorrectos en NVIDIA.
- Pérdida de calidad medible frente a cuantizaciones estándar de tamaño similar: Q8_0_ROCMFPX (PSNR 30,4) por debajo de Q8_0 ggml (34,6); Q4_0_ROCMFP4 (19,4) por debajo de Q4_K (20,7).
- La cuantización a 3 bits (Q3_0_ROCMFPX) presenta pérdida visible de calidad (LPIPS 0,280) y la de 2 bits no se publica por pérdida total de fidelidad al prompt.
- Licencia FLUX Kommunity: uso no comercial; cualquier explotación comercial requiere revisar `LICENSE.md` y `NOTICE.md` del repositorio.
- El repositorio no es una publicación oficial de Black Forest Labs.
- Aviso del 13 de diciembre de 2026: los archivos del modelo se eliminarán en una o dos semanas; el repositorio y el README permanecerán como documentación.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe del modelo base en la información disponible.
- El pipeline completo depende de componentes externos (codificador Qwen3-VL-4B-Instruct en GGUF y VAE `ae.safetensors`) que deben obtenerse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/flux-3-image-klein-ROCmFPX
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Fork ROCmFPX de ggml: https://github.com/charlie12345/ROCmFPX
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Codificador de texto Qwen3-VL-4B-Instruct GGUF: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Parche de integración: `sdcpp-rocmfpx.patch` (incluido en el repositorio)
- Comparativa visual BF16 vs cuantizaciones: `comparison.jpg` (incluida en el repositorio)
- Licencia y avisos: `LICENSE.md` y `NOTICE.md` (incluidos en el repositorio)
