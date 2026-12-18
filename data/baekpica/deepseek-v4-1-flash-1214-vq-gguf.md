# Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-VQ-GGUF es una cuantización vectorial (VQ) en formato GGUF del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario Baekpica. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidad multimodal image-text-to-text, ventana de contexto de 1.048.576 tokens y soporte para inglés, chino y coreano. La conversión aplica una receta de tres etapas (base VQ, iVQ con codebooks ponderados por calibración y hVQ con realimentación de error estilo GPTQ/GPTVQ) que comprime los expertos enrutados a aproximadamente 1,6 bits por peso.

El resultado es un GGUF de 113.556.639.424 bytes distribuido en 40 partes, con un sidecar de visión y tablas Engram, pensado para ejecutarse en una única DGX Spark (GB10) mediante el runtime ds4-dfm-rs, o alternativamente con ds4-server. Es relevante porque permite servir un MoE de contexto de un millón de tokens y capacidades de visión en hardware de escritorio con aceleración CUDA, algo inviable con los pesos originales en FP4/FP8.

Se trata de una release experimental de bajo bit: las métricas publicadas miden fidelidad teacher-forced respecto al modelo original, no precisión en tareas ni calidad de muestreo. El modelo se publica bajo licencia MIT y la conversión mantiene la arquitectura, tokenizador y código de inferencia de referencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal image-text-to-text, con torres MTP de borrador para decodificación especulativa y tablas Engram |
| Parametros totales | 485.283.840 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF híbrido: esqueleto q4_K, expertos enrutados en VQ de 8 dimensiones con codebook E4M3 por capa (13 bits K=8192 en capas 0-13; 12 bits K=4096 en capas 14-39), ganancia F16 por fila; ~1,6 bits por peso en expertos enrutados |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (40 partes, 113.556.639.424 bytes) + sidecar de visión + tablas Engram + SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE multimodal con 40 capas (según la asignación de bits descrita: capas 0-13 y 14-39), 384 expertos enrutados por capa, tablas Engram, torres MTP (multi-token prediction) para decodificación especulativa y un módulo de visión separado (vision.py). El checkpoint original se distribuye en FP4/FP8 y esta conversión preserva `config.json`, el tokenizador y el código de inferencia de referencia (`model.py`, `kernel.py`, `engram.py`, `vision.py`) de forma byte-idéntica.

La cuantización se aplica en tres etapas. Primero, una base VQ con la receta `vq8sh14-q4k-mtpnative` de YoungAi: esqueleto q4_K, tres torres MTP de borrador y expertos enrutados divididos en vectores de 8 pesos a lo largo de cada fila, cada uno reemplazado por uno de K codewords compartidos por capa (K=8192 en las capas 0-13, K=4096 en las 14-39). Segundo, iVQ: se ejecuta el checkpoint sobre un conjunto de calibración y se ponderan los codebooks, la asignación y las ganancias por fila según la energía de entrada por canal (Lloyd ponderado). Tercero, hVQ: con los codebooks fijos, se reajustan los índices y ganancias con realimentación de error GPTQ/GPTVQ a través de la correlación de entrada (`t = 1`, damping 0, shrink de expertos raros a 4.096 tokens), asignando bloques de 8 columnas en orden con la métrica 8×8 del bloque.

El conjunto de calibración, heredado sin cambios de la release 1017, consta de 3.095 secuencias y 3.653.893 tokens de web, matemáticas, código, chat multilingüe, razonamiento, tool calls DSML, SWE, programación competitiva y finanzas de contexto largo. El esqueleto q4_K, las torres MTP, normas, routers, sidecar de visión y tablas Engram no se modifican en la fase de calibración.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 1.048.576 tokens.
- Procesamiento multimodal image-text-to-text mediante el sidecar de visión.
- Tool calling y function calling, con llamadas a herramientas en paralelo (según la model card del modelo base, 1214 usa paralelismo para reducir rondas de tool calls).
- Razonamiento agéntico y multi-paso orientado a tareas de terminal, SWE y automatización de escritorio.
- Matemáticas y razonamiento científico de nivel investigación (los benchmarks del modelo base incluyen THU-ResearchMath).
- Decodificación especulativa nativa mediante tres torres MTP de borrador.
- Capacidades multilingües en inglés, chino y coreano.
- Modo de razonamiento extendido (etiquetas think) según la model card del modelo base.

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo base reporta 61,1 en Terminal-Bench 4.1 y 46,5 en Terminal-Bench Science 0.1; con tool calling y 1M de contexto puede ejecutar sesiones largas de shell, depuración y scripting en una DGX Spark.
- Ingeniería de software agéntica (SWE): con 13,1 en SWE-sweep del modelo base y contexto de un millón de tokens, es adecuado para recorrer repositorios completos, aplicar parches y validar con herramientas en pipelines de CI/CD.
- Automatización de escritorio: OSWorld V2.1 (subconjunto offline) reporta 83,3 en el modelo base; el modelo puede controlar interfaces gráficas mediante tool calls y visión.
- Análisis de documentos y finanzas de contexto largo: la ventana de 1.048.576 tokens permite procesar informes extensos, contratos o series financieras en una sola pasada sin troceado.
- Atención al cliente multilingüe: soporte de conversaciones multi-turno en inglés, chino y coreano con contexto largo y llamadas a herramientas para consultar sistemas internos.
- Investigación matemática y científica asistida: 65,7 en THU-ResearchMath en el modelo base; útil para derivaciones, verificación simbólica y exploración de hipótesis con razonamiento extendido.
- Asistente multimodal de imagen y texto: el pipeline image-text-to-text y el sidecar de visión permiten describir, analizar y razonar sobre imágenes dentro de flujos de trabajo textuales.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a mediciones de DeepSeek sobre los pesos originales del modelo base (no de esta conversión):

| Benchmark (modelo base, pesos originales) | 1214 | 1017 |
|---|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 |
| SWE-sweep | 13,1 | 4,9 |
| OSWorld V2.1 (subconjunto offline) | 83,3 | 74,9 |
| THU-ResearchMath | 65,7 | 42,7 |

No se han publicado resultados de benchmarks de esta cuantización VQ/hVQ; la model card indica explícitamente que las métricas de la conversión describen fidelidad teacher-forced respecto al modelo FP4/FP8 original, no precisión en tareas ni calidad de muestreo.

## Requisitos de hardware

- VRAM estimada: el GGUF ocupa 113.556.639.424 bytes (~105,8 GiB) en 40 partes; se requiere memoria unificada o VRAM suficiente para cargar ese tamaño más el sidecar de visión y las tablas Engram.
- Hardware objetivo: una DGX Spark (GB10) con CUDA, según la model card; el runtime ds4-dfm-rs está diseñado para ese equipo.
- GPU recomendadas: DGX Spark / GB10; no se documentan pruebas en A100, H100 ni RTX 4090, y el tamaño del modelo supera la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: ds4-dfm-rs (CUDA, DGX Spark) y ds4-server de YoungAi, que lee el mismo layout; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card señala que la release aún no se ha servido en una DGX Spark y que el rendimiento está por medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-VQ-GGUF (esta) | 485.283.840 (metadatos Hub) | 1.048.576 | MIT | GGUF VQ/hVQ (~1,6 bits en expertos) | Release experimental, runtime ds4-dfm-rs |
| DeepSeek-V4.1-Flash-1017-hVQ-GGUF | no disponible | 1.048.576 | MIT | GGUF hVQ | Mismo layout, receta y runtime; pesos de 1017 |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | 1.048.576 | no disponible | FP4/FP8 | Pesos de referencia del modelo base |
| DeepSeek-V4.1-Flash-1017 (original) | no disponible | 1.048.576 | no disponible | FP4/FP8 | Checkpoint anterior con benchmarks inferiores en terminal y matemáticas |

## Limitaciones y advertencias

- Release experimental de bajo bit: los expertos enrutados están a ~1,6 bits por peso; la fidelidad teacher-forced no garantiza precisión en tareas ni calidad de salida muestreada.
- El rendimiento en DGX Spark (velocidad y comportamiento de servicio) no se ha medido todavía.
- Los benchmarks publicados son de DeepSeek sobre los pesos originales, no de esta cuantización.
- Idiomas limitados a inglés, chino y coreano; no se documenta soporte para español.
- Riesgo de alucinación y sesgos no evaluados en la model card; no hay análisis de sesgos publicado.
- El despliegue depende de runtimes específicos (ds4-dfm-rs, ds4-server); no se ofrece integración con ecosistemas estándar como vLLM o llama.cpp.
- La licencia MIT se declara en el repositorio de la conversión; conviene verificar las condiciones del modelo base de DeepSeek antes de uso comercial.
- Los parámetros totales reportados por el Hub (485.283.840) no coinciden con el tamaño del GGUF (113,5 GB), lo que sugiere que el metadato puede ser incompleto o referirse a otra magnitud; no hay dato de parámetros activos.

## Enlaces

- Hugging Face: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release 1017 hVQ: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1017-hVQ-GGUF
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- Receta (RECIPE.md): https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF/blob/main/RECIPE.md
- Discusiones de la comunidad: https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF/discussions
