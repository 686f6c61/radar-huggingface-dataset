# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-6bit

## Resumen

Loop4-HC v3.0 — Qwen4-35B-A3B (MLX 6bit Bundle) es un paquete listo para ejecutar en Apple Silicon que combina los pesos cuantizados a 6 bits del modelo Qwen4-35B-A3B (publicados por mlx-community) con un sidecar de 34,82 MB en BF16/FP32 denominado Loop4-HC v3.0, que implementa un mecanismo de recurrencia de profundidad (Depth-AttnRes) sobre el transformer original. El autor del sidecar y del runner es 0xBakeer; el modelo base subyacente es Qwen4-35B-A3B, de Qwen.

El paquete resuelve el problema de probar técnicas de "looped transformer" o recurrencia de profundidad sobre un MoE multimodal grande sin necesidad de reentrenar ni fusionar pesos: los shards base se preservan bit a bit y el sidecar se ejecuta en FP32 sobre Metal, casteándose de vuelta al dtype del residual stream. Incluye un runner propio (`loop4hc-mlx`) que soporta pasadas uniformes (T=1, T=2, T=3) y un modo prompt-split con fork de caché copy-on-write.

Es relevante ahora porque demuestra que se puede añadir cómputo recurrente en inferencia sobre un modelo de 55.964.571.376 parámetros totales (MoE, ~3B activos según el nombre) en hardware de consumo Apple, manteniendo compatibilidad drop-in con `mlx-lm` estándar y paridad exacta (diferencia de logits 0.000000) cuando las compuertas están a cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con sidecar de recurrencia de profundidad (looped-transformer, Depth-AttnRes) |
| Parametros totales | 55.964.571.376 |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine uniforme (group_size=64); routers MoE (`mlp.gate`) y torre de visión sin cuantizar; sidecar en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), sidecar safetensors BF16 y FP32 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) de tipo `Qwen4MoeForConditionalGeneration`, con 55.964.571.376 parámetros totales y aproximadamente 3B activos por token según la convención A3B. Sobre él se aplica el sidecar Loop4-HC v3.0, que introduce 76 tensores puente de tipo `WorkspaceEntry` y `CrossPassMixer` en las capas L15, L19, L23 y L27, más un componente `LoopCD-Hidden`. Estos tensores ejecutan internamente en FP32 sobre Metal y se castean al dtype del residual stream, permitiendo recurrencia de profundidad con T pasadas (T=1 equivale a paridad exacta con el modelo stock).

El sidecar no se fusiona ni se cuantiza: se mantiene como módulo separado cargado por el runner. El entrenamiento del sidecar no está descrito en la información disponible (no se especifican tokens, composición del dataset ni si hubo RLHF/DPO). La innovación técnica principal es la recurrencia de profundidad con cachés aisladas por pasada: QSA KV+indexer y Gated DeltaNet con `40 + (T - 1) * 16` capas virtuales (72 slots de caché a T=3), soportando modo uniforme y prompt-split (prefill T=1 con fork copy-on-write y decodificación T=3). Se reporta una diferencia máxima de 1,19e-06 en FP32 frente a la referencia PyTorch en los 76 tensores puente reales.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de recurrencia configurable (T=1, T=2, T=3) que incrementa el cómputo efectivo por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión sin cuantizar del modelo base.
- Razonamiento matemático y resolución de ecuaciones (los ejemplos de la model card incluyen aritmética y álgebra).
- Modo de "pensamiento" recurrente: el sidecar permite menos tokens de pensamiento con mayor precisión según las gráficas de eficiencia referenciadas.
- Compatibilidad drop-in con `mlx_lm.generate` y con herramientas MLX estándar.
- Soporte de prompt-split para separar prefill y decodificación con estados de caché aislados.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Razonamiento matemático asistido en local: el runner permite resolver ecuaciones y aritmética con T=3 para aumentar la profundidad efectiva sin salir de un Mac con Apple Silicon.
- Experimentación con looped transformers: investigadores pueden comparar T=1, T=2 y T=3 sobre el mismo checkpoint sin reentrenar, gracias a la paridad exacta a T=1.
- Inferencia multimodal en estación de trabajo Apple: la torre de visión sin cuantizar permite tareas image-text-to-text en hardware de consumo.
- Evaluación de eficiencia de pensamiento: las gráficas de compresión de tokens permiten medir el trade-off entre presupuesto de pensamiento y precisión en tareas de razonamiento.
- Prototipado de agentes multi-paso: el modo prompt-split con fork de caché facilita separar contexto de prompt y generación en flujos multi-turno.
- Docencia y reproducción de resultados: el paquete incluye checksums SHA-256 y runner standalone, lo que permite reproducir benchmarks de forma verificable.
- Desarrollo de runners MLX personalizados: el código `loop4hc-mlx` sirve como referencia para integrar sidecars en `mlx-lm`.

## Benchmarks y rendimiento

La model card referencia varias gráficas de benchmarks (multi-benchmark T1/T2/T3, comparativa de 8 suites frente a Qwen4-35B-A3B FP8 en vLLM, eficiencia de pensamiento y frontera de presupuesto de pensamiento), pero no se incluyen los valores numéricos en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 46,1 GB; los pesos base son 42,89 GiB en 6 bits, más el sidecar (34,82 MB BF16 o 69,64 MB FP32). Se recomienda al menos 64 GB de memoria unificada para margen de caché KV y contexto.
- Hardware objetivo: Apple Silicon (Metal). Verificado en Apple Silicon según la model card; no se especifica el chip concreto.
- GPU NVIDIA: no soportado de forma nativa por este bundle (es MLX); requeriría conversión a otro formato.
- Cabe en GPU de consumo Apple con 64 GB o más (Mac Studio, MacBook Pro M-series Max/Ultra). No cabe en GPUs de consumo NVIDIA de 24 GB sin cuantización adicional y conversión.
- Despliegue: runner `loop4hc-mlx` incluido, `mlx-lm` (rama main con soporte qwen4_exp/qwen4_moe), `mlx>=0.30.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles. El coste computacional escala con T pasadas (T=3 implica mayor cómputo por token que T=1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B MLX 6bit | 55,96B totales (~3B activos) | no disponible | 6-bit MLX + sidecar BF16/FP32 | Apache-2.0 | Hugging Face (MLX, Apple Silicon) |
| Qwen4-35B-A3B (base) | 55,96B totales (~3B activos) | no disponible | FP8/BF16 (original) | Apache-2.0 (presumible, no confirmado) | Hugging Face |
| mlx-community/Qwen4-35B-A3B-6bit | 55,96B totales (~3B activos) | no disponible | 6-bit MLX | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B FP8 (vLLM) | 55,96B totales (~3B activos) | no disponible | FP8 | Apache-2.0 (presumible) | Hugging Face |

Rendimiento comparativo: las gráficas de la model card indican mejoras de precisión y eficiencia de tokens del sidecar frente al base FP8 en vLLM, pero los valores numéricos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo para Apple Silicon con MLX; no es portable directamente a CUDA, ROCm ni a runners estándar de vLLM/llama.cpp sin conversión.
- El sidecar es un añadido experimental de un autor individual (0xBakeer) con 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria.
- El entrenamiento del sidecar no está documentado (datos, tokens, metodología), lo que limita la reproducibilidad científica.
- A T>1 el modelo deja de ser el Qwen4 original: los pesos del sidecar alteran el comportamiento y pueden introducir sesgos no evaluados.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de seguridad ni de sesgo.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe óptimo.
- Longitud de contexto no disponible; planificar el despliegue con margen de memoria para cachés KV (72 slots a T=3).
- Aunque la licencia es Apache-2.0, conviene verificar la licencia del modelo base Qwen4-35B-A3B para uso comercial.
- El tamaño del repo (46,1 GB) y la memoria unificada requerida limitan el despliegue a equipos Apple de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-6bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sidecar sin cuantizar: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentación MLX: https://ml-explore.github.io/mlx/
