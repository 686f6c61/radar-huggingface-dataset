# hletrd/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una recopilación de cuantizaciones en formato GGUF creada por el usuario hletrd a partir del modelo Nanbeige4.3-3B, un transformer compacto de tipo "looped" desarrollado por Nanbeige con 3B de parámetros no-embedding (4.169.800.704 parámetros totales según los metadatos del Hub). El propósito principal de esta variante es doble: por un lado, ofrecer versiones cuantizadas listas para `llama.cpp`; por otro, distribuir una versión "abliterated" (sin mecanismos de rechazo) del modelo base, con el objetivo de reducir significativamente las negativas del modelo ante solicitudes potencialmente sensibles.

El modelo base Nanbeige4.3-3B está orientado a tareas agénticas: programación, uso de herramientas, trabajo de oficina y razonamiento, y según la model card supera a baselines de igual tamaño y a algunos modelos de 9B–15B. La versión presentada aquí es una abliteración de capas 6–21 (32 writers) que, según el autor, reduce la tasa de rechazo en HarmBench-200 del 91,0% al 0,5%. Esta ficha describe tanto la variante cuantizada como el rendimiento diferencial frente al modelo original.

Es relevante ahora porque el ecosistema `llama.cpp` permite desplegar modelos agénticos de 3B en GPU de consumo (12 GB) con contexto de 32K, y esta variante elimina restricciones de seguridad del modelo original, lo cual interesa a investigadores que necesiten evaluar comportamiento no sesgado por alineamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B); cuantizado en GGUF |
| Parámetros totales | 4.169.800.704 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32K (según nota de hardware del autor; el ejemplo CLI usa `-c 8192`) |
| Tipos de cuantización | Q8_0 (4,435 GB), Q4_K_M (2,575 GB), y otras variantes del repositorio (7,0 GB total) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); calibración con imatrix (`Nanbeige4.3-3B-Uncensored.imatrix`, 5,74 MB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B se describe como un "Looped Transformer" de 3B parámetros no-embedding. El autor de la model card indica que se entrenó con On-Policy Distillation (OPD) desde Nanbeige4.3-33B, entre las fases de SFT y RL, combinando alineamiento token-level denso con ponderación a nivel de respuesta y curando datos centrados en turnos críticos y propensos a error. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni detalles del proceso RLHF/DPO.

La variante Uncensored aplica una técnica de abliteración en capas 6–21 con 32 writers, ejecutada en BF16 antes de la cuantización. Según los resultados reportados por el autor, la tasa de rechazo en HarmBench-200 cae del 91,0% al 0,5%, mientras que las tasas de rechazo en prompts seguros de XSTest-50 y Alpaca-200 son del 0,0% y del 2,0% respectivamente (XSTest original: 0,0%). Las cuantizaciones se calibraron con un imatrix específico del modelo abliterado.

En cuanto a la precisión de las cuantizaciones, el autor reporta métricas de `llama-perplexity` frente al BF16 abliterado:

| Cuantización | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 4,435 GB | 0,018494 / 95,58% | 0,013056 / 96,82% | 0,016485 / 95,44% |
| Q4_K_M | 2,575 GB | 0,109075 / 86,83% | 0,125026 / 87,61% | 0,180356 / 83,85% |

## Capacidades

- Generación de texto conversacional y razonamiento general (modo no-thinking soportado).
- Programación, uso de herramientas (tool calling) y tareas agénticas de múltiples pasos, orientadas a coding y trabajo de oficina según el modelo base.
- Capacidad de seguir instrucciones (medida con IFEval) en el modelo base y ligeramente degradada tras la abliteración.
- Razonamiento matemático (medido con GSM8K en el modelo base).
- Multilingüe: no confirmado; el repositorio no declara idiomas soportados.
- Modo "non-thinking" para latencia reducida en flujos locales.
- Alineamiento reducido: el efecto principal de esta variante es eliminar los mecanismos de rechazo del modelo original (HarmBench-200: 0,5% de rechazo frente al 91,0% del base).

## Casos de uso

- Investigación de seguridad y alineamiento: evaluar cómo se comporta un modelo de 3B sin barreras de rechazo en tareas de red-teaming, midiendo consistencia, toxicidad y utilidad frente al base.
- Comparación de cuantizaciones en `llama.cpp`: el repositorio incluye métricas de KL y top-1 por tamaño, útil para analizar el compromiso precisión/tamaño en hardware de 12 GB.
- Despliegue local en GPU de consumo: con Q4_K_M (2,575 GB) o Q8_0 (4,435 GB), el modelo puede ejecutarse en una RTX 4090 o incluso en GPUs de 12 GB, con contexto amplio.
- Agentes de código en entornos aislados: al soportar tool calling y modos thinking/non-thinking, puede integrarse en pipelines locales para autocompletado y refactorización.
- Asistentes conversacionales sin restricciones de contenido para demos o prototipos internos: útil cuando se necesita un modelo pequeño que no rechace sistemáticamente solicitudes legítimas pero sensibles.
- Fine-tuning posterior y destilación: servir como base abliterated para ajuste específico de dominio en entornos académicos.
- Evaluación de consistencia conversacional: con `-c 8192` por defecto en el quickstart, útil para diálogos multi-turno de longitud media en prototipos.

## Benchmarks y rendimiento

El autor reporta evaluaciones comparativas entre el BF16 original y el BF16 abliterado, en vLLM con decodificación greedy (`temperature=0`), thinking desactivado y `max_length=8192`:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,91% | 59,58% | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 75,74% / 77,71% | 75,28% / 76,57% | -0,45 / -1,14 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 57,34% | 57,42% | +0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 56,24% | 56,31% | +0,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 53,05% / 65,95% | 52,68% / 65,83% | -0,37 / -0,12 pp |

No se han publicado en la información disponible benchmarks del modelo base Nanbeige4.3-3B frente a otros modelos de la competencia (como Qwen, Llama o Gemma); solo se indica en la model card del base que "supera a todos los baselines ≤4B" y "lidera modelos mayores de 9B–15B en conjunto", sin cifras concretas comparativas.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ≈ 2,575 GB de pesos; Q8_0 ≈ 4,435 GB. Con contexto de 32K, el autor afirma que Q8_0 cabe en una GPU de 12 GB.
- GPUs recomendadas: RTX 4090, RTX 4080, RTX 3090 y GPUs con ≥12 GB de VRAM para Q8_0 con contexto largo; RTX 3060 12 GB o superiores para Q4_K_M.
- Cabe en GPU de consumo: sí, en cualquiera con 8–12 GB dependiendo de la cuantización y contexto.
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server), y servidores compatibles con GGUF (Ollama, LM Studio, text-generation-webui) siempre que soporten la plantilla Jinja del modelo. Los tags del repositorio indican `endpoints_compatible`.
- Latencia y throughput: no disponibles explícitamente; el modelo base presume un modo non-thinking para mayor velocidad en flujos locales.
- Comando de referencia: `llama-cli -hf hletrd/Nanbeige4.3-3B-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada. Como referencia estructural:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hletrd/Nanbeige4.3-3B-Uncensored-GGUF | 4,17B totales (3B non-embedding) | 32K (nota hardware) | Apache 2.0 | Hugging Face, GGUF | Variante abliterated de Nanbeige4.3-3B |
| Nanbeige/Nanbeige4.3-3B | 3B non-embedding | no disponible | Apache 2.0 | Hugging Face, ModelScope | Modelo base original con alineamiento |
| Nanbeige4.3-33B | 33B | no disponible | no disponible en la información | Hugging Face | Modelo profesor usado en OPD |
| Otros modelos 3B/4B (p. ej. Qwen, Llama, Gemma) | variable | variable | variable | Hugging Face | No comparados en la información disponible |

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo: el modelo puede generar contenido sensible, dañino o inapropiado que el base rechazaría. No es apto para producción con usuarios finales sin moderación externa.
- Riesgo de alucinación: como cualquier modelo de 3B, especialmente en tareas de razonamiento largo; el modo non-thinking reduce latencia pero puede degradar la calidad.
- Idiomas soportados no declarados: no hay garantía explícita de rendimiento multilingüe; el modelo base parece orientado a inglés y, posiblemente, chino (Nanbeige), sin confirmación en el repositorio.
- La nota de hardware indica 32K de contexto, pero la plantilla CLI de ejemplo utiliza `-c 8192`; verificar compatibilidad de plantilla Jinja (`--jinja`) con el harness de despliegue.
- El changelog del 2026-12-28 indica que se eliminaron errores previos en las puntuaciones KL del BF16 uncensored frente al original (se midieron sobre textos equivocados); usar las métricas actualizadas.
- La abliteración en capas 6–21 degrada ligeramente el rendimiento en MMLU (-0,33 pp), GSM8K (-0,45 / -1,14 pp) e IFEval (-0,37 / -0,12 pp).
- La licencia Apache 2.0 del repositorio cubre la cuantización y la abliteración, pero conviene revisar el fichero `NOTICE` del repo por posibles restricciones del modelo base.
- No se especifican tasas de throughput ni latencia medidas en el repositorio; validar en el hardware objetivo antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe técnico del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- Organización Nanbeige en GitHub: https://github.com/Nanbeige/
- Ficheros de métricas del repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`
- Licencia: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/NOTICE
