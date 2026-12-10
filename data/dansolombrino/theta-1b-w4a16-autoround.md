# dansolombrino/theta-1B-w4a16-autoround

## Resumen

Theta-1B-w4a16-autoround es una versión cuantizada a INT4 (esquema W4A16, AutoRound con grupos simétricos de 128) del modelo fundacional `weightspacelabs/theta-1B`, publicada por el usuario dansolombrino. No se trata de un modelo de lenguaje: Theta es un modelo de espacio de pesos (weight-space learning) que codifica los pesos de una red neuronal PyTorch en un espacio latente diferenciable de 128 dimensiones y los decodifica de vuelta a redes funcionales. La cuantización reduce el checkpoint de 3,77 GB en FP32 a 0,54 GB, un factor de compresión de 6,98x.

El modelo conserva 942.475.904 parámetros totales (d_model=1536, 16 capas de encoder y 16 de decoder), de los cuales el 96,13% (905.969.664) están cuantizados; los 29 módulos lineales restantes (capas de entrada/salida, AdaLN, proyecciones de señal y sampler gaussiano) se mantienen en precisión completa para preservar la geometría latente. Es relevante porque permite ejecutar refinamiento latente y optimización de redes en GPU de consumo con fidelidad numérica prácticamente idéntica al modelo BF16.

La publicación incluye kernels fusionados propios (`theta-kernels`) y es compatible directamente con `WeightSpacePipeline.from_pretrained(...)` del paquete `wsl-theta` sin modificaciones. La licencia es MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer de espacio de pesos (16 capas encoder + 16 capas decoder, d_model=1536) |
| Parametros totales | 942.475.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de 2048, no sobre tokens de texto) |
| Tipos de cuantizacion | INT4 W4A16, AutoRound, grupos simetricos de 128, pesos INT32 empaquetados + escalas BF16 (`compressed-tensors`) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch, `compressed-tensors` pack-quantized |

## Arquitectura y entrenamiento

Theta-1B es un autoencoder sobre el espacio de pesos de redes neuronales: recibe los pesos de un modelo PyTorch, los proyecta a un latente diferenciable de 128 dimensiones y los reconstruye como una red funcional. La arquitectura combina bloques transformer de encoder y decoder con modulación AdaLN, proyecciones de señal LAPE/descripción y un sampler latente gaussiano. Esta release no reentrena el modelo base, sino que aplica cuantización post-entrenamiento con AutoRound (SignSGD) sobre 128 módulos lineales del núcleo encoder/decoder.

La calibración se realizó sobre 7 modelos de pesos abiertos (32 ventanas de espacio de pesos) de la familia ViT/CLIP/DeiT (por ejemplo `google/vit-base-patch16-224`, `openai/clip-vit-base-patch16`, `facebook/deit-tiny-patch16-224`), con verificación explícita de no filtración (`check_no_eval_leakage`) contra el conjunto de evaluación reservado (zoos de ResNet18/50, ViT y GPT-2). Los 29 módulos no cuantizados incluyen capas de entrada/salida, modulación AdaLN, proyecciones de señal y el sampler, protegidos para mantener la sensibilidad de condicionamiento y la geometría latente exacta.

## Capacidades

- Codificación de pesos de modelos PyTorch a un latente diferenciable de 128 dimensiones.
- Decodificación de latentes a redes neuronales funcionales.
- Refinamiento latente de 10 pasos para mejorar la reconstrucción.
- Optimización de redes directamente en espacio latente (latent optimization).
- Compatibilidad directa con el pipeline `wsl-theta` sin cambios de código.
- Ejecución con autograd completo sobre los pesos decodificados.
- Soporte de GPUs Ampere, Ada Lovelace, Hopper y Blackwell con desempeño tipo BF16.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales convencionales.

## Casos de uso

- Investigación en weight-space learning: permite experimentar con codificación y reconstrucción de pesos en una sola GPU de consumo, gracias a los 4,98 GiB de VRAM pico frente a los 8,39 GiB del modelo FP32.
- Optimización de redes en espacio latente: se puede entrenar en el latente de 128 dimensiones en lugar de en el espacio de pesos completo, reduciendo el coste computacional de la búsqueda de hiperparámetros de arquitectura.
- Edición y fusión de modelos: codificar dos checkpoints, interpolar o combinar sus latentes y decodificar una red nueva, con fidelidad de decodificación de coseno 0,99842.
- Distribución de checkpoints comprimidos: almacenar y servir modelos en 0,54 GB en lugar de 3,77 GB, útil en pipelines con restricciones de ancho de banda.
- Prototipado de meta-aprendizaje: usar el refinamiento de 10 pasos (411 ms por ventana en RTX 4090) para ajustar redes generadas sin reentrenar desde cero.
- Evaluación comparativa de cuantizaciones: sirve como referencia INT4 frente a las variantes bf16, fp8, int8-w8a8 y nvfp4 del mismo modelo base.
- Docencia y reproducción de experimentos: el bajo requisito de VRAM permite ejecutar el pipeline completo en estaciones de trabajo con RTX 3090 o 4090.

## Benchmarks y rendimiento

Fidelidad numérica frente a la referencia FP32 oficial (RTX 4090, ventanas de 2048):

| Modo | Coseno encode | Coseno decode | Coseno refine 10 pasos | Coseno gradiente autograd | Error absoluto maximo decode |
|---|---:|---:|---:|---:|---:|
| w4a16-autoround | 0,99495 | 0,99842 | 0,99858 | 0,96528 | 0,6787 |

Latencia y VRAM en RTX 4090 (batch_size=2, window_size=2048):

| Modo | Encode (ms/win) | Decode (ms/win) | Refine 10 pasos (ms/win) | Opt. latente (ms/win) | Aceleracion vs BF16 (enc/ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 64,27 | 65,39 | 1547,6 | 152,81 | 0,23x / 0,27x | 8,39 |
| bf16 | 14,62 | 15,46 | 413,0 | 39,22 | 1,00x / 1,00x | 4,97 |
| bf16+compile | 15,16 | 14,99 | 357,1 | 34,34 | 0,96x / 1,16x | 4,22 |
| w4a16-autoround | 14,56 | 15,41 | 411,4 | 39,05 | 1,00x / 1,00x | 4,98 |

Latencia y VRAM en RTX 3090 Ti (batch_size=2, window_size=2048):

| Modo | Encode (ms/win) | Decode (ms/win) | Refine 10 pasos (ms/win) | Opt. latente (ms/win) | Aceleracion vs BF16 (enc/ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 114,68 | 118,06 | 3818,9 | 395,85 | 0,22x / 0,23x | 14,71 |
| bf16 | 25,32 | 27,13 | 872,2 | 94,43 | 1,00x / 1,00x | 8,53 |
| bf16+compile | 25,98 | 25,96 | 742,7 | 78,90 | 0,97x / 1,17x | 6,79 |
| w4a16-autoround | 25,44 | 27,18 | 873,5 | 94,72 | 1,00x / 1,00x | 8,54 |

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 4,98 GiB en RTX 4090 y 8,54 GiB en RTX 3090 Ti (batch_size=2, window_size=2048).
- GPUs soportadas de forma nativa: Ampere (RTX 3090, A100), Ada Lovelace (RTX 4090, L40S), Hopper (H100, H200) y Blackwell (RTX 5090, B200).
- Cabe en GPUs de consumo: sí, en RTX 3090, 4090 y 5090 con margen suficiente.
- Despliegue: pipeline `wsl-theta` con kernels fusionados de `theta-kernels`; no está pensado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Throughput: encode de 14,56 ms/ventana y refine de 10 pasos de 411,4 ms/ventana en RTX 4090, prácticamente idéntico a BF16 pese a la compresión 6,98x.
- El modo `bf16+compile` ofrece menor VRAM (4,22 GiB) y mayor velocidad de refinamiento (357,1 ms/ventana) que esta variante cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | VRAM pico (RTX 4090) | Fidelidad decode | Licencia |
|---|---|---:|---:|---:|---|
| theta-1B-w4a16-autoround | 942,5 M (96,13% INT4) | 0,54 GB | 4,98 GiB | 0,99842 | MIT |
| theta-1B-bf16 | 942,5 M | No disponible | 4,97 GiB | No disponible | MIT |
| theta-1B-fp8 | 942,5 M | No disponible | No disponible | No disponible | MIT |
| theta-1B-int8-w8a8 | 942,5 M | No disponible | No disponible | No disponible | MIT |
| theta-1B-nvfp4 | 942,5 M | No disponible | No disponible | No disponible | MIT |

Las variantes hermanas comparten arquitectura y licencia; los datos de tamano, VRAM y fidelidad de las versiones bf16, fp8, int8-w8a8 y nvfp4 no están publicados en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni agentes.
- La cuantización introduce un error absoluto máximo de 0,6787 en la decodificación y reduce el coseno del gradiente de autograd a 0,96528, lo que puede afectar a optimizaciones de precisión alta.
- Los 29 módulos no cuantizados deben permanecer en precisión completa; alterarlos rompe la compatibilidad con el pipeline original.
- La calibración se limita a 7 modelos de la familia ViT/CLIP/DeiT; el comportamiento sobre arquitecturas muy distintas (LLMs, CNN profundas) no está validado.
- No se han publicado datos de sesgo, alucinación ni rendimiento multilingüe porque el modelo no opera sobre texto.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `weightspacelabs/theta-1B`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Requiere kernels propios (`theta-kernels`) para el rendimiento declarado; sin ellos el desempeño puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Codigo y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Variante bf16: https://huggingface.co/dansolombrino/theta-1B-bf16
- Variante fp8: https://huggingface.co/dansolombrino/theta-1B-fp8
- Variante int8-w8a8: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Variante nvfp4: https://huggingface.co/dansolombrino/theta-1B-nvfp4
