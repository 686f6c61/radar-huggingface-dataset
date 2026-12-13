# dansolombrino/theta-1B-nvfp4

## Resumen

Theta-1B-nvfp4 es una versión cuantizada en NVFP4 del modelo fundacional `weightspacelabs/theta-1B`, publicado por el usuario dansolombrino. No se trata de un modelo de lenguaje al uso: Theta es un modelo de espacio de pesos (weight-space learning) que codifica los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite optimizar redes directamente en ese espacio latente. El problema que resuelve es la compresión y manipulación de checkpoints de modelos: reduce el footprint en disco 6,47 veces respecto a FP32 (de 3,77 GB a 0,58 GB) manteniendo la compatibilidad directa con el pipeline original `wsl-theta`.

La arquitectura es un autoencoder transformer con `d_model=1536`, 16 capas de encoder y 16 de decoder, con 942.475.904 parámetros totales, de los cuales se cuantizan 905.969.664 (96,13%). La cuantización emplea el esquema NVFP4 (E2M1 de 4 bits con escalas locales FP8 E4M3 por bloque de 16 y escala global FP32 por tensor), aplicada con AutoRound calibrado sobre 7 modelos abiertos y 32 ventanas de espacio de pesos, con verificación explícita de ausencia de fuga respecto al conjunto de evaluación.

Es relevante ahora porque demuestra que la cuantización de 4 bits agresiva puede aplicarse a un modelo de espacio de pesos sin destruir la geometría latente: la similitud coseno media del embedding de 128 dimensiones frente a FP32 es de 0,85988, y tras 10 pasos de refinamiento latente la precisión de reconstrucción se recupera hasta quedar a menos de medio punto del baseline FP32 en varias redes. La licencia MIT facilita su uso comercial y de investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer (16 capas encoder + 16 decoder, `d_model=1536`), modelo de espacio de pesos |
| Parametros totales | 942.475.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; opera sobre ventanas de pesos) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, bloque 16, escalas FP8 E4M3FN + escala global FP32 por tensor); capas no cuantizadas en FP32/FP16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`); librería pytorch |
| Modelo base | weightspacelabs/theta-1B |
| Parametros cuantizados | 905.969.664 (96,13%) |
| Tamano del repo | 2,3 GB (pesos publicados: 0,58 GB) |
| Ratio de compresion vs FP32 | 6,47x |
| VRAM pico (refinamiento 10 pasos) | 11,03 GiB |
| Similitud coseno media embedding 128-d vs FP32 | 0,85988 |

## Arquitectura y entrenamiento

Theta es un autoencoder transformer simétrico: 16 capas de encoder que proyectan los pesos de una red neuronal de entrada a un latente gaussiano de 128 dimensiones, y 16 capas de decoder que reconstruyen pesos funcionales a partir de ese latente. El modelo incluye mecanismos de condicionamiento (AdaLN) y módulos de proyección de señales de descripción y LAPE, además de un sampler gaussiano (`sampler.fc_mean`, `sampler.fc_std`) que parametriza el espacio latente. La cuantización NVFP4 se aplica solo a las 128 lineales de los bloques transformer del encoder y decoder; las 29 lineales de condicionamiento, E/S, AdaLN y sampler se mantienen sin cuantizar para preservar la sensibilidad al condicionamiento y la geometría exacta del latente.

La calibración de AutoRound se realizó sobre 7 modelos abiertos (variantes ViT tiny, base y small de WinKawaks, facebook, google, openai y timm) con 32 ventanas de espacio de pesos, todas provenientes de checkpoints no solapados. Cada pipeline de calibración ejecuta `check_no_eval_leakage(...)` contra una lista de exclusión que contiene los zoos de evaluación (ResNet-18 CIFAR-10/CIFAR-100, ViT CIFAR-10, GPT-2 LM1B, ViT-S, torchvision ResNet-18/50 y smallcnn-cifar10), garantizando que ninguna red de evaluación entra en calibración. Los kernels fusionados (`theta-kernels` v5) implementan emulación nativa de NVFP4 en Turing, Ampere, Ada Lovelace y Hopper, y usan los Tensor Cores FP4 nativos en Blackwell.

## Capacidades

- Codificación de pesos de redes neuronales en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a redes funcionales con pesos reconstruidos.
- Refinamiento latente en 10 pasos (Adam, `lr=0.05`) que recupera precisión de reconstrucción tras la cuantización.
- Optimización de redes en espacio latente sin entrenamiento directo en el espacio de pesos.
- Recalibración de BatchNorm sin etiquetas sobre imágenes de entrenamiento para ResNets.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta` sin modificar código.
- Emulación NVFP4 nativa en GPUs Turing, Ampere, Ada Lovelace y Hopper; Tensor Cores FP4 en Blackwell.
- Unpack BF16 drop-in en Ampere y Hopper como alternativa a la emulación.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Compresión de checkpoints en producción: almacenar y distribuir redes neuronales en 0,58 GB en lugar de 3,77 GB, con un ratio de 6,47x, reduciendo costes de almacenamiento y ancho de banda en registros de modelos.
- Búsqueda y recuperación de modelos por similitud: usar el embedding de 128 dimensiones (coseno 0,85988 frente a FP32) para indexar y buscar redes por cercanía en espacio de pesos en catálogos grandes.
- Ajuste fino en espacio latente: optimizar directamente el latente de 128 dimensiones en lugar de los pesos completos, reduciendo el coste computacional y de memoria del ajuste.
- Destilación y merging de redes: interpolar o combinar latentes de distintos modelos para generar variantes intermedias y evaluar su comportamiento tras decodificar.
- Investigación en weight-space learning: estudiar la geometría del espacio latente de Theta con una versión cuantizada que cabe en GPUs de consumo, comparando frente al baseline FP32 en el mismo harness.
- Despliegue en GPUs de gama consumer: ejecutar decodificación y refinamiento en RTX 2080 Ti, RTX 3090 o RTX 4090 gracias a la emulación NVFP4 de `theta-kernels` v5, con picos de 3,86 GiB (Turing), 4,81 GiB (Ampere) y 14,80 GiB (Ada, `bs=8` con CUDA graphs).
- Reconstrucción de redes tras cuantización: recuperar ResNet-18 CIFAR-10 hasta 82,4% Top-1 (frente a 82,7% del baseline FP32 refinado) mediante 10 pasos de refinamiento latente.

## Benchmarks y rendimiento

Reconstrucción de 7 redes con 10 pasos de refinamiento latente y preservación del embedding (evaluado con `WeightSpacePipeline.from_pretrained` sin modificar, siguiendo `refine.ipynb` y `embed.ipynb`):

| Red | Metrica | Original | FP32 baseline (paso 0 → 10) | Cuantizado (paso 0 → 10) | Delta refinado vs FP32 | R² pesos (paso 10) | Cos. embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 | 85,5% | 82,3% → 82,7% | 76,5% → 82,4% | -0,3% | 0,8473 | 0,89152 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 | 74,0% | 57,5% → 65,2% | 57,5% → 64,6% | -0,5% | 0,8627 | 0,82389 |
| ViT-S, CIFAR-10 (no vista) | Top-1 | 85,1% | 63,9% → 74,9% | 50,0% → (dato truncado en la información disponible) | no disponible | no disponible | no disponible |

Rendimiento de kernels por arquitectura de GPU (`theta-kernels` v5):

| Arquitectura | Aceleracion decode | Aceleracion refine | VRAM |
|---|---|---|---|
| Turing (SM75) | hasta 1,75x vs FP16 | hasta 1,43x vs FP16 | 3,86 GiB (1,34 GiB opt. latente) |
| Ampere (SM80/86) | hasta 1,86x vs BF16 | hasta 1,72x vs BF16 | 4,81 GiB |
| Ada Lovelace (SM89) | unpack NVFP4→FP8 en 1 paso, error 3x menor | no disponible | 14,80 GiB a `bs=8` con CUDA graphs, 502,1 ms/ventana |
| Hopper (SM90) | emulación nativa + unpack BF16 | no disponible | no disponible |
| Blackwell (SM100/120) | Tensor Cores FP4 nativos | no disponible | no disponible |

En Ada Lovelace se reporta un 63,75% de media alineada en 7 redes de visión y un NLL de GPT-2 de 6,46.

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 11,03 GiB.
- Turing (RTX 2080 Ti, T4): emulación NVFP4 nativa, 3,86 GiB en decode y 1,34 GiB en optimización latente; hasta 1,75x decode y 1,43x refine frente a FP16.
- Ampere (RTX 3090, RTX 3090 Ti, A100): emulación nativa, 4,81 GiB; hasta 1,86x decode y 1,72x refine frente a BF16; unpack BF16 drop-in disponible.
- Ada Lovelace (RTX 4090, L40S): emulación nativa con unpack NVFP4→FP8 en un paso (error 3x menor); 14,80 GiB con `bs=8` y CUDA graphs a 502,1 ms/ventana.
- Hopper (H100, H200): emulación nativa y unpack BF16 drop-in.
- Blackwell (RTX 5090, B200): Tensor Cores FP4 nativos, sin emulación.
- Cabe en GPUs de consumo: RTX 2080 Ti, RTX 3090, RTX 4090 y RTX 5090.
- Despliegue mediante la librería `wsl-theta` (`WeightSpacePipeline`) y los kernels fusionados de `theta-kernels` v5; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto.
- Throughput: 502,1 ms por ventana en Ada Lovelace con `bs=8` y CUDA graphs.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano pesos | Licencia | Formato |
|---|---|---|---|---|---|
| theta-1B-nvfp4 (este) | 942.475.904 | NVFP4 (96,13% de params) | 0,58 GB | MIT | safetensors (compressed-tensors) |
| theta-1B-bf16 | 942.475.904 | BF16 | no disponible | MIT | safetensors |
| theta-1B-fp8 | 942.475.904 | FP8 | no disponible | MIT | safetensors |
| theta-1B-int8-w8a8 | 942.475.904 | INT8 W8A8 | no disponible | MIT | safetensors |
| theta-1B-w4a16-autoround | 942.475.904 | W4A16 AutoRound | no disponible | MIT | safetensors |

Las cinco variantes comparten arquitectura y modelo base; la diferencia es el esquema de cuantización y el ratio de compresión. No se dispone de datos de rendimiento comparativos entre las variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües. Cualquier uso como LLM es un error de categoría.
- La cuantización NVFP4 introduce pérdida de fidelidad: la similitud coseno media del embedding de 128 dimensiones frente a FP32 es de 0,85988, no de 1,0.
- La reconstrucción sin refinamiento degrada notablemente (por ejemplo, ResNet-18 CIFAR-10 cae a 76,5% Top-1 en el paso 0); el refinamiento de 10 pasos es necesario para recuperar precisión.
- El refinamiento no iguala exactamente al baseline FP32: se observan deltas de -0,3% y -0,5% en Top-1 tras 10 pasos en ResNet-18.
- Los resultados de ViT-S CIFAR-10 aparecen truncados en la información disponible; no se puede verificar su comportamiento completo.
- Las 29 lineales de condicionamiento, E/S, AdaLN y sampler se mantienen sin cuantizar; modificar ese alcance rompería la geometría latente.
- La emulación NVFP4 en Turing, Ampere, Ada y Hopper no usa Tensor Cores FP4 nativos; el rendimiento real depende de la generación de GPU.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base `weightspacelabs/theta-1B` y de las redes que se codifiquen.
- El modelo está pensado para investigación en weight-space learning; no se documentan garantías de robustez en producción ni sesgos, al no operar sobre datos de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-1B-nvfp4
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Variante bf16: https://huggingface.co/dansolombrino/theta-1B-bf16
- Variante fp8: https://huggingface.co/dansolombrino/theta-1B-fp8
- Variante int8-w8a8: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Variante w4a16-autoround: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
