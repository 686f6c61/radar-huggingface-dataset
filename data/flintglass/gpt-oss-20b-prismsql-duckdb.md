# flintglass/GPT-OSS-20B-PrismSQL-DuckDB

## Resumen

`flintglass/GPT-OSS-20B-PrismSQL-DuckDB` es un ajuste fino (LoRA SFT, rango 32) del modelo `openai/gpt-oss-20b`, publicado por Flintglass Labs bajo licencia Apache-2.0. El modelo está especializado en generación de SQL analítico (text-to-SQL) para DuckDB, orientado a consultas OLAP que deben verificar su ejecución correcta contra instantáneas de base de datos duales.

El entrenamiento se realizó exclusivamente sobre el corpus sintético `flintglass/PrismSQL-DuckDB-Hard-Corpus`, compuesto por tareas de SQL OLAP verificadas por ejecución en DuckDB a lo largo de 14 dominios de entrenamiento. El objetivo es reducir errores de validez sintáctica y semántica en consultas analíticas complejas, incluyendo casos límite como NULLs, empates, denominadores cero, particiones vacías y fechas frontera.

Es relevante porque demuestra que un ajuste fino ligero sobre un modelo base de 20B puede superar en tareas de SQL analítico a modelos significativamente más grandes (Gemma-4-31B-IT, Qwen3.8-27B, GPT-OSS-120B, DeepSeek-V3.2) en el conjunto de evaluación declarado, con menor consumo de tokens por consulta. El modelo se distribuye en BF16 y en cuantizaciones GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `openai/gpt-oss-20b`; arquitectura MoE según el modelo base) |
| Parametros totales | no disponible (el recuento del hub no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF en `flintglass/GPT-OSS-20B-PrismSQL-DuckDB-GGUF` (tipos concretos no disponibles) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` y se ajusta mediante LoRA SFT con rango 32 (Tinker LoRA SFT). No se introduce una arquitectura nueva: se conserva la del modelo base y se especializa el comportamiento en generación de SQL analítico para DuckDB.

El dataset de entrenamiento es `flintglass/PrismSQL-DuckDB-Hard-Corpus`, 100% sintético, generado mediante un pipeline de oráculo de ejecución dual sobre DuckDB (con `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b` como generadores). Cada tarea se verifica ejecutando la consulta contra dos instantáneas de base de datos: una visible y otra oculta con casos límite (NULLs, empates, denominadores cero, particiones vacías y fechas frontera). El corpus cubre 14 dominios de entrenamiento y los splits de evaluación usan dominios estrictamente disjuntos. El checkpoint seleccionado (época 2) se eligió únicamente sobre `validation.jsonl` (300 tareas), con un mejor Both-DB Pass@1 de validación del 65,33%.

## Capacidades

- Generación de texto y SQL analítico (text-to-SQL) para DuckDB, orientado a consultas OLAP.
- Generación de consultas verificables por ejecución, con manejo explícito de casos límite (NULLs, empates, denominadores cero, particiones vacías, fechas frontera).
- Razonamiento multi-paso implícito en la construcción de consultas analíticas complejas.
- Conversacional, según el pipeline declarado (`text-generation`, `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada. El modelo base es de texto; no se declaran capacidades multimodales.

## Casos de uso

- Generación de consultas analíticas en DuckDB: el modelo convierte preguntas de negocio en SQL OLAP ejecutable, con una tasa de validez del 89,40% y Pass@1 dual-DB del 65,60% en el conjunto de evaluación declarado, lo que lo hace adecuado para pipelines de BI donde la consulta se valida antes de ejecutarse.
- Asistentes de análisis de datos integrados en notebooks o herramientas de BI: el modelo produce consultas más cortas (196,1 tokens de media frente a 263,6 del base), reduciendo latencia y coste en entornos interactivos.
- Validación y corrección de SQL existente: dado su entrenamiento con doble instantánea (visible y oculta con casos límite), puede emplearse para detectar consultas que fallan en escenarios de borde antes de desplegarlas en producción.
- Automatización de informes OLAP: generación de agregaciones, ventanas y particiones sobre tablas DuckDB para informes periódicos, aprovechando la cobertura de 14 dominios analíticos del corpus de entrenamiento.
- Integración en pipelines de CI/CD de datos: como generador de consultas candidatas que se ejecutan contra instantáneas de prueba, el modelo encaja en flujos de verificación automática de SQL antes de fusionar cambios.
- Evaluación comparativa de modelos text-to-SQL: sirve como referencia especializada frente a modelos generalistas más grandes, con un protocolo de evaluación reproducible (temperatura 0,0, 512 tokens máximos, ejecución real en DuckDB).
- Educación y prototipado de consultas analíticas: útil para generar ejemplos de SQL OLAP en DuckDB con casos límite documentados.

## Benchmarks y rendimiento

Evaluación en `PrismSQL-DuckDB-Hard` (`hard_test`, n = 500 tareas / 1.000 instantáneas DuckDB, 4 dominios no vistos), con temperatura 0,0 y 512 tokens máximos, ejecutando contra instantánea visible y oculta:

| Modelo | Both-DB Exec Pass@1 ↑ | Sample DB Exact ↑ | Valid SQL Rate ↑ | Avg Tokens |
|---|---:|---:|---:|---:|
| `flintglass/GPT-OSS-20B-PrismSQL-DuckDB` (entrenado, Ep 2) | 65,60% (+14,00 pts) | 77,40% | 89,40% | 196,1 (-25,6%) |
| `openai/gpt-oss-20b` (base sin ajustar) | 51,60% | 62,20% | 75,40% | 263,6 |
| `Gemma-4-31B-IT` | 64,60% | 74,20% | 86,20% | 223,2 |
| `Qwen3.8-27B` | 56,00% | 65,60% | 84,20% | 237,4 |
| `GPT-OSS-120B` | 53,40% | 60,80% | 71,20% | 326,3 |
| `DeepSeek-V3.2` | 52,20% | 63,00% | 82,00% | 238,9 |
| `Qwen3.6-35B-A3B` | 46,80% | 54,60% | 77,80% | 257,9 |

Nota del autor: los baselines frontier se evaluaron zero-shot sin ajuste fino sobre este corpus, y todos los splits proceden de dominios sintéticos disjuntos generados por el mismo pipeline de oráculo de ejecución dual. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 42,8 GB en BF16, lo que orienta a un despliegue en GPU con al menos ~40 GB de VRAM para BF16 completo; para cuantizaciones GGUF, consultar el repositorio `flintglass/GPT-OSS-20B-PrismSQL-DuckDB-GGUF`.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del repositorio, encajan A100 80GB, H100, L40S o configuraciones multi-GPU; no se confirma en la model card.
- ¿Cabe en consumer GPU?: no disponible en la información proporcionada; depende de la cuantización GGUF elegida.
- Opciones de despliegue: no se especifican en la model card. El pipeline es `text-generation` y los pesos están en safetensors y GGUF, por lo que son compatibles con motores estándar (vLLM, llama.cpp, Ollama, TGI) siempre que soporten la arquitectura del modelo base `openai/gpt-oss-20b`.
- Latencia y throughput estimados: no disponible en la información proporcionada. Como referencia indirecta, el modelo entrenado genera una media de 196,1 tokens por consulta frente a 263,6 del base, lo que reduce el coste por generación.

## Comparativa con modelos similares

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `flintglass/GPT-OSS-20B-PrismSQL-DuckDB` | 65,60% | 77,40% | 89,40% | 196,1 | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| `openai/gpt-oss-20b` (base) | 51,60% | 62,20% | 75,40% | 263,6 | no disponible en la información | Hugging Face |
| `Gemma-4-31B-IT` | 64,60% | 74,20% | 86,20% | 223,2 | no disponible en la información | no disponible |
| `Qwen3.8-27B` | 56,00% | 65,60% | 84,20% | 237,4 | no disponible en la información | no disponible |
| `GPT-OSS-120B` | 53,40% | 60,80% | 71,20% | 326,3 | no disponible en la información | no disponible |
| `DeepSeek-V3.2` | 52,20% | 63,00% | 82,00% | 238,9 | no disponible en la información | no disponible |
| `Qwen3.6-35B-A3B` | 46,80% | 54,60% | 77,80% | 257,9 | no disponible en la información | no disponible |

La comparativa se limita a la tarea de SQL analítico en DuckDB sobre el conjunto declarado; no hay datos de parámetros, contexto ni otros benchmarks en la información disponible para estos modelos.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado exclusivamente a SQL analítico en DuckDB; su rendimiento en otras tareas o dialectos SQL (PostgreSQL, MySQL, BigQuery) no está documentado.
- Idioma: solo inglés (`language: en`); no se declara soporte multilingüe.
- Entrenamiento 100% sintético: el corpus procede de un pipeline de oráculo de ejecución dual con modelos generadores; el propio autor advierte de la distribución sintética y de que los dominios de evaluación son disjuntos, lo que limita la generalización a esquemas y datos reales no vistos.
- Riesgo de alucinación: como todo modelo generativo de SQL, puede producir consultas sintácticamente válidas pero semánticamente incorrectas; la tasa de validez SQL es del 89,40%, por lo que un 10,60% de las consultas generadas no son válidas y requieren validación posterior.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base `openai/gpt-oss-20b` y del corpus de entrenamiento; no se detallan en la model card.
- Caveat de producción: el checkpoint se seleccionó sobre validación con 300 tareas; el conjunto de test tiene 500 tareas y 4 dominios no vistos, por lo que las métricas declaradas pueden no trasladarse a esquemas reales con distribuciones distintas.
- Metadatos del hub incompletos: no se declaran parámetros totales/activos, longitud de contexto ni tipos de cuantización concretos; el recuento de parámetros del hub no está verificado.
- Repositorio recién creado (0 descargas, 0 likes en la información disponible) y sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-DuckDB
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-DuckDB-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
