# flintglass/PrismPandas-35B-A3B-GGUF

## Resumen

PrismPandas-35B-A3B-GGUF es la distribucion en formato GGUF del modelo PrismPandas-35B-A3B, desarrollado por Flintglass Labs y publicado por el usuario flintglass. Se trata de un modelo de generacion de texto especializado en la generacion de codigo analitico con pandas y Python para tareas de ciencia de datos, afinado sobre el modelo base Qwen3.6-35B-A3B (segun la comparativa de la model card). Su proposito es resolver un problema concreto: que un modelo local genere codigo pandas correcto y ejecutable sobre DataFrames reales, algo en lo que los modelos generalistas fallan con frecuencia.

El modelo tiene 34.660.610.688 parametros totales y una arquitectura de mezcla de expertos (MoE) con 3B de parametros activos, segun indica el sufijo A3B y la correspondencia con el modelo base Qwen3.6-35B-A3B. Se distribuye bajo licencia Apache-2.0 y esta pensado para ejecutarse en local con llama.cpp u Ollama, con cuantizaciones Q4_K_M (19,71 GB) y Q6_K (26,56 GB). Su relevancia radica en que ofrece una alternativa ejecutable en hardware de consumo para agentes de analisis de datos, con una mejora reportada de 30 puntos porcentuales en ejecucion correcta de codigo pandas frente a su base sin afinar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada de Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 |
| Parametros activos | 3B (segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (19,71 GB), Q6_K (26,56 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 49,7 GB en total) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Por el identificador y la comparativa incluida, se trata de un modelo MoE con 35B de parametros totales y 3B activos, afinado mediante LoRA sobre una base Qwen3.6-35B-A3B. El ajuste se realizo sobre el dataset propio flintglass/PrismPandas-Hard-Corpus, orientado a tareas de generacion de codigo pandas de dificultad elevada con pares de DataFrames como fixtures de evaluacion.

La evaluacion reportada se midio sobre el modelo fusionado en BF16 (merged BF16 / LoRA), mientras que las cuantizaciones GGUF solo se sometieron a pruebas basicas con llama-cli. No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo Python y pandas para manipulacion, agregacion y transformacion de DataFrames.
- Generacion de codigo ejecutable verificado sobre fixtures de DataFrames (tasa de codigo valido del 81,80% en la evaluacion reportada).
- Razonamiento multi-paso orientado a tareas analiticas (el modelo base Qwen3.6 es de tipo razonador, aunque la model card no lo detalla).
- Conversacion multi-turno (tag conversational en el Hub).
- Compatibilidad con endpoints (endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de codigo pandas en local: el modelo produce scripts de manipulacion de DataFrames que pueden ejecutarse directamente en entornos de analisis, gracias a su especializacion en tareas pandas y a su tasa de codigo valido del 81,80%.
- Agentes de ciencia de datos: integrado en un agente que recibe una pregunta sobre un DataFrame y devuelve codigo ejecutable, el modelo puede encadenar pasos de inspeccion, transformacion y agregacion con un consumo medio de 287,1 tokens por tarea.
- Asistentes de notebooks: autocompletado y generacion de celdas pandas dentro de Jupyter, con la ventaja de que la cuantizacion Q4_K_M cabe en 19,71 GB y puede ejecutarse en una GPU de consumo.
- Automatizacion de pipelines ETL: generacion de funciones de limpieza y transformacion de datos que se revisan antes de integrarse en un pipeline de produccion.
- Evaluacion de calidad de datos: el modelo puede generar codigo de validacion (comprobacion de nulos, tipos, duplicados) sobre fixtures de DataFrames, un caso alineado con el corpus de entrenamiento.
- Educacion y formacion en pandas: explicacion y generacion de ejemplos de codigo pandas para estudiantes, ejecutables en local sin depender de APIs externas.
- Prototipado de analisis exploratorio: generacion rapida de codigo de resumen estadistico y visualizacion basica sobre DataFrames de tamaño medio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismPandas-Hard (n = 500 tareas, 1.000 fixtures de DataFrame, evaluacion en BF16):

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismPandas-35B-A3B (BF16) | 61,80% (+30,00 pts) | 75,40% | 81,80% | 287,1 (-39,4%) |
| Qwen/Qwen3.6-35B-A3B (base sin afinar) | 31,80% | 36,40% | 37,80% | 473,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores corresponden al modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con llama-cli y no tienen resultados de benchmark publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB para Q4_K_M (archivo de 19,71 GB) y aproximadamente 27 GB para Q6_K (archivo de 26,56 GB), mas overhead de contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q6_K; RTX 4090 (24 GB) para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) con Q4_K_M; en GPUs de 16 GB no cabe la cuantizacion Q4_K_M completa.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo TGI o vLLM, aunque no se detalla.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia, el modelo consume una media de 287,1 tokens por tarea en la evaluacion, lo que reduce el coste de generacion frente al base (473,9 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento pandas (Exec Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPandas-35B-A3B-GGUF | 34,66B totales / 3B activos | no disponible | 61,80% (BF16) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 31,80% (base sin afinar) | no disponible en la informacion | Hugging Face |
| Alternativas de codigo pandas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base Qwen3.6-35B-A3B sin afinar, donde PrismPandas mejora en 30 puntos porcentuales la ejecucion correcta sobre ambos DataFrames y reduce un 39,4% los tokens medios por tarea. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo genera codigo; existe riesgo de que produzca llamadas a APIs de pandas inexistentes o logica incorrecta, por lo que el codigo debe ejecutarse y revisarse antes de usarlo en produccion. La tasa de codigo valido reportada es del 81,80%, lo que implica que cerca de una de cada cinco generaciones no es valida.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide garantizar el manejo de DataFrames con esquemas muy extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no impone restricciones de uso adicionales conocidas.
- Caveats para produccion: las metricas de benchmark se midieron en BF16 y no en las cuantizaciones GGUF distribuidas, que solo se probaron con llama-cli; el rendimiento real en Q4_K_M y Q6_K puede diferir. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que no cuenta con validacion de la comunidad.
- El modelo esta especializado en pandas; su rendimiento en tareas generales de texto o codigo fuera de ese dominio no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismPandas-35B-A3B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismPandas-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Modelo de referencia Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B (referenciado en la comparativa de la model card)
- Otros enlaces (papers, blogs, demos): no disponible en la informacion proporcionada.
