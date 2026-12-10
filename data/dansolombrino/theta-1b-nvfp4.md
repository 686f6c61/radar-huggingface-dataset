# dansolombrino/theta-1B-nvfp4

## Resumen

Theta-1B-nvfp4 es una versión cuantizada en NVFP4 del modelo fundacional `weightspacelabs/theta-1B`, publicada por el usuario dansolombrino. No se trata de un modelo de lenguaje al uso, sino de un modelo de espacio de pesos (weight-space model): codifica los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite refinar u optimizar arquitecturas directamente en ese espacio latente. El modelo base lo desarrolla Weight Space Labs y esta versión concreta aplica cuantización de 4 bits con escalas FP8 por bloques de 16.

La relevancia de esta release es el ahorro de almacenamiento y la eficiencia de despliegue: reduce el checkpoint FP32 original de 3,77 GB a 0,58 GB (ratio de compresión de 6,47x) manteniendo una fidelidad numérica muy alta (coseno de decodificación de 0,99954 frente al FP32 de referencia). La arquitectura subyacente es un transformer encoder-decoder con `d_model=1536` y 16 capas por lado, con 942.475.904 parámetros totales, de los cuales el 96,13% (905.969.664) están cuantizados.

El modelo esta pensado para investigadores y desarrolladores que trabajan en meta-aprendizaje, reconstrucción de pesos, embeddings de modelos y optimización en espacio latente, no para generación de texto. Es compatible de forma directa con el pipeline `wsl-theta` sin modificar el código de carga.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (16 capas encoder + 16 capas decoder, `d_model=1536`) con espacio latente diferenciable de 128 dimensiones |
| Parametros totales | 942.475.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de `window_size=2048`, no sobre tokens de texto) |
| Tipos de cuantizacion | NVFP4: pesos FP4 E2M1 con escalas locales FP8 E4M3FN por bloque de 16 y escala global FP32 por tensor; 96,13% de parámetros cuantizados, 29 lineales protegidos en precisión completa o media |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural de forma directa) |
| Licencia | MIT |
| Formato de pesos | safetensors con `compressed-tensors` (NVFP4 empaquetado), librería PyTorch |

## Arquitectura y entrenamiento

El modelo base Theta-1B es un transformer encoder-decoder que aprende una representación latente compacta (128 dimensiones) del espacio de pesos de redes neuronales. El encoder proyecta ventanas de pesos de tamaño 2048 a ese latente y el decoder las reconstruye en redes funcionales. Incluye módulos de condicionamiento (AdaLN, proyecciones de señales LAPE y de descripción) y un muestreador gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`) que no se cuantizan para preservar la geometría exacta del espacio latente.

Esta versión concreta aplica cuantización AutoRound con el esquema NVFP4 de `compressed-tensors` sobre los 128 lineales core de los bloques transformer del encoder y decoder. Los 29 lineales no core (capas de entrada y salida, mezclas de embeddings posicionales, cabezas AdaLN, proyecciones de señales y muestreador) se mantienen sin cuantizar. La calibración se realizó sobre 7 modelos de pesos abiertos (32 ventanas de espacio de pesos) de la familia ViT y CLIP (vit-tiny, deit-tiny, vit-mae-base, vit-base, clip-vit-base-patch16, clip-vit-base-patch32 y un checkpoint de timm), con verificación explícita de ausencia de fuga contra un conjunto de evaluación reservado (eval-zoo de ResNet18 y ViT sobre CIFAR y GPT-2 LM1B, entre otros). No se dispone de información sobre el número de tokens de entrenamiento ni sobre fases de RLHF o DPO, ya que el modelo no se entrena con texto.

## Capacidades

- Codificación de los pesos de una red neuronal PyTorch en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a pesos funcionales de una red.
- Refinamiento latente en 10 pasos para mejorar la fidelidad de reconstrucción.
- Optimización de redes directamente en el espacio latente (latent optimization) con gradientes.
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta` sin modificar el código.
- Ejecución con autograd completo en GPUs Ampere, Ada Lovelace, Hopper y, con soporte nativo de tensor cores FP4, en Blackwell.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido habitual: no es un modelo de lenguaje.

## Casos de uso

- Compresión de checkpoints en pipelines de investigación: almacenar representaciones latentes de modelos en lugar de pesos completos, reduciendo el footprint de disco 6,47x frente a FP32 con pérdida de fidelidad mínima.
- Búsqueda y recuperación de modelos por similitud en espacio latente: codificar un zoo de checkpoints y comparar sus latentes de 128 dimensiones para tareas de model retrieval o deduplicación.
- Meta-aprendizaje y optimización de arquitecturas: optimizar los pesos de una red en el espacio latente con gradientes, útil para inicialización y ajuste rápido de modelos pequeños.
- Reconstrucción y análisis de redes: decodificar latentes para estudiar qué información del espacio de pesos se preserva y cuál se pierde, con métricas de coseno de reconstrucción.
- Investigación en cuantización de modelos fundacionales de pesos: servir como referencia NVFP4 para comparar fidelidad numérica frente a bf16, fp8, int8-w8a8 y w4a16-autoround del mismo modelo base.
- Despliegue en GPUs de consumo: ejecutar el pipeline completo de refinamiento en 10 pasos con un pico de VRAM de 4,98 GiB en una RTX 4090, lo que permite experimentar en hardware de escritorio.
- Evaluación de fidelidad de gradientes: usar el coseno de gradiente (0,99665 frente a FP32) como métrica para validar que el entrenamiento en espacio latente cuantizado no degrada la optimización.

## Benchmarks y rendimiento

Fidelidad numérica frente a FP32 oficial, medida en RTX 4090 con `window_size=2048`:

| Modo | Coseno encode | Coseno decode | Coseno refine 10 pasos | Coseno gradiente autograd | Error absoluto máximo decode |
|---|---:|---:|---:|---:|---:|
| nvfp4 | 0,99598 | 0,99954 | 0,99953 | 0,99665 | 0,3886 |

Latencia e VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/ventana) | Decode (ms/ventana) | Refine 10 pasos (ms/ventana) | Opt. latente (ms/ventana) | Aceleración vs bf16 (enc/ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 64,27 | 65,39 | 1547,6 | 152,81 | 0,23x / 0,27x | 8,39 |
| bf16 | 14,62 | 15,46 | 413,0 | 39,22 | 1,00x / 1,00x | 4,97 |
| bf16+compile | 15,16 | 14,99 | 357,1 | 34,34 | 0,96x / 1,16x | 4,22 |
| nvfp4 | 14,65 | 15,50 | 411,8 | 39,01 | 1,00x / 1,00x | 4,98 |

Latencia e VRAM en RTX 3090 Ti (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/ventana) | Decode (ms/ventana) | Refine 10 pasos (ms/ventana) | Opt. latente (ms/ventana) | Aceleración vs bf16 (enc/ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 114,68 | 118,06 | 3818,9 | 395,85 | 0,22x / 0,23x | 14,71 |
| bf16 | 25,32 | 27,13 | 872,2 | 94,43 | 1,00x / 1,00x | 8,53 |
| bf16+compile | 25,98 | 25,96 | 742,7 | 78,90 | 0,97x / 1,17x | 6,79 |
| nvfp4 | 25,40 | 27,16 | 873,7 | 94,49 | 1,00x / 1,00x | 8,55 |

No se han publicado resultados de benchmarks de tareas de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia y refinamiento: 4,98 GiB de pico en RTX 4090 y 8,55 GiB en RTX 3090 Ti con `batch_size=2` y `window_size=2048`.
- GPUs recomendadas: RTX 4090 y L40S (Ada Lovelace), A100 y RTX 3090 (Ampere), H100 y H200 (Hopper); Blackwell (RTX 5090, B200) aprovecha tensor cores FP4 nativos.
- Cabe en GPUs de consumo: sí, en RTX 4090 (4,98 GiB pico) y en RTX 3090 Ti (8,55 GiB pico); también en tarjetas con al menos 6-9 GiB de VRAM según la GPU.
- Opciones de despliegue: pipeline `wsl-theta` con PyTorch y los kernels fusionados de `theta-kernels` (repositorio `theta-quant`); no hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de generación de texto.
- Latencia y throughput: encode de 14,65 ms/ventana y refine de 10 pasos de 411,8 ms/ventana en RTX 4090; el rendimiento en nvfp4 iguala prácticamente a bf16 en Ampere y Ada, sin aceleración adicional en esas arquitecturas.

## Comparativa con modelos similares

Comparación con las otras releases del mismo modelo base, todas publicadas por el mismo autor:

| Modelo | Cuantización | Tamaño de pesos | Licencia | Fidelidad decode (coseno) | VRAM pico (RTX 4090) |
|---|---|---|---|---|---|
| theta-1B (base) | FP32 | 3,77 GB | MIT | 1,00000 (referencia) | 8,39 GiB |
| theta-1B-bf16 | BF16 | No disponible | MIT | No disponible | 4,97 GiB |
| theta-1B-fp8 | FP8 | No disponible | MIT | No disponible | No disponible |
| theta-1B-int8-w8a8 | INT8 W8A8 | No disponible | MIT | No disponible | No disponible |
| theta-1B-w4a16-autoround | W4A16 | No disponible | MIT | No disponible | No disponible |
| theta-1B-nvfp4 | NVFP4 | 0,58 GB | MIT | 0,99954 | 4,98 GiB |

No se dispone de información sobre modelos de espacio de pesos comparables de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni soporta tool calling; cualquier uso en esos términos es un error de categoría.
- La cuantización introduce un error absoluto máximo de decodificación de 0,3886 y un coseno de encode de 0,99598, inferior al de decode; tareas que dependan de una reconstrucción de pesos muy precisa pueden verse afectadas.
- El 3,87% de parámetros no cuantizados (capas de condicionamiento, AdaLN, sampler) debe mantenerse en precisión completa o media para preservar la geometría latente; alterar ese alcance rompe la compatibilidad.
- No se han publicado datos sobre sesgos, alucinación o comportamiento en idiomas, ya que el modelo no procesa lenguaje natural.
- La calibración se hizo solo sobre modelos ViT y CLIP pequeños; el comportamiento en arquitecturas muy distintas (LLMs grandes, SSM, modelos de difusión) no está validado en la información disponible.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `weightspacelabs/theta-1B` y de los checkpoints que se codifiquen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una release muy reciente y sin validación comunitaria.
- Depende de kernels específicos (`theta-kernels`) y de la librería `wsl-theta`; no hay ecosistema de despliegue estándar (vLLM, TGI, llama.cpp).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-1B-nvfp4
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release bf16: https://huggingface.co/dansolombrino/theta-1B-bf16
- Release fp8: https://huggingface.co/dansolombrino/theta-1B-fp8
- Release int8-w8a8: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Release w4a16-autoround: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
