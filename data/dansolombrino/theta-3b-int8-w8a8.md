# dansolombrino/theta-3B-int8-w8a8

## Resumen

Theta-3B-int8-w8a8 es una versión cuantizada en INT8 (W8A8) del modelo fundacional `weightspacelabs/theta-3B`, desarrollada por el usuario dansolombrino. No se trata de un modelo de lenguaje al uso: Theta es un modelo fundacional de espacios de pesos (weight-space learning) que codifica los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite refinarlos u optimizarlos directamente en ese espacio latente. La cuantización reduce el checkpoint de 13,07 GB en FP32 a 3,37 GB, un factor de compresión de 3,88×.

La arquitectura subyacente es un transformer encoder-decoder con `d_model=3072`, 14 capas de encoder y 14 de decoder, y un total de 3.267.324.544 parámetros. La versión cuantizada aplica SmoothQuant con migración de activaciones sin fuga de datos sobre 112 capas lineales de los bloques transformer (el 97,05% de los parámetros), preservando en precisión completa o media los módulos de condicionamiento, E/S, AdaLN y el muestreador latente gaussiano. La serialización se realiza mediante `TorchAoConfig` con `Int8DynamicActivationInt8WeightConfig`.

Su relevancia radica en que mantiene la compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` de la librería `wsl-theta` sin modificar el código, y en que ofrece aceleraciones de hasta 1,95× frente a BF16 en GPUs Ada Lovelace gracias a los kernels fusionados de `theta-kernels`, con una fidelidad de decodificación (coseno 0,99983) prácticamente idéntica al modelo original en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (weight-space autoencoder), 14 capas encoder + 14 capas decoder, `d_model=3072` |
| Parametros totales | 3.267.324.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de `window_size=2048`) |
| Tipos de cuantizacion | INT8 W8A8: pesos per-channel, activaciones dinámicas per-token (SmoothQuant + TorchAO); variantes hermanas bf16, fp8, w4a16-autoround, nvfp4 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (serializado vía TorchAoConfig); requiere `wsl-theta` y `theta-kernels` para inferencia |

## Arquitectura y entrenamiento

El modelo base Theta-3B es un autoencoder de espacios de pesos: un encoder transformer procesa ventanas de pesos de otras redes (por ejemplo, ViT o ResNet) y las proyecta a un latente diferenciable de 128 dimensiones; un decoder transformer reconstruye pesos funcionales a partir de ese latente. Incluye módulos de condicionamiento (proyecciones de señal LAPE y descripción), modulación AdaLN en el decoder y un muestreador gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). La cuantización W8A8 se aplica solo a las 112 capas lineales core de los bloques encoder/decoder (97,05% de los parámetros); los 27 módulos lineales restantes se mantienen en precisión completa o media para preservar la geometría latente exacta y la sensibilidad al condicionamiento.

La calibración de SmoothQuant se realizó sin fuga de datos sobre 7 modelos de pesos abiertos (ViT tiny/base, DeiT tiny, ViT-MAE, CLIP ViT base/patch16 y patch32, timm ViT tiny) con 32 ventanas de espacio de pesos, excluyendo explícitamente los conjuntos de evaluación (eval-zoo de ResNet18/ViT sobre CIFAR, GPT-2 LM1B, torchvision ResNet18/50 y smallcnn-cifar10) mediante comprobaciones `check_no_eval_leakage(...)`. La migración de activaciones se pliega a través de LayerNorm del encoder, AdaLN del decoder y la ruta `c_attn[V]→c_proj`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF/DPO, ya que no es un modelo generativo de texto.

## Capacidades

- Codificación de pesos de redes neuronales PyTorch en un latente compacto de 128 dimensiones.
- Decodificación de latentes de vuelta a redes funcionales con coseno de 0,99983 frente a FP32.
- Refinamiento latente de 10 pasos con coseno de 0,99947 (0,99980 con kernels fusionados).
- Optimización de redes en espacio latente (latent optimization) con gradientes automáticos.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta`.
- Aceleración por kernels INT8 nativos (`torch._int_mm`) en Ampere, Ada Lovelace, Hopper y Blackwell.
- No soporta tool calling, function calling, agentes ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Compresión de checkpoints en producción: codificar los pesos de modelos ViT o ResNet en el latente de 128 dimensiones permite almacenar y transportar redes con una huella de disco 3,88× menor que FP32, adecuado para pipelines de distribución de modelos.
- Edición de redes en espacio latente: optimizar directamente el latente para ajustar el comportamiento de una red (por ejemplo, mejorar precisión en una tarea concreta) sin reentrenar los pesos originales, gracias a la diferenciabilidad del decoder.
- Búsqueda y recuperación de modelos: usar el embedding latente como firma compacta para indexar y comparar arquitecturas o checkpoints en un catálogo interno.
- Aumento de datos de pesos: muestrear el latente gaussiano para generar variantes de pesos funcionales que sirvan como inicializaciones o ensembles diversos.
- Despliegue en GPUs de consumo: con 3,83 GiB de VRAM pico en modo `int8-w8a8` sin kernels y 9,04 GiB con kernels e int8-bwd, cabe en RTX 4090 y RTX 3090, lo que permite refinar redes en estaciones de trabajo sin A100/H100.
- Investigación en weight-space learning: estudiar la geometría del espacio latente de Theta con la versión cuantizada como aproximación de bajo coste al modelo FP32, validada con cosenos superiores a 0,9997.
- Serving de baja latencia: con los kernels fusionados, la codificación baja a 24,50 ms/ventana en RTX 4090 (1,94× frente a BF16), útil en servicios que procesan lotes de checkpoints.

## Benchmarks y rendimiento

Fidelidad numérica frente a FP32 oficial (RTX 4090, `window_size=2048`):

| Modo | Encode coseno ↑ | Decode coseno ↑ | Refine 10 pasos coseno ↑ | Gradiente autograd coseno ↑ | Error máx. abs. decode ↓ |
|---|---:|---:|---:|---:|---:|
| `int8-w8a8` | 0,99984 | 0,99983 | 0,99947 | 0,88520 | 0,1498 |
| `int8-w8a8+kernels` | 0,99984 | 0,99983 | 0,99980 | 0,99978 | 0,1341 |
| `int8-w8a8+kernels(int8-bwd)` | 0,99984 | 0,99983 | 0,99980 | 0,99972 | 0,1341 |

Latencia y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Speedup vs BF16 (Enc/Ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 188,95 | 192,19 | 4146,8 | 411,67 | 0,25× / 0,29× | 14,62 |
| `bf16` | 47,48 | 48,49 | 1209,1 | 114,39 | 1,00× / 1,00× | 11,67 |
| `bf16+compile` | 43,55 | 45,11 | 1064,1 | 104,27 | 1,09× / 1,14× | 10,36 |
| `int8-w8a8` | 119,81 | 120,61 | 1234,6 | 146,66 | 0,40× / 0,98× | 3,83 |
| `int8-w8a8+kernels` | 24,50 | 24,98 | 1022,0 | 117,23 | 1,94× / 1,18× | 7,54 |
| `int8-w8a8+kernels(int8-bwd)` | 24,53 | 24,94 | 621,4 | 64,72 | 1,94× / 1,95× | 9,04 |

No se han publicado resultados de benchmarks de tareas downstream (MMLU, HumanEval, GSM8K) porque el modelo no es un LLM. Los datos de RTX 3090 Ti (`batch_size=1`) están truncados en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,83 GiB en modo `int8-w8a8` sin kernels; 7,54 GiB con kernels fusionados; 9,04 GiB con kernels e int8-bwd (RTX 4090, `batch_size=2`).
- GPUs soportadas con tensor cores INT8 nativos: Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe en GPUs de consumo: RTX 4090 y RTX 3090 Ti confirmadas en los benchmarks; el modo sin kernels (3,83 GiB) deja margen para GPUs de 8 GB.
- Despliegue: requiere la librería `wsl-theta` (pipeline `WeightSpacePipeline`) y opcionalmente `theta-kernels` desde https://github.com/dansolombrino/theta-quant. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 24,50 ms/ventana de codificación y 24,98 ms/ventana de decodificación con kernels en RTX 4090; el refinamiento de 10 pasos baja a 621,4 ms/ventana con int8-bwd.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Caso de uso |
|---|---|---|---|---|---|
| `dansolombrino/theta-3B-int8-w8a8` | 3,27B | INT8 W8A8 | 3,37 GB | MIT | Autoencoder de pesos cuantizado |
| `dansolombrino/theta-3B-bf16` | 3,27B | BF16 | No disponible | MIT | Misma tarea, mayor precisión y VRAM |
| `dansolombrino/theta-3B-fp8` | 3,27B | FP8 | No disponible | MIT | Misma tarea, orientado a Hopper/Blackwell |
| `dansolombrino/theta-3B-w4a16-autoround` | 3,27B | W4A16 | No disponible | MIT | Mayor compresión con AutoRound |
| `dansolombrino/theta-3B-nvfp4` | 3,27B | NVFP4 | No disponible | MIT | Máxima compresión en Blackwell |

No se conocen alternativas de terceros para la tarea de weight-space learning con estas características en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling; su uso está restringido a codificar, decodificar y optimizar pesos de redes neuronales.
- El coseno de gradiente en modo `int8-w8a8` sin kernels cae a 0,88520, lo que degrada la optimización latente; para entrenamiento o refinamiento conviene usar los kernels fusionados.
- El error máximo absoluto de decodificación es 0,1341-0,1498, superior al de una reconstrucción en FP32; puede afectar a tareas que requieran pesos exactos.
- La calibración se hizo sobre modelos ViT/CLIP/DeiT; el rendimiento en arquitecturas muy distintas (LLMs, SSM, difusión) no está validado.
- Dependencia de las librerías `wsl-theta` y `theta-kernels`; sin ellas el checkpoint no es utilizable directamente con PyTorch estándar.
- Licencia MIT permite uso comercial, pero se hereda del modelo base `weightspacelabs/theta-3B`; conviene verificar los términos del upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Los benchmarks de latencia solo cubren RTX 4090 y parcialmente RTX 3090 Ti; no hay datos de A100, H100 ni B200.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Código y kernels: https://github.com/dansolombrino/theta-quant
- Variante BF16: https://huggingface.co/dansolombrino/theta-3B-bf16
- Variante FP8: https://huggingface.co/dansolombrino/theta-3B-fp8
- Variante W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Variante NVFP4: https://huggingface.co/dansolombrino/theta-3B-nvfp4
