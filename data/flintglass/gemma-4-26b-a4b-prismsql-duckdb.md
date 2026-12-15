# flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB` es un ajuste fino mediante LoRA SFT (r=32) del modelo `google/gemma-4-26b-a4b-it`, desarrollado por Flintglass Labs. El modelo está especializado en generación de SQL analítico (OLAP) para DuckDB, entrenado exclusivamente sobre el corpus sintético `flintglass/PrismSQL-DuckDB-Hard-Corpus`, que cubre 14 dominios analíticos con verificación de ejecución sobre doble snapshot de base de datos.

El modelo se distribuye en BF16 con licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. La relevancia de este ajuste reside en que mejora la tasa de éxito de ejecución en SQL DuckDB frente a su modelo base (47,60 % frente a 45,20 % en Both-DB Exec Pass@1), manteniendo un número medio de tokens generados ligeramente inferior (232,3 frente a 235,0).

El identificador del modelo indica una arquitectura MoE con 26B de parámetros totales y 4B activos, aunque el autor no publica especificaciones detalladas de arquitectura, contexto ni cuantizaciones en la model card. Existe una versión GGUF publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere MoE con 26B totales y 4B activos, sin confirmar en la model card) |
| Parametros totales | no disponible (el identificador del modelo indica 26B) |
| Parametros activos | no disponible (el identificador del modelo indica 4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio principal; existe una version GGUF publicada por el autor |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA con rango r=32 del modelo base `google/gemma-4-26b-a4b-it`. El entrenamiento se realizó exclusivamente sobre el corpus `flintglass/PrismSQL-DuckDB-Hard-Corpus`, un conjunto de datos 100 % sintético de SQL analítico OLAP para DuckDB, con verificación de ejecución sobre doble snapshot y cobertura de 14 dominios analíticos de entrenamiento.

El corpus fue generado mediante un pipeline oráculo de ejecución dual con dos modelos (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) bajo licencia Apache-2.0. Los splits de entrenamiento, validación y test emplean dominios analíticos estrictamente disjuntos. El checkpoint seleccionado corresponde a la época 2, elegido exclusivamente sobre `validation.jsonl` (300 tareas, mejor Both-DB Pass@1 de validación: 42,67 %). No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas adicionales como RLHF o DPO.

## Capacidades

- Generación de SQL analítico (OLAP) para el motor DuckDB, con énfasis en consultas complejas.
- Generación de texto conversacional y completado de secuencias (pipeline text-generation).
- Manejo de casos límite en SQL: valores NULL, empates, denominadores cero, particiones vacías y fechas en frontera, según la evaluación del autor.
- Ejecución verificada contra doble snapshot de base de datos (snapshot visible y snapshot oculto de casos límite).
- Soporte multilingüe: únicamente inglés según los metadatos del modelo.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso autónomo, visión ni audio en la información disponible.

## Casos de uso

- Generación de consultas analíticas en DuckDB: el modelo traduce preguntas en lenguaje natural a SQL OLAP ejecutable, con entrenamiento específico en casos límite (NULLs, empates, denominadores cero), lo que reduce errores en consultas de agregación y particionado.
- Asistentes de BI y análisis de datos: integrado en herramientas de business intelligence para que analistas no técnicos formulen consultas sobre tablas DuckDB sin escribir SQL manualmente.
- Pipelines de validación de SQL en CI/CD: el modelo puede generar consultas candidatas que se ejecutan contra snapshots de prueba para verificar corrección antes de desplegarlas en producción.
- Enriquecimiento de catálogos de datos: generación automática de consultas de ejemplo y documentación SQL a partir de esquemas de tablas en DuckDB.
- Automatización de informes periódicos: producción de consultas OLAP parametrizadas para informes recurrentes sobre datos analíticos, aprovechando la ventana de contexto del modelo base (no disponible en la model card).
- Educación y formación en SQL analítico: generación de consultas de referencia y explicaciones sobre patrones OLAP complejos en DuckDB para entornos de aprendizaje.
- Migración de consultas entre dialectos SQL: uso del modelo para reescribir consultas hacia el dialecto DuckDB, aunque el entrenamiento se centra en generación desde lenguaje natural.

## Benchmarks y rendimiento

Evaluación sobre `PrismSQL-DuckDB-Hard` (`hard_test`, n = 500 tareas / 1.000 snapshots DuckDB, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=512`, ejecución real aislada de DuckDB contra snapshot visible y snapshot oculto de casos límite:

| Modelo | Both-DB Exec Pass@1 ↑ | Sample DB Exact ↑ | Valid SQL Rate ↑ | Avg Tokens |
|---|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB` (Ep 2) | **47,60 %** (+2,40 pts) | **67,60 %** | **63,60 %** | **232,3** (-1,1 %) |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 45,20 % | 62,20 % | 60,20 % | 235,0 |
| `Gemma-4-31B-IT` (`google/gemma-4-31b-it`) | 64,60 % | 74,20 % | 86,20 % | 223,2 |
| `Qwen3.8-27B` (`qwen/qwen3.8-27b`) | 56,00 % | 65,60 % | 84,20 % | 237,4 |
| `GPT-OSS-120B` (`openai/gpt-oss-120b`) | 53,40 % | 60,80 % | 71,20 % | 326,3 |
| `DeepSeek-V3.2` (`deepseek/deepseek-v3.2`) | 52,20 % | 63,00 % | 82,00 % | 238,9 |
| `Qwen3.6-35B-A3B` (`qwen/qwen3.6-35b-a3b`) | 46,80 % | 54,60 % | 77,80 % | 257,9 |

Los baselines de modelos frontera fueron evaluados zero-shot sin ajuste sobre este corpus. El ajuste mejora al modelo base en 2,40 puntos en Both-DB Exec Pass@1 y 5,40 puntos en Sample DB Exact, con una reducción del 1,1 % en tokens medios generados.

## Requisitos de hardware

- El modelo se distribuye en BF16 (tamaño del repositorio: 51,6 GB), lo que implica requisitos de VRAM elevados para inferencia en precisión completa; no se publica una estimación de VRAM en la model card.
- No se especifican GPU recomendadas ni modelos concretos (A100, H100, RTX 4090) en la información disponible.
- La existencia de una versión GGUF publicada por el autor permite despliegue en GPU de consumo mediante cuantización, pero no se detallan los niveles de cuantización ni los requisitos de VRAM asociados.
- Opciones de despliegue: no disponibles en la información proporcionada; la versión GGUF sugiere compatibilidad con runtimes que consumen ese formato (llama.cpp, Ollama), sin confirmación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Both-DB Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB` | 26B totales / 4B activos (según identificador) | no disponible | 47,60 % | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B totales / 4B activos (según identificador) | no disponible | 45,20 % | no disponible en la información | Hugging Face |
| `google/gemma-4-31b-it` | 31B (según identificador) | no disponible | 64,60 % | no disponible en la información | Hugging Face |
| `qwen/qwen3.8-27b` | 27B (según identificador) | no disponible | 56,00 % | no disponible en la información | Hugging Face |
| `qwen/qwen3.6-35b-a3b` | 35B totales / 3B activos (según identificador) | no disponible | 46,80 % | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Entrenamiento 100 % sintético: el corpus `PrismSQL-DuckDB-Hard-Corpus` es completamente sintético, por lo que el rendimiento en esquemas y consultas del mundo real puede diferir del evaluado.
- Sesgo de dominio: el ajuste cubre 14 dominios analíticos de entrenamiento; consultas fuera de esos dominios o dialectos SQL distintos de DuckDB no están cubiertas por el entrenamiento.
- Idioma: soporte únicamente en inglés según los metadatos; no se garantiza rendimiento en otros idiomas.
- Tasa de validez SQL del 63,60 %: más de un tercio de las generaciones no producen SQL válido en el conjunto de evaluación, lo que exige validación y reintentos en producción.
- Brecha frente a modelos mayores: el modelo base Gemma-4-31B-IT alcanza 64,60 % de Both-DB Exec Pass@1 frente al 47,60 % de este ajuste, por lo que en tareas de máxima precisión puede ser preferible un modelo de mayor tamaño.
- Evaluación zero-shot de baselines: los modelos frontera comparados no fueron ajustados sobre el corpus, lo que limita la comparación directa en condiciones equivalentes de especialización.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base `google/gemma-4-26b-a4b-it` tiene su propia licencia que debe verificarse antes de uso comercial.
- Riesgo de alucinación en SQL: como todo modelo generativo, puede producir consultas sintácticamente válidas pero semánticamente incorrectas; se recomienda ejecución verificada contra snapshots antes de usar en producción.
- No se documentan limitaciones específicas de contexto, sesgos demográficos ni caveats adicionales en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
