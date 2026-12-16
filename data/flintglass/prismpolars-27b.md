# flintglass/PrismPolars-27B

## Resumen

PrismPolars-27B es un ajuste fino (LoRA SFT) del modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario flintglass, especializado en la generacion de codigo Python para analitica de datos con la libreria Polars 1.x. El modelo resuelve el problema de generar codigo Polars correcto y ejecutable sobre DataFrames, una tarea donde los modelos generalistas fallan con frecuencia: segun la evaluacion del autor, el modelo base sin ajustar obtiene un 32,60% de ejecucion correcta frente al 66,00% del modelo ajustado.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico flintglass/PrismPolars-Hard-Corpus, compuesto por codigo Polars verificado mediante ejecucion dual sobre DataFrames, abarcando 14 dominios de analitica. El modelo tiene 26.895.998.464 parametros (aproximadamente 27B) en precision BF16, con un tamano de repositorio de 53,8 GB, y se distribuye bajo licencia Apache-2.0.

Su relevancia actual radica en que ofrece una mejora sustancial en una tarea vertical concreta (ingenieria de datos con Polars) manteniendo una licencia permisiva y pesos abiertos, lo que facilita su integracion en pipelines de analitica y su despliegue en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B, tipo qwen3_5_text) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF disponible en flintglass/PrismPolars-27B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27 mil millones de parametros. Sobre esta base se aplico un ajuste fino supervisado (SFT) mediante LoRA, entrenado exclusivamente con el dataset flintglass/PrismPolars-Hard-Corpus. Este corpus es 100% sintetico y contiene codigo Python de Polars 1.x verificado mediante ejecucion dual sobre DataFrames, cubriendo 14 dominios de analitica.

La generacion del corpus empleo un pipeline con oraculo de ejecucion basado en dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. El checkpoint seleccionado corresponde a la epoca 1, elegido estrictamente por el mejor Pass@1 en validation.jsonl (300 tareas, 65,33% Both-DF Pass@1). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Python para la libreria Polars 1.x, incluyendo operaciones analiticas sobre DataFrames.
- Ejecucion correcta sobre DataFrames visibles y sobre DataFrames ocultos con casos limite (nulos, empates, grupos vacios, denominadores cero, fechas limite).
- Generacion de codigo valido sintacticamente en el 92,80% de los casos evaluados.
- Capacidad conversacional y de generacion de texto (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines de transformacion de datos: el modelo puede producir codigo Polars a partir de descripciones en lenguaje natural para tareas ETL, agregaciones, joins y limpieza de datos, aprovechando su entrenamiento especifico en Polars 1.x.
- Asistente de analitica en notebooks: integrado en entornos interactivos, puede sugerir y completar expresiones Polars correctas sobre DataFrames cargados por el usuario, reduciendo errores de API y de logica.
- Automatizacion de informes analiticos: el modelo puede generar scripts de analisis reproducibles sobre datasets tabulares, con manejo de casos limite como nulos y grupos vacios gracias a su entrenamiento con DataFrames de borde.
- Migracion de codigo pandas a Polars: puede reescribir operaciones de pandas a su equivalente en Polars 1.x, un caso frecuente en equipos que modernizan sus stacks de datos.
- Validacion y correccion de codigo Polars: el modelo puede revisar fragmentos de codigo existentes y proponer correcciones cuando detecta patrones incorrectos o incompatibilidades de version.
- Integracion en pipelines de CI/CD para data engineering: como generador de codigo verificado, puede alimentar procesos de generacion automatica de transformaciones que luego se validan con tests de ejecucion.
- Soporte a equipos de business intelligence: generacion de consultas y transformaciones sobre DataFrames para analistas con conocimientos limitados de Polars.

## Benchmarks y rendimiento

Evaluacion sobre PrismPolars-Hard (hard_test, n = 500 tareas / 1.000 fixtures de Polars, 4 dominios no vistos), con temperature=0.0, max_tokens=512 y ejecucion real de Python Polars 1.x sobre DataFrames de muestra visibles y DataFrames ocultos con casos limite:

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Hidden DF Exact | Valid Code | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismPolars-27B (Ep 1) | 66,00% | 73,20% | 67,60% | 92,80% | 255,5 |
| Qwen/Qwen3.8-27B (base sin ajustar) | 32,60% | 38,80% | 33,80% | 51,40% | 330,4 |
| Gemma-4-31B-IT | 43,20% | 50,60% | 45,20% | 62,00% | 302,1 |
| DeepSeek-V3.2 | 40,40% | 51,60% | 43,40% | 69,20% | 241,9 |
| Qwen3.8-27B | 29,40% | 36,40% | 30,20% | 48,00% | 313,3 |
| Qwen3.6-35B-A3B | 14,80% | 18,00% | 15,20% | 21,20% | 459,7 |
| GPT-OSS-120B | 7,40% | 10,00% | 8,20% | 14,00% | 380,0 |

Los baselines de modelos frontera en OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus. La mejora del modelo ajustado respecto al base es de +33,40 puntos en Both-DF Exec Pass@1, con una reduccion del 22,7% en tokens medios generados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 64-80 GB para contexto amplio.
- Con cuantizacion GGUF (disponible en flintglass/PrismPolars-27B-GGUF): el requisito baja sustancialmente; en Q4 se situaria en torno a 16-18 GB, aunque no se han publicado cifras oficiales de VRAM por cuantizacion.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16; en consumer GPU, una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva (Q4 o inferior) y contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos ultimos mediante los pesos GGUF del repositorio companion).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DF Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismPolars-27B | ~27B | No disponible | 66,00% | Apache-2.0 | Pesos abiertos (HF) |
| Qwen/Qwen3.8-27B | ~27B | No disponible | 32,60% | No disponible | Pesos abiertos (HF) |
| Gemma-4-31B-IT | ~31B | No disponible | 43,20% | No disponible | Pesos abiertos (HF) |
| DeepSeek-V3.2 | No disponible | No disponible | 40,40% | No disponible | API / pesos abiertos |
| Qwen3.6-35B-A3B | ~35B (MoE) | No disponible | 14,80% | No disponible | Pesos abiertos (HF) |

La comparativa se limita a la tarea especifica de generacion de codigo Polars evaluada por el autor; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en Polars 1.x; su rendimiento en otras tareas de generacion de texto o codigo no ha sido evaluado y podria degradarse respecto al modelo base.
- El entrenamiento se realizo exclusivamente sobre datos sinteticos generados por un pipeline con oraculo de ejecucion; existe riesgo de sobreajuste a la distribucion sintetica y de sesgos derivados de los modelos generadores del corpus.
- Riesgo de alucinacion en APIs de Polars no cubiertas por el corpus o en versiones distintas de Polars 1.x.
- Idioma soportado: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo base Qwen/Qwen3.8-27B tiene su propia licencia que debe verificarse antes de su uso en produccion.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM por cuantizacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismPolars-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPolars-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Suite Flintglass (datasets relacionados): https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
