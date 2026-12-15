# flintglass/Gemma-4-E4B-PrismPandas

## Resumen

`flintglass/Gemma-4-E4B-PrismPandas` es un ajuste fino mediante LoRA SFT (rango 64) del modelo `google/gemma-4-e4b-it`, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. Su especialidad es la generación de código analítico en Python con `pandas`: el modelo está entrenado exclusivamente sobre `flintglass/PrismPandas-Hard-Corpus`, un corpus 100% sintético con tareas verificadas por ejecución dual de DataFrames en 14 dominios analíticos.

El modelo aborda un problema concreto: los LLM de propósito general cometen errores frecuentes al escribir código `pandas` que debe funcionar sobre datos reales con casos límite (NaN, empates, grupos vacíos, denominadores cero, fechas en los límites). El ajuste eleva la tasa de código válido y de ejecución correcta simultánea sobre DataFrame visible y DataFrame oculto de casos límite, reduciendo además la longitud media de las respuestas.

Es relevante porque demuestra que un ajuste LoRA pequeño sobre un modelo compacto puede superar a modelos frontera de decenas de miles de millones de parámetros en una tarea vertical verificable por ejecución, con licencia permisiva (Apache-2.0) y pesos en BF16 más cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B), ajuste LoRA SFT r=64 sobre `google/gemma-4-e4b-it` |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); cuantizaciones GGUF en repo separado `flintglass/Gemma-4-E4B-PrismPandas-GGUF` (tipos concretos no disponibles) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo derivado) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it` y se ajusta con LoRA de rango 64 (SFT) sobre el corpus `flintglass/PrismPandas-Hard-Corpus`. El corpus es 100% sintético y fue generado por un pipeline oráculo de ejecución dual de `pandas` con dos modelos Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). Cubre 14 dominios analíticos y tareas verificadas contra dos DataFrames: uno visible en el enunciado y otro oculto con casos límite (NaN, empates, grupos vacíos, denominadores cero, fechas en los límites).

El checkpoint seleccionado es el de la época 3, elegido estrictamente sobre `validation.jsonl` (300 tareas, mejor Both-DF Pass@1 de validación del 68,33%). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO posteriores al SFT. Como innovación destacable, el pipeline de evaluación ejecuta realmente el código `pandas` generado en un entorno Python aislado contra ambos DataFrames, en lugar de puntuar solo por coincidencia textual.

## Capacidades

- Generación de código Python con `pandas` para tareas analíticas: agregaciones, agrupaciones, filtros, uniones, manipulación de fechas y tratamiento de valores nulos.
- Razonamiento orientado a código verificable por ejecución, con énfasis en robustez ante casos límite (NaN, empates, grupos vacíos, denominadores cero, fechas en los límites).
- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste específico para 14 dominios analíticos del corpus de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de código `pandas` en producción: el modelo produce fragmentos de código analítico que se ejecutan directamente contra DataFrames reales; su entrenamiento con verificación por ejecución dual lo hace adecuado para pipelines de transformación de datos donde los casos límite son frecuentes.
- Asistentes de análisis de datos en notebooks: integrado en un asistente que recibe la descripción de un DataFrame y una pregunta de negocio, devuelve código `pandas` ejecutable con una tasa de código válido del 86,40% en la evaluación del autor.
- Limpieza y normalización de datos tabulares: tratamiento de NaN, duplicados, tipos y fechas en los límites, escenarios que el corpus de entrenamiento cubre explícitamente con DataFrames ocultos de casos límite.
- Automatización de informes analíticos: generación de agregaciones y resúmenes por grupo (con manejo de grupos vacíos y empates) para informes periódicos sobre datos tabulares.
- Evaluación y test de pipelines de datos: el modelo puede generar casos de prueba y código de validación sobre DataFrames de ejemplo, aprovechando su entrenamiento en tareas verificadas por ejecución.
- Despliegue en entornos con recursos limitados: al ser un ajuste de un modelo compacto de la familia Gemma 4 (variante E4B) con cuantizaciones GGUF disponibles, puede ejecutarse en hardware de consumo para tareas de generación de código `pandas` en local.
- Integración en agentes de datos: como componente de generación de código dentro de un agente que orquesta consultas SQL, DuckDB y `pandas` (la trilogía de corpus del autor: `PrismSQL-Hard-Corpus`, `PrismSQL-DuckDB-Hard-Corpus` y `PrismPandas-Hard-Corpus`).

## Benchmarks y rendimiento

Evaluación del autor sobre `PrismPandas-Hard` (`hard_test`, n = 500 tareas / 1.000 fixtures de DataFrame, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=512` y ejecución real de `pandas` en Python aislado contra DataFrame visible y DataFrame oculto de casos límite:

| Modelo | Both-DF Exec Pass@1 ↑ | Sample DF Exact ↑ | Valid Code Rate ↑ | Avg Tokens |
|---|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismPandas` (entrenado, ép. 3) | 69,80% (+26,60 pts) | 78,40% | 86,40% | 293,5 (-29,2%) |
| `google/gemma-4-e4b-it` (base sin ajustar) | 43,20% | 50,60% | 54,80% | 414,5 |
| `Gemma-4-31B-IT` (`google/gemma-4-31b-it`) | 74,20% | 82,40% | 87,60% | 325,4 |
| `DeepSeek-V3.2` (`deepseek/deepseek-v3.2`) | 68,40% | 78,00% | 90,40% | 261,7 |
| `GPT-OSS-120B` (`openai/gpt-oss-120b`) | 67,60% | 76,80% | 82,40% | 323,1 |
| `Qwen3.8-27B` (`qwen/qwen3.8-27b`) | 63,60% | 71,00% | 78,40% | 377,0 |
| `Qwen3.6-35B-A3B` (`qwen/qwen3.6-35b-a3b`) | 33,60% | 37,80% | 40,20% | 470,1 |

Nota del autor: las líneas base frontera se evaluaron zero-shot sin ajuste sobre este corpus. El corpus es sintético y generado por el mismo pipeline oráculo en todos los splits, con dominios estrictamente disjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 15,9 GB (pesos BF16 más artefactos), pero el recuento de parámetros no está verificado y no se infiere de ese dato.
- GPU recomendadas: no disponible en la información proporcionada.
- Ejecución en GPU de consumo: no confirmada; la existencia de cuantizaciones GGUF en repo separado sugiere viabilidad en hardware de consumo, pero no se especifican requisitos.
- Opciones de despliegue: pesos safetensors compatibles con el ecosistema Transformers; cuantizaciones GGUF para llama.cpp y derivados (Ollama, entre otros). No se detallan configuraciones de vLLM ni TGI.
- Latencia y throughput estimados: no disponible. Como referencia indirecta, la longitud media de respuesta en la evaluación es de 293,5 tokens frente a 414,5 del modelo base, una reducción del 29,2%.

## Comparativa con modelos similares

| Modelo | Tipo | Both-DF Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---|---|
| `flintglass/Gemma-4-E4B-PrismPandas` | Ajuste LoRA de Gemma-4-E4B-IT | 69,80% | Apache-2.0 | Hugging Face (repo + GGUF) |
| `google/gemma-4-e4b-it` | Base sin ajustar, mismo tamaño | 43,20% | No disponible en la información | Hugging Face |
| `Gemma-4-31B-IT` | Modelo de mayor tamaño | 74,20% | No disponible en la información | Hugging Face |
| `DeepSeek-V3.2` | Modelo frontera | 68,40% | No disponible en la información | Hugging Face |
| `GPT-OSS-120B` | Modelo frontera | 67,60% | No disponible en la información | Hugging Face |

El ajuste supera a todos los modelos frontera comparados en la métrica principal de la evaluación del autor (Both-DF Exec Pass@1), con la excepción de `Gemma-4-31B-IT`, que queda 4,4 puntos por encima. La comparación se realizó zero-shot para las líneas base y con ajuste específico para este modelo, por lo que no es una comparación de igualdad de condiciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el código generado puede ser sintácticamente válido pero semánticamente incorrecto; la tasa de código válido es del 86,40%, lo que implica que un 13,60% de las salidas no supera la validación en la evaluación del autor. Se recomienda ejecutar y validar el código antes de usarlo en producción.
- Limitaciones de idioma: el modelo está etiquetado solo en inglés (`en`); el rendimiento en castellano u otros idiomas no está evaluado.
- Limitaciones de dominio: el ajuste está especializado en código `pandas` para análisis tabular; su rendimiento fuera de ese dominio no está evaluado y podría degradarse respecto al modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; el modelo base `google/gemma-4-e4b-it` tiene su propia licencia, no detallada en la información disponible, que conviene verificar antes de uso comercial.
- Caveat de evaluación: todos los splits del corpus son sintéticos y generados por el mismo pipeline oráculo, con dominios disjuntos pero misma distribución de generación; el rendimiento en datos reales de producción puede diferir del reportado.
- El checkpoint se seleccionó sobre validación (300 tareas); el conjunto de test tiene 500 tareas, por lo que la varianza de las métricas puede ser apreciable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPandas
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPandas-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Corpus SQL: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus SQL DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo Gemma-4-31B-IT (línea base): https://huggingface.co/google/gemma-4-31b-it
- Modelo Gemma-4-26B-A4B-IT (oráculo del pipeline): https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo GPT-OSS-120B (oráculo del pipeline): https://huggingface.co/openai/gpt-oss-120b
