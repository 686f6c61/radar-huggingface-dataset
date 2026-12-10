# dansolombrino/theta-200M-fp8

## Resumen

Theta-200M-fp8 es una versión cuantizada en FP8 del modelo fundacional de redes neuronales Theta-200M, desarrollado por Weight Space Labs y distribuido por el usuario dansolombrino. No se trata de un modelo de lenguaje, sino de un autoencoder que aprende a proyectar los pesos de otras redes neuronales (por ejemplo, un ResNet-18 o un ViT) en un espacio latente diferenciable de 128 dimensiones, y a reconstruirlos de vuelta en redes funcionales. Resuelve el problema de manipular y optimizar pesos de modelos directamente en un espacio latente compacto, en lugar de trabajar con los millones de parámetros originales.

La relevancia de esta release concreta es la eficiencia: aplica cuantización FineGrained FP8 (bloques de 128×128 en formato E4M3) sobre el 93,12% de los parámetros (201,3 M de 216,2 M), reduciendo el peso en disco a 0,23 GB frente a los 0,86 GB del checkpoint FP32 original, es decir, una compresión de 3,74×. Mantiene una compatibilidad directa con el pipeline original `WeightSpacePipeline.from_pretrained(...)` y ofrece kernels fusionados propios para GPUs con tensor cores FP8 (Ada Lovelace, Hopper y Blackwell).

La arquitectura subyacente es un transformer encoder-decoder con `d_model=1024` y 8 capas en cada bloque, con un total de 216.198.784 parámetros. La cuantización preserva las capas de condicionamiento, E/S, AdaLN y el muestreador gaussiano en precisión completa o media para no romper la geometría latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas encoder + 8 capas decoder, `d_model=1024`) para reconstrucción de pesos en espacio latente |
| Parametros totales | 216.198.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre ventanas de pesos de `window_size=2048`) |
| Tipos de cuantizacion | FP8 E4M3 FineGrained block-128×128 (93,12% de parámetros); 21 capas lineales en FP32/BF16; releases hermanos: bf16, int8-w8a8, w4a16-autoround, nvfp4 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, `library_name: pytorch`) |

## Arquitectura y entrenamiento

Theta-200M es un modelo fundacional de pesos neuronales con arquitectura transformer encoder-decoder. El encoder proyecta ventanas de pesos (`window_size=2048`) a un latente diferenciable de 128 dimensiones; el decoder reconstruye pesos funcionales a partir de ese latente. Incluye módulos de condicionamiento y modulación AdaLN, proyecciones de señal LAPE y de descripción, y un muestreador gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). El modelo base fue entrenado por Weight Space Labs; la model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos se consideran no disponibles.

Esta release aplica cuantización FineGrained FP8 E4M3 con bloques de 128×128 sobre las 64 capas lineales core de los bloques transformer (encoder y decoder). Las 21 capas lineales restantes se mantienen sin cuantizar: `input_layer`, `output_layer` y `position_embedding.mix` de encoder y decoder, todas las cabezas `adaln.linear` y `final_adaln.linear`, los módulos `signal_modules.*` y el muestreador gaussiano. La calibración es data-free (sin dataset de calibración) y aplica una comprobación `check_no_eval_leakage(...)` contra una lista de exclusión de redes de evaluación (zoos de ResNet-18 CIFAR-10/100, ViT CIFAR-10, GPT-2 LM1B, ViT-small, ResNet-18/50 de torchvision y una CNN pequeña de CIFAR-10) para garantizar cero filtración de evaluación.

## Capacidades

- Codificación de pesos de redes PyTorch en un latente diferenciable de 128 dimensiones.
- Decodificación de latentes de vuelta a redes neuronales funcionales.
- Refinamiento latente de 10 pasos sobre el latente codificado.
- Optimización de redes en espacio latente (latent optimization) con gradientes.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta`.
- Inferencia numérica de alta fidelidad: coseno de decodificación 0,99976 y coseno de gradiente autograd 0,99964 frente a FP32.
- Ejecución nativa en tensor cores FP8 en GPUs Ada Lovelace, Hopper y Blackwell mediante los kernels `theta-kernels`; fallback de dequantización a BF16 en Ampere.
- No soporta tool calling, agentes, visión, audio ni generación de texto: su dominio es exclusivamente el espacio de pesos.

## Casos de uso

- Compresión de checkpoints en pipelines de investigación: usar Theta para almacenar redes enteras como latentes de 128 dimensiones y reconstruirlas bajo demanda, reduciendo el almacenamiento en un factor de 3,74× respecto a FP32.
- Edición de modelos en espacio latente: optimizar directamente el latente para ajustar el comportamiento de una red (por ejemplo, afinar un ResNet-18) sin tocar los pesos originales, aprovechando que el decoder produce redes funcionales.
- Búsqueda y exploración de zoos de modelos: codificar un conjunto de redes (ResNet, ViT, GPT-2) en latentes y aplicar búsqueda por similitud o interpolación en el espacio de pesos.
- Aprendizaje por transferencia entre arquitecturas: inicializar una red nueva decodificando un latente derivado de otra red relacionada, reduciendo el coste de entrenamiento desde cero.
- Fine-tuning en espacio latente con bajo coste de memoria: con 1,24 GiB de VRAM pico en refinamiento de 10 pasos en RTX 4090, es viable iterar sobre muchas redes en una sola GPU consumer.
- Investigación en weight-space learning: servir como componente fijo para estudiar geometría de pesos, destilación o meta-aprendizaje sin reentrenar el autoencoder.
- Despliegue en producción de herramientas de análisis de modelos: integrar la codificación/decodificación en servicios que auditen o comparen checkpoints, con kernels FP8 nativos en GPUs modernas.

## Benchmarks y rendimiento

Fidelidad numérica frente a FP32 (RTX 4090, `window_size=2048`):

| Modo | Encode cosine | Decode cosine | Refine 10 pasos cosine | Gradiente autograd cosine | Error máx. abs. decode |
|---|---:|---:|---:|---:|---:|
| `fp8+kernels` | 0,99957 | 0,99976 | 0,99975 | 0,99966 | 0,3113 |
| `fp8+kernels(fp8-bwd)` | 0,99957 | 0,99976 | 0,99975 | 0,99964 | 0,3113 |

Latencia y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) | Decode (ms/win) | Refine 10 pasos (ms/win) | Latent opt (ms/win) | Speedup vs BF16 (enc / ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 16,29 | 16,54 | 424,5 | 42,33 | 0,23× / 0,24× | 2,58 |
| `bf16` | 3,73 | 4,02 | 103,0 | 14,98 | 1,00× / 1,00× | 1,57 |
| `bf16+compile` | 3,89 | 3,91 | 85,8 | 8,79 | 0,96× / 1,20× | 1,32 |
| `fp8+kernels` | 3,14 | 4,09 | 104,4 | 16,88 | 1,19× / 0,99× | 1,15 |
| `fp8+kernels(fp8-bwd)` | 2,81 | 3,59 | 94,6 | 18,62 | 1,33× / 1,09× | 1,24 |

Latencia y VRAM en RTX 3090 Ti (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) | Decode (ms/win) | Refine 10 pasos (ms/win) | Latent opt (ms/win) | Speedup vs BF16 (enc / ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 29,62 | 30,71 | 1074,9 | 117,28 | 0,27× / 0,24× | 4,52 |
| `bf16` | 7,88 | 8,26 | 263,2 | 29,22 | 1,00× / 1,00× | 2,69 |
| `bf16+compile` | 7,67 | 8,21 | 213,0 | 24,26 | 1,03× / 1,24× | 2,08 |
| `fp8` | 7,86 | 8,23 | 263,4 | 29,40 | 1,00× / 1,00× | 2,68 |

## Requisitos de hardware

- VRAM pico en refinamiento de 10 pasos: 1,24 GiB en RTX 4090 con `fp8+kernels(fp8-bwd)`; 1,15 GiB con `fp8+kernels`; 1,57 GiB en BF16.
- En RTX 3090 Ti (Ampere) sin tensor cores FP8 nativos, el modo `fp8` cae a dequantización BF16 y el pico es de 2,68 GiB.
- GPUs recomendadas: RTX 4090 / L40S (SM89), H100 / H200 (SM90) y RTX 5090 / B200 (SM100/120) para FP8 nativo con `theta-kernels`; A100, RTX 3090 y RTX 3090 Ti funcionan con fallback BF16.
- Cabe holgadamente en cualquier GPU consumer con al menos 2-3 GiB libres, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `wsl-theta` con `transformers>=5.0` y los kernels fusionados de `theta-quant`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Throughput medido en RTX 4090: encode 2,81 ms/ventana y decode 3,59 ms/ventana en el mejor modo FP8; refine de 10 pasos en 94,6 ms/ventana.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `dansolombrino/theta-200M-fp8` | 216,2 M (201,3 M cuantizados) | ventana de pesos 2048 | MIT | safetensors FP8 | Hugging Face |
| `dansolombrino/theta-200M-bf16` | 216,2 M | ventana de pesos 2048 | MIT | safetensors BF16 | Hugging Face |
| `dansolombrino/theta-200M-int8-w8a8` | 216,2 M | ventana de pesos 2048 | MIT | safetensors INT8 | Hugging Face |
| `dansolombrino/theta-200M-nvfp4` | 216,2 M | ventana de pesos 2048 | MIT | safetensors NVFP4 | Hugging Face |
| `weightspacelabs/theta-200M` (base) | 216,2 M | ventana de pesos 2048 | MIT | FP32 | Hugging Face |

No se dispone de información sobre otros modelos de weight-space learning comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling, agentes, visión o audio.
- Solo se cuantizan las 64 capas lineales core; el resto permanece en FP32/BF16, por lo que la compresión efectiva (3,74×) es menor que la teórica de una cuantización total.
- En GPUs Ampere (A100, RTX 3090/3090 Ti) no hay aceleración FP8 nativa: el modo `fp8` se ejecuta como dequantización BF16 y no aporta speedup.
- El error máximo absoluto de decodificación es de 0,3113, lo que puede afectar a tareas que requieran reconstrucción bit-exacta de pesos.
- La calibración es data-free y excluye explícitamente las redes de evaluación, pero no hay garantía de generalización a arquitecturas muy distintas de las vistas en entrenamiento.
- La model card no documenta sesgos, composición del dataset de entrenamiento ni evaluación multilingüe (no aplica al no ser modelo de lenguaje).
- Aunque la licencia es MIT, conviene verificar la licencia del modelo base `weightspacelabs/theta-200M` para uso comercial en produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; es una release reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dansolombrino/theta-200M-fp8
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release BF16 hermana: https://huggingface.co/dansolombrino/theta-200M-bf16
- Release INT8 W8A8 hermana: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Release W4A16 AutoRound hermana: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
- Release NVFP4 hermana: https://huggingface.co/dansolombrino/theta-200M-nvfp4
