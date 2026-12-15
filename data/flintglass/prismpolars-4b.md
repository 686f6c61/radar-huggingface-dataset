# flintglass/PrismPolars-4B

## Resumen

PrismPolars-4B es un ajuste fino por LoRA SFT (rango 64) del modelo base Qwen/Qwen3.5-4B, desarrollado por flintglass y publicado bajo licencia Apache-2.0. Su propósito es generar codigo Python con la libreria Polars 1.x para tareas de analitica y data engineering sobre DataFrames, un nicho donde los modelos generalistas rinden de forma pobre. El modelo se entreno exclusivamente sobre el corpus sintetico flintglass/PrismPolars-Hard-Corpus, que contiene codigo verificado por ejecucion dual-DataFrame en 14 dominios analiticos.

El modelo tiene 4.205.751.296 parametros en formato BF16 y un tamano de repositorio de 8,4 GB. La model card reporta una mejora sustancial frente al base sin ajustar en la evaluacion PrismPolars-Hard: 62,40 % de Pass@1 en ejecucion dual-DataFrame frente al 5,20 % del base Qwen/Qwen3.5-4B, con un 89,80 % de codigo valido. Es relevante ahora porque demuestra que un ajuste fino pequeno y especializado sobre un modelo de 4B puede superar a modelos frontier de 27B a 120B en una tarea vertical concreta, a un coste de inferencia mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, tag qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en flintglass/PrismPolars-4B-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.200 millones de parametros. Sobre el se aplico un ajuste fino supervisado con LoRA de rango 64 (r=64). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre si hubo fases de RLHF o DPO.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismPolars-Hard-Corpus, un corpus 100 % sintetico de codigo Python Polars 1.x verificado por ejecucion contra dos DataFrames (visible y oculto de casos limite) en 14 dominios analiticos. El corpus fue generado por un pipeline oraculo de ejecucion dual-modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo Apache-2.0. El checkpoint seleccionado corresponde a la epoca 3, elegido estrictamente por validacion (300 tareas, mejor Both-DF Pass@1 de 58,67 %). La model card advierte que los splits usan dominios analiticos estrictamente disjuntos.

## Capacidades

- Generacion de codigo Python con la libreria Polars 1.x para analitica sobre DataFrames.
- Razonamiento analitico multi-paso sobre transformaciones de DataFrames (agregaciones, joins, filtros, ventanas, fechas).
- Manejo de casos limite: nulos, empates, grupos vacios, denominadores cero y fechas en frontera.
- Generacion de codigo ejecutable y verificado (89,80 % de codigo valido en la evaluacion reportada).
- Capacidad conversacional y de generacion de texto heredada del base Qwen/Qwen3.5-4B.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card.
- Soporte de agentes y razonamiento multi-paso: heredado del base, no documentado especificamente.
- Capacidades multilingues: limitadas al ingles segun el tag de idioma.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines ETL en Polars: el modelo produce codigo Polars 1.x ejecutable a partir de una descripcion de la transformacion, adecuado porque fue entrenado y verificado por ejecucion sobre este tipo de tareas.
- Asistencia en notebooks de analitica: autocompletar y corregir codigo Polars en celdas interactivas, aprovechando su manejo de casos limite (nulos, grupos vacios).
- Migracion de pandas a Polars: traducir expresiones de pandas a su equivalente en Polars 1.x, tarea alineada con el dominio del corpus de entrenamiento.
- Automatizacion de informes analiticos: generar codigo que calcule metricas agregadas sobre DataFrames en pipelines de CI/CD, con validacion por ejecucion.
- Agente de data engineering en entornos acotados: integrar el modelo en un flujo que proponga y ejecute transformaciones Polars, apropiado por su bajo coste (4B) y su tasa de codigo valido del 89,80 %.
- Educacion y soporte tecnico sobre Polars: explicar y generar ejemplos de API Polars 1.x para desarrolladores, con respuestas en ingles.
- Generacion de tests de transformaciones de DataFrames: crear casos de prueba que cubran nulos, empates y denominadores cero, gracias al entrenamiento sobre fixtures de casos limite.

## Benchmarks y rendimiento

Evaluacion en PrismPolars-Hard (hard_test, n = 500 tareas / 1.000 fixtures Polars, 4 dominios no vistos), temperatura 0,0 y max_tokens 512, con ejecucion aislada de Python Polars 1.x contra DataFrame visible y DataFrame oculto de casos limite:

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Hidden DF Exact | Codigo valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismPolars-4B (Ep 3) | 62,40 % | 69,60 % | 65,20 % | 89,80 % | 265,2 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 5,20 % | 6,80 % | 5,60 % | 15,00 % | 278,4 |
| Gemma-4-31B-IT | 43,20 % | 50,60 % | 45,20 % | 62,00 % | 302,1 |
| DeepSeek-V3.2 | 40,40 % | 51,60 % | 43,40 % | 69,20 % | 241,9 |
| Qwen3.8-27B | 29,40 % | 36,40 % | 30,20 % | 48,00 % | 313,3 |
| Qwen3.6-35B-A3B | 14,80 % | 18,00 % | 15,20 % | 21,20 % | 459,7 |
| GPT-OSS-120B | 7,40 % | 10,00 % | 8,20 % | 14,00 % | 380,0 |

Nota de la model card: los baselines frontier se evaluaron zero-shot sin ajuste fino sobre este corpus, y todos los splits usan dominios analiticos disjuntos sintetizados por el mismo pipeline oraculo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos, por lo que se recomienda al menos 10-12 GB de VRAM para inferencia con margen de contexto.
- VRAM estimada con cuantizacion GGUF (Q4/Q5): reducible a aproximadamente 2,5-3,5 GB segun el nivel de cuantizacion del repo flintglass/PrismPolars-4B-GGUF.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) cabe con holgura en BF16.
- GPU de consumo: cabe en RTX 3090, RTX 4080 y RTX 4090 en BF16; en cuantizacion GGUF cabe en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (via GGUF), entre otros.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DF Pass@1 (PrismPolars-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismPolars-4B | 4,2B | no disponible | 62,40 % | Apache-2.0 | Hugging Face (repo + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | 5,20 % | Apache-2.0 (segun base) | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 43,20 % | no disponible | Hugging Face (google/gemma-4-31b-it) |
| DeepSeek-V3.2 | no disponible | no disponible | 40,40 % | no disponible | OpenRouter / Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 29,40 % | no disponible | Hugging Face (qwen/qwen3.8-27b) |
| Qwen3.6-35B-A3B | 35B (MoE, A3B) | no disponible | 14,80 % | no disponible | Hugging Face (qwen/qwen3.6-35b-a3b) |
| GPT-OSS-120B | 120B | no disponible | 7,40 % | no disponible | OpenRouter / Hugging Face (openai/gpt-oss-120b) |

La comparacion se limita a la tarea PrismPolars-Hard; el modelo especializado supera a los baselines generalistas en esta tarea concreta, pero no hay datos comparativos en tareas generales de generacion de texto.

## Limitaciones y advertencias

- El ajuste fino esta orientado exclusivamente a Polars 1.x y a dominios analiticos del corpus sintetico; el rendimiento en tareas generales puede degradarse respecto al base Qwen/Qwen3.5-4B.
- El corpus de entrenamiento es 100 % sintetico y generado por un pipeline oraculo dual-modelo; existe riesgo de sesgo hacia los patrones y estilos de ese generador.
- Los splits de evaluacion usan dominios analiticos disjuntos, pero no se ha evaluado fuera de la distribucion del corpus sintetico.
- Idioma limitado al ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion en codigo Polars fuera de los dominios cubiertos o en versiones distintas de Polars 1.x.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantias.
- El modelo tiene 1 descarga y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- No se dispone de informacion sobre la longitud de contexto, el proceso de entrenamiento (tokens, RLHF/DPO) ni el soporte de tool calling.
- La model card no detalla el esquema de cuantizacion GGUF ni los requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPolars-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPolars-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
- Corpus PrismSQL: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus PrismSQL-DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Corpus PrismPandas: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Baseline Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it
- Baseline Qwen3.8-27B: https://huggingface.co/qwen/qwen3.8-27b
- Baseline Qwen3.6-35B-A3B: https://huggingface.co/qwen/qwen3.6-35b-a3b
- Baseline GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b
