# flintglass/PrismPandas-4B

## Resumen

PrismPandas-4B es un ajuste fino por LoRA SFT (rango 64) del modelo base Qwen/Qwen3.5-4B, desarrollado por flintglass y especializado en generacion de codigo analitico con pandas en Python. El modelo se ha entrenado exclusivamente sobre el corpus sintetico PrismPandas-Hard-Corpus, compuesto por tareas de analisis con doble DataFrame verificadas por ejecucion real y repartidas en 14 dominios de entrenamiento.

El modelo resuelve un problema concreto: los LLM generalistas cometen errores frecuentes al generar codigo pandas cuando el DataFrame contiene casos limite (valores NaN, empates, grupos vacios, denominadores cero, fechas en el limite de rango). PrismPandas-4B se evalua precisamente frente a esos escenarios ocultos, y lo hace con un modelo de solo 4.205.751.296 parametros que cabe en hardware de consumo.

Su relevancia actual radica en que, segun la evaluacion publicada por el autor, un modelo de 4B ajustado de forma especifica supera a modelos frontier de 27B a 120B en tareas de analisis pandas verificadas por ejecucion, con una tasa de codigo valido del 79,80 % y un coste de despliegue muy inferior. La licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF facilitan su uso comercial y su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B, tipo qwen3_5_text); ajuste fino LoRA SFT con rango r=64 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; cuantizaciones GGUF en flintglass/PrismPandas-4B-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (r=64) del modelo Qwen/Qwen3.5-4B, con arquitectura transformer y pipeline de text-generation. El entrenamiento se realizo exclusivamente sobre flintglass/PrismPandas-Hard-Corpus, un corpus 100 % sintetico de codigo analitico pandas verificado mediante ejecucion sobre doble DataFrame, distribuido en 14 dominios de entrenamiento. El checkpoint seleccionado (epoch 3) se eligio estrictamente sobre validation.jsonl (300 tareas, mejor Both-DF Pass@1 de validacion del 60,67 %).

El corpus se genero con un pipeline oracle de ejecucion pandas a doble modelo, bajo licencia Apache-2.0, empleando google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. La evaluacion se realizo con temperatura 0.0 y max_tokens 512, ejecutando codigo pandas real en un entorno Python aislado contra los DataFrames visibles y contra DataFrames ocultos con casos limite. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo Python con pandas para tareas de analisis de datos.
- Razonamiento sobre operaciones de DataFrame: agrupaciones, agregaciones, joins, filtros y transformaciones.
- Manejo de casos limite en datos reales: valores NaN, empates, grupos vacios, denominadores cero y fechas en el limite del rango.
- Generacion de codigo verificado por ejecucion: el modelo produce codigo ejecutable con una tasa de codigo valido del 79,80 % segun la evaluacion del autor.
- Conversacion multi-turno en ingles (pipeline conversational).
- Capacidad multilingue: limitada al ingles segun los metadatos del modelo.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de analisis exploratorio de datos: el modelo genera codigo pandas para inspeccionar, limpiar y resumir DataFrames directamente en notebooks o scripts, con manejo explicito de valores nulos y casos limite.
- Automatizacion de pipelines de reporting: integrado en un pipeline de CI/CD o en un orquestador de tareas, puede transformar DataFrames de entrada en agregaciones y tablas de salida sin intervencion manual.
- Generacion de codigo para notebooks en produccion: el modelo produce codigo ejecutable a partir de descripciones en lenguaje natural, lo que permite acelerar la creacion de analisis reproducibles en entornos de ciencia de datos.
- Validacion y depuracion de codigo pandas: el modelo puede reescribir consultas problematicas (por ejemplo, operaciones con denominadores cero o grupos vacios) y proponer alternativas robustas.
- Analisis de datos tabulares en agentes: como componente de un agente de datos, el modelo puede recibir esquemas de DataFrame y devolver el codigo necesario para responder preguntas analiticas concretas.
- Formacion y documentacion tecnica: el modelo sirve como referencia para generar ejemplos de codigo pandas en documentacion interna, tutoriales o materiales de onboarding para equipos de datos.
- Prototipado local sin coste de API: al ser un modelo de 4B con cuantizaciones GGUF, puede ejecutarse en portatiles o estaciones de trabajo para prototipar analisis sin depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluacion sobre PrismPandas-Hard (hard_test, n = 500 tareas, 1.000 fixtures de DataFrame, 4 dominios no vistos). Base y modelos entrenados se evaluaron de forma identica (temperature=0.0, max_tokens=512) con ejecucion real de pandas en Python aislado contra los DataFrames visibles y contra DataFrames ocultos con casos limite.

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/PrismPandas-4B (Trained, Ep 3) | 63,40 % | 74,00 % | 79,80 % | 257,6 |
| Qwen/Qwen3.5-4B (Untuned Base) | 29,00 % | 37,60 % | 56,40 % | 271,1 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 74,20 % | 82,40 % | 87,60 % | 325,4 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 68,40 % | 78,00 % | 90,40 % | 261,7 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 67,60 % | 76,80 % | 82,40 % | 323,1 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 63,60 % | 71,00 % | 78,40 % | 377,0 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 33,60 % | 37,80 % | 40,20 % | 470,1 |

Nota del autor: todos los splits usan dominios analiticos estrictamente disjuntos sintetizados por el mismo pipeline oracle de ejecucion pandas a doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b). Los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste fino sobre este corpus. El ajuste fino aporta +34,40 puntos en Both-DF Exec Pass@1 y reduce el numero medio de tokens un 5,0 % frente al base sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB en BF16 (tamano del repo); en cuantizacion GGUF de 4 bits se situaria en el entorno de 2,5 a 3 GB, aunque el autor no publica cifras de VRAM por cuantizacion.
- GPU recomendadas: una GPU consumer con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti, RTX 4070, RTX 4090) permite inferencia en BF16; para cuantizaciones GGUF de 4 bits bastaria una GPU con 4 GB de VRAM. En entornos de servidor, A100 o H100 permiten mayor throughput, aunque no se han publicado mediciones.
- Cabe en GPU consumer: si, en BF16 con 8 GB o mas de VRAM, y en cuantizacion GGUF de 4 bits en GPUs de gama media.
- Opciones de despliegue: llama.cpp u Ollama mediante las cuantizaciones GGUF de flintglass/PrismPandas-4B-GGUF; vLLM y TGI para despliegue en servidor con pesos safetensors (no se ha confirmado compatibilidad explicita en la informacion disponible).
- Latencia y throughput estimados: no disponibles. El unico dato relacionado es el numero medio de tokens generados (257,6), que no equivale a latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DF Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismPandas-4B | 4.205.751.296 | no disponible | 63,40 % | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-4B (base sin ajustar) | 4B (aprox.) | no disponible | 29,00 % | no disponible | Hugging Face |
| Qwen3.8-27B | 27B (aprox.) | no disponible | 63,60 % | no disponible | OpenRouter / Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 68,40 % | no disponible | OpenRouter |
| GPT-OSS-120B | 120B (aprox.) | no disponible | 67,60 % | no disponible | OpenRouter |
| Gemma-4-31B-IT | 31B (aprox.) | no disponible | 74,20 % | no disponible | OpenRouter |

PrismPandas-4B iguala practicamente a Qwen3.8-27B (63,40 % frente a 63,60 %) con una fraccion de los parametros, y queda por debajo de DeepSeek-V3.2 (68,40 %), GPT-OSS-120B (67,60 %) y Gemma-4-31B-IT (74,20 %) en la tarea especifica de analisis pandas. La comparativa debe interpretarse con cautela: los baselines frontier se evaluaron zero-shot sin ajuste fino sobre el corpus, mientras que PrismPandas-4B se ajusto especificamente sobre el. No se dispone de datos de contexto ni de licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se ha entrenado exclusivamente sobre un corpus sintetico en ingles; no se han publicado analisis de sesgos.
- Riesgo de alucinacion: el modelo puede generar codigo pandas sintacticamente valido pero semanticamente incorrecto; la tasa de codigo valido es del 79,80 %, lo que implica que aproximadamente una de cada cinco generaciones no ejecuta correctamente.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; debe conservarse el aviso de licencia.
- Dependencia del dominio: el ajuste fino es especifico de pandas y del corpus PrismPandas-Hard; el rendimiento fuera de tareas de analisis de datos no esta garantizado y puede degradarse respecto al modelo base.
- Evaluacion limitada: los resultados publicados provienen de una unica evaluacion (hard_test, n = 500 tareas) realizada por el autor; no se dispone de evaluacion independiente ni de benchmarks generales (MMLU, HumanEval, GSM8K).
- Modelo reciente y sin traccion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Caveat de produccion: el modelo genera codigo que debe ejecutarse en un entorno aislado; no se recomienda ejecutar su salida directamente en produccion sin revision y sandboxing.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPandas-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPandas-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Dataset PrismSQL-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Dataset PrismSQL-DuckDB-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
