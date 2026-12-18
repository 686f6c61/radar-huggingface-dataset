# bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-8bit

## Resumen

ThinkingCap-Qwen4-35B-A3B-MLX-8bit es una cuantización de 8 bits en formato MLX (safetensors nativo de Apple) del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tuning de BottleCap AI sobre el Qwen4-35B-A3B del equipo Qwen. El modelo base es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas de razonamiento eficiente en tokens y a entradas de imagen y texto.

Esta versión concreta está pensada para ejecución en Apple Silicon (y, según la model card, también en backends CUDA de MLX) mediante la librería mlx-vlm. Emplea cuantización afín de 8 bits con tamaño de grupo 64, mantiene las capas de normalización y el tower de visión en BF16, e incluye una cabeza MTP (multi-token prediction) sin cuantizar para decodificación especulativa.

Su relevancia actual radica en ofrecer una alternativa cuantizada de alta fidelidad (KL de 0,0159 frente a BF16 y 96,4 % de acuerdo top-1 en los rollouts evaluados) para desplegar un modelo MoE de 35B en hardware de consumo con memoria unificada, sin renunciar a capacidades multimodales ni a modos de razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), con tower de visión y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 64; norms y vision tower en BF16; cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors nativo MLX (12 shards, 61,60 GB); también disponible GGUF del mismo modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos, desarrollado por el equipo Qwen (Alibaba Cloud) y ajustado posteriormente por BottleCap AI bajo el nombre ThinkingCap. La model card indica que el fine-tuning está orientado a eficiencia de tokens y razonamiento eficiente ("token-efficient", "efficient-thinking"), con modos de esfuerzo de razonamiento configurables (low, high, xhigh) que se observan en los conjuntos de evaluación empleados (GPQA, SWE, tau2, Terminal-bench).

La cuantización MLX 8-bit se generó con `mlx_vlm.convert` (mlx-vlm 0.8.5) usando cuantización afín de 8 bits con grupo 64. Las capas de normalización y el tower de visión permanecen en BF16. Se incluye la cabeza MTP actualizada que Qwen publicó el 2026-12-07, en BF16 sin cuantizar, como 31 tensores `mtp.*` en el último shard, destinada a runtimes que implementan decodificación especulativa MTP. La model card reporta que, con 2 tokens redactados (`--draft-block-size 3`), la decodificación es 1,21× más rápida en razonamiento, 1,22× en código y 1,03× en prosa, medido en una NVIDIA GB10 con backend CUDA de MLX (no en Apple Silicon). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (low, high, xhigh).
- Procesamiento de entradas de imagen y texto (`image-text-to-text`), con tower de visión incluido en los pesos.
- Capacidades de código y matemáticas, evidenciadas por los conjuntos de evaluación empleados (SWE, Terminal-bench, GPQA).
- Decodificación especulativa mediante cabeza MTP, con aceleración medida de hasta 1,22× en código.
- Conversación multi-turno (etiqueta `conversational`).
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada, aunque los benchmarks de tau2 y Terminal-bench sugieren evaluación en entornos de agentes.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think (mencionado en la model card como "efficient-thinking").

## Casos de uso

- Razonamiento matemático y científico en local: el modelo puede resolver problemas de tipo GPQA y matemáticas con modos de esfuerzo ajustables, permitiendo elegir entre latencia baja (low) y mayor profundidad (xhigh) según la tarea.
- Asistencia de programación en Apple Silicon: con 3B parámetros activos y cuantización 8-bit, es viable ejecutarlo en un Mac con memoria unificada para autocompletado y generación de código en editores, aprovechando la decodificación especulativa MTP para reducir latencia en código (1,22×).
- Agentes autónomos de terminal y automatización: los benchmarks Terminal-bench y tau2 indican que el modelo está evaluado en tareas de agente con herramientas; puede usarse en pipelines de automatización de shell y gestión de tareas multi-paso.
- Análisis de imágenes con texto: al incluir el tower de visión, puede describir capturas, extraer información de diagramas o responder preguntas sobre imágenes en flujos de documentación técnica.
- Evaluación de modelos y benchmarking local: la ficha proporciona métricas de fidelidad frente a BF16 (KL 0,0159, top-1 96,4 %), lo que permite usar esta versión como referencia para validar otras cuantizaciones en el mismo hardware.
- Prototipado de investigación en MLX: investigadores que desarrollan con mlx-vlm pueden cargar el checkpoint directamente (con `--trust-remote-code`) para experimentar con decodificación especulativa MTP y comparar con las variantes 4-bit, FP8 o GGUF.
- Despliegue en entornos con memoria unificada limitada: el checkpoint de 61,60 GB en 12 shards permite ejecutar un MoE de 35B en equipos Apple con 64 GB o más de memoria unificada, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) para esta cuantización; remite a la model card del modelo base para la evaluación completa. Sí publica métricas de fidelidad frente a BF16:

| Metrica | MLX 4-bit | MLX 8-bit (este repo) |
|---|---:|---:|
| KL por token de finalización (60 rollouts, 14.678 tokens) | 0,0318 | 0,0159 |
| Acuerdo top-1 con BF16 | 94,9 % | 96,4 % |

En el conjunto completo de 358 rollouts (186.347 tokens), el archivo 8-bit obtiene KL 0,0162. Para comparar, los archivos GGUF evaluados con llama.cpp frente a BF16 GGUF obtienen: Q8_0 0,0135, Q6_K 0,0171, Q4_K_M 0,0213 y Q4_K_XL 0,0205 (la model card advierte que la comparación es aproximada porque el evaluador GGUF usa su propia referencia BF16).

Aceleración con MTP (medida en NVIDIA GB10 con backend CUDA de MLX, greedy, 6 prompts por conjunto, una petición a la vez, `--draft-block-size 3`): 1,21× en razonamiento, 1,22× en código, 1,03× en prosa. La model card advierte que con MTP el texto greedy no siempre es idéntico al obtenido sin MTP.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 61,60 GB en disco (12 shards). La memoria necesaria para inferencia no está indicada en la información proporcionada; por el tamaño del checkpoint, se requiere un equipo con al menos ~64 GB de memoria unificada o VRAM.
- GPU recomendadas: la model card menciona pruebas en NVIDIA GB10 con backend CUDA de MLX; no se especifican otras GPU.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el formato MLX está orientado a Apple Silicon, aunque la model card documenta ejecución en CUDA mediante MLX.
- Opciones de despliegue: mlx-vlm (probado con 0.8.5), con soporte de `--trust-remote-code`; requiere instalar `tiktoken` y `xgrammar`. Existe una carpeta `tokenizer-compat/` con tokenizer estándar de Hugging Face para runtimes que no pueden ejecutar el código tiktoken. Para llama.cpp se ofrece `mmproj-ThinkingCap-Qwen4-35B-A3B-f16.gguf` como proyector de visión.
- Latencia y throughput: no se publican cifras absolutas; solo las aceleraciones relativas de MTP indicadas arriba (1,03×–1,22×).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-MLX-8bit (este) | 35B totales / 3B activos | no disponible | MLX safetensors 8-bit | Apache 2.0 | KL 0,0159 vs BF16; MTP incluido |
| ThinkingCap-Qwen4-35B-A3B-MLX-4bit | 35B / 3B | no disponible | MLX safetensors 4-bit | Apache 2.0 | KL 0,0318; top-1 94,9 % |
| ThinkingCap-Qwen4-35B-A3B-FP8 | 35B / 3B | no disponible | FP8 | Apache 2.0 | Mismo modelo base, otra cuantización |
| ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B / 3B | no disponible | NVFP4 | Apache 2.0 | Mismo modelo base, orientado a NVIDIA |
| ThinkingCap-Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible | GGUF (Q8_0, Q6_K, Q4_K_M, Q4_K_XL) | Apache 2.0 | Para llama.cpp; KL 0,0135–0,0213 |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | BF16 | Apache 2.0 | Modelo original de Qwen Team, 2026 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta de forma específica; como modelo generativo de 35B, es esperable en tareas abiertas, pero no hay datos publicados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; no se debe asumir cobertura multilingüe sin verificar en la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es derivado de Qwen4-35B-A3B (Copyright 2026 Alibaba Cloud); conviene conservar avisos de licencia y atribución.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- La decodificación MTP puede producir texto greedy no idéntico al de la decodificación sin MTP; las aceleraciones medidas son en NVIDIA GB10 con CUDA, no en Apple Silicon.
- La comparación de KL frente a GGUF es aproximada porque el evaluador GGUF usa su propia referencia BF16.
- El tokenizer raíz es de tipo tiktoken y requiere ejecutar código del repositorio (`--trust-remote-code`); para entornos restringidos debe usarse `tokenizer-compat/`.
- El checkpoint ocupa 61,60 GB; no cabe en GPU de consumo con menos de 64 GB de memoria.
- No se han publicado resultados de benchmarks de tarea para esta cuantización; las cifras de calidad se limitan a fidelidad frente a BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-8bit
- Modelo base (bf16): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Variante NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Variante GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Variante RCO GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-RCO-GGUF
- Variante MLX 4-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-4bit
- Variante Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Sitio del autor: https://www.bottlecapai.com/
