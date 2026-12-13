# dansolombrino/theta-200M-fp8

## Resumen

Theta-200M-fp8 es la versión cuantizada en FP8 del modelo fundacional `weightspacelabs/theta-200M` de Weight Space Labs, publicada por el usuario dansolombrino. No es un modelo de lenguaje al uso: es un autoencoder que aprende a codificar los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, y a decodificarlos de vuelta en redes funcionales. Resuelve el problema de manipular y optimizar redes neuronales directamente en el espacio de pesos, sin necesidad de entrenarlas de nuevo desde cero.

La relevancia de esta release concreta está en la compresión: aplica cuantización FP8 E4M3 con granularidad de bloque 128×128 sobre el 93,12% de los parámetros (201,3 millones de los 216,2 millones totales), reduciendo el checkpoint de 0,86 GB en FP32 a 0,23 GB, un factor de 3,74×. El modelo mantiene compatibilidad directa con el pipeline original `WeightSpacePipeline.from_pretrained(...)` sin modificar el código de usuario.

Arquitectura transformer con 8 capas de encoder y 8 de decoder, `d_model=1024` y un total de 216.198.784 parámetros. Está pensado para investigación en weight-space learning: reconstrucción de redes, refinamiento latente en 10 pasos y optimización de redes en espacio latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas encoder + 8 capas decoder, `d_model=1024`) con sampler latente gaussiano de 128 dimensiones |
| Parametros totales | 216.198.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3FN con granularidad de bloque 128×128 (FineGrainedFP8Config de Hugging Face); 64 lineales del core encoder/decoder cuantizados, 21 lineales de condicionamiento/I/O/AdaLN/sampler preservados en precisión completa o media |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo base es un autoencoder transformer con 8 capas de encoder y 8 de decoder, dimensión de modelo 1024, que proyecta los pesos de una red neuronal arbitraria a un vector latente de 128 dimensiones mediante un sampler gaussiano (`sampler.fc_mean`, `sampler.fc_std`). El decoder reconstruye pesos funcionales a partir de ese latente, con módulos de condicionamiento AdaLN y proyecciones de señal LAPE/description para guiar la reconstrucción.

Esta release aplica cuantización FP8 E4M3FN data-free con bloques de 128×128 sobre los 64 lineales del core del transformer, manteniendo en precisión completa los 21 lineales sensibles (input/output layers, position embedding mix, cabezas AdaLN, módulos de señal y sampler). La calibración no requiere dataset y aplica una comprobación `check_no_eval_leakage(...)` contra una lista de exclusión de redes de evaluación (zoos ResNet-18 CIFAR-10/100, ViT CIFAR-10, GPT-2 LM1B, ViT-S, ResNet-18/50 de torchvision, smallcnn-cifar10) para garantizar cero filtración. Los kernels fusionados (`theta-kernels` v5) habilitan FP8 nativo en GPUs Ada Lovelace, Hopper y Blackwell, con fallback de dequantización a BF16 en Ampere y FP16 en Turing.

## Capacidades

- Codificación de pesos de redes PyTorch en un espacio latente diferenciable de 128 dimensiones.
- Decodificación de latentes a redes neuronales funcionales.
- Refinamiento latente en 10 pasos (Adam, `lr=0.05`) con recalibración de BatchNorm no etiquetada.
- Optimización de redes directamente en espacio latente (hasta 5,70× más rápida que BF16 en GPUs Ada con kernels nativos FP8).
- Reconstrucción de arquitecturas diversas: ResNet-18/50, ViT-S, GPT-2 (6 capas × 128).
- Embeddings de modelo de 128 dimensiones para comparación y búsqueda entre redes.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` sin modificar código.
- No soporta tool calling, agentes, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Búsqueda y recuperación de redes neuronales: usar los embeddings de 128 dimensiones para indexar checkpoints y encontrar arquitecturas o pesos similares mediante similitud coseno, con una preservación de embedding de 0,74–0,99 frente a FP32 según la red.
- Compresión de repositorios de checkpoints: almacenar redes codificadas en el latente de Theta reduce el footprint en disco 3,74× frente a FP32, útil para zoos de modelos de investigación.
- Refinamiento de redes preentrenadas sin datos etiquetados: el pipeline de 10 pasos con recalibración de BatchNorm permite recuperar precisión tras perturbaciones, con deltas de -0,3% de media en visión frente a la línea base FP32.
- Optimización en espacio latente en producción: con kernels FP8 nativos en RTX 4090, L40S, H100 o B200 se obtiene hasta 5,70× de aceleración frente a BF16 en optimización latente, adecuado para pipelines de investigación que iteran sobre muchas redes.
- Estudio de transferencia entre arquitecturas: el modelo reconstruye tanto ResNet como ViT y GPT-2, lo que permite experimentar con interpolación y manipulación de pesos entre familias.
- Despliegue en hardware de gama media: el pico de VRAM de 5,10 GiB para refinamiento de 10 pasos cabe en GPUs consumer, y el fallback BF16/FP16 permite ejecutarlo en Ampere y Turing sin kernels FP8.
- Investigación en weight-space learning: servir como base para estudiar geometría del espacio de pesos, ya que preserva la geometría latente al mantener sin cuantizar los módulos de condicionamiento y sampler.

## Benchmarks y rendimiento

Reconstrucción de 7 redes con 10 pasos de refinamiento latente, comparando línea base FP32 y versión cuantizada en el mismo harness:

| Red | Métrica | Original | FP32 (paso 0 → 10) | FP8 (paso 0 → 10) | Δ refinado vs FP32 | R² pesos (paso 10) | Cos embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 ↑ | 85,5% | 78,5% → 80,1% | 78,2% → 80,0% | -0,2% | 0,8042 | 0,76933 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 ↑ | 74,0% | 58,9% → 62,2% | 58,6% → 61,7% | -0,5% | 0,8461 | 0,80163 |
| ViT-S, CIFAR-10 (no vista) | Top-1 ↑ | 85,1% | 39,6% → 58,7% | 40,3% → 61,1% | +2,4% | 0,7776 | 0,81784 |
| ResNet-18, ImageNet | Top-1 ↑ | 69,8% | 34,0% → 42,5% | 32,9% → 42,1% | -0,5% | 0,8775 | 0,81279 |
| ResNet-50, ImageNet | Top-1 ↑ | 76,1% | 16,7% → 19,9% | 8,6% → 16,7% | -3,1% | 0,7740 | 0,74331 |
| ViT-S, ImageNet | Top-1 ↑ | 79,9% | 0,1% → 0,1% | 0,1% → 0,1% | -0,0% | 0,8580 | 0,93584 |
| GPT-2 (6L×128), LM1B (no vista) | NLL ↓ | 4,68 | 8,14 → 6,98 | 8,62 → 6,92 | -0,05 | 0,9408 | 0,98689 |
| Media visión (6 redes) | Top-1 ↑ | 78,4% | 37,98% → 43,93% | 36,45% → 43,61% | -0,32% | — | — |

Rendimiento de kernels en GPUs Ada Lovelace (RTX 4090 / L40S): 532 TOPS con cuBLASLt, hasta 3,22× de aceleración en refinamiento de 7 redes y 5,70× en optimización latente frente a BF16, con CUDA graphs no checkpointed a `bs=8` en 496,5 ms/ventana.

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 5,10 GiB.
- Tamaño del checkpoint cuantizado: 0,23 GB (0,22 GiB); base FP32: 0,86 GB.
- Turing (RTX 2080 Ti, T4, SM75): fallback de dequantización a FP16.
- Ampere (RTX 3090, A100, SM80/86): fallback de dequantización a BF16, drop-in.
- Ada Lovelace (RTX 4090, L40S, SM89): FP8 nativo con `theta-kernels` v5.
- Hopper (H100, H200, SM90): FP8 nativo con `theta-kernels` v5.
- Blackwell (RTX 5090, B200, SM100/120): FP8 nativo con `theta-kernels` v5.
- Cabe en GPUs consumer (RTX 3090, RTX 4090, RTX 5090) tanto en modo nativo FP8 como en fallback.
- Despliegue mediante PyTorch y el pipeline `wsl-theta` (`WeightSpacePipeline.from_pretrained`); kernels fusionados vía `theta-kernels` del repositorio `dansolombrino/theta-quant`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible (no es un modelo de lenguaje).

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño en disco | Licencia | Notas |
|---|---|---:|---:|---|---|
| `dansolombrino/theta-200M-fp8` | 216,2 M | FP8 E4M3 bloque 128×128 | 0,23 GB | MIT | FP8 nativo en Ada/Hopper/Blackwell |
| `dansolombrino/theta-200M-bf16` | 216,2 M | BF16 | No disponible | MIT | Release hermana sin cuantizar |
| `dansolombrino/theta-200M-int8-w8a8` | 216,2 M | INT8 W8A8 | No disponible | MIT | Release hermana con cuantización INT8 |
| `dansolombrino/theta-200M-w4a16-autoround` | 216,2 M | W4A16 | No disponible | MIT | Release hermana de 4 bits |
| `dansolombrino/theta-200M-nvfp4` | 216,2 M | NVFP4 | No disponible | MIT | Release hermana en FP4 para Blackwell |
| `weightspacelabs/theta-200M` (base) | 216,2 M | FP32 | 0,86 GB | MIT | Checkpoint original de referencia |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni soporta tool calling. Cualquier uso conversacional es un error de categoría.
- La cuantización FP8 introduce degradación medible: R² de pesos entre 0,77 y 0,94 según la red, y pérdida de hasta 3,1% de Top-1 en ResNet-50 ImageNet tras refinamiento frente a FP32.
- El embedding latente no es idéntico al de FP32: similitud coseno media de 0,83823, con casos como ResNet-50 ImageNet en 0,74331. No apto si se requiere equivalencia exacta con el modelo base.
- ViT-S en ImageNet no se recupera en ninguno de los dos casos (0,1% Top-1): limitación del modelo base, no de la cuantización, pero relevante para no sobreinterpretar resultados.
- La reconstrucción de ResNet-50 en ImageNet parte de un 8,6% de Top-1 en el paso 0 en FP8 frente a 16,7% en FP32, lo que indica mayor sensibilidad de redes profundas a la cuantización.
- Los kernels FP8 nativos solo están disponibles en Ada Lovelace, Hopper y Blackwell; en Ampere y Turing se ejecuta en fallback BF16/FP16, perdiendo las aceleraciones anunciadas.
- No hay datos publicados sobre sesgos, alucinación o comportamiento multilingüe porque el modelo no procesa lenguaje natural.
- Licencia MIT permite uso comercial, pero el modelo está orientado a investigación en weight-space learning; no se documentan garantías de robustez en producción.
- El repo tiene 62 descargas y 0 likes en el momento de la ficha: ecosistema muy pequeño, sin validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-200M-fp8
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Release BF16 hermana: https://huggingface.co/dansolombrino/theta-200M-bf16
- Release INT8 W8A8 hermana: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Release W4A16 AutoRound hermana: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
- Release NVFP4 hermana: https://huggingface.co/dansolombrino/theta-200M-nvfp4
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
