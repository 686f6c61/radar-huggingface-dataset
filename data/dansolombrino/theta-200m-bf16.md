# dansolombrino/theta-200M-bf16

## Resumen

Theta-200M-bf16 es una versión en precisión BF16 del modelo fundacional Theta-200M desarrollado por Weight Space Labs, un modelo que no opera sobre texto ni imágenes sino sobre los pesos de otras redes neuronales. Concretamente, codifica los pesos de un modelo PyTorch arbitrario en un espacio latente diferenciable de 128 dimensiones, permite decodificarlos de vuelta a una red funcional y posibilita la optimización de redes directamente en ese espacio latente en lugar del espacio de pesos original. Esta release concreta, publicada por el usuario dansolombrino, aplica un downcast puro a BF16 sobre el checkpoint FP32 original, reduciendo el peso en disco de 0,86 GB a 0,43 GB (ratio de compresión 2,00×) sin pérdida apreciable de calidad según las métricas reportadas.

El modelo cuenta con 216.198.784 parámetros totales, con `d_model=1024` y una arquitectura encoder-decoder de 8 capas por lado. No es un modelo de lenguaje: su `pipeline_tag` es `other` y su función es servir como autoencoder de pesos, un componente dentro de un pipeline más amplio (`WeightSpacePipeline`) que permite tareas como reconstrucción de redes, refinamiento latente en 10 pasos y optimización de modelos en espacio latente. Es relevante para investigadores interesados en weight-space learning, meta-learning y compresión de modelos, ya que demuestra que es posible manipular redes neuronales como objetos matemáticos en un espacio latente de baja dimensión.

La release mantiene compatibilidad directa con el código sin modificar de `wsl-theta`, de modo que puede sustituirse por el checkpoint original cambiando únicamente el identificador en `from_pretrained`. La licencia es MIT, lo que facilita su uso comercial y su integración en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas encoder + 8 capas decoder), `d_model=1024`; autoencoder de pesos con espacio latente de 128 dimensiones |
| Parametros totales | 216.198.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre tensores de pesos, no sobre secuencias de texto) |
| Tipos de cuantizacion | BF16 (downcast puro desde FP32); existen releases hermanas en FP8, INT8 W8A8, W4A16 AutoRound y NVFP4 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (BFloat16) |

## Arquitectura y entrenamiento

Theta-200M es un autoencoder de pesos con arquitectura transformer encoder-decoder simétrica: 8 capas de encoder y 8 de decoder con dimensión de modelo 1024, que proyectan los pesos de una red neuronal de entrada a un espacio latente gaussiano de 128 dimensiones y los reconstruyen de vuelta. El modelo incorpora mecanismos de condicionamiento mediante AdaLN (adaptive layer normalization) y módulos de proyección de señales LAPE y de descripción, además de un sampler latente gaussiano (`sampler.fc_mean`, `sampler.fc_std`) que parametriza la distribución del embedding. Esta release BF16 cuantiza los 64 lineales core de los bloques encoder/decoder (201.326.592 parámetros, el 93,12% del total) y preserva en precisión completa o media los 21 lineales de condicionamiento, E/S, AdaLN y sampler para mantener la geometría latente exacta.

El proceso de downcast a BF16 es data-free: no requiere dataset de calibración, y el pipeline verifica explícitamente la ausencia de filtración de los conjuntos de evaluación held-out (zoos de ResNet-18, ViT y GPT-2 de CIFAR-10, CIFAR-100, ImageNet y LM1B). No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset original de Theta-200M, ya que la model card de esta release se centra en el proceso de cuantización y no en el entrenamiento del modelo base. La innovación principal es precisamente el enfoque de weight-space learning: tratar los pesos de una red como una modalidad sobre la que operar con técnicas de deep learning convencionales.

## Capacidades

- Codificación de pesos de modelos PyTorch en un espacio latente diferenciable de 128 dimensiones.
- Decodificación de embeddings latentes de vuelta a redes neuronales funcionales.
- Refinamiento latente en 10 pasos con Adam (`lr=0.05`) para mejorar la calidad de la reconstrucción.
- Optimización de redes en espacio latente (por ejemplo, `SmallCNN` en CIFAR-10), con aceleración frente a la optimización directa sobre pesos.
- Reconstrucción de arquitecturas diversas: ResNet-18, ResNet-50, ViT-Small, GPT-2 (6 capas × 128) y SmallCNN.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta`.
- Preservación del embedding latente con coseno medio de 0,99735 frente a FP32 en las 7 redes evaluadas.
- No soporta tool calling, agentes, visión ni generación de texto: no es un modelo generativo de lenguaje.

## Casos de uso

- Investigación en weight-space learning: usar el modelo para estudiar cómo se organizan las redes neuronales en un espacio latente de 128 dimensiones, analizando vecindades, interpolaciones y trayectorias de optimización entre checkpoints.
- Compresión de checkpoints en producción: sustituir el checkpoint FP32 de Theta-200M por esta versión BF16 para reducir el footprint en disco a la mitad (0,43 GB) manteniendo la compatibilidad total con el pipeline, útil en entornos con almacenamiento limitado.
- Meta-learning y optimización en espacio latente: entrenar modelos pequeños (como SmallCNN en CIFAR-10) optimizando directamente el embedding latente en lugar de los pesos, aprovechando la aceleración reportada frente a Adam sobre pesos.
- Reconstrucción y refinamiento de redes preentrenadas: tomar un modelo PyTorch, codificarlo, aplicar 10 pasos de refinamiento latente y decodificarlo para obtener una versión funcional, útil en pipelines de destilación o adaptación.
- Análisis de sensibilidad de arquitecturas: comparar la fidelidad de reconstrucción entre ResNet, ViT y GPT-2 para identificar qué familias de redes son más compatibles con el espacio latente de Theta.
- Generación de variantes de modelos: muestrear del espacio latente gaussiano para producir redes nuevas o interpoladas, explorando técnicas de model merging y síntesis de pesos.
- Despliegue en GPUs de consumo: gracias al soporte nativo de BF16 Tensor Cores en Ampere, Ada, Hopper y Blackwell, el modelo puede ejecutarse en RTX 3090, RTX 4090 o RTX 5090 con un pico de VRAM de 5,10 GiB en refinamiento de 10 pasos.

## Benchmarks y rendimiento

Resultados de reconstrucción con 10 pasos de refinamiento latente y preservación del embedding de 128 dimensiones frente a FP32:

| Red | Métrica | Original | FP32 (paso 0 → 10) | BF16 (paso 0 → 10) | Δ refinado vs FP32 | R² pesos (paso 10) | Coseno embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 | Top-1 | 85,5% | 78,5% → 80,1% | 78,0% → 80,1% | -0,0% | 0,8054 | 0,99626 |
| ResNet-18, CIFAR-100 | Top-1 | 74,0% | 58,9% → 62,2% | 57,8% → 61,4% | -0,8% | 0,8496 | 0,99673 |
| ViT-S, CIFAR-10 | Top-1 | 85,1% | 39,6% → 58,7% | 40,4% → 60,6% | +1,8% | 0,7780 | 0,99750 |
| ResNet-18, ImageNet | Top-1 | 69,8% | 34,0% → 42,5% | 33,8% → 42,2% | -0,4% | 0,8786 | 0,99694 |
| ResNet-50, ImageNet | Top-1 | 76,1% | 16,7% → 19,9% | 9,6% → 19,6% | -0,3% | 0,7767 | 0,99488 |
| ViT-S, ImageNet | Top-1 | 79,9% | 0,1% → 0,1% | 0,1% → 0,1% | -0,0% | 0,8552 | 0,99934 |
| GPT-2 (6L×128), LM1B | NLL | 4,68 | 8,14 → 6,98 | 8,48 → 7,09 | +0,12 | 0,9402 | 0,99977 |
| Media visión (6 redes) | Top-1 | 78,4% | 37,98% → 43,93% | 36,61% → 43,98% | +0,06% | — | 0,99735 |

Resultados de optimización en espacio latente (SmallCNN, CIFAR-10, objetivo 66,0%, semillas 2000–2009, RTX 3090):

| Optimizador | Semillas alcanzadas | Pasos medianos hasta 66% | Aceleración vs Adam | Latencia (ms/paso) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|
| Adam sobre pesos (`lr=0.003`) | — | 81 | — | — | — |

La tabla de optimización está incompleta en la información disponible: solo se ofrece la fila de Adam sobre pesos, sin los datos del optimizador en espacio latente ni las cifras de aceleración, latencia y VRAM.

## Requisitos de hardware

- VRAM estimada: 5,10 GiB de pico en refinamiento latente de 10 pasos.
- GPUs recomendadas: cualquier GPU con soporte nativo de BF16 Tensor Cores: Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe en GPUs de consumo: sí, con 5,10 GiB de pico cabe en RTX 3090, RTX 4090 y RTX 5090, así como en GPUs con 8 GB o más.
- Opciones de despliegue: el modelo se usa a través de `wsl-theta` (`WeightSpacePipeline.from_pretrained(...)`); los kernels fusionados están disponibles en el repositorio `theta-kernels` en GitHub. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: los benchmarks de optimización se ejecutaron en una RTX 3090, pero la tabla de latencia por paso está incompleta en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dansolombrino/theta-200M-bf16 | 216.198.784 | No aplica | Autoencoder de pesos BF16 | MIT | Hugging Face |
| weightspacelabs/theta-200M | 216.198.784 | No aplica | Autoencoder de pesos FP32 (base) | MIT | Hugging Face |
| dansolombrino/theta-200M-fp8 | 216.198.784 | No aplica | Autoencoder de pesos FP8 | MIT | Hugging Face |
| dansolombrino/theta-200M-int8-w8a8 | 216.198.784 | No aplica | Autoencoder de pesos INT8 W8A8 | MIT | Hugging Face |
| dansolombrino/theta-200M-w4a16-autoround | 216.198.784 | No aplica | Autoencoder de pesos W4A16 | MIT | Hugging Face |
| dansolombrino/theta-200M-nvfp4 | 216.198.784 | No aplica | Autoencoder de pesos NVFP4 | MIT | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la categoría de weight-space learning, por lo que la comparativa se limita a las releases hermanas del mismo modelo base.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no tiene capacidades de razonamiento, código, matemáticas ni visión en el sentido convencional.
- La reconstrucción de pesos no es perfecta: el R² de pesos en el paso 10 oscila entre 0,7767 (ResNet-50) y 0,9402 (GPT-2), y la precisión Top-1 tras refinamiento queda por debajo del modelo original en todas las redes evaluadas (por ejemplo, ViT-S en ImageNet se queda en 0,1% frente al 79,9% original).
- La calidad de reconstrucción depende de la arquitectura: ResNet y GPT-2 se reconstruyen razonablemente, pero ViT-Small en ImageNet es prácticamente irrecuperable con este pipeline.
- El proceso de downcast a BF16 es data-free, pero la model card no documenta análisis de sesgos ni de alucinación, que en este contexto no aplican de la forma habitual.
- La licencia MIT permite uso comercial, pero el modelo base `weightspacelabs/theta-200M` debe verificarse por separado para confirmar que mantiene la misma licencia en todas las jurisdicciones.
- El uso en producción requiere el código de `wsl-theta` y los kernels de `theta-kernels`; no hay integración con servidores de inferencia estándar.
- La información sobre el entrenamiento original de Theta-200M (datos, tokens, RLHF) no está disponible en esta model card.
- El repositorio tiene 64 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-200M-bf16
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Release FP8: https://huggingface.co/dansolombrino/theta-200M-fp8
- Release INT8 W8A8: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Release W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
- Release NVFP4: https://huggingface.co/dansolombrino/theta-200M-nvfp4
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
