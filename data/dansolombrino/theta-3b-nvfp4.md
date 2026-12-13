# dansolombrino/theta-3B-nvfp4

## Resumen

Theta-3B-nvfp4 es una versión cuantizada a NVFP4 del modelo fundacional `weightspacelabs/theta-3B`, desarrollado por Weight Space Labs y redistribuido en formato comprimido por el usuario dansolombrino. Theta no es un modelo de lenguaje al uso: es un modelo de espacio de pesos (weight-space model) que codifica los pesos de otras redes neuronales PyTorch en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite optimizar arquitecturas directamente en ese espacio latente.

La relevancia de esta release concreta es la compresión: pasa de un checkpoint base de 13,07 GB en FP32 a 1,98 GB, un ratio de 6,61×, manteniendo compatibilidad directa con el pipeline original `WeightSpacePipeline.from_pretrained(...)` sin modificar código. La cuantización cubre el 97,05% de los 3.267.324.544 parámetros totales (112 capas lineales de los bloques transformer del encoder y decoder), dejando 27 capas de acondicionamiento, E/S, AdaLN y sampler en precisión completa o media.

El modelo está pensado para investigadores que trabajan en meta-aprendizaje, reconstrucción de pesos, embeddings de modelos y optimización en espacio latente, no para generación de texto o tareas de NLP convencionales. Se distribuye bajo licencia MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (14 capas encoder + 14 capas decoder, `d_model=3072`) para codificación/decodificación de pesos en espacio latente |
| Parametros totales | 3.267.324.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas locales FP8 E4M3FN por bloque de 16 + escala global FP32 por tensor); 97,05% de parámetros cuantizados, 27 capas lineales en precisión completa/media |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (`compressed-tensors`, `nvfp4-pack-quantized`) |
| Tamano del repositorio | 3,7 GB (pesos publicados: 1,98 GB / 1,84 GiB) |
| Ratio de compresion vs FP32 | 6,61× |
| VRAM pico (refinamiento de 10 pasos) | 12,20 GiB |
| Similitud coseno media del embedding 128-d vs FP32 | 0,94276 |
| Modelo base | weightspacelabs/theta-3B |

## Arquitectura y entrenamiento

Theta-3B es un transformer encoder-decoder con `d_model=3072` y 14 capas en cada mitad. El encoder transforma los pesos de una red neuronal arbitraria en un vector latente de 128 dimensiones; el decoder reconstruye pesos funcionales a partir de ese vector. El modelo incorpora módulos específicos de acondicionamiento: capas `input_layer`/`output_layer` y `position_embedding.mix` en encoder y decoder, cabezas de modulación AdaLN (`adaln.linear`, `final_adaln.linear`), proyecciones de señal LAPE y descripción (`signal_modules.*`) y un sampler gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). Estos 27 módulos se mantienen sin cuantizar para preservar la geometría exacta del espacio latente.

La cuantización de esta release emplea AutoRound calibrado sobre `compressed-tensors` en esquema NVFP4: pesos de 4 bits E2M1 con escalas locales FP8 E4M3FN por bloque de 16 y escala global FP32 por tensor. La calibración se realizó sobre 7 modelos de pesos abiertos (32 ventanas de espacio de pesos): `WinKawaks/vit-tiny-patch16-224`, `facebook/deit-tiny-patch16-224`, `facebook/vit-mae-base`, `google/vit-base-patch16-224`, `openai/clip-vit-base-patch16`, `openai/clip-vit-base-patch32` y `timm/vit_tiny_patch16_224.augreg_in21k_ft_in1k`. El pipeline aplica `check_no_eval_leakage(...)` para garantizar que ninguna red del conjunto de evaluación entre en calibración. Los kernels fusionados (`theta-kernels` v5) aceleran decode y refine en todas las arquitecturas GPU relevantes (Turing, Ampere, Ada, Hopper y Blackwell), con soporte nativo de Tensor Cores FP4 en Blackwell.

## Capacidades

- Codificación de pesos PyTorch arbitrarios en un espacio latente diferenciable de 128 dimensiones.
- Decodificación de vectores latentes de vuelta a redes neuronales funcionales.
- Refinamiento latente en 10 pasos con Adam (`lr=0.05`) para recuperar precisión tras la reconstrucción.
- Optimización de redes directamente en espacio latente (latent optimization), sin backprop sobre los pesos originales.
- Cálculo de embeddings de modelos de 128 dimensiones para comparación y búsqueda entre redes.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` del paquete `wsl-theta` sin modificar código.
- Soporte de kernels fusionados (`theta_kernels.accelerate_theta`) para decode y refine acelerados.
- Recalibración de BatchNorm no etiquetada sobre imágenes de entrenamiento para ResNets.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio: no es un modelo lingüístico.

## Casos de uso

- Investigación en reconstrucción de pesos: codificar y decodificar redes como ResNet-18 o ViT y medir la fidelidad de la reconstrucción con métricas como R² de pesos y precisión top-1 tras refinamiento.
- Meta-aprendizaje y optimización en espacio latente: optimizar directamente el vector de 128 dimensiones en lugar de los millones de pesos de la red, reduciendo drásticamente el coste computacional del ajuste.
- Búsqueda y recuperación de modelos: usar el embedding de 128 dimensiones para indexar y comparar arquitecturas o checkpoints en un espacio vectorial compacto.
- Compresión de checkpoints para distribución: empaquetar modelos en 1,98 GB frente a 13,07 GB en FP32, útil para almacenar zoos de modelos o servirlos en infraestructura con disco y ancho de banda limitados.
- Investigación sobre cuantización extrema: servir como referencia reproducible para estudiar el impacto de NVFP4 en modelos no lingüísticos y en espacios latentes sensibles.
- Edición de redes en espacio latente: interpolar, promediar o modificar vectores latentes para generar variantes de una red y evaluar su comportamiento funcional.
- Despliegue en GPUs de consumo: con 12,20 GiB de VRAM pico en refinamiento de 10 pasos, cabe en RTX 4090 (24 GB) y, con emulación nativa, en RTX 3090, RTX 2080 Ti y T4.

## Benchmarks y rendimiento

Evaluación sobre 7 redes con refinamiento latente de 10 pasos (Adam, `lr=0.05`), comparando contra la línea base FP32 medida en el mismo harness:

| Red | Métrica | Original | FP32 (paso 0 → 10) | NVFP4 + kernels (paso 0 → 10) | Δ refinado vs FP32 | R² pesos (paso 10) | Cos embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 ↑ | 85,5% | 83,0% → 84,1% | 82,6% → 83,8% | -0,3% | 0,9203 | 0,91252 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 ↑ | 74,0% | 61,0% → 66,3% | 61,0% → 65,6% | -0,7% | 0,8827 | 0,9413 |

Rendimiento de kernels por arquitectura GPU (según la model card):

| Arquitectura | Aceleración decode / refine vs referencia | VRAM |
|---|---|---|
| Turing (SM75) | Hasta 1,75× decode / 1,43× refine vs FP16 | 3,86 GiB (1,34 GiB en optimización latente) |
| Ampere (SM80/86) | Hasta 1,86× decode / 1,72× refine vs BF16 | 4,81 GiB |
| Ada Lovelace (SM89) | Unpack NVFP4→FP8 en 1 pasada, error 3× menor; GPT-2 NLL 6,46; bs=8 con CUDA graphs | 14,80 GiB a 502,1 ms/ventana |
| Hopper (SM90) | Emulación NVFP4 nativa + unpack BF16 | No disponible |
| Blackwell (SM100/120) | Tensor Cores FP4 nativos | No disponible |

## Requisitos de hardware

- VRAM estimada: 12,20 GiB en el refinamiento de 10 pasos; 14,80 GiB con `bs=8` y CUDA graphs en Ada Lovelace; 3,86 GiB en decode FP16 sobre Turing y 4,81 GiB sobre Ampere.
- GPUs recomendadas: H100/H200 y B200 para máximo rendimiento; RTX 4090/L40S con unpack NVFP4→FP8 en una pasada; A100 y RTX 3090 con emulación NVFP4.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) de forma holgada; en RTX 3090 y RTX 2080 Ti con emulación y menor throughput.
- Opciones de despliegue: `wsl-theta` (`WeightSpacePipeline.from_pretrained`) con `theta_kernels.accelerate_theta`; el formato `compressed-tensors` es compatible con el ecosistema de compresión de vLLM, aunque no hay confirmación de soporte específico para este pipeline.
- Latencia y throughput: 502,1 ms por ventana con `bs=8` y CUDA graphs en Ada Lovelace; aceleraciones de hasta 1,86× decode y 1,72× refine frente a BF16 en Ampere.

## Comparativa con modelos similares

No existen modelos directamente comparables en el ecosistema abierto: Theta opera en espacio de pesos, no en espacio de tokens. La comparación más útil es entre las distintas releases del mismo modelo:

| Release | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| `dansolombrino/theta-3B-nvfp4` | NVFP4 (E2M1, bloque 16) | 1,98 GB | MIT | Hugging Face |
| `dansolombrino/theta-3B-bf16` | BF16 | No disponible | MIT | Hugging Face |
| `dansolombrino/theta-3B-fp8` | FP8 | No disponible | MIT | Hugging Face |
| `dansolombrino/theta-3B-int8-w8a8` | INT8 W8A8 | No disponible | MIT | Hugging Face |
| `dansolombrino/theta-3B-w4a16-autoround` | W4A16 AutoRound | No disponible | MIT | Hugging Face |
| `weightspacelabs/theta-3B` (base) | FP32 | 13,07 GB | MIT | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido habitual.
- La cuantización NVFP4 introduce degradación medible: entre 0,3 y 0,7 puntos de top-1 tras refinamiento frente a FP32, con R² de pesos de 0,88–0,92 y coseno de embedding de 0,91–0,94.
- El refinamiento latente de 10 pasos es necesario para recuperar precisión; sin él, la caída respecto a FP32 es mayor.
- Las 27 capas protegidas (AdaLN, sampler, E/S, módulos de señal) no se cuantizan; alterarlas rompería la geometría del espacio latente.
- La calibración se limita a 7 modelos ViT/CLIP; el comportamiento en arquitecturas muy distintas (LLMs, SSM, modelos de audio) no está validado en la información disponible.
- El rendimiento depende de `theta-kernels` v5; sin estos kernels, la emulación NVFP4 en GPUs sin Tensor Cores FP4 puede ser notablemente más lenta.
- Licencia MIT permite uso comercial, pero el modelo base y los kernels deben revisarse por separado.
- Riesgo de alucinación no aplica en el sentido lingüístico; el riesgo equivalente es la reconstrucción de redes no funcionales o con comportamiento divergente al original.
- El repositorio tiene 102 descargas y 0 likes en el momento de la consulta: validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-3B-nvfp4
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release BF16: https://huggingface.co/dansolombrino/theta-3B-bf16
- Release FP8: https://huggingface.co/dansolombrino/theta-3B-fp8
- Release INT8 W8A8: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Release W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Zoo de evaluación ResNet-18 CIFAR-10: https://huggingface.co/weightspacelabs/eval-zoo-resnet18-cifar10
- Zoo de evaluación ResNet-18 CIFAR-100: https://huggingface.co/weightspacelabs/eval-zoo-resnet18-cifar100
- Zoo de evaluación ViT CIFAR-10: https://huggingface.co/weightspacelabs/eval-zoo-vit-cifar10
- Zoo de evaluación GPT-2 LM1B: https://huggingface.co/weightspacelabs/eval-zoo-gpt2-lm1b
