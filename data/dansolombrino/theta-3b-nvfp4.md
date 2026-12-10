# dansolombrino/theta-3B-nvfp4

## Resumen

Theta-3B-nvfp4 es una versión cuantizada en NVFP4 del modelo fundacional Theta-3B desarrollado por Weight Space Labs. No se trata de un modelo de lenguaje al uso: Theta es un modelo fundacional de redes neuronales, es decir, aprende un espacio latente diferenciable de 128 dimensiones en el que codifica los pesos de otras redes neuronales (por ejemplo, ViT o ResNet) y desde el que puede decodificarlos de vuelta a redes funcionales. Esta release, publicada por dansolombrino, aplica cuantización NVFP4 calibrada con AutoRound sobre el 97,05 % de los parámetros del checkpoint original.

El modelo base tiene 3.267.324.544 parámetros con `d_model=3072` y una arquitectura encoder-decoder de 14 capas por bloque. La cuantización reduce el peso en disco de 13,07 GB (FP32) a 1,98 GB, un factor de compresión de 6,61×, manteniendo una fidelidad numérica alta (coseno de decodificación de 0,99959 frente al FP32 de referencia) y compatibilidad directa con el pipeline `WeightSpacePipeline.from_pretrained(...)` sin modificaciones.

Su relevancia radica en que permite ejecutar tareas de reconstrucción y refinamiento de pesos neuronales en latente con requisitos de VRAM moderados (11,67 GiB de pico en una RTX 4090) y con soporte de autograd completo, lo que habilita la optimización de redes en espacio latente en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer (14 capas encoder + 14 capas decoder, `d_model=3072`), espacio latente de 128 dimensiones |
| Parametros totales | 3.267.324.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de `window_size=2048`) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas locales block-16 FP8 E4M3FN, escala global FP32 por tensor); calibración AutoRound con `compressed-tensors` |
| Idiomas soportados | No disponible (el modelo no procesa texto; opera sobre pesos de redes) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo PyTorch, 3,7 GB en total) |

## Arquitectura y entrenamiento

Theta-3B es un autoencoder transformer encoder-decoder que proyecta los pesos de una red neuronal (procesados en ventanas de tamaño 2048) a un latente diferenciable de 128 dimensiones y los reconstruye de vuelta. El checkpoint cuantizado conserva en precisión completa o media 27 módulos lineales no centrales: `input_layer`, `output_layer` y `position_embedding.mix` de encoder y decoder, las cabezas de modulación `adaln.linear` y `final_adaln.linear`, los módulos de proyección de señal (`signal_modules.*`) y el muestreador gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). Los 112 lineales centrales de los bloques transformer (97,05 % de los parámetros) se cuantizan a NVFP4.

La calibración se realizó con AutoRound sobre 7 modelos de pesos abiertos (32 ventanas de espacio de pesos) de familias ViT y CLIP, con verificación explícita de ausencia de fuga (`check_no_eval_leakage`) contra un conjunto de evaluación excluido que incluye zoos de ResNet18, ViT y GPT-2. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO, dado que el modelo no se entrena sobre texto.

## Capacidades

- Codificación de pesos de redes neuronales a un latente compacto de 128 dimensiones.
- Decodificación del latente de vuelta a redes funcionales con coseno de 0,99959 frente a FP32.
- Refinamiento latente de 10 pasos con coseno de 0,99957.
- Optimización de redes en espacio latente con gradientes (coseno de gradiente de 0,99906 frente a FP32).
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` sin cambios en el código de `wsl-theta`.
- Soporte de autograd completo para todas las GPU Ampere, Ada Lovelace, Hopper y Blackwell.
- Aceleración nativa con tensor cores FP4 en Blackwell (SM100/120).
- No dispone de capacidades de generación de texto, visión, tool calling ni razonamiento multi-paso: es un modelo de espacio de pesos, no un LLM.

## Casos de uso

- Compresión de checkpoints de modelos: codificar los pesos de una red (ViT, ResNet, etc.) en el latente de 128 dimensiones y almacenar solo el latente, reduciendo el almacenamiento drásticamente frente al checkpoint original.
- Reconstrucción y despliegue de redes: decodificar latentes a redes funcionales con fidelidad numérica alta (coseno > 0,9995), adecuado para pipelines donde el peso en disco es crítico.
- Optimización de redes en espacio latente: usar el autograd completo para ajustar redes en el espacio latente de 128 dimensiones en lugar de en el espacio de parámetros completo, con un pico de VRAM de 11,67 GiB en RTX 4090.
- Investigación en weight-space learning: comparar fidelidad de distintas cuantizaciones (bf16, fp8, int8-w8a8, w4a16, nvfp4) sobre el mismo modelo base para estudiar el impacto de la precisión en la geometría latente.
- Fine-tuning de bajo coste: refinar redes en latente con 10 pasos de refinamiento (1.206 ms por ventana en RTX 4090) en lugar de reentrenar en el espacio de parámetros.
- Prototipado en GPU de consumo: ejecutar el pipeline completo en una RTX 3090 Ti (8,89 GiB de pico) o RTX 4090 (11,67 GiB de pico), sin necesidad de GPUs de centro de datos.
- Evaluación comparativa de cuantizaciones: servir como referencia NVFP4 dentro del conjunto de releases hermanas (bf16, fp8, int8-w8a8, w4a16-autoround) para medir degradación numérica y latencia.

## Benchmarks y rendimiento

Fidelidad numérica y diferenciable frente a FP32 oficial (RTX 4090, `window_size=2048`):

| Modo | Coseno encode ↑ | Coseno decode ↑ | Coseno refine 10 pasos ↑ | Coseno gradiente autograd ↑ | Error absoluto máx. decode ↓ |
|---|---:|---:|---:|---:|---:|
| `nvfp4` | 0,99852 | 0,99959 | 0,99957 | 0,99906 | 0,2457 |

Latencia y VRAM en NVIDIA GeForce RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Speedup vs BF16 (Enc/Ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 188,95 | 192,19 | 4146,8 | 411,67 | 0,25× / 0,29× | 14,62 |
| `bf16` | 47,48 | 48,49 | 1209,1 | 114,39 | 1,00× / 1,00× | 11,67 |
| `bf16+compile` | 43,55 | 45,11 | 1064,1 | 104,27 | 1,09× / 1,14× | 10,36 |
| `nvfp4` | 47,00 | 48,07 | 1206,3 | 114,01 | 1,01× / 1,00× | 11,67 |

Latencia y VRAM en NVIDIA GeForce RTX 3090 Ti (`batch_size=1`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Speedup vs BF16 (Enc/Ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 341,68 | 346,49 | 7986,2 | 794,47 | 0,19× / 0,20× | 10,39 |
| `bf16` | 65,62 | 68,23 | 1605,7 | 160,54 | 1,00× / 1,00× | 8,89 |
| `bf16+compile` | 66,47 | 66,07 | 1419,9 | 141,83 | 0,99× / 1,13× | 8,23 |
| `nvfp4` | 65,19 | 68,10 | 1605,3 | 160,48 | 1,01× / 1,00× | 8,89 |

## Requisitos de hardware

- VRAM estimada para inferencia y refinamiento: 11,67 GiB de pico en RTX 4090 (`batch_size=2`) y 8,89 GiB en RTX 3090 Ti (`batch_size=1`) con `window_size=2048`.
- GPUs recomendadas: RTX 4090, L40S (Ada Lovelace), A100, H100/H200 (Hopper), RTX 5090 y B200 (Blackwell, con tensor cores FP4 nativos).
- Compatibilidad con GPU de consumo: sí, en RTX 3090/3090 Ti, RTX 4090 y RTX 5090; el pico de VRAM queda por debajo de 12 GiB.
- Opciones de despliegue: librería `wsl-theta` con `WeightSpacePipeline.from_pretrained(...)` y kernels fusionados de `theta-kernels`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia observada: encode de 47,00 ms/ventana y refine de 10 pasos de 1.206,3 ms/ventana en RTX 4090; encode de 65,19 ms/ventana y refine de 1.605,3 ms/ventana en RTX 3090 Ti.
- El modo `nvfp4` iguala aproximadamente el rendimiento de `bf16` en Ampere y Ada (speedup 1,00-1,01×); la ventaja principal es el tamaño en disco (6,61× menor que FP32) y el soporte nativo de FP4 en Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `dansolombrino/theta-3B-nvfp4` | 3,27 B | No disponible | MIT | safetensors NVFP4 | 1,98 GB, coseno decode 0,99959 |
| `dansolombrino/theta-3B-bf16` | 3,27 B | No disponible | MIT | safetensors BF16 | Release hermana en BF16 |
| `dansolombrino/theta-3B-fp8` | 3,27 B | No disponible | MIT | safetensors FP8 | Release hermana en FP8 |
| `dansolombrino/theta-3B-int8-w8a8` | 3,27 B | No disponible | MIT | safetensors INT8 | Release hermana W8A8 |
| `dansolombrino/theta-3B-w4a16-autoround` | 3,27 B | No disponible | MIT | safetensors W4A16 | Release hermana W4A16 con AutoRound |

No se dispone de datos de benchmarks de modelos competidores de espacio de pesos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no procesa texto ni imágenes de forma nativa: opera sobre pesos de redes neuronales, por lo que no sirve para tareas de NLP, visión o generación convencional.
- El error absoluto máximo de decodificación es de 0,2457, lo que puede afectar a redes sensibles a perturbaciones pequeñas en los pesos.
- El 2,95 % de los parámetros (27 módulos no centrales) se mantiene sin cuantizar; la cuantización no es homogénea en todo el checkpoint.
- La calibración se realizó exclusivamente sobre modelos ViT y CLIP de pesos abiertos; el comportamiento en otras familias de arquitecturas (LLMs, SSM, etc.) no está documentado.
- No se documentan sesgos, alucinaciones ni comportamiento multilingüe porque el modelo no genera lenguaje.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base `weightspacelabs/theta-3B` y de los checkpoints que se codifiquen con él.
- El rendimiento en Ampere y Ada iguala a BF16, sin ganancia de velocidad; el beneficio de NVFP4 se limita al tamaño en disco y a Blackwell.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dansolombrino/theta-3B-nvfp4
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release BF16: https://huggingface.co/dansolombrino/theta-3B-bf16
- Release FP8: https://huggingface.co/dansolombrino/theta-3B-fp8
- Release INT8 W8A8: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Release W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
