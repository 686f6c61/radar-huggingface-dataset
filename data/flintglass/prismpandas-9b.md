# flintglass/PrismPandas-9B

## Resumen

PrismPandas-9B es un ajuste fino por LoRA SFT (rango 64) del modelo Qwen/Qwen3.5-9B, desarrollado por Flintglass Labs y especializado en generación de código analítico de pandas en Python. El modelo está entrenado exclusivamente sobre el corpus sintético PrismPandas-Hard-Corpus, compuesto por tareas de código pandas verificadas por ejecución sobre pares de DataFrames a lo largo de 14 dominios de entrenamiento.

El problema que aborda es la baja fiabilidad de los modelos generalistas al generar código pandas que funcione correctamente sobre datos sucios o con casos límite (valores NaN, empates, grupos vacíos, denominadores cero, fechas en frontera). El ajuste eleva la tasa de éxito de ejecución en ambos DataFrames de un 40,60 % (base sin ajustar) a un 68,00 %, con una reducción del 15 % en tokens generados.

Con 8.953.803.264 parámetros y licencia Apache-2.0, es relevante para equipos que necesitan un modelo local, pequeño y de licencia permisiva para pipelines de análisis de datos, agentes de ciencia de datos o generación de código pandas en producción sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; tipo `qwen3_5_text`) |
| Parámetros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos publicados); GGUF disponible en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 17,9 GB); GGUF en flintglass/PrismPandas-9B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA con rango 64, entrenado exclusivamente con el corpus flintglass/PrismPandas-Hard-Corpus. Este corpus es 100 % sintético y fue generado por un pipeline oráculo de ejecución de pandas con dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), con verificación de ejecución sobre pares de DataFrames en 14 dominios analíticos.

El conjunto de evaluación PrismPandas-Hard contiene 500 tareas y 1.000 fixtures de DataFrame, con 4 dominios no vistos en entrenamiento. La evaluación se realizó con temperatura 0,0 y máximo de 512 tokens, ejecutando código pandas real en Python contra el DataFrame de muestra visible y contra DataFrames ocultos con casos límite (NaN, empates, grupos vacíos, denominadores cero, fechas en frontera). El checkpoint seleccionado (época 2) se eligió estrictamente sobre validation.jsonl (300 tareas, mejor Pass@1 en ambos DataFrames del 67,33 %). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de código Python orientado a análisis de datos con pandas.
- Razonamiento analítico sobre estructuras DataFrame: agregaciones, agrupaciones, uniones, filtrados y transformaciones.
- Manejo de casos límite en datos reales: valores NaN, empates, grupos vacíos, denominadores cero y fechas en frontera.
- Generación de código verificado por ejecución (el corpus de entrenamiento se validó ejecutando el código sobre datos reales).
- Conversación multi-turno (pipeline `text-generation` con etiqueta `conversational`).
- Capacidad multilingüe limitada al inglés.
- No se ha documentado soporte de tool calling, function calling, modo de razonamiento extendido, visión ni audio en la información disponible.

## Casos de uso

- Generación de código pandas para limpieza de datos: el modelo produce transformaciones verificadas por ejecución sobre DataFrames con valores NaN y tipos mixtos, adecuado para pipelines ETL donde el código debe ejecutarse sin errores.
- Agentes de ciencia de datos: integración en flujos multi-paso donde el modelo recibe un DataFrame y una pregunta analítica y devuelve código ejecutable, aprovechando su entrenamiento en 14 dominios analíticos.
- Automatización de informes analíticos: generación de agregaciones y resúmenes (groupby, pivot, merge) sobre datos tabulares con casos límite frecuentes en producción.
- Asistente de notebooks para analistas: autocompletado y corrección de código pandas en entornos Jupyter, con menor tasa de alucinación que el modelo base en tareas de ejecución verificada.
- Evaluación y benchmarking interno: modelo de referencia pequeño y Apache-2.0 para comparar pipelines de generación de código analítico sin coste de API.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo de 9B con licencia permisiva, puede ejecutarse en infraestructura propia para tratar datos sensibles sin enviarlos a servicios externos.
- Generación de código para migraciones de datos: el modelo puede producir scripts pandas que transforman esquemas entre DataFrames, útil en procesos de consolidación de fuentes.

## Benchmarks y rendimiento

Evaluación sobre PrismPandas-Hard (`hard_test`, n = 500 tareas / 1.000 fixtures de DataFrame, 4 dominios no vistos), temperatura 0,0, máximo 512 tokens, ejecución real de pandas contra DataFrame de muestra y DataFrame oculto con casos límite:

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/PrismPandas-9B (entrenado, época 2) | 68,00 % | 77,00 % | 83,60 % | 253,8 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 40,60 % | 50,00 % | 61,00 % | 298,7 |
| Gemma-4-31B-IT | 74,20 % | 82,40 % | 87,60 % | 325,4 |
| DeepSeek-V3.2 | 68,40 % | 78,00 % | 90,40 % | 261,7 |
| GPT-OSS-120B | 67,60 % | 76,80 % | 82,40 % | 323,1 |
| Qwen3.8-27B | 63,60 % | 71,00 % | 78,40 % | 377,0 |
| Qwen3.6-35B-A3B | 33,60 % | 37,80 % | 40,20 % | 470,1 |

El ajuste supone una mejora de +27,40 puntos porcentuales en Pass@1 sobre el modelo base, con una reducción del 15,0 % en tokens generados. Los modelos frontera de la comparativa se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB en BF16 (pesos de 17,9 GB), alrededor de 10 GB en cuantización de 8 bits y entre 5 y 6 GB en cuantizaciones GGUF de 4 bits.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 8-12 GB para cuantizaciones GGUF de 4-8 bits.
- Cabe en GPU consumer: sí, en RTX 4090 con BF16 y en GPUs de 8-12 GB con cuantización GGUF.
- Opciones de despliegue: vLLM, llama.cpp y Ollama mediante los GGUF publicados en flintglass/PrismPandas-9B-GGUF; TGI para despliegue en servidor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 (PrismPandas-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismPandas-9B | 8,95 B | No disponible | 68,00 % | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen/Qwen3.5-9B (base) | 8,95 B | No disponible | 40,60 % | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27 B (aprox.) | No disponible | 63,60 % | No disponible en la información | OpenRouter (evaluación) |
| Qwen3.6-35B-A3B | 35 B (MoE, A3B) | No disponible | 33,60 % | No disponible en la información | OpenRouter (evaluación) |
| Gemma-4-31B-IT | 31 B (aprox.) | No disponible | 74,20 % | No disponible en la información | OpenRouter (evaluación) |

PrismPandas-9B supera al modelo base del que deriva en 27,40 puntos y compite con modelos de 27-120 B en Pass@1, con menor número de tokens generados que todos ellos salvo DeepSeek-V3.2. El coste de inferencia y despliegue es muy inferior al de los modelos de mayor tamaño.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre datos sintéticos generados por un pipeline de dos modelos; puede presentar sesgos de distribución hacia los patrones de ese corpus y no cubrir dominios analíticos no representados en los 14 dominios de entrenamiento.
- El soporte de idiomas se limita al inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- La evaluación se realizó con temperatura 0,0 y máximo 512 tokens; el comportamiento con temperatura > 0 y generaciones más largas no está documentado.
- La tasa de código válido es del 83,60 %, lo que implica que aproximadamente un 16 % de las generaciones no supera la validación de ejecución en el conjunto de evaluación.
- Riesgo de alucinación en APIs de pandas poco comunes o en versiones específicas de la librería; el modelo no está entrenado para razonamiento general ni para tareas fuera del dominio pandas.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo base Qwen3.5-9B debe verificarse por separado en cuanto a sus términos de uso.
- No hay información sobre longitud de contexto efectiva, latencia ni throughput; deben medirse en el entorno de despliegue antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validación comunitaria independiente del rendimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPandas-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPandas-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Corpus relacionado (SQL): https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus relacionado (DuckDB): https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
