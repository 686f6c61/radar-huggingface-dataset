# dansolombrino/theta-200M-w4a16-autoround

## Resumen

Theta-200M-w4a16-autoround es una versión cuantizada a INT4 (W4A16) del modelo fundacional `weightspacelabs/theta-200M`, publicado por el usuario dansolombrino. No se trata de un modelo de lenguaje, sino de un modelo de espacio de pesos (weight-space learning): un autoencoder que codifica los pesos de otras redes neuronales (por ejemplo, ResNet o ViT) en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite optimizarlos directamente en ese espacio latente. La cuantización la realiza con AutoRound de Intel en modo simétrico por grupos de 128, usando el formato `compressed-tensors`.

El modelo base tiene 216.198.784 parámetros (d_model=1024, 8 capas de encoder y 8 de decoder) y se distribuye originalmente en FP32 (0,86 GB). Esta release reduce el peso a 0,13 GB, un factor de compresión de 6,47×, cuantizando el 93,12% de los parámetros (201.326.592) y preservando en precisión completa o media los 21 módulos lineales de condicionamiento, E/S, AdaLN y sampler. Es relevante porque demuestra que la cuantización agresiva a 4 bits puede mantener una fidelidad numérica casi idéntica al original (coseno de decode 0,99881 frente a FP32) sin sacrificar el entrenamiento por autograd.

La licencia es MIT, heredada del modelo base, y el pipeline declarado es `other`. La release incluye kernels fusionados propios en el repositorio `theta-quant` y es compatible de forma directa con `WeightSpacePipeline.from_pretrained(...)` del paquete `wsl-theta`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer de espacio de pesos (8 capas encoder + 8 capas decoder, d_model=1024, latente de 128 dimensiones) |
| Parametros totales | 216.198.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de pesos de tamaño configurable, p. ej. window_size=2048) |
| Tipos de cuantizacion | INT4 W4A16 simetrico, group size 128, AutoRound SignSGD, formato compressed-tensors pack-quantized (pesos INT32 + escalas BF16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), PyTorch |

## Arquitectura y entrenamiento

El modelo es un autoencoder de espacio de pesos: recibe ventanas de pesos de una red neuronal, las proyecta a un latente diferenciable de 128 dimensiones y las reconstruye. La arquitectura consta de 8 capas de encoder y 8 de decoder con d_model=1024, más módulos de condicionamiento (AdaLN), proyecciones de señal LAPE y de descripción, y un sampler gaussiano latente. En esta release se cuantizan los 64 lineales Transformer del núcleo encoder/decoder (93,12% de los parámetros) y se protegen los 21 lineales restantes para preservar la geometría latente y la sensibilidad al condicionamiento.

La calibración de AutoRound se realizó sobre 7 modelos de pesos abiertos (ViT-tiny, DeiT-tiny, ViT-MAE-base, ViT-base, CLIP-ViT-base-patch16, CLIP-ViT-base-patch32 y un ViT-tiny de timm), generando 32 ventanas de espacio de pesos. El pipeline impone una comprobación `check_no_eval_leakage(...)` contra una lista de exclusión de evaluación (zoos ResNet-18, ViT, GPT-2 y torchvision), de modo que ningún modelo de evaluación entra en calibración. No se documentan en la información disponible detalles sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Codificación de pesos de redes neuronales a un latente diferenciable de 128 dimensiones.
- Decodificación del latente a redes funcionales con fidelidad numérica alta (coseno de decode 0,99881 frente a FP32).
- Refinamiento latente de 10 pasos sobre el latente codificado.
- Optimización de redes en espacio latente con gradientes por autograd (coseno de gradiente 0,99691 frente a FP32).
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta` sin modificaciones.
- Soporte de kernels fusionados propios (`theta-kernels`) para unpack INT4 a velocidad BF16.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes.
- No dispone de capacidades multimodales de visión, audio ni thinking mode.

## Casos de uso

- Compresión de checkpoints de modelos en producción: codificar los pesos de una red (ResNet, ViT) al latente de 128 dimensiones y almacenar solo ese latente, reduciendo el footprint en disco 6,47× respecto a FP32 con una pérdida de fidelidad de decode inferior al 0,12%.
- Edición de modelos en espacio latente: optimizar directamente el latente con 10 pasos de refinamiento para ajustar el comportamiento de una red sin reentrenar los pesos originales, aprovechando que el autograd funciona sobre la versión cuantizada.
- Búsqueda y recuperación de modelos: indexar zoos de checkpoints por su embedding latente de 128 dimensiones para tareas de similitud, clustering o detección de duplicados entre redes.
- Transferencia entre arquitecturas: codificar pesos de un ViT y decodificarlos para inicializar o adaptar otra red de la misma familia, usando la geometría latente como espacio común.
- Despliegue en GPUs de consumo: ejecutar el pipeline completo (encode, decode, refine y optimización latente) en una RTX 4090 o RTX 3090 Ti con un pico de VRAM de 1,57 GiB y 2,68 GiB respectivamente, sin necesidad de GPUs de datacenter.
- Investigación en weight-space learning: servir como referencia cuantizada para estudiar cómo afecta la cuantización INT4 a la geometría latente y a la diferenciabilidad de un autoencoder de pesos.
- Prototipado en entornos con memoria limitada: usar el modelo en portátiles con GPU Ampere o superior para experimentar con optimización de redes en espacio latente sin disponer de A100/H100.

## Benchmarks y rendimiento

Fidelidad numérica y diferenciable frente a FP32 oficial (RTX 4090, window_size=2048):

| Modo | Encode cosine ↑ | Decode cosine ↑ | Refine 10 pasos cosine ↑ | Gradiente autograd cosine ↑ | Decode max abs err ↓ |
|---|---:|---:|---:|---:|---:|
| w4a16-autoround | 0,99874 | 0,99881 | 0,99880 | 0,99691 | 0,8301 |

Latencia y VRAM en NVIDIA GeForce RTX 4090 (batch_size=2, window_size=2048):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Speedup vs BF16 (Enc/Ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 16,29 | 16,54 | 424,5 | 42,33 | 0,23× / 0,24× | 2,58 |
| bf16 | 3,73 | 4,02 | 103,0 | 14,98 | 1,00× / 1,00× | 1,57 |
| bf16+compile | 3,89 | 3,91 | 85,8 | 8,79 | 0,96× / 1,20× | 1,32 |
| w4a16-autoround | 3,66 | 3,97 | 102,6 | 14,14 | 1,02× / 1,00× | 1,57 |

Latencia y VRAM en NVIDIA GeForce RTX 3090 Ti (batch_size=2, window_size=2048):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Speedup vs BF16 (Enc/Ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 29,62 | 30,71 | 1074,9 | 117,28 | 0,27× / 0,24× | 4,52 |
| bf16 | 7,88 | 8,26 | 263,2 | 29,22 | 1,00× / 1,00× | 2,69 |
| bf16+compile | 7,67 | 8,21 | 213,0 | 24,26 | 1,03× / 1,24× | 2,08 |
| w4a16-autoround | 7,76 | 8,26 | 263,9 | 29,46 | 1,02× / 1,00× | 2,68 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,57 GiB de pico en RTX 4090 y 2,68 GiB en RTX 3090 Ti con batch_size=2 y window_size=2048; el peso en disco es de 0,13 GB.
- GPUs recomendadas: cualquier GPU Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) o Blackwell (RTX 5090, B200, SM100/120). En todas se soporta unpack a velocidad BF16 y refinamiento completo por autograd.
- Cabe en GPU de consumo: sí, en RTX 3090 Ti (2,68 GiB), RTX 4090 (1,57 GiB) y RTX 5090.
- Opciones de despliegue: `wsl-theta` con `WeightSpacePipeline.from_pretrained(...)`; kernels fusionados `theta-kernels` desde el repositorio `theta-quant`; formato `compressed-tensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: encode 3,66 ms/ventana y decode 3,97 ms/ventana en RTX 4090; refine de 10 pasos 102,6 ms/ventana; optimización latente 14,14 ms/ventana. En RTX 3090 Ti, encode 7,76 ms, decode 8,26 ms, refine 263,9 ms y optimización latente 29,46 ms por ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-200M-w4a16-autoround (esta release) | 216,2 M (93,12% cuantizado) | ventanas de pesos configurables (p. ej. 2048) | INT4 W4A16 compressed-tensors | MIT | Hugging Face |
| theta-200M-bf16 (hermano) | 216,2 M | ventanas de pesos configurables | BF16 | MIT | Hugging Face (dansolombrino/theta-200M-bf16) |
| theta-200M-fp8 (hermano) | 216,2 M | ventanas de pesos configurables | FP8 | MIT | Hugging Face (dansolombrino/theta-200M-fp8) |
| theta-200M-int8-w8a8 (hermano) | 216,2 M | ventanas de pesos configurables | INT8 W8A8 | MIT | Hugging Face (dansolombrino/theta-200M-int8-w8a8) |
| theta-200M-nvfp4 (hermano) | 216,2 M | ventanas de pesos configurables | NVFP4 | MIT | Hugging Face (dansolombrino/theta-200M-nvfp4) |

No se dispone de información sobre modelos de terceros comparables en la categoría de weight-space learning en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling, agentes o razonamiento multi-paso.
- La fidelidad de decode no es perfecta: el error absoluto máximo de decode es 0,8301 frente a FP32, y el coseno de gradiente es 0,99691, por lo que la optimización en espacio latente puede divergir ligeramente del comportamiento del modelo original.
- La cuantización se calibró exclusivamente sobre ventanas de pesos de modelos ViT y CLIP; el comportamiento en otros tipos de redes (CNN profundas, transformers de lenguaje) no está validado en la información disponible.
- El modelo base no documenta sesgos, datos de entrenamiento ni riesgos de alucinación; al no ser un modelo generativo de texto, los riesgos habituales de sesgo lingüístico no aplican, pero la reconstrucción de pesos puede amplificar errores en capas no representadas en la calibración.
- Los 21 módulos protegidos (AdaLN, sampler, proyecciones de señal, E/S) permanecen en precisión completa o media; modificar el pipeline para cuantizarlos rompería la geometría latente y la compatibilidad con `wsl-theta`.
- Licencia MIT: permite uso comercial, modificación y redistribución, pero se recomienda conservar el aviso de copyright original del modelo base `weightspacelabs/theta-200M`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del rendimiento reportado.
- El tamaño del repo (1,9 GB) es notablemente mayor que el peso publicado (0,13 GB), probablemente por artefactos de calibración y checkpoints intermedios; conviene revisar qué se descarga antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release BF16 hermana: https://huggingface.co/dansolombrino/theta-200M-bf16
- Release FP8 hermana: https://huggingface.co/dansolombrino/theta-200M-fp8
- Release INT8 W8A8 hermana: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Release NVFP4 hermana: https://huggingface.co/dansolombrino/theta-200M-nvfp4
