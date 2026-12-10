# dansolombrino/theta-200M-int8-w8a8

## Resumen

Theta-200M-int8-w8a8 es una versión cuantizada a INT8 (esquema W8A8) del modelo fundacional `weightspacelabs/theta-200M`, publicado por el usuario dansolombrino. No es un modelo de lenguaje: es un autoencoder que proyecta los pesos de otras redes neuronales (por ejemplo, ViT o ResNet) en un espacio latente diferenciable de 128 dimensiones, los reconstruye en redes funcionales y permite refinarlos u optimizarlos directamente en ese espacio latente. El checkpoint base tiene 216 millones de parámetros, con `d_model=1024` y 8 capas de encoder y 8 de decoder.

La relevancia de esta release concreta es la compresión: pasa de 0,86 GB en FP32 a 0,23 GB, un factor de 3,73×, manteniendo una fidelidad numérica muy alta (coseno de decodificación de 0,99989 frente al original). Para ello cuantiza el 93,12% de los parámetros (las 64 capas lineales de los bloques Transformer del encoder y decoder) y deja en precisión completa los módulos de condicionamiento, E/S, AdaLN y el sampler gaussiano, que son sensibles a la geometría del espacio latente.

El interés práctico está en que es compatible directamente con `WeightSpacePipeline.from_pretrained(...)` sin modificar el código de `wsl-theta`, y en que incluye kernels fusionados propios (`theta-kernels`) que recuperan el rendimiento en GPU. La licencia es MIT, igual que el modelo base. La fecha de creación del repositorio es 2026-12-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder Transformer (8 capas encoder + 8 decoder, `d_model=1024`) para reconstrucción de pesos en espacio latente; cuantización W8A8 con SmoothQuant y TorchAO |
| Parametros totales | 216.198.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; opera sobre ventanas de pesos de `window_size=2048`) |
| Tipos de cuantizacion | INT8 W8A8 (pesos per-channel, activaciones dinámicas per-token); también existen releases bf16, fp8, w4a16-autoround y nvfp4 del mismo modelo |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (serializado con `TorchAoConfig` / `Int8DynamicActivationInt8WeightConfig`), librería PyTorch |

## Arquitectura y entrenamiento

El modelo es un autoencoder simétrico sobre pesos de redes neuronales: un encoder de 8 capas Transformer comprime ventanas de pesos (`window_size=2048`) en un latente de 128 dimensiones, y un decoder de 8 capas DiT con modulación AdaLN reconstruye los pesos originales. Incluye módulos de proyección de señales (LAPE y descripción) y un sampler gaussiano (`fc_mean`, `fc_std`) que define el espacio latente. Sobre esta arquitectura se pueden ejecutar pasos de refinamiento latente (10 pasos en los benchmarks) y optimización de redes directamente en el espacio latente.

La cuantización aplica SmoothQuant con migración de activaciones "leak-free" plegada a través de las LayerNorm del encoder, el AdaLN del decoder y la ruta `c_attn[V]→c_proj`. Las 64 capas lineales centrales se cuantizan a INT8; los 21 módulos restantes (capas de entrada/salida, `position_embedding.mix`, cabezas AdaLN, proyecciones de señal y sampler) se mantienen sin cuantizar. La calibración se hizo sobre 7 modelos de pesos abiertos (ViT-tiny, DeiT-tiny, ViT-MAE, ViT-base, CLIP ViT-B/16 y B/32, timm ViT-tiny) con 32 ventanas de pesos, y se aplicó una comprobación `check_no_eval_leakage(...)` contra un conjunto de exclusión de evaluación (zoos de ResNet18, ViT, GPT-2 y torchvision) para garantizar cero filtración.

## Capacidades

- Codificación de pesos de redes neuronales en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a redes funcionales con alta fidelidad (coseno de 0,99989).
- Refinamiento latente de 10 pasos para mejorar la reconstrucción.
- Optimización de redes en espacio latente mediante gradientes (coseno de gradiente de 0,99976 con kernels INT8 en backward).
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta` sin cambios de código.
- Inferencia acelerada con kernels fusionados propios (`theta-kernels`, basados en `torch._int_mm`) en Ampere, Ada Lovelace, Hopper y Blackwell.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: su dominio es exclusivamente el espacio de pesos.

## Casos de uso

- Compresión de checkpoints para despliegue: sustituir el checkpoint FP32 (0,86 GB) por esta versión INT8 (0,23 GB) en pipelines que codifican y decodifican pesos, reduciendo el espacio en disco 3,73× sin pérdida apreciable de fidelidad.
- Búsqueda y edición de modelos en espacio latente: codificar un modelo, aplicar interpolación o edición sobre el latente de 128 dimensiones y decodificar una red funcional nueva, usando el refinamiento de 10 pasos para recuperar calidad.
- Meta-aprendizaje y optimización de pesos: optimizar directamente los latentes con gradientes (0,99976 de coseno frente a FP32) en lugar de los millones de parámetros originales, lo que reduce el coste de cómputo de la optimización.
- Investigación en "weight space learning": experimentar con representaciones de pesos de forma reproducible, ya que el modelo es compatible con el pipeline oficial y la calibración está documentada y libre de fugas.
- Empaquetado de zoos de modelos: almacenar un conjunto de redes (ViT, ResNet) como latentes comprimidos y reconstruirlas bajo demanda, útil para servir catálogos de modelos con poco almacenamiento.
- Inferencia en GPU de gama consumer: el refinamiento de 10 pasos cabe en 1,28 GiB de VRAM pico, por lo que se puede ejecutar en una RTX 4090 o RTX 3090 Ti con kernels INT8 a velocidad comparable a BF16 (1,18× en encode, 0,95× en refinamiento en RTX 4090).
- Evaluación de técnicas de cuantización: sirve como referencia práctica de SmoothQuant + TorchAO aplicado a un modelo no lingüístico, con métricas de fidelidad numérica y latencia publicadas.

## Benchmarks y rendimiento

Fidelidad numérica frente a FP32 oficial (RTX 4090, `window_size=2048`):

| Modo | Coseno encode | Coseno decode | Coseno refine 10 pasos | Coseno gradiente | Error máx. abs. decode |
|---|---:|---:|---:|---:|---:|
| `int8-w8a8` | 0,99986 | 0,99989 | 0,99953 | 0,75836 | 0,1630 |
| `int8-w8a8+kernels` | 0,99987 | 0,99989 | 0,99988 | 0,99980 | 0,1747 |
| `int8-w8a8+kernels(int8-bwd)` | 0,99987 | 0,99989 | 0,99988 | 0,99976 | 0,1747 |

Latencia y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) | Decode (ms/win) | Refine 10 pasos (ms/win) | Opt. latente (ms/win) | Speedup enc/ref vs BF16 | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 16,29 | 16,54 | 424,5 | 42,33 | 0,23× / 0,24× | 2,58 |
| `bf16` | 3,73 | 4,02 | 103,0 | 14,98 | 1,00× / 1,00× | 1,57 |
| `bf16+compile` | 3,89 | 3,91 | 85,8 | 8,79 | 0,96× / 1,20× | 1,32 |
| `int8-w8a8` | 24,87 | 25,56 | 285,2 | 52,52 | 0,15× / 0,36× | 0,50 |
| `int8-w8a8+kernels` | 3,15 | 3,68 | 108,5 | 17,36 | 1,18× / 0,95× | 1,15 |
| `int8-w8a8+kernels(int8-bwd)` | 3,14 | 3,71 | 102,5 | 19,73 | 1,19× / 1,00× | 1,28 |

Los datos de RTX 3090 Ti están truncados en la información disponible; no se publican resultados completos para esa GPU.

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 1,28 GiB con `int8-w8a8+kernels(int8-bwd)`; 1,15 GiB con `int8-w8a8+kernels`; 0,50 GiB con `int8-w8a8` sin kernels.
- GPU compatibles con Tensor Cores INT8: Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe sobradamente en GPU consumer; el modelo base ocupa 0,23 GB en disco y el pico de VRAM es inferior a 2 GiB en todas las configuraciones medidas.
- Despliegue mediante PyTorch con `theta-kernels` (repositorio `dansolombrino/theta-quant`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Rendimiento en RTX 4090: encode 3,14 ms/ventana y refinamiento 102,5 ms/ventana con kernels INT8, comparable a BF16 (3,73 y 103,0 ms respectivamente). Sin kernels, el modo INT8 es notablemente más lento (24,87 y 285,2 ms).
- Aceleración frente a BF16 con kernels: hasta 1,95× en Ada Lovelace y 1,46× en Ampere según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño en disco | Licencia | Fidelidad decode (coseno) |
|---|---|---:|---:|---|---:|
| `theta-200M-int8-w8a8` (este) | 216 M | INT8 W8A8 | 0,23 GB | MIT | 0,99989 |
| `theta-200M-bf16` | 216 M | BF16 | No disponible | MIT | No disponible |
| `theta-200M-fp8` | 216 M | FP8 | No disponible | MIT | No disponible |
| `theta-200M-w4a16-autoround` | 216 M | W4A16 | No disponible | MIT | No disponible |
| `theta-200M-nvfp4` | 216 M | NVFP4 | No disponible | MIT | No disponible |
| `weightspacelabs/theta-200M` (base) | 216 M | FP32 | 0,86 GB | MIT | 1,000 (referencia) |

No se dispone de datos de benchmarks de los releases hermanos (bf16, fp8, w4a16, nvfp4) en la información proporcionada, por lo que la comparación numérica se limita al checkpoint base FP32.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, no razona, no responde preguntas y no procesa imágenes; usarlo fuera de su dominio de pesos no tiene sentido.
- El error máximo absoluto de decodificación es de 0,1630-0,1747, por lo que la reconstrucción no es bit-exacta frente a FP32; para aplicaciones que exijan pesos idénticos hay que usar el checkpoint original.
- El coseno de gradiente sin kernels cae a 0,75836, lo que degrada la optimización en espacio latente; para entrenamiento o ajuste fino conviene usar los kernels (`+kernels` o `int8-bwd`) o BF16.
- Sin `theta-kernels`, el modo INT8 es más lento que BF16 (0,15× en encode y 0,36× en refinamiento en RTX 4090); el rendimiento depende críticamente de los kernels fusionados.
- La calibración se hizo sobre modelos ViT y CLIP; el comportamiento sobre arquitecturas muy distintas (por ejemplo, LLM o SSM) no está documentado y podría degradarse.
- No se publican datos de sesgo, alucinación ni idioma porque el modelo no opera sobre esos dominios; cualquier evaluación de ese tipo es inaplicable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación (2026-12-10) es posterior a la actualidad conocida; conviene verificar la procedencia y la integridad de los pesos antes de usarlo en producción.
- Aunque la licencia es MIT y permite uso comercial, el modelo base y los kernels (`theta-quant`) deben revisarse por separado para confirmar sus condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Release BF16: https://huggingface.co/dansolombrino/theta-200M-bf16
- Release FP8: https://huggingface.co/dansolombrino/theta-200M-fp8
- Release W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
- Release NVFP4: https://huggingface.co/dansolombrino/theta-200M-nvfp4
- Código y kernels: https://github.com/dansolombrino/theta-quant
