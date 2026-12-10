# dansolombrino/theta-200M-nvfp4

## Resumen

Theta-200M-nvfp4 es una versión cuantizada en NVFP4 del modelo fundacional `weightspacelabs/theta-200M`, publicado por el usuario dansolombrino. No se trata de un modelo de lenguaje, sino de un autoencoder de espacio de pesos (*weight-space learning*): codifica los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite refinar u optimizar esas redes directamente en el espacio latente.

El modelo base tiene 216.198.784 parámetros con `d_model=1024`, 8 capas de encoder y 8 de decoder, y se distribuye en FP32 con 0,86 GB. Esta versión NVFP4 reduce el peso a 0,14 GB, un factor de compresión de 6,05× respecto a FP32, manteniendo una fidelidad de decodificación de coseno 0,99927 frente a la referencia FP32.

Su relevancia radica en que demuestra que la cuantización agresiva a 4 bits es viable en una tarea sensible a la precisión numérica como la reconstrucción de pesos, y en que es *drop-in compatible* con la API `WeightSpacePipeline.from_pretrained(...)` de la librería `wsl-theta`, sin cambios de código en el pipeline del usuario.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer de espacio de pesos (8 capas encoder + 8 capas decoder, `d_model=1024`, latente de 128 dimensiones) |
| Parametros totales | 216.198.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto; opera sobre ventanas de pesos de 2048 elementos) |
| Tipos de cuantizacion | NVFP4: pesos FP4 E2M1 con escalas locales FP8 E4M3FN por bloque de 16 y escala global FP32 por tensor; 64 lineales del núcleo cuantizados (93,12 % de los parámetros), 21 lineales preservados en precisión completa o media |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors, `compressed-tensors` (`nvfp4-pack-quantized`), librería PyTorch |

## Arquitectura y entrenamiento

El modelo es un autoencoder simétrico de 16 capas transformer (8 de encoder, 8 de decoder) con dimensión de modelo 1024 y un cuello latente de 128 dimensiones. Procesa los pesos de una red de entrada como ventanas de 2048 elementos, las proyecta a ese espacio latente compacto y las reconstruye. Dispone de módulos de condicionamiento (AdaLN, LAPE y proyecciones de señal de descripción) que preservan la geometría exacta del latente.

La cuantización se realizó con AutoRound calibrado sobre `compressed-tensors`, en formato NVFP4. La calibración se hizo sobre 7 modelos de pesos abiertos (32 ventanas de espacio de pesos) de la familia ViT: `WinKawaks/vit-tiny-patch16-224`, `facebook/deit-tiny-patch16-224`, `facebook/vit-mae-base`, `google/vit-base-patch16-224`, `openai/clip-vit-base-patch16`, `openai/clip-vit-base-patch32` y `timm/vit_tiny_patch16_224.augreg_in21k_ft_in1k`. El pipeline impone una comprobación `check_no_eval_leakage(...)` que garantiza que ningún modelo del conjunto de evaluación (zoos de ResNet18, ViT, GPT-2 y SmallCNN) entre en la calibración. Los kernels fusionados se distribuyen en el repositorio `theta-kernels` del mismo autor.

## Capacidades

- Codificación de los pesos de una red PyTorch arbitraria en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a una red funcional con fidelidad de coseno 0,99927 frente a FP32.
- Refinamiento latente en 10 pasos (coseno 0,99926 frente a FP32).
- Optimización de redes directamente en el espacio latente con gradientes automáticos (coseno de gradiente 0,99929 frente a FP32).
- Compatibilidad *drop-in* con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta`, sin modificar el código del pipeline.
- Ejecución en GPUs Ampere, Ada Lovelace, Hopper y Blackwell; en Blackwell usa los Tensor Cores FP4 nativos.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Compresión de checkpoints en producción: codificar los pesos de una red entrenada en el latente de 128 dimensiones para almacenar o transmitir el modelo con una huella de disco 6,05× menor que FP32, decodificándolo cuando se necesite.
- Búsqueda y recuperación de modelos por similitud de pesos: usar el latente como *embedding* de modelo para indexar checkpoints y encontrar arquitecturas o inicializaciones cercanas sin cargar los pesos completos.
- Edición de redes en el espacio latente: aplicar transformaciones (interpolación, poda suave, ajuste de tarea) sobre el latente de 128 dimensiones en lugar de sobre millones de pesos, con gradientes de coseno 0,99929 frente a FP32.
- Refinamiento post-cuantización: dado un modelo cuantizado, decodificarlo y ejecutar los 10 pasos de refinamiento latente para recuperar precisión antes de desplegarlo.
- Investigación en *weight-space learning*: banco de pruebas para estudiar cómo afecta la cuantización NVFP4 a la geometría del espacio latente y a la sensibilidad de los módulos de condicionamiento.
- *Ensembling* y merge de modelos: combinar latentes de varios checkpoints para generar redes híbridas y decodificarlas, aprovechando que el espacio latente es diferenciable y de baja dimensión.
- Despliegue en GPUs de consumo: el refinamiento de 10 pasos cabe en 1,57 GiB de VRAM en una RTX 4090, lo que permite experimentar con edición de pesos en hardware de gama alta doméstica.

## Benchmarks y rendimiento

Fidelidad numérica frente a la referencia FP32 oficial (RTX 4090, ventanas de 2048):

| Modo | Coseno encode ↑ | Coseno decode ↑ | Coseno refine 10 pasos ↑ | Coseno gradiente autograd ↑ | Error máximo absoluto decode ↓ |
|---|---:|---:|---:|---:|---:|
| `nvfp4` | 0,99902 | 0,99927 | 0,99926 | 0,99929 | 0,6990 |

Latencia y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Aceleración vs BF16 (enc / ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 16,29 | 16,54 | 424,5 | 42,33 | 0,23× / 0,24× | 2,58 |
| `bf16` | 3,73 | 4,02 | 103,0 | 14,98 | 1,00× / 1,00× | 1,57 |
| `bf16+compile` | 3,89 | 3,91 | 85,8 | 8,79 | 0,96× / 1,20× | 1,32 |
| `nvfp4` | 3,73 | 4,13 | 103,0 | 14,86 | 1,00× / 1,00× | 1,57 |

Latencia y VRAM en RTX 3090 Ti (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Aceleración vs BF16 (enc / ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 29,62 | 30,71 | 1074,9 | 117,28 | 0,27× / 0,24× | 4,52 |
| `bf16` | 7,88 | 8,26 | 263,2 | 29,22 | 1,00× / 1,00× | 2,69 |
| `bf16+compile` | 7,67 | 8,21 | 213,0 | 24,26 | 1,03× / 1,24× | 2,08 |
| `nvfp4` | 7,78 | 8,25 | 264,0 | 29,41 | 1,01× / 1,00× | 2,68 |

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 1,57 GiB en RTX 4090 y 2,68 GiB en RTX 3090 Ti (frente a 2,58 y 4,52 GiB en FP32).
- GPUs soportadas: Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89) y Hopper (H100, H200, SM90) con *unpack* a velocidad BF16 y autograd completo; Blackwell (RTX 5090, B200, SM100/120) con Tensor Cores FP4 nativos.
- Cabe en cualquier GPU de consumo con al menos 2-3 GiB de VRAM libre; no requiere A100 ni H100 para inferencia o refinamiento.
- Despliegue mediante PyTorch con la librería `wsl-theta` y los kernels de `theta-kernels`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput: 3,73 ms por ventana de 2048 elementos en encode y 103 ms por ventana en refinamiento de 10 pasos en RTX 4090; el modo NVFP4 iguala a BF16 en latencia, sin aceleración adicional en Ada Lovelace.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño en disco | Coseno decode vs FP32 | Licencia |
|---|---|---|---|---|---|
| `dansolombrino/theta-200M-nvfp4` | 216,2 M | NVFP4 (4 bits) | 0,14 GB | 0,99927 | MIT |
| `dansolombrino/theta-200M-bf16` | 216,2 M | BF16 | No disponible | No disponible | MIT |
| `dansolombrino/theta-200M-fp8` | 216,2 M | FP8 | No disponible | No disponible | MIT |
| `dansolombrino/theta-200M-int8-w8a8` | 216,2 M | INT8 W8A8 | No disponible | No disponible | MIT |
| `dansolombrino/theta-200M-w4a16-autoround` | 216,2 M | W4A16 | No disponible | No disponible | MIT |

Las variantes hermanas comparten arquitectura y licencia; solo cambia el esquema de cuantización. No se dispone de datos de fidelidad ni de tamaño para las variantes bf16, fp8, int8-w8a8 y w4a16 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La calibración se hizo exclusivamente con modelos ViT de tamaño tiny/base; el rendimiento en arquitecturas muy distintas (LLMs, CNN grandes, SSM) no está validado.
- El error máximo absoluto de decodificación es 0,6990, lo que puede ser problemático en capas numéricamente sensibles aunque el coseno global sea alto.
- La cuantización NVFP4 no aporta aceleración frente a BF16 en GPUs Ada Lovelace ni Ampere; solo en Blackwell se aprovechan los Tensor Cores FP4 nativos.
- 21 módulos (entradas/salidas, AdaLN, proyecciones de señal y sampler gaussiano) quedan sin cuantizar; modificarlos o recuantizarlos puede romper la geometría del latente.
- El repositorio tiene 0 descargas y 0 *likes*, y fue creado el 2026-12-10; no hay validación comunitaria ni resultados de terceros.
- Licencia MIT, que permite uso comercial, pero el modelo base y los kernels asociados deben verificarse por separado antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-200M-nvfp4
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Variante bf16: https://huggingface.co/dansolombrino/theta-200M-bf16
- Variante fp8: https://huggingface.co/dansolombrino/theta-200M-fp8
- Variante int8-w8a8: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Variante w4a16-autoround: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
