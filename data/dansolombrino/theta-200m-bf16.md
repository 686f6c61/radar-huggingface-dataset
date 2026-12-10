# dansolombrino/theta-200M-bf16

## Resumen

Theta-200M-bf16 es la versión en precisión BFloat16 de Theta-200M, un modelo fundacional desarrollado por Weight Space Labs que opera sobre el espacio de pesos de redes neuronales en lugar de sobre datos. Concretamente, codifica los pesos de un modelo PyTorch en un espacio latente diferenciable y compacto de 128 dimensiones, y los decodifica de vuelta en redes funcionales. Esta release, publicada por dansolombrino, es compatible directamente con el pipeline oficial `wsl-theta` sin modificaciones.

El modelo resuelve un problema concreto: manipular, reconstruir y optimizar redes neuronales enteras en un espacio latente de bajo rango, en lugar de entrenar cada red desde cero. Con 216 millones de parámetros totales (d_model=1024, 8 capas de encoder y 8 de decoder), permite tareas como refinamiento latente en 10 pasos, embedding de modelos y optimización de redes en espacio latente.

La relevancia de esta release es práctica: reduce el peso en disco del checkpoint base FP32 (0,86 GB) a 0,43 GB, un factor de compresión de 2,00×, manteniendo una fidelidad numérica muy alta (coseno medio de embedding de 0,99735 frente a FP32). Es una conversión BF16 pura, sin cuantización de bajo bit, con un conjunto de capas protegidas para preservar la geometría latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer (8 capas encoder + 8 capas decoder), espacio latente de 128 dimensiones |
| Parametros totales | 216.198.784 (d_model=1024) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de pesos, `window_size=2048`) |
| Tipos de cuantizacion | BF16 (downcast puro); releases hermanas en fp8, int8-w8a8, w4a16-autoround y nvfp4 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (BFloat16), librería pytorch |
| Parametros cuantizados | 201.326.592 (93,12%) |
| Tamano del checkpoint | 0,43 GB (0,40 GiB) frente a 0,86 GB FP32 |
| VRAM pico (refine de 10 pasos) | 5,10 GiB |
| Modelo base | weightspacelabs/theta-200M |

## Arquitectura y entrenamiento

Theta-200M es un autoencoder transformer que proyecta los pesos de una red neuronal arbitraria a un latente gaussiano de 128 dimensiones y los reconstruye mediante un decoder. La arquitectura incluye módulos de condicionamiento específicos: capas `input_layer`, `output_layer` y `position_embedding.mix` en encoder y decoder, cabezas de modulación AdaLN (`adaln.linear`, `final_adaln.linear`), proyecciones de señal LAPE y de descripción (`signal_modules.*`), y un sampler gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). En esta release BF16, esas 21 capas lineales no núcleo se mantienen en precisión completa o media para preservar la sensibilidad al condicionamiento y la geometría latente exacta.

La conversión es un downcast BF16 sin datos de calibración (data-free), por lo que no requiere dataset. El pipeline de calibración aplica `check_no_eval_leakage(...)` contra una lista de exclusión de evaluación, garantizando que ninguna red de los zoos de evaluación entre en calibración: `eval-zoo-resnet18-cifar10`, `eval-zoo-resnet18-cifar100`, `eval-zoo-vit-cifar10`, `eval-zoo-gpt2-lm1b`, `WinKawaks/vit-small-patch16-224`, `torchvision:resnet18`, `torchvision:resnet50` y `smallcnn-cifar10`. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Codificación de pesos de modelos PyTorch en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a redes funcionales.
- Refinamiento latente en 10 pasos con Adam (`lr=0.05`) y recalibración de BatchNorm no etiquetada sobre 512 imágenes de entrenamiento para ResNets.
- Embedding de modelos: cálculo de similitud coseno de embeddings latentes de 128 dimensiones (mean-pooled sobre tokens válidos).
- Optimización de redes en espacio latente (latent optimization) con gradientes autograd.
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta` sin modificar.
- Soporte de ejecución con `torch.compile` (modo `bf16+compile`).
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento multi-step en el sentido habitual.

## Casos de uso

- Reconstrucción y refinamiento de clasificadores de visión: dado un ResNet-18 o ViT-S, el modelo codifica sus pesos, los decodifica y aplica 10 pasos de refinamiento latente para recuperar precisión Top-1 (por ejemplo, ResNet-18 CIFAR-10 pasa de 78,0% a 80,1% en la versión cuantizada).
- Compresión de checkpoints en producción: el formato BF16 reduce el peso en disco de 0,86 GB a 0,43 GB (2,00×) manteniendo coseno de embedding de 0,99735 frente a FP32, útil para almacenar y distribuir zoos de modelos.
- Búsqueda y comparación de modelos por similitud: el embedding latente de 128 dimensiones permite medir proximidad entre redes (coseno de 0,99+ frente a FP32) para clustering o detección de duplicados en un zoo.
- Optimización de redes en espacio latente: en lugar de entrenar desde cero, se optimiza el latente con gradientes autograd para ajustar una red a una tarea, con latencias de refinamiento medidas en GPU.
- Investigación en weight-space learning: servir como base reproducible para experimentos de interpolación, edición y análisis de pesos de redes neuronales.
- Despliegue en GPUs de consumo: con 5,10 GiB de VRAM pico en refine de 10 pasos, cabe en RTX 3090, RTX 4090, RTX 5090 y GPUs de datacenter (A100, H100, H200, B200) con soporte nativo de tensor cores BF16.
- Integración en pipelines de CI para validar checkpoints: codificar y decodificar pesos de forma determinista y comparar cosenos para detectar regresiones en el entrenamiento.

## Benchmarks y rendimiento

Reconstrucción de 7 redes con refinamiento latente de 10 pasos y preservación de embedding (frente a FP32 oficial):

| Red | Metrica | Original | FP32 (paso 0 → 10) | BF16 (paso 0 → 10) | Delta refinado vs FP32 | R² pesos (paso 10) | Cos embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 | Top-1 ↑ | 85,5% | 79,0% → 80,6% | 78,0% → 80,1% | -0,5% | 0,8054 | 0,99626 |
| ResNet-18, CIFAR-100 | Top-1 ↑ | 74,0% | 59,1% → 63,2% | 57,8% → 61,4% | -1,8% | 0,8496 | 0,99673 |
| ViT-S, CIFAR-10 | Top-1 ↑ | 85,1% | 39,2% → 60,9% | 40,4% → 60,6% | -0,3% | 0,7780 | 0,99750 |
| ResNet-18, ImageNet | Top-1 ↑ | 69,8% | 34,0% → 42,6% | 33,8% → 42,2% | -0,4% | 0,8786 | 0,99694 |
| ResNet-50, ImageNet | Top-1 ↑ | 76,1% | 16,2% → 19,9% | 9,6% → 19,6% | -0,3% | 0,7767 | 0,99488 |
| ViT-S, ImageNet | Top-1 ↑ | 79,9% | 0,1% → 0,1% | 0,1% → 0,1% | +0,0% | 0,8552 | 0,99934 |
| GPT-2 (6L×128), LM1B | NLL ↓ | 4,68 | 7,69 → 6,28 | 8,48 → 7,09 | +0,81 | 0,9402 | 0,99977 |
| Media visión (6 redes) | Top-1 ↑ | 78,4% | 37,9% → 44,6% | 36,6% → 44,0% | -0,6% | — | 0,99735 |

Fidelidad numérica y diferenciable frente a FP32 (RTX 4090, `window_size=2048`):

| Modo | Coseno encode ↑ | Coseno decode ↑ | Coseno refine 10 pasos ↑ | Coseno gradiente autograd ↑ | Error máx. abs. decode ↓ |
|---|---:|---:|---:|---:|---:|
| `bf16` | 0,99992 | 0,99992 | 0,99992 | 0,99992 | 0,1250 |
| `bf16+compile` | 0,99996 | 0,99996 | 0,99993 | 0,99994 | 0,0845 |

## Requisitos de hardware

- VRAM estimada: 5,10 GiB de pico en refinamiento de 10 pasos (medido en RTX 4090, `batch_size=2`, `window_size=2048`).
- GPUs recomendadas: Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120), todas con soporte nativo de tensor cores BF16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y RTX 5090.
- Opciones de despliegue: librería `pytorch` con el pipeline `wsl-theta` (`WeightSpacePipeline.from_pretrained`) y kernels fusionados `theta-kernels` del repositorio `dansolombrino/theta-quant`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: la información disponible incluye una tabla de latencias de encode, decode, refine de 10 pasos y optimización latente en RTX 4090, pero los valores numéricos de esa tabla no se han incluido en los datos proporcionados, por lo que se indican como no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dansolombrino/theta-200M-bf16 | 216.198.784 | no disponible | safetensors BF16 | MIT | Hugging Face |
| dansolombrino/theta-200M-fp8 | no disponible | no disponible | safetensors FP8 | MIT | Hugging Face |
| dansolombrino/theta-200M-int8-w8a8 | no disponible | no disponible | safetensors INT8 | MIT | Hugging Face |
| dansolombrino/theta-200M-w4a16-autoround | no disponible | no disponible | safetensors W4A16 | MIT | Hugging Face |
| dansolombrino/theta-200M-nvfp4 | no disponible | no disponible | safetensors NVFP4 | MIT | Hugging Face |
| weightspacelabs/theta-200M (FP32) | 216.198.784 | no disponible | safetensors FP32 | MIT | Hugging Face |

No se dispone de información sobre modelos de otras familias comparables en la misma categoría de weight-space learning.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un generador de texto: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- El refinamiento latente no recupera la precisión original de las redes: la media de visión pasa de 78,4% original a 44,0% tras reconstrucción y refine en BF16.
- ViT-S en ImageNet se mantiene en 0,1% Top-1 incluso tras refine, tanto en FP32 como en BF16; el modelo no reconstruye bien esa red en ese régimen.
- GPT-2 en LM1B empeora la NLL tras refine (8,48 → 7,09 en BF16, frente a 7,69 → 6,28 en FP32), con un delta de +0,81 frente a FP32.
- El downcast BF16 introduce un error máximo absoluto de decode de 0,1250 (0,0845 con `torch.compile`), mayor que en otras precisiones.
- Las capas no núcleo (AdaLN, sampler, proyecciones de señal) se mantienen en precisión completa o media; no deben cuantizarse sin validar la geometría latente.
- La calibración es data-free y excluye explícitamente los zoos de evaluación; cualquier evaluación con esos conjuntos debe asumir esa separación.
- Licencia MIT, permisiva para uso comercial, pero se recomienda verificar la licencia del modelo base `weightspacelabs/theta-200M` antes de producción.
- No se documentan sesgos, idiomas ni riesgos de alucinación porque el modelo no procesa lenguaje natural.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dansolombrino/theta-200M-bf16
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Release FP8: https://huggingface.co/dansolombrino/theta-200M-fp8
- Release INT8 W8A8: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Release W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
- Release NVFP4: https://huggingface.co/dansolombrino/theta-200M-nvfp4
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Zoo de evaluación ResNet-18 CIFAR-10: https://huggingface.co/weightspacelabs/eval-zoo-resnet18-cifar10
- Zoo de evaluación ResNet-18 CIFAR-100: https://huggingface.co/weightspacelabs/eval-zoo-resnet18-cifar100
- Zoo de evaluación ViT CIFAR-10: https://huggingface.co/weightspacelabs/eval-zoo-vit-cifar10
- Zoo de evaluación GPT-2 LM1B: https://huggingface.co/weightspacelabs/eval-zoo-gpt2-lm1b
- ViT-small patch16-224: https://huggingface.co/WinKawaks/vit-small-patch16-224
