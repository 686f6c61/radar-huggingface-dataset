# flintglass/Gemma-4-E4B-PrismPolars

## Resumen

`flintglass/Gemma-4-E4B-PrismPolars` es un ajuste fino mediante LoRA SFT (r=64) del modelo `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. El modelo está especializado en generación de código Python con la librería Polars 1.x para tareas de análisis de datos, ingeniería de datos y manipulación de DataFrames. Se entrenó exclusivamente sobre el corpus sintético `flintglass/PrismPolars-Hard-Corpus`, compuesto por pares de DataFrames y código Polars verificado por ejecución en 14 dominios analíticos.

El modelo es relevante porque demuestra que un ajuste fino pequeño y específico sobre un modelo base de 4B parámetros puede superar ampliamente en una tarea vertical a modelos mucho más grandes: en la evaluación `PrismPolars-Hard` (500 tareas, 1.000 fixtures de Polars), el modelo entrenado alcanza un 61,80% de Pass@1 en ejecución sobre ambos DataFrames (visible y oculto), frente al 13,80% del base sin ajustar y por encima de modelos como Gemma-4-31B-IT (43,20%) o DeepSeek-V3.2 (40,40%).

El modelo está orientado a un único idioma (inglés) y a un caso de uso muy concreto, por lo que su utilidad fuera de la generación de código Polars es limitada. El repositorio ocupa 15,9 GB en formato safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de `google/gemma-4-e4b-it`) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF disponible en `flintglass/Gemma-4-E4B-PrismPolars-GGUF` |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it` y se ajusta mediante LoRA SFT con rango r=64. No se proporcionan detalles sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, mecanismos de atención) ni sobre el número de tokens de entrenamiento o la composición detallada del dataset más allá de la descripción del corpus.

El entrenamiento se realizó exclusivamente sobre `flintglass/PrismPolars-Hard-Corpus`, un corpus 100% sintético de código Python Polars 1.x verificado por ejecución contra pares de DataFrames, distribuido en 14 dominios analíticos de entrenamiento. La generación del corpus utilizó un pipeline oráculo de ejecución con dos modelos (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`), ambos bajo licencia Apache-2.0. El checkpoint seleccionado fue el de la época 3, elegido estrictamente por el mejor Pass@1 en validación (`validation.jsonl`, 300 tareas, 56,67% Both-DF Pass@1). No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de código Python con la librería Polars 1.x para análisis de DataFrames.
- Ejecución verificada contra DataFrames visibles y contra DataFrames ocultos con casos límite (nulos, empates, grupos vacíos, denominadores cero, fechas frontera).
- Generación de código analítico en 14 dominios de ingeniería de datos.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Generación de pipelines de transformación con Polars: el modelo produce código Python que opera sobre pares de DataFrames, verificable por ejecución, adecuado para asistentes de código dentro de notebooks o entornos de análisis.
- Automatización de tareas de agregación y agrupación: gracias a su entrenamiento con casos límite (nulos, empates, grupos vacíos), el modelo genera código robusto para `group_by`, agregaciones condicionales y denominadores que pueden ser cero.
- Asistente de migración de Pandas a Polars: el modelo puede traducir operaciones analíticas a la API de Polars 1.x, útil en equipos que estén migrando su stack de DataFrames.
- Generación de código para validación de datos: el modelo puede producir expresiones Polars que detecten y gestionen valores nulos, fechas frontera y grupos vacíos, aplicable en pipelines de calidad de datos.
- Integración en herramientas de desarrollo asistido: al ser un modelo de 4B parámetros, puede desplegarse en entornos locales o de baja latencia para autocompletar y generar consultas analíticas sobre DataFrames.
- Evaluación comparativa de código generado: el modelo sirve como referencia para medir la calidad de generación de código Polars frente a modelos generalistas, dado que su evaluación se realizó con ejecución real y casos ocultos.
- Formación y documentación interna: el modelo puede generar ejemplos de código Polars para documentación técnica o material de formación en equipos de datos.

## Benchmarks y rendimiento

Evaluación sobre `PrismPolars-Hard` (`hard_test`, n = 500 tareas, 1.000 fixtures de Polars, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=512` y ejecución aislada real de Python Polars 1.x contra DataFrames de muestra visibles y DataFrames ocultos con casos límite:

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Hidden DF Exact | Valid Code | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismPolars` (entrenado, época 3) | 61,80% | 69,40% | 64,80% | 89,60% | 299,3 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 13,80% | 17,40% | 14,20% | 24,80% | 393,7 |
| `Gemma-4-31B-IT` | 43,20% | 50,60% | 45,20% | 62,00% | 302,1 |
| `DeepSeek-V3.2` | 40,40% | 51,60% | 43,40% | 69,20% | 241,9 |
| `Qwen3.8-27B` | 29,40% | 36,40% | 30,20% | 48,00% | 313,3 |
| `Qwen3.6-35B-A3B` | 14,80% | 18,00% | 15,20% | 21,20% | 459,7 |
| `GPT-OSS-120B` | 7,40% | 10,00% | 8,20% | 14,00% | 380,0 |

Nota del autor: los baselines de frontera se evaluaron zero-shot sin ajuste fino sobre este corpus. Todas las particiones usan dominios analíticos estrictamente disjuntos sintetizados por el mismo pipeline oráculo de ejecución Polars 1.x (Apache-2.0).

## Requisitos de hardware

- El repositorio ocupa 15,9 GB en BF16 safetensors; el modelo base es de 4B parámetros. No se dispone de estimaciones oficiales de VRAM para inferencia.
- Para inferencia en BF16 se requiere aproximadamente el tamaño del repositorio en memoria de GPU más overhead, aunque no hay cifra verificada en la información proporcionada.
- Existe una variante GGUF (`flintglass/Gemma-4-E4B-PrismPolars-GGUF`) que permite cuantización para reducir requisitos de memoria, pero no se detallan los niveles de cuantización ni sus tamaños.
- No se indican GPU recomendadas ni si cabe en GPU de consumo; la disponibilidad de GGUF sugiere que puede ejecutarse en GPU de consumo mediante llama.cpp u Ollama, pero no hay confirmación en la información disponible.
- Opciones de despliegue: no se especifican en la información proporcionada. La existencia de GGUF apunta a llama.cpp y Ollama, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Both-DF Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismPolars` | No disponible (base 4B) | No disponible | 61,80% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| `google/gemma-4-e4b-it` | No disponible (base 4B) | No disponible | 13,80% | No disponible en la información | Hugging Face |
| `Gemma-4-31B-IT` | No disponible | No disponible | 43,20% | No disponible en la información | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 40,40% | No disponible en la información | OpenRouter |

La comparativa se limita a la métrica de ejecución en la tarea `PrismPolars-Hard`; no se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Especialización muy estrecha: el modelo está entrenado exclusivamente para generar código Polars 1.x en inglés; su rendimiento fuera de esa tarea no está documentado y probablemente sea inferior al del modelo base.
- Idioma limitado al inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Corpus sintético: el entrenamiento se realizó sobre datos 100% sintéticos generados por un pipeline oráculo; el rendimiento en código Polars real de producción con patrones no representados en el corpus no está garantizado.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar código Polars sintácticamente válido pero semánticamente incorrecto; la evaluación por ejecución real es necesaria antes de usar el código en producción.
- Sesgos: no se documentan análisis de sesgos en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse; la información proporcionada no detalla la licencia del base.
- Sin datos de contexto máximo: no se especifica la longitud de contexto, lo que limita la planificación de casos de uso con DataFrames grandes o conversaciones largas.
- Repositorio sin descargas ni likes: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Recuento de parámetros no verificado: el tamaño del repositorio (15,9 GB) no debe usarse para inferir parámetros ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPolars
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPolars-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
- Suite de datasets Flintglass: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus · https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus · https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
