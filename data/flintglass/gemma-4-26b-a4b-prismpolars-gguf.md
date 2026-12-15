# flintglass/Gemma-4-26B-A4B-PrismPolars-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismPolars-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismPolars`, un ajuste fino del modelo base Gemma-4-26B-A4B especializado en generacion de codigo Python para ingenieria de datos con la libreria Polars. Lo publica el usuario de Hugging Face `flintglass` bajo licencia Apache-2.0 y está disenado para ejecutarse con `llama.cpp` y Ollama.

El modelo cuenta con 25.233.142.046 parametros totales segun los metadatos del Hub, y el sufijo "A4B" del nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos, aunque la model card no detalla la arquitectura interna. El repositorio GGUF ocupa 35,9 GB e incluye cuantizaciones Q4_K_M (15,64 GB) y Q5_K_M (17,82 GB).

Su relevancia inmediata radica en que ofrece una alternativa cuantizada y ejecutable en hardware de consumo para tareas de generacion de codigo Polars, un nicho especifico de ingenieria de datos, con una licencia permisiva Apache-2.0. El autor reporta un 64,80% de Both-DF Exec Pass@1 en su corpus de evaluacion `PrismPolars-Hard-Corpus`, con una mejora de +18,60 puntos respecto al modelo base y un 93,60% de codigo valido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida del sufijo "A4B" del nombre; detalles no disponibles |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub) |
| Parametros activos | ~4B (inferido del sufijo "A4B"; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (15,64 GB), Q5_K_M (17,82 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | flintglass/Gemma-4-26B-A4B-PrismPolars |
| Dataset de entrenamiento | flintglass/PrismPolars-Hard-Corpus |
| Tamano del repositorio | 35,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de lo que se deduce del nombre del modelo: un Gemma-4 de 26B parametros totales con arquitectura MoE y aproximadamente 4B parametros activos ("A4B"). El modelo es un ajuste fino de `flintglass/Gemma-4-26B-A4B-PrismPolars`, entrenado sobre el dataset `flintglass/PrismPolars-Hard-Corpus`, orientado a tareas de generacion de codigo Polars para ingenieria de datos en Python.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica metrica de rendimiento reportada es el 64,80% de Both-DF Exec Pass@1 en `PrismPolars-Hard-Corpus` (+18,60 puntos frente al modelo base) y un 93,60% de codigo valido.

## Capacidades

- Generacion de codigo Python especializado en la libreria Polars para ingenieria de datos.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte de ejecucion local mediante `llama.cpp` y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingue limitada al ingles (tag `en`).
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Generacion de pipelines de transformacion de datos con Polars: el modelo puede producir codigo Python que use expresiones lazy, `group_by`, `join` y `pivot` sobre DataFrames, aprovechando su ajuste especifico en el dominio.
- Asistente de refactorizacion de codigo pandas a Polars: dado que el modelo esta entrenado en Polars, puede convertir fragmentos de codigo de pandas en equivalentes idiomaticos de Polars.
- Autocompletado en entornos de desarrollo para ingenieria de datos: integrable como backend de un plugin de editor mediante `llama.cpp` o Ollama, ofreciendo sugerencias de codigo Polars en local.
- Generacion de tests unitarios para funciones de transformacion de datos: el modelo puede producir casos de prueba con `polars.testing` a partir de una especificacion de funcion.
- Documentacion automatica de scripts de datos: el modelo puede generar docstrings y comentarios explicativos para funciones que manipulan DataFrames.
- Prototipado rapido de ETL en notebooks: ejecutado en local con Ollama, permite iterar sobre transformaciones de datos sin depender de APIs externas, util en entornos con requisitos de privacidad.
- Evaluacion de calidad de codigo generado: con un 93,60% de codigo valido reportado, es adecuado para tareas donde la sintaxis correcta y la ejecutabilidad son criticas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Both-DF Exec Pass@1 (PrismPolars-Hard-Corpus) | 64,80% | +18,60 puntos vs modelo base |
| Valid Code (PrismPolars-Hard-Corpus) | 93,60% | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para la cuantizacion Q4_K_M (15,64 GB de pesos) y aproximadamente 18 GB para Q5_K_M (17,82 GB), mas overhead de contexto KV cache.
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar Q4_K_M y Q5_K_M con margen; A100 y H100 sobradas para cualquier cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16-20 GB con Q4_K_M, aunque el margen para contexto largo sera reducido.
- Opciones de despliegue: `llama.cpp`, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismPolars-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF (por ejemplo, servidores con endpoints compatibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismPolars-GGUF | 25,2B totales (~4B activos) | No disponible | Apache-2.0 | GGUF | Especializado en Polars |
| flintglass/Gemma-4-26B-A4B-PrismPolars | 25,2B totales (~4B activos) | No disponible | Apache-2.0 | Safetensors (presumible) | Modelo base del ajuste |
| Modelos Gemma-4-26B-A4B genericos | ~26B | No disponible | Segun licencia Gemma | Multiples | No especializados en Polars |

No se dispone de datos suficientes para una comparativa detallada con modelos de la misma categoria en tareas de generacion de codigo Polars.

## Limitaciones y advertencias

- El modelo solo soporta ingles segun los metadatos; no se garantiza calidad en castellano ni otros idiomas.
- La especializacion en Polars puede implicar un rendimiento inferior en tareas generales de generacion de codigo o texto fuera de ese dominio.
- No se documentan sesgos conocidos, pero al ser un ajuste fino sobre un modelo base, hereda los sesgos del modelo original.
- Riesgo de alucinacion en APIs de Polars poco frecuentes o en versiones recientes de la libreria.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma puede tener condiciones adicionales que deben verificarse antes de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre longitud de contexto, lo que limita la planificacion de casos de uso con documentos largos.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo original en safetensors; el impacto en tareas de codigo Polars no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPolars-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPolars
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
