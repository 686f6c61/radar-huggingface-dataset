# dansolombrino/theta-3B-bf16

## Resumen

Theta-3B-bf16 es una release en precisión BFloat16 del modelo fundacional `weightspacelabs/theta-3B`, desarrollada por el usuario dansolombrino. No es un modelo de lenguaje al uso: es un modelo de espacio de pesos (weight-space model) que codifica los pesos de otras redes neuronales PyTorch en un espacio latente diferenciable de 128 dimensiones y los decodifica de vuelta a redes funcionales. Resuelve el problema de manipular, comprimir y optimizar redes neuronales directamente en el espacio de sus parámetros, sin necesidad de datos de entrenamiento.

La release mantiene compatibilidad directa con la API `WeightSpacePipeline.from_pretrained(...)` de la librería `wsl-theta`, por lo que puede sustituir al checkpoint original FP32 sin cambios de código. El modelo cuenta con 3.267.324.544 parámetros y una arquitectura de autoencoder transformer con 14 capas de encoder y 14 de decoder, con `d_model=3072`.

La contribución principal de esta versión es la reducción del peso en disco de 13,07 GB (FP32) a 6,53 GB (BF16), un factor de compresión de 2,00×, preservando una fidelidad numérica muy alta (coseno de decodificación de 0,99986 frente al original FP32). Esto lo hace relevante para despliegues con VRAM limitada y para pipelines de investigación en weight-space learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer (14 capas encoder + 14 capas decoder, d_model=3072) |
| Parametros totales | 3.267.324.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de tamaño configurable, p. ej. window_size=2048) |
| Tipos de cuantizacion | BF16 (esta release); existen variantes fp8, int8-w8a8, w4a16-autoround y nvfp4 publicadas por el mismo autor |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un autoencoder transformer simétrico con 14 capas de encoder y 14 de decoder y dimensión de modelo de 3072. Procesa los pesos de una red neuronal de entrada como ventanas (por defecto `window_size=2048`) y los proyecta a un espacio latente gaussiano de 128 dimensiones, desde el que puede reconstruirlos o refinarlos de forma diferenciable. Incluye módulos específicos de acondicionamiento: capas de entrada/salida, mezcla de embeddings posicionales, cabezas de modulación AdaLN, módulos de proyección de señales LAPE y de descripción, y un muestreador latente gaussiano (`fc_mean`, `fc_std`).

La release BF16 aplica un downcast puro de pesos a bfloat16 sobre 112 lineales del núcleo encoder/decoder (el 97,05% de los parámetros, 3.170.893.824), dejando intactos los 27 lineales de acondicionamiento, E/S, AdaLN y muestreador para preservar la geometría latente y la sensibilidad al condicionamiento. No requiere calibración con datos (data-free), y el pipeline verifica explícitamente la ausencia de fuga de los conjuntos de evaluación reservados (zoos de ResNet18, ViT, GPT-2, etc.). No se dispone de información sobre el volumen de tokens o la composición del dataset de entrenamiento original.

## Capacidades

- Codificación de los pesos de una red PyTorch arbitraria (dentro de las arquitecturas soportadas) a un vector latente de 128 dimensiones.
- Decodificación del vector latente de vuelta a una red funcional con el mismo `state_dict`.
- Refinamiento latente en 10 pasos (weight matching sin datos) para mejorar la reconstrucción.
- Optimización de redes directamente en el espacio latente (latent optimization).
- Diferenciabilidad completa: permite retropropagar gradientes a través del encoder/decoder (coseno de gradiente de autograd de 0,99990 frente a FP32).
- Soporte de compilación con `torch.compile` para acelerar la inferencia (hasta 1,14× en refinamiento).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido conversacional.

## Casos de uso

- Compresión y almacenamiento de checkpoints: codificar redes entrenadas en el espacio latente de 128 dimensiones para almacenarlas con una huella mucho menor que los pesos originales, y decodificarlas cuando se necesiten.
- Edición de modelos sin datos: modificar el vector latente (por ejemplo, interpolando entre dos redes o aplicando perturbaciones) y decodificar para obtener variantes funcionales sin reentrenar.
- Aprendizaje por transferencia en espacio de pesos: inicializar una red nueva a partir de la decodificación de un latente derivado de otra red relacionada, útil en escenarios con pocos datos.
- Investigación en weight-space learning: estudiar la geometría del espacio de pesos, hacer análisis de interpolación, poda o búsqueda de arquitecturas sobre representaciones latentes.
- Refinamiento de pesos sin datos: usar los 10 pasos de refinamiento latente para aproximar los pesos de una red objetivo cuando no se dispone del conjunto de entrenamiento original.
- Optimización de hiperparámetros de red en el espacio latente: realizar búsquedas sobre el latente en lugar de sobre millones de pesos individuales, reduciendo la dimensionalidad del problema.
- Despliegue en GPUs de consumo: gracias a los 6,53 GB de pesos y los 11,67 GiB de VRAM pico en refinamiento, es viable en RTX 3090, RTX 4090 o RTX 5090 para experimentación.

## Benchmarks y rendimiento

Fidelidad numérica frente a la referencia FP32 oficial (RTX 4090, `window_size=2048`):

| Modo | Coseno encode ↑ | Coseno decode ↑ | Coseno refine 10 pasos ↑ | Coseno gradiente autograd ↑ | Error máx. abs. decode ↓ |
|---|---:|---:|---:|---:|---:|
| bf16 | 0,99991 | 0,99986 | 0,99983 | 0,99990 | 0,0959 |
| bf16+compile | 0,99991 | 0,99986 | 0,99983 | 0,99990 | 0,0977 |

Latencia y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Aceleración enc/ref ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 188,95 | 192,19 | 4146,8 | 411,67 | 0,25× / 0,29× | 14,62 |
| bf16 | 47,48 | 48,49 | 1209,1 | 114,39 | 1,00× / 1,00× | 11,67 |
| bf16+compile | 43,55 | 45,11 | 1064,1 | 104,27 | 1,09× / 1,14× | 10,36 |

Latencia y VRAM en RTX 3090 Ti (`batch_size=1`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Aceleración enc/ref ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 341,68 | 346,49 | 7986,2 | 794,47 | 0,19× / 0,20× | 10,39 |
| bf16 | 65,62 | 68,23 | 1605,7 | 160,54 | 1,00× / 1,00× | 8,89 |
| bf16+compile | 66,47 | 66,07 | 1419,9 | 141,83 | 0,99× / 1,13× | 8,23 |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,67 GiB en modo bf16 y 10,36 GiB con `torch.compile` en RTX 4090 (batch_size=2); 8,89 GiB en RTX 3090 Ti (batch_size=1).
- GPU recomendadas: A100, H100/H200, L40S, RTX 3090/3090 Ti, RTX 4090, RTX 5090, B200. Se requiere soporte nativo de BF16 Tensor Cores (Ampere SM80/86 en adelante).
- Cabe en GPUs de consumo: sí, en RTX 3090 (24 GB), RTX 4090 (24 GB) y RTX 5090 (32 GB); no en GPUs con menos de ~12 GB de VRAM para el pipeline completo.
- Opciones de despliegue: librería `wsl-theta` (PyTorch); kernels fusionados en `theta-kernels` (repositorio `dansolombrino/theta-quant`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput: ver tablas de benchmarks (encode ~47 ms/ventana, decode ~48 ms/ventana, refine 10 pasos ~1209 ms/ventana en RTX 4090 bf16; ~1,09× y 1,14× de aceleración con `torch.compile`).

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Compresión vs FP32 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-3B-bf16 (esta release) | 3,27B | BF16 safetensors | 2,00× | MIT | Hugging Face |
| theta-3B (original) | 3,27B | FP32 | 1,00× | MIT | Hugging Face |
| theta-3B-fp8 | 3,27B | FP8 | no disponible | MIT | Hugging Face |
| theta-3B-int8-w8a8 | 3,27B | INT8 W8A8 | no disponible | MIT | Hugging Face |
| theta-3B-w4a16-autoround | 3,27B | W4A16 | no disponible | MIT | Hugging Face |
| theta-3B-nvfp4 | 3,27B | NVFP4 | no disponible | MIT | Hugging Face |

No se dispone de información sobre otros modelos de espacio de pesos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones; su uso está restringido a manipulación de pesos de redes neuronales.
- Solo soporta las arquitecturas de red incluidas en el conjunto de evaluación/entrenamiento (ResNet18, ResNet50, ViT-small, GPT-2 LM1B, smallcnn-cifar10, entre otras); redes fuera de ese dominio pueden reconstruirse con baja fidelidad.
- Aunque el coseno de decodificación es 0,99986, el error máximo absoluto de decodificación es 0,0959, por lo que la reconstrucción no es exacta bit a bit.
- El refinamiento latente de 10 pasos es computacionalmente costoso (~1,2 s por ventana en RTX 4090 bf16) y puede no ser viable en pipelines de tiempo real.
- Requiere GPU con soporte nativo de BF16 Tensor Cores (Ampere o superior); en GPUs anteriores el rendimiento se degrada.
- Licencia MIT permite uso comercial, pero el modelo base `weightspacelabs/theta-3B` debe verificarse por separado para confirmar compatibilidad de términos.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones idiomáticas, dado que el modelo no procesa lenguaje natural.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una release muy reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/dansolombrino/theta-3B-bf16
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release FP8: https://huggingface.co/dansolombrino/theta-3B-fp8
- Release INT8 W8A8: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Release W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Release NVFP4: https://huggingface.co/dansolombrino/theta-3B-nvfp4
