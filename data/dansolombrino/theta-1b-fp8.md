# dansolombrino/theta-1B-fp8

## Resumen

Theta-1B-fp8 es la versión cuantizada en FP8 (bloques 128×128, formato E4M3) del modelo fundacional `weightspacelabs/theta-1B`, publicado por el usuario dansolombrino. No es un modelo de lenguaje: es un autoencoder de espacio de pesos (weight-space learning) que codifica los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite refinar u optimizar esas redes directamente en el espacio latente. Resuelve el problema de almacenar, transmitir y manipular redes neuronales como objetos compactos en lugar de checkpoints completos.

El modelo base tiene 942.475.904 parámetros (`d_model=1536`, 16 capas de encoder y 16 de decoder). Esta release cuantiza el 96,13 % de esos parámetros (905.969.664) en FP8, manteniendo 29 capas lineales no centrales en precisión completa o media para preservar la geometría exacta del latente. El resultado es un checkpoint de 0,98 GB frente a los 3,77 GB en FP32 del original, una compresión de 3,85×, con una compatibilidad total con el pipeline `WeightSpacePipeline.from_pretrained(...)` sin modificaciones.

Su relevancia ahora es práctica: demuestra que la cuantización agresiva en FP8 puede aplicarse a un modelo generativo de pesos sin destruir la fidelidad de reconstrucción tras refinamiento latente, y ofrece kernels fusionados (`theta-kernels` v5) con soporte nativo de Tensor Cores FP8 en Ada Lovelace, Hopper y Blackwell. La licencia MIT y la disponibilidad de variantes bf16, int8-w8a8, w4a16 y nvfp4 lo convierten en una opción desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer de espacio de pesos (16 capas encoder + 16 decoder, `d_model=1536`), con modulación AdaLN, LAPE y sampler latente gaussiano |
| Parametros totales | 942.475.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3FN con bloques 128×128 (FineGrainedFP8Config) y activaciones FP8 dinámicas; 29 lineales protegidas en precisión completa/media |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,7 GB; pesos publicados de 0,98 GB) |

## Arquitectura y entrenamiento

Theta-1B es un autoencoder simétrico: un encoder de 16 capas transformer comprime los pesos de una red neuronal arbitraria en un vector latente de 128 dimensiones, y un decoder de 16 capas lo reconstruye en una red funcional. La arquitectura incorpora modulación AdaLN (adaptive layer normalization) para condicionar la generación, módulos de proyección de señales LAPE y de descripción, y un sampler latente gaussiano con cabezas `fc_mean` y `fc_std`. El modelo base se distribuye como fundación para weight-space learning, orientado a reconstrucción de pesos, embedding de modelos y optimización en espacio latente.

Esta release aplica cuantización FP8 de bloques 128×128 sin datos de calibración (data-free). El alcance cuantizado cubre 128 lineales centrales de los bloques transformer del encoder y decoder (96,13 % de los parámetros). Se protegen explícitamente 29 módulos: `input_layer`, `output_layer` y `position_embedding.mix` de encoder y decoder, todas las cabezas `adaln.linear` y `final_adaln.linear`, los módulos de proyección de señales (`signal_modules.*`) y el sampler (`fc_mean`, `fc_std`). La calibración aplica una comprobación `check_no_eval_leakage(...)` contra una lista de exclusión de redes de evaluación (zoos de ResNet-18 CIFAR-10/100, ViT CIFAR-10, GPT-2 LM1B, ViT-S ImageNet, ResNet-18/50 de torchvision y un CNN pequeño), garantizando cero filtración de datos de evaluación. Los kernels fusionados se publican en el repositorio `theta-quant`.

## Capacidades

- Codificación de pesos de redes PyTorch en un latente diferenciable de 128 dimensiones.
- Decodificación del latente a redes neuronales funcionales.
- Refinamiento latente en 10 pasos (Adam, `lr=0.05`) con recalibración de BatchNorm no etiquetada.
- Optimización de redes directamente en espacio latente (latent optimization).
- Embedding de modelos para comparación y búsqueda por similitud (coseno sobre latente de 128 dimensiones).
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` sin modificar el código de `wsl-theta`.
- Soporte nativo de Tensor Cores FP8 en GPUs Ada Lovelace, Hopper y Blackwell mediante `theta-kernels` v5; fallback de dequantización a BF16 en Ampere y FP16 en Turing.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Almacenamiento y distribución de checkpoints: codificar redes en el latente de 128 dimensiones y almacenar solo el vector, reduciendo el espacio en disco 3,85× respecto a FP32 y facilitando la transmisión de modelos entre entornos.
- Búsqueda y deduplicación de modelos: usar el embedding latente de 128 dimensiones para medir similitud coseno entre redes y detectar checkpoints duplicados o casi idénticos en un registro interno.
- Reconstrucción de redes tras cuantización: decodificar el latente y aplicar los 10 pasos de refinamiento para recuperar precisión Top-1 cercana al baseline FP32 (delta medio de -0,06 % en la media de visión de 6 redes).
- Optimización en espacio latente: entrenar directamente sobre el vector de 128 dimensiones en lugar de sobre millones de pesos, con aceleración de hasta 5,70× frente a BF16 en GPUs Ada Lovelace según la model card.
- Fine-tuning eficiente de clasificadores: partir de una red codificada, refinar en latente y decodificar para obtener una variante ajustada sin entrenar todos los parámetros.
- Investigación en weight-space learning: servir como banco de pruebas para estudiar cómo la cuantización FP8 afecta a la geometría del espacio latente y a la fidelidad de reconstrucción.
- Despliegue en GPUs de consumo: ejecutar el pipeline en RTX 4090 (soporte nativo FP8) o en RTX 3090 con fallback BF16, con un pico de VRAM de 11,03 GiB en el refinamiento de 10 pasos.

## Benchmarks y rendimiento

Resultados de reconstrucción de 7 redes con 10 pasos de refinamiento latente, comparando el baseline FP32 con la versión cuantizada en el mismo harness:

| Red | Métrica | Original | FP32 (paso 0 → 10) | Cuantizado (paso 0 → 10) | Δ refinado vs FP32 | R² de pesos (paso 10) | Cos. embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 ↑ | 85,5 % | 82,3 % → 82,7 % | 79,4 % → 83,2 % | +0,5 % | 0,8527 | 0,85377 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 ↑ | 74,0 % | 57,5 % → 65,2 % | 58,0 % → 65,0 % | -0,2 % | 0,8697 | 0,78802 |
| ViT-S, CIFAR-10 (no vista) | Top-1 ↑ | 85,1 % | 63,9 % → 74,9 % | 60,6 % → 74,3 % | -0,6 % | 0,8647 | 0,54246 |
| ResNet-18, ImageNet | Top-1 ↑ | 69,8 % | 45,9 % → 54,2 % | 39,4 % → 54,7 % | +0,6 % | 0,9059 | 0,80591 |
| ResNet-50, ImageNet | Top-1 ↑ | 76,1 % | 36,0 % → 52,5 % | 29,1 % → 51,8 % | -0,6 % | 0,8701 | 0,83257 |
| ViT-S, ImageNet | Top-1 ↑ | 79,9 % | 0,1 % → 0,2 % | 0,1 % → 0,2 % | -0,0 % | 0,8939 | 0,90879 |
| GPT-2 (6L×128), LM1B (no vista) | NLL ↓ | 4,68 | 7,89 → 6,47 | 8,05 → 6,80 | +0,33 | 0,9239 | 0,93014 |
| Media de visión (6 redes) | Top-1 ↑ | 78,4 % | 47,63 % → 54,94 % | 44,43 % → 54,88 % | -0,06 % | — | 0,80881 |

Rendimiento de kernels en Ada Lovelace (RTX 4090 / L40S, SM89) con `theta-kernels` v5: 532 TOPS cuBLASLt, hasta 3,22× de aceleración en refinamiento de 7 redes y 5,70× en optimización latente frente a BF16; grafos CUDA no checkpointed con `bs=8` a 496,5 ms por ventana. La model card está truncada en la sección "2. Late", por lo que no se dispone del resto de resultados.

## Requisitos de hardware

- VRAM estimada: 11,03 GiB de pico en el refinamiento de 10 pasos (dato de la model card).
- GPUs con soporte nativo FP8 (Tensor Cores): Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Ampere (RTX 3090, A100, SM80/86): fallback de dequantización a BF16, drop-in.
- Turing (RTX 2080 Ti, T4, SM75): fallback de dequantización a FP16.
- Cabe en GPUs de consumo: RTX 4090 con soporte nativo FP8; RTX 3090 mediante fallback BF16.
- Opciones de despliegue: el pipeline `wsl-theta` con `WeightSpacePipeline.from_pretrained(...)` y los kernels `theta-kernels` v5 del repositorio `theta-quant`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en Ada Lovelace, grafos CUDA no checkpointed con `bs=8` a 496,5 ms por ventana; aceleraciones relativas de 3,22× y 5,70× frente a BF16 según la model card. No se dispone de cifras absolutas para otras arquitecturas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| theta-1B-fp8 | 942.475.904 | No aplica | FP8 E4M3 bloques 128×128 | MIT | safetensors | Hugging Face (50 descargas) |
| theta-1B-bf16 | 942.475.904 (mismo base) | No aplica | BF16 | MIT | safetensors | Hugging Face |
| theta-1B-int8-w8a8 | 942.475.904 (mismo base) | No aplica | INT8 W8A8 | MIT | safetensors | Hugging Face |
| theta-1B-w4a16-autoround | 942.475.904 (mismo base) | No aplica | W4A16 AutoRound | MIT | safetensors | Hugging Face |
| theta-1B-nvfp4 | 942.475.904 (mismo base) | No aplica | NVFP4 | MIT | safetensors | Hugging Face |

No se dispone de información sobre modelos de terceros comparables en la categoría de weight-space learning en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling; su pipeline es `other`.
- La model card está truncada en la sección de benchmarks "2. Late", por lo que faltan resultados que podrían matizar el rendimiento declarado.
- La cuantización FP8 degrada el punto de partida de reconstrucción (paso 0) de forma notable: la media de visión cae de 47,63 % (FP32) a 44,43 % (FP8) antes del refinamiento; el refinamiento de 10 pasos es necesario para recuperar la paridad.
- El coseno de embedding latente frente a FP32 varía mucho por red: 0,54246 en ViT-S CIFAR-10 frente a 0,93014 en GPT-2 LM1B, lo que indica que la geometría latente no se preserva por igual en todas las arquitecturas.
- ViT-S ImageNet muestra un colapso de precisión tanto en FP32 como en FP8 (0,1 % → 0,2 % Top-1), lo que sugiere una limitación del propio modelo base en esa configuración, no solo de la cuantización.
- El rendimiento nativo FP8 requiere GPUs Ada Lovelace, Hopper o Blackwell; en Ampere y Turing se ejecuta con dequantización, perdiendo la ventaja de velocidad.
- Las 29 capas protegidas limitan el ahorro máximo alcanzable: el 3,87 % de los parámetros restantes no se comprime.
- Riesgo de alucinación y sesgos: no aplica en el sentido de un LLM, pero la reconstrucción de pesos puede producir redes con comportamiento distinto al original, especialmente en arquitecturas no representadas en el entrenamiento del modelo base.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `weightspacelabs/theta-1B` y de los pesos que se codifiquen con él.
- El repo tiene 50 descargas y 0 likes en el momento de la consulta; es una release reciente (creada el 2026-12-10) sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-1B-fp8
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Variante bf16: https://huggingface.co/dansolombrino/theta-1B-bf16
- Variante int8-w8a8: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Variante w4a16-autoround: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
- Variante nvfp4: https://huggingface.co/dansolombrino/theta-1B-nvfp4
