# dansolombrino/theta-3B-fp8

## Resumen

Theta-3B-fp8 es una versión cuantizada en FP8 del modelo fundacional `weightspacelabs/theta-3B`, publicado por el usuario dansolombrino. No es un modelo de lenguaje al uso: Theta es un modelo de espacio de pesos (weight-space learning) que codifica los pesos de redes neuronales PyTorch en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite optimizar redes directamente en ese espacio latente. Resuelve, por tanto, el problema de comprimir, reconstruir y refinar modelos en su propio espacio de pesos, no de generar texto.

La release FP8 emplea cuantización FineGrainedFP8 con bloques de 128×128 en formato E4M3FN sobre las 112 capas lineales de los bloques Transformer del encoder y decoder (el 97,05% de los 3.267.324.544 parámetros totales), manteniendo en precisión completa las 27 capas de acondicionamiento, E/S, AdaLN y sampler. El resultado es un checkpoint de 3,36 GB (3,13 GiB) frente a los 13,07 GB del original en FP32, una compresión de 3,88×, con una similitud coseno media del embedding de 128 dimensiones frente a FP32 de 0,95544.

Es relevante ahora porque ofrece inferencia nativa en Tensor Cores FP8 en arquitecturas Ada Lovelace, Hopper y Blackwell, con un pico de VRAM de 8,63 GiB para el refinamiento de 10 pasos, y mantiene compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` sin modificar el código de `wsl-theta`. La licencia MIT facilita su adopción tanto en investigación como en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder Transformer (14 capas encoder + 14 decoder, `d_model=3072`), espacio latente de 128 dimensiones |
| Parametros totales | 3.267.324.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de espacio de pesos) |
| Tipos de cuantizacion | FP8 E4M3FN FineGrained block-128×128 (release principal); existen hermanos bf16, int8-w8a8, w4a16-autoround y nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

Theta es un autoencoder Transformer que mapea los pesos de una red neuronal arbitraria a un vector latente de 128 dimensiones y los reconstruye de vuelta a una red funcional. El checkpoint tiene 3.267.324.544 parámetros distribuidos en 14 capas de encoder y 14 de decoder con dimensión de modelo 3072. La release FP8 cuantiza las 112 capas lineales de los bloques Transformer (97,05% de los parámetros) y preserva en precisión completa o media las 27 capas restantes: `input_layer`, `output_layer` y `position_embedding.mix` del encoder y decoder, las cabezas de modulación `adaln.linear` y `final_adaln.linear`, los módulos de proyección de señal LAPE y descripción (`signal_modules.*`) y el sampler gaussiano (`sampler.fc_mean`, `sampler.fc_std`). Esta protección busca preservar la sensibilidad del acondicionamiento y la geometría exacta del latente.

La cuantización se realizó con `FineGrainedFP8Config` de Hugging Face, con pesos FP8 E4M3FN en bloques de 128×128 y activaciones FP8 dinámicas, y es data-free: no requiere dataset de calibración. El pipeline de calibración aplica `check_no_eval_leakage(...)` contra una lista de exclusión de evaluación que incluye los zoos `eval-zoo-resnet18-cifar10`, `eval-zoo-resnet18-cifar100`, `eval-zoo-vit-cifar10` y `eval-zoo-gpt2-lm1b`, además de `vit_small_patch16_224.augreg_in1k`, `WinKawaks/vit-small-patch16-224`, `torchvision:resnet18`, `torchvision:resnet50` y `smallcnn-cifar10`, garantizando cero fugas de datos de evaluación. Los kernels fusionados (`theta-kernels` v5) ofrecen 532 TOPS vía cuBLASLt con backward de FA2 cuantizado, hasta 3,22× de aceleración en el refinamiento de 7 redes y 5,70× en optimización latente frente a BF16.

## Capacidades

- Codificación de pesos de redes PyTorch en un latente diferenciable de 128 dimensiones.
- Decodificación del latente a redes neuronales funcionales.
- Refinamiento latente de 10 pasos con Adam (`lr=0.05`) para recuperar rendimiento tras la reconstrucción.
- Optimización de redes directamente en el espacio latente.
- Embedding de modelos (representación vectorial de una red completa).
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta` sin modificar el código.
- Inferencia nativa en Tensor Cores FP8 en GPU Ada Lovelace, Hopper y Blackwell, con fallback dequantizado a BF16/FP16 en Ampere y Turing.
- No es un modelo generativo de texto: no soporta tool calling, agentes ni capacidades multilingües en el sentido habitual.

## Casos de uso

- Compresión de checkpoints en producción: sustituir el checkpoint FP32 de Theta (13,07 GB) por la versión FP8 (3,36 GB) reduce el almacenamiento 3,88× y el coste de transferencia sin cambiar el código de inferencia.
- Reconstrucción y refinamiento de redes preentrenadas: codificar un ResNet o ViT en el latente, decodificarlo y aplicar 10 pasos de refinamiento para recuperar precisión top-1 (por ejemplo, ResNet-18 en CIFAR-10 pasa de 83,4% a 84,2%).
- Búsqueda y optimización en espacio de pesos: optimizar directamente en el latente de 128 dimensiones en lugar de en el espacio de parámetros completo, con aceleración de hasta 5,70× en GPU Ada Lovelace.
- Embedding de modelos para clustering o recuperación: usar el vector latente de 128 dimensiones para comparar arquitecturas o detectar redes similares (coseno de 0,95544 frente a FP32).
- Despliegue en GPU de consumo: el refinamiento de 10 pasos cabe en 8,63 GiB de VRAM, lo que permite ejecutarlo en una RTX 4090 con Tensor Cores FP8 nativos.
- Investigación en meta-aprendizaje y weight-space learning: servir como base cuantizada para experimentos que requieran codificar y decodificar muchos modelos con bajo coste de memoria.
- Servicio de inferencia con `theta-kernels`: aprovechar los kernels fusionados (532 TOPS cuBLASLt, FA2 bwd cuantizado, CUDA graphs con `bs=8` a 496,5 ms/ventana) para pipelines de refinamiento por lotes.

## Benchmarks y rendimiento

Resultados de reconstrucción de 7 redes con refinamiento latente de 10 pasos y preservación del embedding de 128 dimensiones, medidos con el pipeline sin modificar de Weight Space Labs:

| Red | Métrica | Original | FP32 (paso 0 → 10) | Cuantizado (paso 0 → 10) | Δ refinado vs FP32 | R² pesos (paso 10) | Cos. emb. 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no visto) | Top-1 ↑ | 85,5% | 83,0% → 84,1% | 83,4% → 84,2% | +0,1% | 0,9232 | 0,94861 |
| ResNet-18, CIFAR-100 (no visto) | Top-1 ↑ | 74,0% | 61,0% → 66,3% | 60,7% → 65,5% | -0,8% | 0,8841 | 0,97159 |
| ViT-S, CIFAR-10 (no visto) | Top-1 ↑ | 85,1% | 72,9% → 81,9% | 73,2% → 81,9% | +0,0% | 0,9237 | 0,95455 |
| ResNet-18, ImageNet | Top-1 ↑ | 69,8% | 52,4% → 62,3% | 51,8% → 62,4% | +0,0% | 0,9387 | 0,98436 |
| ResNet-50, ImageNet | Top-1 ↑ | 76,1% | 60,0% → 67,7% | 59,6% → 67,6% | -0,1% | 0,9072 | 0,94689 |
| ViT-S, ImageNet | Top-1 ↑ | 78,8% | 0,9% → 30,6% | 0,7% → 27,4% | -3,2% | 0,9188 | 0,89294 |
| GPT-2 (6L×128), LM1B (no visto) | NLL ↓ | 4,68 | 6,73 → 6,40 | 6,74 → 6,38 | -0,02 | 0,9560 | 0,98914 |
| Media visión (6 redes) | Top-1 ↑ | 78,2% | 55,04% → 65,47% | 54,89% → 64,82% | -0,65% | — | 0,95544 |

Rendimiento de kernels en Ada Lovelace (RTX 4090/L40S, SM89) con `theta-kernels` v5: 532 TOPS cuBLASLt con FA2 bwd cuantizado, hasta 3,22× en refinamiento de 7 redes y 5,70× en optimización latente frente a BF16, CUDA graphs no checkpointed con `bs=8` a 496,5 ms/ventana y modo `low_memory=True` sin `W^T`.

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 8,63 GiB.
- Tamaño del checkpoint en disco: 3,36 GB (3,13 GiB).
- Turing (RTX 2080 Ti, T4, SM75): fallback dequantizado a FP16.
- Ampere (RTX 3090, A100, SM80/86): fallback dequantizado a BF16, drop-in.
- Ada Lovelace (RTX 4090, L40S, SM89): Tensor Cores FP8 nativos con `theta-kernels` v5.
- Hopper (H100, H200, SM90): Tensor Cores FP8 nativos con `theta-kernels` v5.
- Blackwell (RTX 5090, B200, SM100/120): Tensor Cores FP8 nativos con `theta-kernels` v5.
- Cabe en GPU de consumo: sí, por ejemplo una RTX 4090 con 24 GiB ejecuta el refinamiento completo con margen.
- Despliegue: PyTorch con `wsl-theta` y `theta-kernels` v5; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia: 496,5 ms por ventana con CUDA graphs `bs=8` no checkpointed en Ada Lovelace; aceleración de 3,22× y 5,70× frente a BF16 en refinamiento y optimización latente respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dansolombrino/theta-3B-fp8 | 3.267.324.544 | no aplica | FP8 E4M3FN block-128×128 | MIT | Hugging Face |
| dansolombrino/theta-3B-bf16 | no disponible | no aplica | BF16 | MIT | Hugging Face |
| dansolombrino/theta-3B-int8-w8a8 | no disponible | no aplica | INT8 W8A8 | MIT | Hugging Face |
| dansolombrino/theta-3B-w4a16-autoround | no disponible | no aplica | W4A16 | MIT | Hugging Face |
| dansolombrino/theta-3B-nvfp4 | no disponible | no aplica | NVFP4 | MIT | Hugging Face |
| weightspacelabs/theta-3B (base) | 3.267.324.544 | no aplica | FP32 (13,07 GB) | MIT | Hugging Face |

No se dispone de información sobre modelos de terceros comparables en la categoría de weight-space learning en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües.
- La cuantización FP8 introduce una pérdida medible: la media de top-1 en visión baja 0,65 puntos frente a FP32 tras el refinamiento, con el caso más desfavorable en ViT-S/ImageNet (-3,2%).
- El refinamiento latente es necesario para recuperar rendimiento; sin los 10 pasos, la precisión cae drásticamente (por ejemplo, ViT-S/ImageNet pasa de 0,7% a 27,4% solo tras refinamiento).
- El refinamiento de ResNets requiere recalibración de BatchNorm sin etiquetas sobre 512 imágenes de entrenamiento.
- La evaluación de GPT-2 se hizo sobre 256 bloques de LM1B verificados dentro de 0,0001 de NLL respecto al split completo, lo que limita la generalización de esa métrica.
- La ganancia de rendimiento FP8 depende de la arquitectura: en Turing y Ampere se ejecuta como fallback dequantizado, sin aceleración nativa.
- El modo `low_memory=True` elimina `W^T` y puede afectar al rendimiento en escenarios concretos; no se documentan sus límites exactos.
- No se han publicado datos sobre sesgos, alucinación o comportamiento en idiomas porque el modelo no opera en ese dominio.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base `weightspacelabs/theta-3B` y de las redes que se codifiquen con Theta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-3B-fp8
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release bf16: https://huggingface.co/dansolombrino/theta-3B-bf16
- Release int8-w8a8: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Release w4a16-autoround: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Release nvfp4: https://huggingface.co/dansolombrino/theta-3B-nvfp4
