# augen6/Qwen4-35B-A3B-LookAtMyQuant-11.4GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-11.4GB es una compilación cuantizada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba. Esta versión concreta la publica el usuario augen6 (los artefactos originales de la familia LookAtMyQuant aparecen bajo el identificador shinmegamiboson) y aplica el compilador de precisión mixta LookAtMyQuant seguido de una destilación proximal de razonamiento largo. El objetivo es comprimir los 69,0 GB de pesos del transformer original (111,0 GB contando la tabla n-gram de 160 millones de filas y el embedding de entrada) hasta unos 11,4 GB en memoria y 18,45 GB en disco.

El modelo resuelve el problema de ejecutar un MoE de 35B parámetros en hardware de consumo: cabe en Macs de 16 GB y en GPUs NVIDIA de 12-16 GB. La compresión se apoya en cuantización a ~2 bits por peso de experto enrutado, manteniendo mayor precisión en atención, proyecciones de estado recurrentes DeltaNet, expertos compartidos y buckets de tokens n-gram de alta frecuencia. Sobre esa base se aplica una destilación de razonamiento largo que ajusta normas, routers, compuertas críticas de estado, escalas de salida por fila y adaptadores residuales de rango 16 (~28 MB en total).

La relevancia actual está en que demuestra que un modelo MoE grande puede retener buena parte de su capacidad de razonamiento matemático y factual con menos de una sexta parte de la memoria del original, con una divergencia KL de 0,0922 nats por token frente al modelo de 16 bits en trazas de razonamiento de 0-16K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención y proyecciones de estado recurrentes DeltaNet (según la model card) |
| Parametros totales | 35B (heredado del nombre del modelo base; no se detalla en la información disponible) |
| Parametros activos | ~3B (A3B en el nombre del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible (se evalúan tareas de 8K-32K multi-hop, pero no se declara la ventana máxima) |
| Tipos de cuantizacion | Precisión mixta LookAtMyQuant: ~2 bits por peso de experto enrutado, mayor precisión en atención, DeltaNet, expertos compartidos y buckets n-gram; escalas empaquetadas en 16 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | Formato propio del runtime LookAtMyQuant (librería trellis); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con componentes de atención y proyecciones de estado recurrentes DeltaNet, según se desprende de la descripción del método de cuantización. La compilación LookAtMyQuant asigna precisión variable por componente: los pesos de expertos enrutados bajan a ~2 bits, mientras que atención, proyecciones de estado DeltaNet, expertos compartidos y buckets de tokens n-gram de alta frecuencia conservan más bits. La tabla n-gram de 160 millones de filas y el embedding de entrada se almacenan aparte (7,07 GB en disco en la versión v2 de 100M tokens contados) y no consumen RAM adicional.

Sobre esa base cuantizada se aplica una destilación proximal de razonamiento largo que entrena normas, routers, compuertas críticas de estado, escalas de salida por fila (plegadas en las escalas empaquetadas de 16 bits sin coste de bytes) y adaptadores residuales compactos de rango 16 (~28 MB). La model card no detalla el número de tokens de entrenamiento ni la composición del dataset de destilación, ni si hubo RLHF o DPO. Incluye un drafter especulativo de 4 bits de 51,9 MB que acelera la decodificación de forma sin pérdida (1,87 tokens por paso de verificación).

## Capacidades

- Generación de texto y razonamiento de varios pasos con modo de pensamiento largo (presupuesto de 14.336 tokens de thinking en las evaluaciones).
- Razonamiento matemático: resuelve problemas de competición (AIME 2024+2025, MATH-500 nivel 5) y álgebra simbólica.
- Razonamiento científico y factual: evaluación en GPQA Diamond y tareas de recall factual (PopQA, SimpleQA).
- Tareas multi-hop de contexto largo: auditoría y seguimiento de información en ventanas de 8K-32K tokens.
- Decodificación especulativa mediante drafter de 4 bits (51,9 MB) con 1,87 tokens por paso de verificación.
- Ejecución en Apple Silicon (MLX) y NVIDIA CUDA mediante el runtime LookAtMyQuant.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de visión o audio: no disponible.

## Casos de uso

- Razonamiento matemático en local: resolución de problemas de competición y álgebra paso a paso en un Mac de 16 GB o una GPU de 12-16 GB, aprovechando el modo de pensamiento largo y el 97,01% en MATH-500 nivel 5.
- Asistente de análisis científico: consultas sobre química, física y biología de nivel GPQA Diamond (68,75% de acierto) en estaciones de trabajo sin GPU de datacenter.
- Auditoría de documentos largos: seguimiento multi-hop en contextos de 8K-32K tokens, donde el modelo alcanza el 100% en la suite de evaluación, útil para revisión de contratos o informes extensos.
- Prototipado en portátiles Apple Silicon: uso del runtime MLX con 67,3 tokens/s en decodificación plana (M5 Max) para iterar sobre prompts y pipelines sin infraestructura cloud.
- Evaluación de cuantizaciones: referencia para medir el impacto de la compresión a 2 bits frente al modelo de 16 bits, con métricas de divergencia KL y precisión publicadas.
- Despliegue en GPUs de consumo: inferencia en tarjetas NVIDIA de 12-16 GB mediante el runtime CUDA, con 167,6 tokens/s en H100 como referencia de techo.
- Recuperación factual asistida: consultas sobre entidades raras (PopQA 25,6% tras la mejora v2) en aplicaciones de question answering donde el recall importa más que la latencia.

## Benchmarks y rendimiento

Evaluación sobre la suite de razonamiento largo de 263 ítems sin recorte (reasoning_effort="high", presupuesto de pensamiento de 14.336 tokens, mismos IDs de prompt y corrección simbólica para todos los modelos):

| Benchmark | Esta build (11,4 GB RAM) | Unsloth UD-IQ2_XXS (11,88 GB RAM) | Original 16 bits (69,0 GB RAM) |
|---|---:|---:|---:|
| AIME 2024 + 2025 (60 problemas, % acierto) | 71,67% | 65,00% | 78,33% |
| MATH-500 nivel 5 (67 problemas, % acierto) | 97,01% | 92,54% | 97,01% |
| GPQA Diamond (64 problemas, % acierto) | 68,75% | 62,50% | 71,88% |
| Multi-hop 8K-32K auditoría y seguimiento (72 ítems, % acierto) | 100,00% | 95,83% | 98,61% |
| Puntuación combinada 263 ítems (% acierto) | 85,17% | 79,85% | 87,07% |

Métricas adicionales de la model card:

| Métrica | Valor |
|---|---|
| Divergencia KL de siguiente token (0-16K trazas) | 0,0922 nats/token |
| Bucles de repetición | 13,1% (frente a 23,0% de UD-IQ2_XXS) |
| Recall factual PopQA + SimpleQA (300 ítems, tabla v2) | 28,7% (frente a 22,3% con v1) |
| PopQA entidades raras (tabla v2) | 25,6% (frente a 16,7% con v1; BF16: 26,7%) |

Velocidad de decodificación (single-stream, bs=1, suma de kernels por capa, no throughput de servidor):

| Hardware | Decodificación plana (tokens/s) | Con drafter de 51,9 MB (tokens/s) |
|---|---:|---:|
| NVIDIA H100 80 GB (CUDA) | 167,6 | 145,6 |
| Apple M5 Max (Metal / MLX) | 67,3 | 80,1 |

## Requisitos de hardware

- VRAM estimada: 11,4 GB en memoria para el modelo; 18,45 GB en disco incluyendo la tabla n-gram v2 de 7,07 GB.
- GPUs recomendadas: NVIDIA H100 80 GB como referencia de rendimiento (167,6 tokens/s); funciona en GPUs NVIDIA de 12-16 GB según la model card.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB (la model card cita 12-16 GB NVIDIA).
- Apple Silicon: cabe en Macs de 16 GB; 67,3 tokens/s en M5 Max con MLX.
- Opciones de despliegue: runtime LookAtMyQuant (pip install desde GitHub) con backend MLX para Apple Silicon y CUDA para NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de velocidad de decodificación; el drafter de 4 bits mejora el rendimiento en M5 Max (67,3 → 80,1 tokens/s) pero lo reduce en H100 (167,6 → 145,6 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Memoria | Contexto | Puntuación combinada (263 ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (11,4 GB) | 35B MoE (~3B activos) | 11,4 GB RAM / 18,45 GB disco | No disponible | 85,17% | No disponible | Hugging Face (augen6) |
| LookAtMyQuant 14,7 GB | 35B MoE | 14,7 GB RAM / 21,69 GB disco | No disponible | 88,59% | No disponible | Hugging Face (shinmegamiboson) |
| LookAtMyQuant 19,1 GB | 35B MoE | 19,1 GB RAM / 26,13 GB disco | No disponible | 90,11% | No disponible | Hugging Face (shinmegamiboson) |
| Unsloth UD-IQ2_XXS (GGUF) | 35B MoE | 11,88 GB RAM / 23,39 GB disco | No disponible | 79,85% | No disponible | Hugging Face (Unsloth) |
| Original 16 bits | 35B MoE | 69,0 GB RAM | No disponible | 87,07% | No disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La model card solo declara soporte de inglés; el rendimiento en otros idiomas no está evaluado.
- La cuantización a ~2 bits introduce degradación medible: la puntuación combinada baja de 87,07% (16 bits) a 85,17%, y la divergencia KL es de 0,0922 nats/token.
- El recall factual en entidades raras sigue por debajo del modelo de 16 bits (25,6% frente a 26,7% en PopQA), lo que implica mayor riesgo de alucinación en consultas sobre entidades poco frecuentes.
- Tasa de bucles de repetición del 13,1% en razonamiento largo, aunque inferior a la de UD-IQ2_XXS (23,0%).
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegar.
- Requiere el runtime propietario LookAtMyQuant; no hay formatos estándar (GGUF, safetensors) ni soporte confirmado en vLLM, llama.cpp u Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- El autor del repositorio (augen6) difiere del identificador de los artefactos originales de la familia (shinmegamiboson), lo que conviene tener en cuenta para trazabilidad.
- El drafter especulativo mejora la velocidad en Apple Silicon pero la reduce en H100 según los datos publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Build 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Build 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Split 5,3-13,5 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Split móvil 3,5-10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
