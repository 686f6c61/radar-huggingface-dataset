# 0xWhiteMage/Qwen4-35B-A3B-Kearuga-FITQ2-5.7bpw

## Resumen

Kearuga es una release cuantizada en FITQ 2.0 (5,70 bpw de media) del modelo base limpio Qwen4-35B-A3B de Qwen, publicada por el usuario 0xWhiteMage el 27 de diciembre de 2026. Se trata de una cuantización trellis del modelo multimodal image-text-to-text, sin fine-tuning ni abliteración, con el objetivo de reducir el peso descargable a 63,8 GiB manteniendo una alta fidelidad respecto al BF16 original.

La release está pensada para la familia de hardware DGX Spark y GB10: mantiene 24,82 GiB de pesos del decodificador de texto residentes en GPU y deja una tabla PLE n-gram en BF16 exacto de 38,15 GiB que se mapea desde memoria del host en lugar de copiarse a VRAM. Los embeddings de tokens, el LM head, las normales, routers y gates quedan sin cuantizar (BF16/FP32), y el presupuesto de cuantización se aplica a las matrices de expertos enrutados y proyecciones densas.

Su relevancia actual es que, según la model card, obtiene un 93,89% de top-1 en el split público `fast_core` de QuantMark (70 filas, 10 dominios, 72.743 tokens), lo que la sitúa en el puesto 15 de 162 arms de Qwen4 en el leaderboard de QuantMark, por delante del Qwen4 Official FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) basada en Qwen4-35B-A3B; cuantización trellis FITQ 2.0 |
| Parametros totales | 29.520.938.807 (metadatos Hub); el nombre del modelo indica 35B |
| Parametros activos | A3B (3B activos según el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (v2), media 5,70 bpw; componentes críticos (embeddings, LM head, PLE, normales, routers y gates) en BF16/FP32 exactos |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | safetensors (FITQ 2.0, 20 shards, 33.164 tensores); librería fitq |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint base Qwen/Qwen4-35B-A3B (revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`), un transformer MoE multimodal de la familia Qwen4 con capacidad image-text-to-text. No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica de esta release es el esquema FITQ 2.0: cuantización trellis con un mapa automático de anchos de bits que concentra el ahorro en las matrices de expertos enrutados y proyecciones densas mientras preserva en precisión exacta el embedding de tokens, el LM head, la tabla PLE n-gram en BF16 (38,15 GiB), las normales, los routers y los gates. La tabla PLE está diseñada para mapearse desde el host en lugar de residir en VRAM, de forma que solo 24,82 GiB de pesos del decodificador de texto quedan en la GPU. La release declara `inference: false` en la model card pese a ser un modelo de inferencia cuantizado.

## Capacidades

- Generación de texto y razonamiento, además de capacidades multimodales de imagen-a-texto por el pipeline image-text-to-text heredado del modelo base.
- Generación de código y resolución de tareas de matemáticas inferidas del modelo base Qwen4-35B-A3B; no se detallan evaluaciones específicas en la model card.
- Soporte de inglés como único idioma declarado en los metadatos (`language: en`).
- Capacidad de agentes y sesiones multi-turno, inferida de los dominios `agentic`, `realmark_sessions` y `code` evaluados en QuantMark.
- No se declara soporte de tool calling ni function calling en la información disponible.
- No se declara modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Despliegue en DGX Spark o GB10: es el caso de uso principal de la release; el reparto de 24,82 GiB en VRAM y 38,15 GiB de tabla PLE mapeada en host está diseñado para estaciones con memoria unificada de esta clase.
- Comparación de calidad de cuantización: sirve como arm de referencia en el leaderboard QuantMark de Qwen4 con métricas públicas de top-1, KL y cobertura top-20, lo que permite medir el efecto de la cuantización FITQ 2.0 frente al BF16 teacher.
- Evaluación de pipelines multimodal imagen-texto: al conservar exactos los embeddings y el LM head, es adecuado para probar tareas de descripción de imágenes y VQA donde los errores de cuantización en la cabeza de salida son críticos.
- Investigación de formatos de cuantización: la release detalla el número de shards, tensores y anchos de bits, útil para reproducir el mapa de cuantización y comparar con otros formatos como GGUF o FP8.
- Razonamiento y sesiones agénticas en inglés: los dominios `reasoning` (KL 0,009632, fidelidad 99,04%) y `agentic` (KL 0,018393) muestran la fidelidad del modelo en esas tareas en el split evaluado.
- Servir modelos grandes en hardware con memoria unificada limitada: la técnica de mapear la tabla PLE desde host permite ajustar el footprint de VRAM a 24,82 GiB sin alterar el resto de la arquitectura.

## Benchmarks y rendimiento

Resultados publicados en la model card en el split público `fast_core` de QuantMark (70 filas, 10 dominios, 72.743 tokens), comparando frente al BF16 teacher:

| Metrica | Valor |
|---|---:|
| Top-1 match rate (`fast_core`) | 93,8867% |
| Macro KL (10 dominios, top-20 lower bound) | 0,017444 |
| KL medio ponderado por tokens | 0,019704 |
| Fidelidad (`100·exp(-KL)`) | 98,27% |
| Cobertura top-K / masa | 0,9092 / 0,9940 |
| KL medio full-vocabulary | 0,0240279 |
| Top-1 agreement (full-vocab harness) | 94,18% |
| Top-5 agreement (full-vocab harness) | 99,82% |
| Tasa de flips de alta confianza (umbral 0,9) | 0,032% (9 / 28.113) |
| Perplejidad (teacher → quant) | 6,2973 → 6,2871 |

Posición declarada: 15ª de 162 arms de Qwen4 en QuantMark (snapshot 2026-12-27), 14ª entre arms cuantizados, +1,43 pt sobre el mejor arm público FITQ (Launch80 FITQ, 92,46%) y +1,78 pt sobre el mejor arm público FITQ 2.0 (BobClawblaw 4,00 bpw, 92,11%); por delante de Qwen4 Official FP8 (93,81% a 9,05 bpw) y de Qwen4 netprojects Q6_K_XL (93,83% a 6,94 bpw). No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24,82 GiB de pesos del decodificador de texto residentes en GPU, más 38,15 GiB de tabla PLE n-gram en BF16 mapeada desde host; total descargado 63,8 GiB (repositorio 68,5 GB).
- GPU recomendadas: DGX Spark con GB10 es el objetivo declarado por los tags de la release; no se especifican otras GPU en la model card.
- Ajuste en GPU consumer: no disponible en la información; el footprint de VRAM (24,82 GiB) excede las GPUs consumer típicas de 24 GB como la RTX 4090, salvo uso parcial con mapeo de PLE en host.
- Opciones de despliegue: librería `fitq`; no se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la model card declara `inference: false`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano / bpw | Top-1 QuantMark (`fast_core`) | Licencia |
|---|---:|---:|---|
| Kearuga FITQ 2.0 5,70 bpw | 63,8 GiB | 93,89% | Apache-2.0 |
| Launch80 FITQ | no disponible | 92,46% | no disponible |
| BobClawblaw FITQ 2.0 4,00 bpw | no disponible | 92,11% | no disponible |
| Qwen4 Official FP8 | 9,05 bpw | 93,81% | Apache-2.0 |
| Qwen4 netprojects Q6_K_XL | 6,94 bpw | 93,83% | no disponible |

En el leaderboard QuantMark de Qwen4 la release se posiciona en el puesto 15 de 162 arms, y primera de la familia FITQ por top-1 match rate.

## Limitaciones y advertencias

- Las métricas publicadas son de agreement y divergencia frente al modelo BF16, no de precisión en tareas; un KL bajo no garantiza respuestas idénticas en todos los prompts.
- Los valores de KL top-20 (`topk_api_k20`) y de vocabulario completo (`exact_full_vocab`) están en escalas distintas y no son directamente comparables entre sí.
- El harness full-vocabulary se ejecutó con pesos desquantizados en PyTorch (cómputo BF16), no con los kernels de un motor de servicio, por lo que la numeración puede diferir ligeramente según el engine.
- La model card declara `inference: false` y la release no documenta cómo servir el modelo desde una librería estándar.
- El idioma declarado es únicamente inglés; no se garantiza calidad multilingüe fuera del dominio `multilingual` evaluado (KL 0,018924).
- El dominio `canary_legal` presenta el peor KL del split (0,039110, fidelidad 96,16%), lo que indica mayor divergencia en textos legales.
- La arquitectura cuantizada es específica de FITQ 2.0; no hay evidencia en la información disponible de compatibilidad con GGUF, llama.cpp o estándares de cuantización habituales.
- Descargas y likes son 0 en el momento de la consulta y el modelo se publicó un día antes; no hay evidencia de uso en producción ni de revisiones por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/0xWhiteMage/Qwen4-35B-A3B-Kearuga-FITQ2-5.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Leaderboard QuantMark: no disponible
- Paper, blog y demo: no disponible en la información proporcionada
