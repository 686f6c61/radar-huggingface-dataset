# flintglass/Gemma-4-26B-A4B-PrismPandas

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismPandas` es un ajuste fino mediante LoRA SFT (rango 64) del modelo `google/gemma-4-26b-a4b-it`, desarrollado por Flintglass Labs. Su especialidad es la generación de código analítico en Python con la librería `pandas`, orientado a tareas de manipulación de DataFrames, agregaciones, limpieza de datos y transformaciones complejas. El entrenamiento se realizó exclusivamente sobre el corpus sintético `flintglass/PrismPandas-Hard-Corpus`, verificado por ejecución real de código en Python.

El modelo parte de una arquitectura Gemma 4 con 26.000 millones de parámetros totales y 4.000 millones activos (esquema MoE, según el sufijo A4B del identificador base). El ajuste se publica en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF disponibles en un repositorio hermano. Su relevancia actual radica en que demuestra que un ajuste fino pequeño y especializado sobre un modelo generalista puede superar al modelo base en una tarea concreta —generación de código `pandas` ejecutable— con una reducción del 25,5% en tokens generados y una mejora de 9,4 puntos en tasa de éxito de ejecución.

El modelo está orientado exclusivamente a inglés y a generación de texto conversacional, con foco en flujos de análisis de datos y agentes de analítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma 4, sufijo A4B) |
| Parametros totales | 26B (según identificador del modelo base) |
| Parametros activos | 4B (según sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF (repo hermano `Gemma-4-26B-A4B-PrismPandas-GGUF`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26b-a4b-it`, un transformer con mezcla de expertos (MoE) de 26B parámetros totales y 4B activos. Sobre esa base se aplicó un ajuste fino LoRA con rango 64 (SFT) entrenado exclusivamente sobre el corpus `flintglass/PrismPandas-Hard-Corpus`, un conjunto 100% sintético con código `pandas` verificado por ejecución dual sobre dos DataFrames (visible y oculto con casos límite: NaN, empates, grupos vacíos, denominadores cero, fechas límite) repartido en 14 dominios analíticos. El checkpoint seleccionado corresponde a la época 1, elegida por mejor Pass@1 en validación (300 tareas, 75,00% Both-DF Pass@1).

La innovación técnica principal no está en la arquitectura sino en el pipeline de datos: el corpus se generó con un oráculo de ejecución de `pandas` usando dos modelos (Gemma-4-26B-A4B-IT y GPT-OSS-120B), y la evaluación se realiza ejecutando el código generado contra DataFrames ocultos con casos límite, lo que penaliza soluciones que solo funcionan en la muestra visible. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de código Python con `pandas` para análisis de datos: agregaciones, agrupaciones, merges, pivotes, limpieza y transformaciones.
- Razonamiento sobre estructuras de datos tabulares y resolución de tareas analíticas multi-paso.
- Generación de código verificado por ejecución (el entrenamiento optimiza la tasa de código válido y ejecutable).
- Conversación multi-turno en inglés (pipeline `text-generation`, tag `conversational`).
- Capacidad de producir código compacto: el modelo entrenado genera de media 284,7 tokens frente a 382,4 del base (-25,5%).
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Agentes de análisis de datos: el modelo genera código `pandas` ejecutable que un orquestador puede correr contra DataFrames reales; su tasa de código válido del 88,40% y su Pass@1 del 74,20% en ejecución dual lo hacen adecuado para pipelines donde el código se valida automáticamente antes de aplicarse.
- Asistentes de notebook para científicos de datos: integrado en entornos tipo Jupyter, el modelo sugiere transformaciones sobre DataFrames existentes, con la ventaja de que fue entrenado para manejar casos límite (NaN, grupos vacíos, denominadores cero) frecuentes en datos reales.
- Automatización de informes analíticos: generación de scripts reproducibles que calculan métricas agregadas sobre tablas de negocio, reduciendo el tiempo de escritura manual de código `pandas` repetitivo.
- Limpieza y normalización de datos: el modelo puede producir pipelines de preprocesado (imputación, tipado, deduplicación, manejo de fechas límite) aprovechando su entrenamiento sobre DataFrames con valores atípicos.
- Integración en pipelines de CI/CD de datos: como generador de código validado por ejecución, encaja en flujos donde cada sugerencia se ejecuta contra fixtures de prueba antes de fusionarse.
- Educación y formación en `pandas`: el modelo puede explicar y generar soluciones idiomáticas a problemas analíticos concretos, útil en entornos de aprendizaje con corrección automática.
- Prototipado rápido de ETL ligero: para transformaciones tabulares de tamaño medio donde no se justifica un motor SQL, el modelo genera código `pandas` directo con menor verbosidad que alternativas generalistas.

## Benchmarks y rendimiento

Evaluación sobre `PrismPandas-Hard` (`hard_test`, n = 500 tareas, 1.000 fixtures de DataFrame, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=512`, ejecutando el código contra DataFrame visible y DataFrame oculto con casos límite.

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismPandas` (Ep 1) | 74,20% | 84,40% | 88,40% | 284,7 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 64,80% | 73,40% | 75,60% | 382,4 |
| `Gemma-4-31B-IT` | 74,20% | 82,40% | 87,60% | 325,4 |
| `DeepSeek-V3.2` | 68,40% | 78,00% | 90,40% | 261,7 |
| `GPT-OSS-120B` | 67,60% | 76,80% | 82,40% | 323,1 |
| `Qwen3.8-27B` | 63,60% | 71,00% | 78,40% | 377,0 |
| `Qwen3.6-35B-A3B` | 33,60% | 37,80% | 40,20% | 470,1 |

Los baselines frontera se evaluaron zero-shot sin ajuste fino sobre este corpus. El modelo ajustado iguala a Gemma-4-31B-IT en Pass@1 con 5B parámetros totales menos, y supera al base en 9,4 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. El repositorio en BF16 ocupa 51,6 GB, lo que orienta el requisito de memoria para carga completa en BF16 (por encima de 52 GB de VRAM o descarga en CPU/offload).
- GPU recomendadas: para BF16 completo, GPU de 80 GB (A100 80GB, H100) o configuraciones multi-GPU. Para cuantizaciones GGUF del repo hermano, GPU consumer de gama alta (RTX 4090 24 GB) y superiores serían viables según el nivel de cuantización, aunque no se publican cifras concretas de VRAM por cuantización.
- Cabe en GPU consumer: sí, mediante cuantización GGUF (disponible en `flintglass/Gemma-4-26B-A4B-PrismPandas-GGUF`), si bien no se detallan los tamaños exactos por nivel.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM/TGI para BF16 en hardware de datacenter; Transformers como vía estándar.
- Latencia y throughput: no disponibles. La reducción del 25,5% en tokens generados respecto al base implica menor coste de inferencia por tarea, aunque no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 (PrismPandas-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismPandas` | 26B (4B activos) | no disponible | 74,20% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B (4B activos) | no disponible | 64,80% | Gemma (según base) | Hugging Face |
| `google/gemma-4-31b-it` | 31B | no disponible | 74,20% | Gemma (según base) | Hugging Face |
| `deepseek/deepseek-v3.2` | no disponible | no disponible | 68,40% | no disponible | Hugging Face / API |
| `openai/gpt-oss-120b` | 120B | no disponible | 67,60% | no disponible | Hugging Face |
| `qwen/qwen3.8-27b` | 27B | no disponible | 63,60% | no disponible | Hugging Face |

Frente al base, el ajuste aporta +9,4 puntos de Pass@1 y -25,5% de tokens. Frente a Gemma-4-31B-IT, iguala Pass@1 con menor tamaño. Frente a DeepSeek-V3.2 y GPT-OSS-120B, gana en Pass@1 pese a ser mucho menor. Frente a Qwen3.8-27B, supera en más de 10 puntos.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado exclusivamente a código `pandas`; su rendimiento en tareas generales de conversación, razonamiento abierto o programación fuera de `pandas` no está documentado y podría degradarse respecto al base.
- Idioma: solo inglés según la model card; no hay evidencia de rendimiento en castellano.
- Corpus sintético: todos los splits provienen de un pipeline sintético con dos modelos generadores; pueden existir sesgos de distribución respecto a datos reales de producción.
- Riesgo de alucinación en APIs de `pandas`: aunque la tasa de código válido es del 88,40%, un 11,60% del código generado no es válido, y un 25,80% falla la ejecución contra DataFrames ocultos con casos límite.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4, ya que el ajuste hereda restricciones potenciales del upstream.
- Sin datos de contexto: no se ha publicado la longitud de contexto soportada, lo que dificulta planificar tareas con DataFrames descritos extensamente.
- Sin datos de hardware detallados: no hay cifras de VRAM por cuantización ni latencia medida, lo que obliga a validar el despliegue empíricamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPandas
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPandas-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Corpus hermano PrismSQL: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus hermano PrismSQL-DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
