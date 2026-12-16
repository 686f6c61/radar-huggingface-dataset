# MaskYuan/Q80T-Q122T-Preview

## Resumen

Moiré Q80T/Q122T Preview es un conjunto de checkpoints cuantizados en EXL3 (ExLlamaV3) desarrollados por MaskYuan a partir de tres modelos base de Qwen: Qwen3-Next-80B-A3B-Instruct, Qwen3-Next-80B-A3B-Thinking y Qwen3.5-122B-A10B. El proyecto aplica cuantización de baja precisión a las matrices de expertos enrutados de arquitecturas Mixture-of-Experts (MoE) para reducir el peso de almacenamiento entre 6,35x y 7,85x respecto a BF16, permitiendo mantener todos los expertos en una única GPU.

El repositorio publica cuatro checkpoints: Q80 y Q122 orientados a contexto largo (con ventanas de hasta 851.968 y 1.572.864 tokens respectivamente, requiriendo escalado YaRN y KV cache cuantizada) y Q80T y Q122T como previews de razonamiento con ventana de 262.144 tokens. La relevancia del proyecto radica en demostrar que un modelo MoE de 80B-122B parámetros totales puede ejecutarse íntegramente en una GPU de consumo (Q80 en una RTX 4090 de 24 GiB) sin descargar expertos a RAM del sistema, manteniendo el 97,63% de la calidad BF16 en tareas de razonamiento y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) |
| Parametros totales | 80B (Q80/Q80T) o 122B (Q122/Q122T) |
| Parametros activos | 3B (Q80/Q80T) u 10B (Q122/Q122T) |
| Longitud de contexto | 262.144 tokens nativo; hasta 851.968 (Q80) y 1.572.864 (Q122) con YaRN |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), cuantizacion de expertos enrutados; KV cache cuantizada para contexto largo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 3 shards (Q80T) o 6 shards (Q122T) |
| Tamano del repo | 121,3 GB totales (los cuatro checkpoints) |
| Tamano de pesos | 19,32 GiB (Q80), 33,72 GiB (Q122), 20,47 GiB (Q80T), 39,07 GiB (Q122T) |

## Arquitectura y entrenamiento

Los modelos base son MoE con 48 capas de texto. Q80/Q80T derivan de Qwen3-Next-80B-A3B (80B totales, 3B activos, hidden size 2.048, 512 expertos enrutados con 10 activos por token, 16 query heads y 2 KV heads). Q122/Q122T derivan de Qwen3.5-122B-A10B (122B totales, 10B activos, hidden size 3.072, 256 expertos con 8 activos por token, 32 query heads y 2 KV heads). Moiré aplica cuantización EXL3 a las matrices de expertos, comprimiendo de 154,62 GiB a 19,71 GiB en Q80 y de 231,93 GiB a 30,80 GiB en Q122 (BF16 a EXL3).

Los checkpoints thinking (Q80T, Q122T) incorporan adaptadores de ajuste: Q80T carga una cabeza de salida rank-16 separada desde `head/`, mientras que Q122T incluye el adaptador fusionado en sus seis shards. Q80T corresponde a la variante RFT4-CE y Q122T a Step46, indicando procesos de ajuste con refuerzo y SFT respectivamente sobre los modelos base Thinking. El repositorio no detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto con modo razonamiento (thinking) en las variantes T.
- Razonamiento matemático y de sentido común (AIME, GPQA, MMLU-Pro evaluados).
- Generación de código (LiveCodeBench, HumanEval, MBPP).
- Recuperación en contexto muy largo: hasta 1,57M tokens con YaRN y KV cache cuantizada.
- Soporte de contexto largo con decodificación eficiente en una sola GPU.
- Capacidades multilingües: no detalladas en la información disponible.
- Tool calling y function calling: no documentado explícitamente en la información disponible.
- Agentes y razonamiento multi-paso: no documentado explícitamente.

## Casos de uso

- Análisis de documentación extensa en una sola GPU: Q122 permite procesar hasta 1,57M tokens con recuperación verificada (1.572.352 tokens en L40S), adecuado para auditoría de contratos, expedientes o bases de código completas sin fragmentación.
- Razonamiento matemático y científico en local: los checkpoints T alcanzan 86,67% en AIME (Q80T) y 90,00% (Q122T) con presupuesto de 48K tokens, útil para resolución de problemas en entornos sin acceso a API externa.
- Generación de código asistida: Q122T obtiene 68,68% en LiveCodeBench a 64K tokens, viable para asistentes de programación integrados en IDE con GPU dedicada.
- Evaluación de modelos en investigación: el repositorio incluye resultados JSON (`long-context/results.json`, `evaluation/paired.json`) y scripts de demo, facilitando la reproducción de experimentos de cuantización MoE.
- Despliegue en estación de trabajo con RTX 4090: Q80 cabe en 24 GiB con 25 MiB de margen y decodifica a 165,97 tokens/s en prompts cortos, apto para prototipado rápido de aplicaciones de razonamiento.
- Servicio de contexto largo en servidor L40S: Q122 ocupa 43,57 GiB de pico con 149,85 tokens/s de decodificación en prompts cortos, adecuado para pipelines de análisis documental en producción.

## Benchmarks y rendimiento

| Modelo | GPU | Tokens recuperados | Decode corto | Memoria pico |
|---|---|---:|---:|---:|
| Q80 | RTX 4090 (24 GiB) | 851.944 | 165,97 tok/s | 23,976 GiB |
| Q122 | L40S | 1.572.352 | 149,85 tok/s | 43,570 GiB |

| Modelo | RULER 512K | MMLU-Pro | GPQA | AIME | LiveCodeBench |
|---|---:|---:|---:|---:|---:|
| Q122T 32K | — | 87,81 | 82,32 | 88,33 | 64,29 |
| Q122T 48K | — | 87,81 | 83,84 | 90,00 | 67,58 |
| Q122T 64K | — | 87,81 | 83,84 | 90,00 | 68,68 |
| Q80T 32K | — | 81,82 | 71,72 | 78,33 | 47,25 |
| Q80T 48K | — | 81,82 | 71,72 | 86,67 | 50,00 |
| Q80T 64K | — | 81,82 | 71,72 | 86,67 | 50,00 |
| Q122 (contexto largo) | 79,74% (BF16: 81,15%) | — | — | — | — |

Q122 retuvo el 97,63% de la puntuación BF16 en promedio en MMLU-Pro, GPQA y AIME. Q80 resolvió 147/164 problemas de HumanEval y 229/257 de MBPP (BF16: 153 y 227). En evaluación emparejada de 1.441 preguntas a 32K, Q80T respondió 39 preguntas menos correctas que su BF16 (75,92% vs 78,63%) y Q122T 8 menos (84,11% vs 84,66%).

## Requisitos de hardware

- VRAM para inferencia: 19,32 GiB (Q80), 33,72 GiB (Q122), 20,47 GiB (Q80T), 39,07 GiB (Q122T) en pesos EXL3.
- GPU recomendadas: RTX 4090 (Q80 cabe en 24 GiB con 25 MiB de margen), L40S (Q122 con 43,57 GiB de pico), H100 para ejecuciones sharded.
- Cabe en GPU de consumo: Q80 y Q80T en RTX 4090; Q122 y Q122T requieren GPU profesional o múltiples GPUs.
- Opciones de despliegue: ExLlamaV3 (exllamav3) por el formato EXL3; el repositorio incluye `release/demo.py` para las configuraciones thinking.
- Throughput estimado: 165,97 tokens/s (Q80, RTX 4090) y 149,85 tokens/s (Q122, L40S) en decodificación con prompts cortos.
- Para contexto largo (851K/1,57M) se requiere escalado YaRN y KV cache cuantizada, con configuraciones documentadas en `long-context/README.md`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moiré Q80T | 80B / 3B activos | 262.144 | Apache 2.0 | Hugging Face (este repo) |
| Moiré Q122T | 122B / 10B activos | 262.144 | Apache 2.0 | Hugging Face (este repo) |
| Qwen3-Next-80B-A3B-Thinking (BF16) | 80B / 3B activos | 262.144 | Apache 2.0 | Hugging Face |
| Qwen3.5-122B-A10B (BF16) | 122B / 10B activos | 262.144 | Apache 2.0 | Hugging Face |

Los checkpoints Moiré ofrecen entre 6,35x y 7,85x de compresión frente a los BF16 originales, a costa de una pérdida de calidad medida (2,71 puntos porcentuales en Q80T a 32K y 0,56 en Q122T). No se dispone de comparativa con otras cuantizaciones (GGUF, AWQ, GPTQ) en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad frente a BF16: Q80T responde 39 preguntas menos correctas de 1.441 a 32K; Q122T pierde 1,41 puntos en RULER 512K respecto a BF16.
- En RULER 512K, Q122 muestra caídas notables en tareas concretas: palabras frecuentes -33,33 pp, seguimiento de variables -20 pp, palabras comunes -15 pp.
- El contexto largo (851K/1,57M) requiere YaRN y KV cache cuantizada; sin esa configuración la ventana efectiva es de 262.144 tokens.
- Requiere ExLlamaV3 para cargar los pesos EXL3; no es compatible con llama.cpp, vLLM u otros runtimes estándar sin conversión.
- Los checkpoints thinking son previews: Q80T necesita la cabeza rank-16 separada en `head/`, y Q122T lleva el adaptador fusionado; el manejo incorrecto puede degradar la salida.
- Idiomas soportados no documentados en la información disponible; no se garantiza cobertura multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero los modelos base Qwen pueden tener términos adicionales que conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MaskYuan/Q80T-Q122T-Preview
- Checkpoint Q80: https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/tree/main/long-context/Q80
- Checkpoint Q122: https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/tree/main/long-context/Q122
- Checkpoint Q80T (RFT4-CE): https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/tree/main/release/Q80T-RFT4-CE
- Checkpoint Q122T (Step46): https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/tree/main/release/Q122T-Step46
- Configuración de contexto largo: https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/blob/main/long-context/README.md
- Configuración de contexto largo (chino): https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/blob/main/long-context/README.zh.md
- Demo: https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/blob/main/release/demo.py
- Resultados de contexto largo (JSON): https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/blob/main/long-context/results.json
- Notas de evaluación (chino): https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/blob/main/evaluation/README.zh.md
- Resultados emparejados (JSON): https://huggingface.co/MaskYuan/Q80T-Q122T-Preview/blob/main/evaluation/paired.json
- Modelo base Qwen3-Next-80B-A3B-Thinking: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Modelo base Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
