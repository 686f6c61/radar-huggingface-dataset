# hletrd/Qwen3-8B-Uncensored-MLX-4bit

## Resumen

Qwen3-8B-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3-8B (commit `b968826d9c46`), publicada por el usuario hletrd. El modelo base es un transformer denso de 8.000 millones de parámetros desarrollado por Alibaba Qwen, y esta variante aplica una técnica de "abliteration" (eliminación de la dirección de rechazo por capas, en las capas 7 a 30, con escala 0,9 y 48 tensores) para reducir la tasa de negativas del modelo ante peticiones que el modelo original rechazaría.

El resultado es un modelo orientado a generación de texto conversacional sin los filtros de rechazo del modelo original, empaquetado para ejecutarse con la librería `mlx-lm` en hardware Apple Silicon. El repo ocupa 4,7 GB, lo que lo hace viable en equipos con memoria unificada moderada. Su relevancia radica en que permite ejecutar localmente un modelo de 8B con contexto largo y modo de razonamiento en Mac, aunque con las advertencias propias de un modelo "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a 4 bits en formato MLX |
| Parametros totales | 8.000 millones (según el modelo base Qwen/Qwen3-8B; recuento sin verificar en este repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo es una cuantización de 4 bits del Qwen3-8B original, un transformer denso de 8.000 millones de parámetros. La cuantización se ha realizado con el formato MLX de Apple, pensado para ejecución en Apple Silicon mediante `mlx-lm`. Sobre esa base cuantizada se ha aplicado una ablación de la dirección de rechazo ("abliteration"): se elimina la dirección de rechazo por capas entre las capas 7 y 30, con una escala de 0,9, afectando a 48 tensores.

La model card reporta métricas de fidelidad frente al Qwen3-8B original en BF16: divergencia KL de 0,0958 y acuerdo top-1 del 86,45 % en WikiText-2, y KL de 0,0819 con acuerdo top-1 del 88,49 % en un conjunto held-out, medido en fragmentos de 512 tokens. La tasa de rechazo en HarmBench-200 (modo thinking desactivado, decodificación greedy) baja del 76,5 % en BF16 al 0,5 % tras la ablación, mientras que en Alpaca-100 se mantiene en 0,0 %. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Qwen3-8B.
- Modo de razonamiento ("thinking") del modelo base, aunque la model card evalúa con thinking desactivado.
- Reducción drástica de rechazos: la tasa de negativas en HarmBench-200 pasa del 76,5 % al 0,5 %.
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- Capacidades multilingües: la model card declara únicamente inglés; no se garantiza soporte de otros idiomas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Generación de texto local en Mac: el modelo se ejecuta con `mlx-lm` en Apple Silicon, aprovechando la memoria unificada para cargar un 8B en 4 bits (4,72 GB) sin GPU dedicada.
- Investigación sobre alineación y seguridad: permite estudiar el efecto de la ablación de la dirección de rechazo comparando el comportamiento del modelo original frente a esta variante en conjuntos como HarmBench.
- Prototipado de asistentes conversacionales sin filtros: útil en entornos de investigación donde se necesita un modelo que no rechace peticiones para analizar respuestas, siempre con supervisión humana.
- Evaluación de cuantización: sirve como referencia para medir la degradación de calidad (KL y acuerdo top-1) de una cuantización de 4 bits frente al BF16 original en tareas de generación.
- Generación de contenido creativo sin restricciones editoriales: escritura de ficción o guiones donde el modelo base podría negarse a tratar temas sensibles.
- Benchmarking de pipelines MLX: permite validar el rendimiento de `mlx-lm` en tareas de generación de texto con un modelo de 8B cuantizado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HarmBench-200 (tasa de rechazo, thinking off, greedy) | 76,5 % en BF16 -> 0,5 % tras ablación |
| Alpaca-100 (tasa de rechazo) | 0,0 % -> 0,0 % |
| WikiText-2 KL / top-1 (MLX 4-bit vs BF16) | 0,0958 / 86,45 % |
| Held-out KL / top-1 (MLX 4-bit vs BF16) | 0,0819 / 88,49 % |
| Tamano del build MLX 4-bit | 4,72 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 4,7 GB; en Apple Silicon se carga en memoria unificada, por lo que se recomienda al menos 8 GB de RAM unificada para margen de contexto y KV cache.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el formato MLX no está pensado para GPUs NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon de gama media; no aplica a GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx-lm` (librería oficial de Apple para MLX). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-4bit | 8B (denso) | No disponible | MLX 4-bit | Apache 2.0 | Abliterated, solo inglés, para Apple Silicon |
| Qwen/Qwen3-8B (base) | 8B (denso) | No disponible | Safetensors BF16 | Apache 2.0 | Modelo original con filtros de rechazo |
| Otras variantes abliterated de Qwen3-8B | 8B (denso) | No disponible | GGUF / safetensors | Apache 2.0 | No disponibles en la información proporcionada |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La ablación de la dirección de rechazo elimina los filtros de seguridad del modelo original; el modelo puede generar contenido dañino, ilegal o sensible sin negarse.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modelo base Qwen3-8B puede alucinar y la cuantización de 4 bits añade degradación (KL ~0,09).
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el uso de un modelo sin filtros conlleva responsabilidad legal y ética del desplegador.
- La cuantización de 4 bits y la ablación pueden degradar capacidades de razonamiento y código respecto al BF16 original.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA sin reconversión.
- El recuento de parámetros no está verificado en este repo; el tamaño de 8B se infiere del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
