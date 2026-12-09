# intel-ai/Qwen3.5-35B-A3B-MXFP8-FP8KV-CT-AutoRound

## Resumen

Este repositorio contiene una versión cuantizada del modelo Qwen3.5-35B-A3B, publicada por el equipo de Intel AI. Se trata de una conversión a MXFP8 (W8A8 con tamaño de grupo 32) generada con la herramienta AutoRound de Intel, manteniendo el router, los embeddings y el lm_head en BF16, y aplicando una caché KV estática en FP8. El objetivo es ofrecer una variante del modelo original con menor huella de memoria y mayor eficiencia de inferencia sin degradar de forma apreciable la calidad.

El modelo base, Qwen3.5-35B-A3B, es un transformer de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba), con 35 mil millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token. Esta ficha describe la variante cuantizada de Intel, que hereda la licencia Apache 2.0 del modelo original.

La relevancia de esta publicación reside en que permite desplegar un modelo MoE de gran tamaño con pesos en FP8 y caché KV en FP8 sobre hardware con soporte para dichos formatos, manteniendo una recuperación de rendimiento cercana al 100 % respecto al modelo en BF16 según las evaluaciones publicadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), cuantizado MXFP8 W8A8 (group_size 32) |
| Parámetros totales | 1.489.835.396 (según safetensors del repo cuantizado); modelo base: 35B totales |
| Parámetros activos | no disponible (el modelo base es A3B, ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP8 (W8A8, group_size 32), caché KV estática FP8; router, embeddings y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. La variante aquí descrita no reentrena el modelo, sino que aplica cuantización post-entrenamiento mediante AutoRound con el esquema MXFP8 (W8A8, tamaño de grupo 32). Los expertos enrutados y las capas de atención se cuantizan a MXFP8, mientras que el router, los embeddings y el lm_head se mantienen en BF16 para preservar la estabilidad del enrutamiento y la calidad de la salida. La caché KV se almacena de forma estática en FP8.

El proceso de generación utiliza RTN (round-to-nearest) con AutoRound y `--iters 0`, es decir, sin iteraciones de ajuste de redondeo, lo que produce una cuantización rápida y reproducible. El resultado se exporta en formato `llm_compressor` compatible con compressed-tensors. No se dispone de información sobre la composición del dataset de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tags conversational).
- Procesamiento de imagen y texto (tag image-text-to-text), lo que sugiere capacidades multimodales heredadas del modelo base.
- Razonamiento y matemáticas, según los benchmarks publicados (GSM8K, MMLU).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia con memoria reducida: al usar pesos MXFP8 y caché KV FP8, el modelo permite servir un MoE de 35B totales en GPUs con menor VRAM que la versión BF16, manteniendo la recuperación de calidad en torno al 99,97 % según el autor.
- Servicio de chat conversacional en producción: el pipeline text-generation y la compatibilidad con vLLM permiten montar un endpoint de conversación multi-turno con `vllm serve` y `--kv-cache-dtype fp8`.
- Evaluación comparativa de cuantización: útil para investigadores que quieran medir la degradación de un MoE al pasar de BF16 a MXFP8 en tareas como GSM8K, MMLU, PIQA o HellaSwag.
- Prototipado de aplicaciones multimodales: el tag image-text-to-text sugiere uso en tareas de imagen y texto, aunque la variante cuantizada no documenta explícitamente dichas capacidades.
- Investigación en eficiencia de hardware: permite estudiar el rendimiento de formatos MXFP8 y caché KV FP8 en GPUs con soporte nativo (por ejemplo, arquitecturas Intel o NVIDIA recientes).
- Educación y experimentación: al ser Apache 2.0 y estar disponible en Hugging Face, sirve para prácticas de cuantización y despliegue con AutoRound y vLLM.

## Benchmarks y rendimiento

| Benchmark | BF16 | MXFP8 | Recuperación |
|---|---:|---:|---:|
| GSM8K | 96,13 | 96,06 | 99,93 % |
| MMLU | 82,57 | 82,75 | 100,22 % |
| PIQA | 82,64 | 82,48 | 99,81 % |
| HellaSwag | 62,32 | 62,26 | 99,90 % |
| Media | 80,91 | 80,89 | 99,97 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 39,4 GB, por lo que se requiere al menos esa cantidad para cargar los pesos, más la memoria para la caché KV y activaciones.
- GPU recomendadas: no disponible en la información proporcionada; se requiere hardware con soporte para MXFP8 y FP8 (por ejemplo, GPUs con soporte FP8 nativo).
- ¿Cabe en GPU de consumo? no disponible; el tamaño del repo (39,4 GB) supera la VRAM de la mayoría de GPUs de consumo actuales.
- Opciones de despliegue: vLLM (versión 0.28.1rc1.dev312+g41848caa6 o superior, con `--kv-cache-dtype fp8`), transformers 5.16.1, AutoRound para generación.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| intel-ai/Qwen3.5-35B-A3B-MXFP8-FP8KV-CT-AutoRound | 35B totales (repo cuantizado: 1,49B en safetensors) | no disponible | Apache 2.0 | safetensors MXFP8 | Hugging Face |
| Qwen/Qwen3.5-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Otras variantes cuantizadas de Qwen3.5-35B-A3B | no disponible | no disponible | Apache 2.0 | GGUF, AWQ, etc. (no confirmado) | no disponible |

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas; no debe usarse como fuente de información veraz sin verificación.
- Riesgo de sesgos y contenido ofensivo heredado del modelo base y de sus datasets de entrenamiento.
- La cuantización MXFP8 puede introducir degradaciones menores en tareas no evaluadas; los benchmarks publicados solo cubren GSM8K, MMLU, PIQA y HellaSwag.
- Requiere versiones específicas de vLLM y transformers, lo que puede complicar el despliegue en entornos existentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda consultar a un abogado antes de usos comerciales y no ofrece garantías legales.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- El aviso del autor indica que los desarrolladores deben realizar pruebas de seguridad antes de desplegar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Qwen3.5-35B-A3B-MXFP8-FP8KV-CT-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- AutoRound (GitHub): https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound: https://arxiv.org/abs/2309.05516
