# Aitherium/AitherZeal-35B-Engineer-v1-Mixed

## Resumen

AitherZeal-35B-Engineer-v1-Mixed es una cuantización de precisión mixta publicada por Aitherium sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos. El modelo está orientado a generación de código y razonamiento técnico, y se distribuye en formato GGUF con una mezcla de cuantizaciones: capas `Q4_K` en los 40 tensores `ffn_down_exps` y en las 12 capas críticas `gate/up` (L00–L03 y L32–L39), y cuantización ternaria `PTQ1_0` con transformada de Hadamard-512 en las 28 capas intermedias, lo que da una media efectiva de 3,217 bpw.

El objetivo del modelo es ofrecer una variante de mayor precisión para código dentro de la familia Aither, con un peso en GPU de 14,31 GiB que cabe en una única GPU de 24–32 GB (RTX 5090) o en estaciones con memoria unificada como DGX Spark GB10. El repositorio incluye además un GGUF de solo cuerpo (14,32 GiB) para compartir tablas PLE externas entre varios troncos de 35B, y un LoRA de tool reaching (`mfl08-v2`) de 25,3 MiB que añade 2,24 puntos en el benchmark propio AitherBench.

La relevancia actual radica en que demuestra que un MoE de 35B puede ejecutarse en hardware de consumo con una calidad de código competitiva (75,42 % en 345 tareas de AitherBench) gracias a la combinación de QAT, LoRA y cuantización mixta con transformadas Hadamard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (derivada de Qwen4-35B-A3B) con atención QSA y DeltaNet en el LoRA |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo base) |
| Longitud de contexto | no disponible (la model card menciona 1M de contexto para el modelo v2 de la familia, no para este) |
| Tipos de cuantizacion | Q4_K, PTQ1_0 (ternario Hadamard-512), Q5_0 (PLE embebido), Q8_0/BF16 (sidecars PLE opcionales) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (self-contained y body-only) + LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B totales y aproximadamente 3B activos. Sobre esa base, Aitherium aplica cuantización mixta: los 40 tensores `ffn_down_exps` y 12 capas `gate/up` críticas para código se mantienen en `Q4_K`, mientras que las 28 capas intermedias se cuantizan a `PTQ1_0` ternario con transformada Hadamard-512, alcanzando 3,217 bpw efectivos en los expertos. Las Per-Layer Embeddings (PLE) se embeben en `Q5_0` en RAM del host, separadas de los pesos en GPU.

El entrenamiento combina QAT (quantization-aware training) y LoRA. El LoRA `mfl08-v2` es un adaptador no enrutado de tipo `attn_norm_only` con 100 pares (10×4 QSA + 30×2 DeltaNet) y 13,97M parámetros entrenables, sin tocar expertos enrutados. La model card cita el paper `arXiv:2612.17333` (Mini-Frontier-Lab) como base metodológica. No se detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento técnico, con foco declarado en código.
- Tool calling / function calling: la model card reporta 5/5 en pruebas de tool-calling para el modelo v2 de la familia; para este modelo concreto no hay dato explícito, pero el LoRA `mfl08-v2` está orientado a "tool reach".
- Soporte de agentes y razonamiento multi-paso (implícito en el diseño de LoRA de tool reach y en el benchmark AitherBench de 345 tareas).
- Capacidades multilingües: limitadas a inglés (`en`).
- Capacidad especial: cuantización mixta con PLE separables para compartir tablas entre troncos; no se menciona modo thinking, visión ni audio para esta variante (la visión y MTP se atribuyen al modelo v2 de la familia).

## Casos de uso

- Asistente de código en estación de trabajo local: el modelo cabe en una RTX 5090 (14,31 GiB en GPU) y ofrece 56,58 tok/s con 99,2 ms de TTFT en DGX Spark, adecuado para autocompletado y refactorización interactiva sin depender de la nube.
- Generación de código en pipelines de CI/CD: al soportar tool calling y formato GGUF, puede integrarse en servidores de inferencia (llama.cpp, vLLM con backend GGUF) para revisiones automáticas de PRs y generación de tests.
- Agentes de programación multi-paso: el LoRA `mfl08-v2` de tool reach mejora en 2,24 puntos las tareas de uso de herramientas, útil en agentes que encadenan llamadas a APIs y ejecución de comandos.
- Despliegue en estaciones con memoria unificada: el GGUF body-only (14,32 GiB) permite compartir una única tabla PLE en disco entre varios troncos de 35B, útil en granjas de inferencia locales con DGX Spark.
- Evaluación comparativa de cuantizaciones: al ser una mezcla Q4_K + PTQ1_0 documentada con AitherBench de 345 tareas, sirve como referencia para estudiar el impacto de la precisión mixta en calidad de código.
- Investigación sobre LoRA no enrutados: el adaptador `attn_norm_only` con 13,97M parámetros entrenables y 0 expertos enrutados es un caso de estudio para adaptación eficiente de MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 75,42 % | Modelo base sin LoRA |
| AitherBench con LoRA `mfl08-v2` | +2,24 pts (6,2× MDE) | Sobre DGX Spark |
| Throughput batch=1 | 56,58 tok/s | DGX Spark GB10 |
| TTFT | 99,2 ms | DGX Spark GB10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,31 GiB de pesos en GPU; el GGUF completo ocupa 27,43 GiB (29,46 GB) incluyendo PLE en RAM del host.
- GPU recomendadas: RTX 5090 (24–32 GB) para el modelo completo en GPU; DGX Spark GB10 (memoria unificada) como estación de trabajo.
- Cabe en GPU de consumo: sí, en RTX 5090 y GPUs de 24 GB o más; no cabe en GPUs de 12–16 GB sin usar la variante body-only con PLE externas.
- Opciones de despliegue: llama.cpp y `awzeal-d` (runtime propio de Aitherium con soporte `--ple-file --ple-mode mmap`); formato GGUF compatible con endpoints estándar.
- Latencia y throughput: 56,58 tok/s y 99,2 ms TTFT en DGX Spark GB10 con batch=1; no hay datos para RTX 5090 en esta ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Peso GPU | AitherBench | Licencia |
|---|---|---|---|---|
| AitherZeal-35B-Engineer-v1-Mixed | 35B (3B activos) | 14,31 GiB | 75,42 % | Apache-2.0 |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B (3B activos) | 8,81 GiB | 73,8 % | Apache-2.0 |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B (3B activos) | 8,81 GiB | 0,8894 (65 ítems) | Apache-2.0 |
| AitherZeal-35B-v2-128E | 35B (3B activos) | 5,49 GiB | 66,7 % | Apache-2.0 |

Todas las alternativas comparten el mismo modelo base Qwen/Qwen4-35B-A3B y licencia Apache-2.0; la variante Engineer-v1-Mixed prioriza precisión de código (mayor peso en GPU) frente a las variantes v2, más ligeras y orientadas a despliegue diario.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- El recuento de parámetros es "sin verificar" según la propia ficha de Hugging Face; no inferir tamaño de pesos ni VRAM a partir de él.
- El benchmark AitherBench es propio de Aitherium y no equivale a benchmarks estándar de la industria; no hay datos de MMLU, HumanEval o GSM8K.
- Riesgo de alucinación no cuantificado en la información disponible.
- La cuantización ternaria `PTQ1_0` en capas intermedias puede degradar tareas sensibles a precisión; la model card no reporta ablaciones por capa.
- El LoRA `mfl08-v2` está entrenado con un runtime específico (`awzeal-core`) y puede no ser portable a otros backends GGUF sin conversión.
- No se menciona modo thinking, visión ni audio para esta variante; esas capacidades se atribuyen a otros modelos de la familia.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante v2 de la familia: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Variante v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante 128E (GitHub releases): https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Paper citado: arXiv:2612.17333
