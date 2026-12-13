# dansolombrino/theta-1B-bf16

## Resumen

Theta-1B-bf16 es una versión en precisión BFloat16 del modelo fundacional `weightspacelabs/theta-1B`, publicado por el usuario dansolombrino. No es un modelo de lenguaje: es un autoencoder de pesos (weight-space autoencoder) que codifica los pesos de otras redes neuronales PyTorch en un espacio latente diferenciable de 128 dimensiones y los decodifica de vuelta a redes funcionales. Resuelve el problema de manipular y optimizar redes neuronales directamente en el espacio de pesos en lugar del espacio de funciones, habilitando tareas como refinamiento latente, interpolación de modelos y optimización en espacio latente.

El modelo tiene 942.475.904 parámetros (d_model=1536, 16 capas de encoder y 16 de decoder) y se distribuye en un checkpoint de 1,88 GB, lo que supone una compresión de 2,00× respecto al checkpoint FP32 original de 3,77 GB. La versión bf16 es compatible directamente con el pipeline `WeightSpacePipeline.from_pretrained(...)` de la librería `wsl-theta` sin modificaciones.

Es relevante porque demuestra que el downcast a BF16 de un modelo de espacio de pesos preserva la geometría latente y el rendimiento de reconstrucción con pérdidas mínimas, manteniendo una similitud coseno media de embeddings de 0,99841 frente a FP32. La licencia es MIT, lo que facilita su uso comercial y su integración en investigación sobre meta-aprendizaje y optimización de redes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer (16 capas encoder + 16 decoder, d_model=1536) sobre espacio de pesos |
| Parametros totales | 942.475.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre tensores de pesos, no sobre secuencias de texto) |
| Tipos de cuantizacion | BF16 (downcast puro); existen variantes fp8, int8-w8a8, w4a16-autoround y nvfp4 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (BFloat16) |

## Arquitectura y entrenamiento

Theta-1B es un autoencoder de espacio de pesos con arquitectura transformer simétrica: un encoder de 16 capas que proyecta los pesos de una red de entrada en un latente gaussiano de 128 dimensiones y un decoder de 16 capas que reconstruye los pesos a partir de ese latente. El modelo incorpora mecanismos de condicionamiento (AdaLN, LAPE y módulos de proyección de señales de descripción) que permiten guiar la reconstrucción según metadatos de la red. De los 942 millones de parámetros, 905.969.664 (96,13%) corresponden a los lineales de los bloques transformer del encoder y decoder, que son el ámbito cuantizado; los 29 lineales restantes de condicionamiento, E/S, AdaLN y sampler se preservan en precisión completa o media para mantener la sensibilidad al condicionamiento y la geometría exacta del latente.

La versión bf16 se obtiene mediante un downcast puro a BFloat16 sin calibración (data-free), lo que evita cualquier fuga de datos de evaluación. El proceso excluye explícitamente las redes de los zoos de evaluación (`eval-zoo-resnet18-cifar10`, `eval-zoo-vit-cifar10`, `eval-zoo-gpt2-lm1b`, entre otras) mediante la comprobación `check_no_eval_leakage(...)`. No se dispone de información sobre el número de tokens ni la composición del dataset de entrenamiento del modelo base, ni sobre si se aplicaron técnicas de RLHF o DPO, dado que no es un modelo generativo de texto.

## Capacidades

- Codificación de los pesos de una red PyTorch en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a una red funcional con pesos reconstruidos.
- Refinamiento latente en 10 pasos de Adam (lr=0,05) para recuperar precisión tras la reconstrucción.
- Optimización de redes directamente en el espacio latente, con aceleración frente a la optimización sobre pesos.
- Preservación de la geometría del latente: similitud coseno media de 0,99841 frente a la referencia FP32.
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta` sin cambios en el código.
- Soporte de aceleración por tensor cores BF16 nativos en Ampere, Ada Lovelace, Hopper y Blackwell.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción y compresión de checkpoints: codificar los pesos de una red entrenada en el latente de 128 dimensiones y almacenar solo ese vector, reduciendo el footprint en disco un 2,00× frente a FP32 y permitiendo recuperar la red con un refinamiento de 10 pasos.
- Meta-aprendizaje y optimización en espacio latente: optimizar el latente en lugar de los pesos individuales para acelerar la convergencia en tareas de entrenamiento, con la ventaja de que el espacio latente es diferenciable y de baja dimensionalidad.
- Interpolación y fusión de modelos: combinar latentes de distintas redes para generar variantes intermedias, útil en investigación sobre model merging y edición de redes.
- Evaluación de robustez de pesos: analizar cómo pequeñas perturbaciones en el latente afectan al rendimiento de la red decodificada, como herramienta de análisis de sensibilidad.
- Investigación en weight-space learning: servir como banco de pruebas para estudiar la estructura del espacio de pesos de redes convolucionales y transformers de visión y lenguaje.
- Despliegue en pipelines de investigación con `wsl-theta`: integrar el modelo en flujos existentes de Weight Space Labs sin modificar el código, aprovechando la compatibilidad drop-in y la licencia MIT.
- Reproducción de experimentos de reconstrucción: validar resultados frente a la referencia FP32 usando los notebooks `refine.ipynb` y `embed.ipynb` del proyecto.

## Benchmarks y rendimiento

Resultados de reconstrucción con 10 pasos de refinamiento latente (7 redes, comparación frente a baseline FP32 en el mismo harness):

| Red | Métrica | Original | FP32 (paso 0 → 10) | BF16 (paso 0 → 10) | Δ refinado vs FP32 | R² pesos (paso 10) | Cos 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 | Top-1 ↑ | 85,5% | 82,3% → 82,7% | 80,2% → 82,9% | +0,2% | 0,8530 | 0,99913 |
| ResNet-18, CIFAR-100 | Top-1 ↑ | 74,0% | 57,5% → 65,2% | 59,3% → 64,8% | -0,3% | 0,8725 | 0,99843 |
| ViT-S, CIFAR-10 | Top-1 ↑ | 85,1% | 63,9% → 74,9% | 63,2% → 74,5% | -0,4% | 0,8639 | 0,99530 |
| ResNet-18, ImageNet | Top-1 ↑ | 69,8% | 45,9% → 54,2% | 44,5% → 54,5% | +0,3% | 0,9066 | 0,99855 |
| ResNet-50, ImageNet | Top-1 ↑ | 76,1% | 36,0% → 52,5% | 34,5% → 52,7% | +0,2% | 0,8705 | 0,99891 |
| ViT-S, ImageNet | Top-1 ↑ | 79,9% | 0,1% → 0,2% | 0,1% → 0,2% | -0,1% | 0,8950 | 0,99942 |
| GPT-2 (6L×128), LM1B | NLL ↓ | 4,68 | 7,89 → 6,47 | 7,97 → 6,64 | +0,17 | 0,9249 | 0,99911 |
| Media visión (6 redes) | Top-1 ↑ | 78,4% | 47,63% → 54,94% | 46,96% → 54,93% | -0,01% | — | 0,99841 |

Aceleración de la optimización latente (`SmallCNN` CIFAR-10, objetivo 66,0%, semillas 2000–2009, RTX 3090):

| Optimizador | Semillas alcanzadas | Pasos medianos hasta 66% ↓ | Aceleración vs Adam ↑ | Latencia (ms/paso) ↓ |
|---|---:|---:|---:|---:|
| Adam sobre pesos (lr=0,003) | — | 8180 | 1,00× | 1,22 |
| Optimización latente | 10/10 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 11,03 GiB.
- GPU con soporte nativo de tensor cores BF16: Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe en GPU de consumo con al menos 12 GB de VRAM para el pipeline de refinamiento; el checkpoint en disco ocupa 1,88 GB.
- Despliegue mediante la librería `wsl-theta` (`WeightSpacePipeline.from_pretrained`), con kernels fusionados en `theta-kernels` (https://github.com/dansolombrino/theta-quant).
- No se dispone de datos de latencia o throughput de inferencia más allá de los 1,22 ms/paso de Adam sobre pesos en la RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-1B-bf16 (este) | 942.475.904 | No aplica | safetensors BF16 | MIT | Hugging Face |
| theta-1B-fp8 | No disponible | No aplica | FP8 | MIT | Hugging Face (dansolombrino) |
| theta-1B-int8-w8a8 | No disponible | No aplica | INT8 W8A8 | MIT | Hugging Face (dansolombrino) |
| theta-1B-w4a16-autoround | No disponible | No aplica | W4A16 | MIT | Hugging Face (dansolombrino) |
| theta-1B-nvfp4 | No disponible | No aplica | NVFP4 | MIT | Hugging Face (dansolombrino) |

No se dispone de información sobre modelos de espacio de pesos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües.
- El refinamiento latente no recupera la precisión original en todos los casos: en ViT-S sobre ImageNet el Top-1 reconstruido es del 0,2% frente al 79,9% original, lo que indica una limitación severa en esa configuración.
- La reconstrucción de GPT-2 en LM1B empeora la NLL de 4,68 a 6,64 tras el refinamiento.
- El modelo está diseñado para pesos de arquitecturas concretas (ResNet, ViT, GPT-2 pequeño, SmallCNN); su generalización a otras arquitecturas no está documentada.
- Riesgo de alucinación no aplica al no ser generativo, pero sí existe riesgo de reconstrucciones no fieles que produzcan redes con comportamiento degradado.
- La licencia MIT permite uso comercial, pero el modelo base `weightspacelabs/theta-1B` debe verificarse por separado para confirmar compatibilidad.
- El checkpoint bf16 preserva 29 lineales en precisión completa o media; modificar esos módulos puede romper la geometría del latente.
- No se dispone de información sobre sesgos, ya que el modelo no procesa datos de entrada en el sentido habitual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-1B-bf16
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Variante fp8: https://huggingface.co/dansolombrino/theta-1B-fp8
- Variante int8-w8a8: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Variante w4a16-autoround: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
- Variante nvfp4: https://huggingface.co/dansolombrino/theta-1B-nvfp4
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
