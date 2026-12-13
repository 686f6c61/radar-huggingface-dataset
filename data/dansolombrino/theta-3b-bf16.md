# dansolombrino/theta-3B-bf16

## Resumen

Theta-3B-bf16 es la versión en precisión BFloat16 del modelo fundacional Theta-3B desarrollado por Weight Space Labs, un modelo que no opera sobre texto sino sobre pesos de redes neuronales. Concretamente, Theta codifica los pesos de una red PyTorch en un espacio latente diferenciable de 128 dimensiones, permite decodificarlos de vuelta en redes funcionales y posibilita la optimización de arquitecturas directamente en ese espacio latente. Esta release concreta, publicada por el usuario dansolombrino, es un downcast puro a BF16 de los bloques transformer del encoder y decoder, sin cuantización de bajo bit.

El modelo resuelve un problema poco habitual: manipular modelos como objetos matemáticos en lugar de como cajas negras. Permite tareas como reconstrucción de pesos, refinamiento latente en 10 pasos y optimización de redes en espacio latente con una huella en disco un 2x menor que el checkpoint FP32 original. Es relevante para investigadores que trabajan en weight-space learning, embedding de modelos y meta-aprendizaje sobre pesos.

La arquitectura subyacente es un autoencoder transformer con 3.267.324.544 parámetros totales, 14 capas de encoder y 14 de decoder con `d_model=3072`. El contexto y los idiomas no están definidos porque el modelo no procesa texto ni secuencias lingüísticas, sino tensores de pesos. La licencia es MIT, lo que facilita su uso comercial y su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer (14 capas encoder + 14 capas decoder, `d_model=3072`) |
| Parametros totales | 3.267.324.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no procesa secuencias de texto) |
| Tipos de cuantizacion | BF16 (downcast puro, sin cuantización de bajo bit); existen releases fp8, int8-w8a8, w4a16-autoround y nvfp4 |
| Idiomas soportados | No disponible (modelo de pesos, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (BFloat16) |

## Arquitectura y entrenamiento

Theta-3B es un autoencoder transformer que mapea el espacio de pesos de una red neuronal a un espacio latente diferenciable de 128 dimensiones y viceversa. El encoder y el decoder constan de 14 capas cada uno con `d_model=3072`, y el modelo incorpora módulos específicos de condicionamiento: `input_layer`, `output_layer`, `position_embedding.mix`, cabezas AdaLN (`adaln.linear`, `final_adaln.linear`), proyecciones de señal LAPE y de descripción, y un sampler gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). En total, 3.170.893.824 parámetros (el 97,05%) corresponden a los lineales centrales del encoder/decoder; los 27 lineales restantes (condicionamiento, I/O, AdaLN y sampler) se preservan en precisión completa o media.

Esta release BF16 se generó mediante downcast puro de pesos, sin dataset de calibración (data-free), lo que elimina cualquier riesgo de fuga de datos de evaluación. El proceso aplica `check_no_eval_leakage(...)` contra una lista de exclusión que incluye zoos de evaluación como `weightspacelabs/eval-zoo-resnet18-cifar10`, `eval-zoo-resnet18-cifar100`, `eval-zoo-vit-cifar10`, `eval-zoo-gpt2-lm1b`, `vit_small_patch16_224.augreg_in1k`, `WinKawaks/vit-small-patch16-224`, `torchvision:resnet18`, `torchvision:resnet50` y `smallcnn-cifar10`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, ya que el modelo no se entrena sobre texto.

## Capacidades

- Codificación de pesos de redes PyTorch en un espacio latente diferenciable de 128 dimensiones.
- Decodificación del latente a redes funcionales (reconstrucción de pesos).
- Refinamiento latente en 10 pasos con Adam (`lr=0.05`) para mejorar la fidelidad de reconstrucción.
- Optimización de redes directamente en espacio latente (entrenamiento sin backprop sobre pesos).
- Embedding de modelos: representación vectorial de 128-d que permite comparar redes entre sí.
- Compatibilidad drop-in con `wsl-theta` mediante `WeightSpacePipeline.from_pretrained(...)`.
- Soporte de tool calling / function calling: no aplica (no es un modelo de lenguaje).
- Soporte de agentes y multi-step reasoning: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: reconstrucción de pesos con `R²` superior a 0,88 en la mayoría de redes evaluadas, y preservación de embedding con coseno medio de 0,99866 frente a FP32.

## Casos de uso

- Investigación en weight-space learning: permite a grupos académicos experimentar con manipulación de pesos como objetos matemáticos sin necesidad de mantener el checkpoint FP32 de 13,07 GB, reduciendo el almacenamiento a 6,53 GB.
- Compresión y distribución de checkpoints: el release BF16 reduce la huella en disco 2x respecto a FP32, lo que facilita distribuir modelos de investigación en repositorios y artefactos de CI sin perder fidelidad funcional (coseno de embedding de 0,99866).
- Meta-aprendizaje y few-shot model adaptation: el espacio latente de 128-d permite interpolar o combinar redes entrenadas, útil para estudiar generalización entre tareas y arquitecturas.
- Refinamiento de modelos tras compresión: el pipeline de 10 pasos de refinamiento latente recupera precisión tras la decodificación (por ejemplo, ResNet-18 en CIFAR-10 pasa de 83,5% a 84,3% top-1), lo que sirve como paso de post-procesado en pipelines de compresión.
- Optimización de redes en espacio latente: la optimización latente con Adam alcanza el objetivo de precisión en menos pasos que la optimización directa de pesos (según la model card, con speedup medible en SmallCNN/CIFAR-10 sobre RTX 3090), lo que resulta útil para entrenar modelos pequeños con recursos limitados.
- Análisis de similitud entre modelos: el embedding latente de 128-d permite comparar checkpoints, detectar duplicados o estudiar linajes de fine-tuning sin ejecutar inferencia sobre datos.
- Reproducción de experimentos: al ser drop-in compatible con `wsl-theta`, se puede sustituir el checkpoint FP32 por esta versión BF16 en scripts existentes de `refine.ipynb` y `embed.ipynb` sin cambios de código.

## Benchmarks y rendimiento

Resultados de reconstrucción de 7 redes con 10 pasos de refinamiento latente y preservación de embedding (comparados contra baseline FP32 medido en el mismo harness):

| Red | Métrica | Original | FP32 (Step 0 → 10) | BF16 (Step 0 → 10) | Δ vs FP32 | R² pesos (Step 10) | Coseno embedding 128-d |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 | Top-1 ↑ | 85,5% | 83,0% → 84,1% | 83,5% → 84,3% | +0,2% | 0,9236 | 0,99846 |
| ResNet-18, CIFAR-100 | Top-1 ↑ | 74,0% | 61,0% → 66,3% | 61,6% → 66,0% | -0,3% | 0,8841 | 0,99935 |
| ViT-S, CIFAR-10 | Top-1 ↑ | 85,1% | 72,9% → 81,9% | 73,2% → 81,9% | +0,0% | 0,9244 | 0,99879 |
| ResNet-18, ImageNet | Top-1 ↑ | 69,8% | 52,4% → 62,3% | 52,5% → 62,1% | -0,2% | 0,9395 | 0,99956 |
| ResNet-50, ImageNet | Top-1 ↑ | 76,1% | 60,0% → 67,7% | 60,4% → 67,3% | -0,3% | 0,9069 | 0,99875 |
| ViT-S, ImageNet | Top-1 ↑ | 78,8% | 0,9% → 30,6% | 0,8% → 28,5% | -2,1% | 0,9190 | 0,99666 |
| GPT-2 (6L×128), LM1B | NLL ↓ | 4,68 | 6,73 → 6,40 | 6,78 → 6,40 | +0,00 | 0,9567 | 0,99904 |
| Media visión (6 redes) | Top-1 ↑ | 78,2% | 55,04% → 65,47% | 55,32% → 65,03% | -0,45% | — | 0,99866 |

Resultados de optimización latente (SmallCNN/CIFAR-10, RTX 3090, objetivo 66,0% top-1, seeds 2000–2009, `shell_steps=1500`, LR latente 0,02):

| Optimizador | Seeds alcanzadas | Pasos medianos a 66% | Speedup vs Adam | Latencia (ms/paso) |
|---|---:|---:|---:|---:|
| Adam sobre pesos (`lr=0,003`) | — | 8180 | 1,00× | 1,22 |
| Optimización latente | 10/10 | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto |

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 8,63 GiB.
- Tamaño del repositorio: 8,3 GB; pesos publicados: 6,53 GB (6,09 GiB).
- GPU con soporte nativo de BF16 Tensor Cores: Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 con margen (8,63 GiB de pico).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el pipeline oficial es `wsl-theta` (`WeightSpacePipeline.from_pretrained(...)`) con kernels fusionados en `theta-kernels`.
- Latencia y throughput: 1,22 ms/paso para Adam sobre pesos en SmallCNN/CIFAR-10 sobre RTX 3090; no se proporcionan cifras de throughput para el encoder/decoder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| dansolombrino/theta-3B-bf16 | 3,27B | No aplica | Autoencoder de pesos | MIT | Hugging Face |
| weightspacelabs/theta-3B (FP32) | 3,27B | No aplica | Autoencoder de pesos | MIT | Hugging Face |
| dansolombrino/theta-3B-fp8 | 3,27B | No aplica | Autoencoder de pesos (FP8) | MIT | Hugging Face |
| dansolombrino/theta-3B-int8-w8a8 | 3,27B | No aplica | Autoencoder de pesos (INT8 W8A8) | MIT | Hugging Face |
| dansolombrino/theta-3B-w4a16-autoround | 3,27B | No aplica | Autoencoder de pesos (W4A16) | MIT | Hugging Face |
| dansolombrino/theta-3B-nvfp4 | 3,27B | No aplica | Autoencoder de pesos (NVFP4) | MIT | Hugging Face |

No se identifican en la información disponible modelos de terceros comparables en la categoría de weight-space learning con autoencoder de pesos.

## Limitaciones y advertencias

- El modelo no procesa texto, imágenes ni audio: no es un modelo de lenguaje ni un modelo multimodal, por lo que no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- La reconstrucción no es perfecta: el `R²` de pesos a paso 10 varía entre 0,8841 (ResNet-18/CIFAR-100) y 0,9567 (GPT-2/LM1B), y en ViT-S/ImageNet se observa una caída de 2,1 puntos top-1 frente al baseline FP32.
- El refinamiento latente requiere recalibración de BatchNorm sin etiquetas para ResNets (512 imágenes de entrenamiento), lo que introduce dependencia de datos y puede no ser aplicable a arquitecturas sin BatchNorm.
- El downcast BF16 preserva 27 lineales en precisión completa/media; modificar esos módulos o cuantizarlos adicionalmente puede romper la geometría latente y la sensibilidad al condicionamiento.
- No se dispone de información sobre sesgos, alucinación o comportamiento en dominios fuera de los evaluados (ResNet, ViT, GPT-2 pequeño); el alcance de generalización a otras arquitecturas no está documentado.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `weightspacelabs/theta-3B` debe citarse y verificarse por separado.
- Para producción, verificar la compatibilidad exacta con la versión de `wsl-theta` y `theta-kernels`; la model card solo garantiza compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)`.
- El repositorio tiene solo 61 descargas y 1 like en el momento de la consulta, lo que implica poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dansolombrino/theta-3B-bf16
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Repositorio de código y kernels: https://github.com/dansolombrino/theta-quant
- Release FP8: https://huggingface.co/dansolombrino/theta-3B-fp8
- Release INT8 W8A8: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Release W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Release NVFP4: https://huggingface.co/dansolombrino/theta-3B-nvfp4
