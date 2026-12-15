# flintglass/Gemma-4-26B-A4B-PrismPolars

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismPolars` es un fine-tune mediante LoRA SFT del modelo base `google/gemma-4-26b-a4b-it`, desarrollado por el usuario flintglass y orientado específicamente a la generación de código Python con la librería Polars 1.x para tareas de ingeniería de datos y análisis de DataFrames. El entrenamiento se ha realizado exclusivamente sobre un corpus sintético propio, `flintglass/PrismPolars-Hard-Corpus`, que contiene código analítico verificado por ejecución dual sobre dos DataFrames (uno visible y otro oculto con casos límite) en 14 dominios de entrenamiento.

El modelo hereda la arquitectura y el tamaño del base (etiquetado como 26B-A4B, lo que sugiere una arquitectura MoE con aproximadamente 26 mil millones de parámetros totales y 4 mil millones activos, aunque el autor no detalla la arquitectura en la model card). Su relevancia radica en que mejora de forma medible al modelo base en una tarea muy concreta: pasa de un 46,20 % a un 64,80 % de Pass@1 en ejecución dual sobre el conjunto de evaluación `PrismPolars-Hard`, con una reducción del 11,1 % en tokens generados. La licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF lo hacen interesante para despliegues locales en pipelines de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base etiquetado como Gemma-4-26B-A4B; presumiblemente MoE, sin detalle en la model card) |
| Parametros totales | No disponible (el identificador sugiere 26B, dato no verificado) |
| Parametros activos | No disponible (el identificador sugiere A4B, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un fine-tune por LoRA SFT sobre `google/gemma-4-26b-a4b-it`. La model card no describe en detalle la arquitectura interna del base, por lo que no se dispone de información sobre número de capas, mecanismo de atención, tipo de normalización ni si emplea mezcla de expertos (aunque el sufijo A4B del identificador es consistente con un MoE de parámetros activos reducidos). Tampoco se documenta la longitud de contexto nativa ni la composición del dataset de preentrenamiento del base.

El entrenamiento se realizó exclusivamente sobre `flintglass/PrismPolars-Hard-Corpus`, un corpus 100 % sintético generado mediante un pipeline oráculo de ejecución dual con Polars 1.x que combina dos modelos (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) bajo licencia Apache-2.0. El corpus cubre 14 dominios analíticos y cada ejemplo se verifica ejecutando el código generado contra dos DataFrames: uno visible y otro oculto con casos límite (nulos, empates, grupos vacíos, denominadores cero, fechas en el límite). El checkpoint seleccionado corresponde a la época 2, elegido estrictamente por mejor Pass@1 en validación (`validation.jsonl`, 300 tareas, 65,33 % Both-DF Pass@1). No se mencionan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de código Python con Polars 1.x para análisis de DataFrames: agregaciones, joins, ventanas, manipulación de fechas, manejo de nulos y casos límite.
- Razonamiento analítico orientado a tareas de ingeniería de datos en 14 dominios de entrenamiento.
- Generación de código verificado por ejecución dual (visible + oculta), lo que reduce errores en casos límite.
- Conversación multi-turno en inglés (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la generación de código.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- No se documenta modo de razonamiento explícito (etiquetas think), visión, audio ni otras modalidades.

## Casos de uso

- Generación de pipelines de Polars en producción: el modelo produce código Polars 1.x verificado contra DataFrames de prueba, adecuado para integrarse en notebooks o scripts de ETL donde se requiere manipulación robusta de nulos y grupos vacíos.
- Asistente de análisis exploratorio en notebooks: el modelo puede generar expresiones Polars para agregaciones, ventanas y joins sobre DataFrames cargados por el usuario, con menor tasa de errores en casos límite que el base (68,00 % frente a 48,20 % en DataFrame oculto).
- Automatización de tareas de limpieza y validación de datos: su entrenamiento con casos límite (denominadores cero, fechas en el límite, empates) lo hace útil para generar código defensivo en validaciones de calidad de datos.
- Migración de código Pandas a Polars: aunque el corpus es específico de Polars, el modelo puede reescribir lógica analítica en la API de Polars 1.x, reduciendo el tiempo de migración en equipos de datos.
- Generación de tests de DataFrames: el modelo puede producir fixtures y aserciones para validar transformaciones Polars, aprovechando su familiaridad con casos límite.
- Educación y documentación técnica: generación de ejemplos comentados de Polars 1.x para documentación interna o formación de equipos, con la ventaja de que el código generado es ejecutable y verificado.
- Evaluación comparativa de modelos en tareas de código analítico: el modelo sirve como referencia especializada frente a modelos generalistas en benchmarks de Polars, dado que el autor publica métricas reproducibles con ejecución real.

## Benchmarks y rendimiento

Evaluación en `PrismPolars-Hard` (`hard_test`, n = 500 tareas / 1.000 fixtures de Polars, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=512` y ejecución aislada de Python Polars 1.x contra DataFrame visible y DataFrame oculto:

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Hidden DF Exact | Valid Code | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismPolars` (Ep 2) | 64,80 % | 74,80 % | 68,00 % | 93,60 % | 287,8 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 46,20 % | 54,20 % | 48,20 % | 66,60 % | 323,8 |
| `Gemma-4-31B-IT` | 43,20 % | 50,60 % | 45,20 % | 62,00 % | 302,1 |
| `DeepSeek-V3.2` | 40,40 % | 51,60 % | 43,40 % | 69,20 % | 241,9 |
| `Qwen3.8-27B` | 29,40 % | 36,40 % | 30,20 % | 48,00 % | 313,3 |
| `Qwen3.6-35B-A3B` | 14,80 % | 18,00 % | 15,20 % | 21,20 % | 459,7 |
| `GPT-OSS-120B` | 7,40 % | 10,00 % | 8,20 % | 14,00 % | 380,0 |

Nota del autor: los baselines frontier se evaluaron zero-shot sin fine-tuning sobre este corpus, y todos los splits usan dominios analíticos disjuntos sintetizados por el mismo pipeline oráculo Apache-2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El tamaño del repo es de 51,6 GB, consistente con pesos en BF16 de un modelo de aproximadamente 26 mil millones de parámetros totales; un despliegue en BF16 requeriría del orden de 52 GB de VRAM más overhead de activaciones y KV cache, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Por tamaño de pesos, un despliegue BF16 completo encajaría en A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se documenta soporte oficial.
- Cabe en consumer GPU: no disponible. Con cuantizaciones GGUF (repo separado `flintglass/Gemma-4-26B-A4B-PrismPolars-GGUF`) podría caber en GPUs de 24 GB en cuantizaciones agresivas, pero el autor no publica tabla de VRAM por cuantización.
- Opciones de despliegue: no se documentan explícitamente. Al ser un modelo de la familia Gemma con pesos safetensors y GGUF disponibles, es razonable esperar compatibilidad con llama.cpp, Ollama y vLLM, pero no está confirmado en la información proporcionada.
- Latencia y throughput estimados: no disponible. El benchmark reporta un promedio de 287,8 tokens generados por tarea, un 11,1 % menos que el base (323,8), lo que sugiere menor coste de generación, pero no se publican latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DF Exec Pass@1 (PrismPolars-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismPolars` | No disponible (ID sugiere 26B-A4B) | No disponible | 64,80 % | Apache-2.0 | Hugging Face (repo + GGUF) |
| `google/gemma-4-26b-a4b-it` | No disponible (ID sugiere 26B-A4B) | No disponible | 46,20 % | No disponible en la información | Hugging Face |
| `Gemma-4-31B-IT` | No disponible (ID sugiere 31B) | No disponible | 43,20 % | No disponible en la información | Hugging Face |
| `Qwen3.8-27B` | No disponible (ID sugiere 27B) | No disponible | 29,40 % | No disponible en la información | Hugging Face |
| `GPT-OSS-120B` | No disponible (ID sugiere 120B) | No disponible | 7,40 % | No disponible en la información | Hugging Face |

La comparativa se limita al benchmark del propio autor sobre `PrismPolars-Hard`; no hay datos de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible. Los baselines frontier se evaluaron zero-shot y sin ajuste sobre el corpus, por lo que la ventaja del modelo fine-tuneado está sesgada hacia la tarea específica de Polars.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo está entrenado exclusivamente sobre un corpus sintético de Polars 1.x en 14 dominios; su rendimiento fuera de tareas de DataFrames con Polars no está evaluado y podría degradarse respecto al base.
- Sesgo de evaluación: los benchmarks publicados son del propio autor, sobre un corpus sintético generado por el mismo pipeline que produjo los datos de entrenamiento, y los baselines frontier se evaluaron zero-shot; los números no son directamente comparables con evaluaciones independientes.
- Riesgo de alucinación: como todo modelo de generación de código, puede producir APIs inexistentes o argumentos incorrectos de Polars; el autor mitiga esto con verificación por ejecución, pero en producción conviene ejecutar el código generado en un entorno aislado.
- Limitación de idioma: solo inglés (`en`); no se documenta soporte de español ni de otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-26b-a4b-it` tiene su propia licencia que no se detalla en la información proporcionada; conviene verificar la compatibilidad antes de un despliegue comercial.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que dificulta planificar tareas con DataFrames o prompts extensos.
- Arquitectura y número de parámetros no verificados: el identificador sugiere MoE 26B-A4B, pero el autor no publica la arquitectura ni confirma los parámetros; el aviso de Hugging Face indica que el recuento de parámetros no está verificado.
- Repo de 51,6 GB: el despliegue en BF16 requiere hardware de gama alta; las cuantizaciones GGUF están en un repo separado sin tabla de VRAM publicada.
- Fecha de creación futura (2026-12-15) y métricas de descargas/likes a cero: el modelo es muy reciente y no cuenta con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPolars
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPolars-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
- Corpus PrismSQL: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus PrismSQL-DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Corpus PrismPandas: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
