# dansolombrino/theta-3B-int8-w8a8

## Resumen

Theta-3B-int8-w8a8 es una versión cuantizada a INT8 (W8A8) del modelo fundacional Theta-3B desarrollado por Weight Space Labs. Theta no es un modelo de lenguaje: es un modelo fundacional de redes neuronales, es decir, un autoencoder que proyecta los pesos de una red PyTorch en un espacio latente diferenciable de 128 dimensiones, los reconstruye de vuelta en redes funcionales y permite optimizar redes directamente en ese espacio latente. Esta release concreta, publicada por el usuario dansolombrino, aplica cuantización SmoothQuant con TorchAO sobre el checkpoint base en FP32.

El modelo mantiene la compatibilidad completa con el pipeline original de `wsl-theta` (`WeightSpacePipeline.from_pretrained(...)`), de modo que puede usarse como reemplazo directo sin modificar el código de inferencia. La cuantización afecta al 97,05% de los 3.267 millones de parámetros (112 capas lineales de los bloques Transformer del encoder y el decoder), dejando en precisión completa 27 capas críticas de condicionamiento, entrada/salida y muestreo latente.

La relevancia de esta release es práctica: reduce el peso en disco de 13,07 GB (FP32) a 3,37 GB, un factor de compresión de 3,88 veces, con un pico de VRAM de 14,95 GiB durante el refinamiento latente de 10 pasos. Esto permite ejecutar el modelo en GPUs consumer de gama alta y en aceleradores con soporte nativo de INT8 (Turing, Ampere, Ada Lovelace, Hopper y Blackwell), con kernels fusionados propios que reportan aceleraciones de hasta 1,97 veces en decodificación frente a BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder Transformer (14 capas encoder + 14 capas decoder, `d_model=3072`) sobre espacio latente de 128 dimensiones |
| Parámetros totales | 3.267.324.544 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de pesos, no de tokens) |
| Tipos de cuantización | INT8 W8A8 (pesos per-channel, activaciones dinámicas per-token); existen releases hermanas bf16, fp8, w4a16-autoround y nvfp4 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (serializado vía `TorchAoConfig` / `Int8DynamicActivationInt8WeightConfig`) |

## Arquitectura y entrenamiento

Theta-3B es un autoencoder de pesos con arquitectura Transformer simétrica: 14 capas de encoder y 14 de decoder con dimensión de modelo 3072, que comprime los pesos de una red neuronal arbitraria en un vector latente de 128 dimensiones y los decodifica de vuelta a pesos funcionales. El decoder incorpora modulación DiT con AdaLN, proyecciones de señal LAPE y de descripción, y un muestreador gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). Esta release aplica cuantización SmoothQuant con migración de activaciones libre de fugas, plegada a través de las LayerNorm del encoder, las AdaLN del decoder y la proyección `c_attn[V]→c_proj`, y serializada con TorchAO.

La calibración se realizó sobre 7 modelos de pesos abiertos y 32 ventanas de espacio de pesos, muestreadas exclusivamente de checkpoints no solapados con el conjunto de evaluación: ViT-tiny, DeiT-tiny, ViT-MAE-base, ViT-base, CLIP-ViT-base, CLIP-ViT-base-patch32 y timm ViT-tiny. Cada pipeline de calibración aplica una comprobación de no fuga contra la lista de exclusión de evaluación, de forma que ningún modelo del zoo de evaluación (ResNet-18, ViT-S, GPT-2 LM1B, etc.) entra en la calibración. Las 27 capas lineales no cuantizadas (entrada/salida, mezcla de embeddings posicionales, cabezas AdaLN, proyecciones de señal y muestreador) se preservan para mantener la geometría latente exacta y la sensibilidad al condicionamiento.

## Capacidades

- Codificación de pesos de modelos PyTorch en un espacio latente diferenciable de 128 dimensiones.
- Decodificación del latente a redes neuronales funcionales con pesos reconstruidos.
- Refinamiento latente de 10 pasos (Adam, `lr=0.05`) para recuperar precisión tras la reconstrucción.
- Optimización de redes en espacio latente en lugar de en espacio de pesos.
- Incrustación (embedding) de modelos: similitud coseno media de 0,98493 frente a la referencia FP32.
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` sin modificar el código del pipeline original.
- Aceleración mediante kernels fusionados `theta-kernels` con soporte INT8 nativo en Turing, Ampere, Ada Lovelace, Hopper y Blackwell.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Compresión y almacenamiento de checkpoints: usar el encoder para guardar modelos como vectores latentes de 128 dimensiones en lugar de pesos completos, reduciendo el espacio ocupado en repositorios y artefactos de CI.
- Reconstrucción de modelos en entornos con VRAM limitada: decodificar redes ViT o ResNet en GPUs de 11 GB (por ejemplo, RTX 2080 Ti) gracias al soporte INT8 nativo y a la reducción de huella.
- Aprendizaje en espacio de pesos: optimizar directamente el latente para tareas de ajuste sin gradientes sobre los pesos originales, útil en meta-aprendizaje y búsqueda de arquitecturas.
- Destilación y fusión de modelos: interpolar o combinar latentes de distintos checkpoints para generar variantes intermedias y evaluar su comportamiento.
- Investigación en representaciones de redes: estudiar la geometría del espacio latente (similitud coseno, distancias) para analizar relaciones entre arquitecturas y tareas.
- Prototipado rápido en investigación académica: desplegar el pipeline completo en una sola GPU consumer con kernels INT8, reduciendo el coste de experimentación frente a la versión FP32.
- Evaluación comparativa de cuantizaciones: servir como referencia INT8 frente a las releases hermanas bf16, fp8, w4a16 y nvfp4 para medir el compromiso precisión/velocidad.

## Benchmarks y rendimiento

Resultados de reconstrucción de 7 redes con refinamiento latente de 10 pasos, comparados contra la línea base FP32 medida en el mismo harness:

| Red | Métrica | Original | FP32 (paso 0 → 10) | INT8 + kernels (paso 0 → 10) | Δ refinado vs FP32 | R² de pesos (paso 10) | Cos. embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 ↑ | 85,5% | 83,0% → 84,1% | 82,9% → 84,2% | +0,0% | 0,9245 | 0,98155 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 ↑ | 74,0% | 61,0% → 66,3% | 61,3% → 65,7% | -0,6% | 0,8884 | 0,98940 |
| ViT-S, CIFAR-10 (no vista) | Top-1 ↑ | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales reportados en la model card:

| Métrica | Valor |
|---|---|
| Similitud coseno media del embedding 128-d vs FP32 | 0,98493 |
| Compresión en disco vs FP32 | 3,88× (3,37 GB frente a 13,07 GB) |
| Pico de VRAM (refinamiento de 10 pasos) | 14,95 GiB |
| Aceleración en decodificación (Turing, vs FP16) | hasta 1,85× |
| Aceleración en refinamiento (Turing, vs FP16) | hasta 1,69× |
| Aceleración en decodificación (Ampere, vs BF16) | hasta 1,97× |
| Aceleración en refinamiento (Ampere, vs BF16) | hasta 1,81× |
| Ada Lovelace, media Vision 7 redes alineadas | -0,07 pp vs BF16 |
| Ada Lovelace, optimización latente | 5,68× |
| Ada Lovelace, `bs=8` con CUDA graphs | 500,9 ms/ventana |

## Requisitos de hardware

- VRAM estimada para inferencia: pico de 14,95 GiB durante el refinamiento latente de 10 pasos; la decodificación simple requiere menos, aunque la cifra exacta no está disponible.
- GPU con INT8 nativo: Turing (RTX 2080 Ti, T4, SM75), Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe en GPU consumer: sí, en RTX 2080 Ti (11 GB) según la model card, y con holgura en RTX 3090, RTX 4090 y RTX 5090.
- Opciones de despliegue: `WeightSpacePipeline.from_pretrained(...)` con `theta_kernels.accelerate_theta`; los kernels fusionados están en el repositorio `theta-quant`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: en Ada Lovelace, 500,9 ms por ventana con `bs=8` y CUDA graphs; aceleraciones de hasta 1,97× en decodificación y 1,81× en refinamiento frente a BF16 en Ampere.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-3B-int8-w8a8 (esta release) | 3,27B | INT8 W8A8 | 3,37 GB | MIT | Hugging Face |
| theta-3B-bf16 | 3,27B | BF16 | no disponible | MIT | Hugging Face |
| theta-3B-fp8 | 3,27B | FP8 | no disponible | MIT | Hugging Face |
| theta-3B-w4a16-autoround | 3,27B | W4A16 | no disponible | MIT | Hugging Face |
| theta-3B-nvfp4 | 3,27B | NVFP4 | no disponible | MIT | Hugging Face |
| theta-3B (base, FP32) | 3,27B | FP32 | 13,07 GB | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos entre las distintas releases hermanas en la información proporcionada. La comparación con modelos de lenguaje de tamaño similar no aplica, ya que Theta opera sobre pesos de redes y no sobre tokens.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling ni razonamiento multi-turno.
- La cuantización introduce una pérdida medible: en ResNet-18/CIFAR-100 el Top-1 refinado cae 0,6 puntos porcentuales frente a FP32, y el R² de pesos en el paso 10 es 0,8884 en ese caso.
- El refinamiento latente de 10 pasos es necesario para recuperar precisión; usar el modelo sin refinamiento (paso 0) degrada notablemente los resultados (por ejemplo, 61,3% frente a 74,0% original en CIFAR-100).
- El pico de VRAM de 14,95 GiB puede exceder GPUs consumer de 12 GB durante el refinamiento, aunque la decodificación simple quepa en 11 GB.
- Las 27 capas protegidas no cuantizadas limitan el ahorro máximo alcanzable; no es una cuantización completa del modelo.
- La calibración se limita a 7 modelos ViT/CLIP; el comportamiento en arquitecturas muy distintas (por ejemplo, modelos de lenguaje de gran tamaño) no está validado en la información disponible.
- No se documentan sesgos, riesgos de alucinación ni restricciones de idioma porque el modelo no procesa lenguaje natural.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint base `weightspacelabs/theta-3B` y de los kernels `theta-kernels`.
- El repositorio tiene 97 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release bf16: https://huggingface.co/dansolombrino/theta-3B-bf16
- Release fp8: https://huggingface.co/dansolombrino/theta-3B-fp8
- Release w4a16-autoround: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Release nvfp4: https://huggingface.co/dansolombrino/theta-3B-nvfp4
