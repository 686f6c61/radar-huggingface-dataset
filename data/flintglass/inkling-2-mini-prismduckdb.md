# flintglass/Inkling-2-Mini-PrismDuckDB

## Resumen

Inkling-2-Mini-PrismDuckDB es un adaptador LoRA (PEFT) publicado por flintglass que especializa el modelo base thinkingmachines/Inkling-2-Mini en generacion de SQL analitico para DuckDB. El adaptador se ha entrenado sobre el corpus sintetico PrismDuckDB-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido) y esta pensado para consultas OLAP con esquemas en memoria, cubriendo casos dificiles como NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas.

La propuesta es relevante porque el modelo base, segun la model card, obtiene un 1,40 % de Pass@1 en el conjunto hard_test, mientras que el adaptador eleva esa cifra al 47,40 % manteniendo el mismo backbone MoE de 26B parametros totales y 3B activos. Todo el pipeline (datos, entrenamiento y adaptador) se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial. El repositorio ocupa 1,5 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (26B-A3B) heredada del modelo base; adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 26B (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe una version GGUF Q4_K_M de 16,28 GB en el repo hermano |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors); GGUF Q4_K_M en el repositorio GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un modelo MoE de 26B parametros totales con 3B activos por token (configuracion 26B-A3B). El ajuste se realiza mediante LoRA con la libreria PEFT, de modo que solo se actualizan las matrices de bajo rango y el backbone permanece congelado. No se especifica en la informacion disponible el rango LoRA, el alpha, la tasa de aprendizaje ni el numero de pasos.

El entrenamiento usa el dataset flintglass/PrismDuckDB-Hard-Corpus, generado de forma sintetica con google/gemma-4-26b-a4b-it y verificado en vivo contra DuckDB. Cada consulta se evalua contra bases de datos semilla visibles y bases ocultas adversariales que introducen NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas. La seleccion de checkpoint se hizo estrictamente sobre validacion (best_epoch=2). No se reporta si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generacion de SQL analitico para DuckDB con verificacion de ejecucion contra el motor real.
- Razonamiento sobre esquemas OLAP en memoria: agregaciones, window functions, joins, filtros con NULLs y condiciones de frontera.
- Escritura de consultas mas concisas: la model card reporta una reduccion del 53,2 % en tokens de salida medios (de 1192,5 a 557,7).
- Capacidad de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explicito.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de consultas analiticas en pipelines de datos: el modelo traduce preguntas de negocio a SQL de DuckDB sobre tablas en memoria, con una tasa de ejecucion limpia del 86,4 % en el conjunto hard_test, lo que reduce la iteracion manual del analista.
- Asistente integrado en notebooks y entornos de exploracion: al ser un adaptador LoRA ligero (1,5 GB) sobre un backbone MoE de 3B activos, puede cargarse junto al modelo base en un portatil con GPU consumer y usarse para autocompletar SQL sobre dataframes convertidos a DuckDB.
- Validacion automatica de migraciones SQL: el adaptador esta entrenado para detectar NULLs, empates exactos y joins sin coincidencia, por lo que es util como generador de consultas de comprobacion en procesos de migracion entre motores.
- Generacion de tests de regresion de consultas: a partir de un esquema y una consulta de referencia, el modelo puede producir variantes que cubran casos limite (timestamps en frontera, claves duplicadas) para incluirlas en la suite de tests.
- Ensenanza y formacion en SQL analitico: el modelo puede explicar y reescribir consultas DuckDB, sirviendo como tutor en cursos de data engineering con ejemplos verificados contra el motor.
- Backend de un copiloto de BI: integrado mediante PEFT y transformers en un servicio interno, el adaptador responde a peticiones de generacion de SQL en menos de 600 tokens de salida de media, lo que reduce coste y latencia frente a modelos generalistas mas grandes.
- Preprocesado en pipelines de CI/CD: como paso previo a la ejecucion de consultas generadas, el adaptador puede usarse para validar sintaxis y semantica DuckDB antes de desplegar cambios en dashboards.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto hard_test (n=500), con el mismo backbone base y el adaptador entrenado:

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismDuckDB (26B-A3B MoE) | 47,40 % | 86,4 % | 63,6 % | 47,4 % | 557,7 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 37,40 % | 78,4 % | 54,2 % | 37,4 % | 586,5 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 33,80 % | 69,8 % | 48,4 % | 33,8 % | 1855,2 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 33,20 % | 72,2 % | 45,6 % | 33,2 % | 502,5 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 32,20 % | 75,2 % | 49,8 % | 32,2 % | 573,6 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 28,20 % | 64,2 % | 40,2 % | 28,2 % | 696,6 |
| Base identico (thinkingmachines/Inkling-2-Mini) | 1,40 % | 3,2 % | 1,8 % | 1,4 % | 1192,5 |

Mejoras clave del adaptador frente al base: +46,00 puntos en Pass@1, ejecucion limpia del 3,2 % al 86,4 % y reduccion del 53,2 % en tokens de salida medios.

## Requisitos de hardware

- VRAM para inferencia: el adaptador LoRA ocupa 1,5 GB en disco; el backbone MoE de 26B-A3B requiere aproximadamente 52-55 GB en BF16/FP16, unos 26-30 GB en cuantizacion de 8 bits y en torno a 14-17 GB en Q4_K_M (la version GGUF publicada pesa 16,28 GB).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 24 GB o RTX 3090 24 GB para Q4_K_M.
- GPU consumer: cabe en RTX 4090 y RTX 3090 con cuantizacion Q4_K_M; en tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB) es ajustado y puede requerir offload parcial a CPU.
- Opciones de despliegue: transformers + peft para cargar el adaptador sobre el base; llama.cpp u Ollama usando el GGUF Q4_K_M del repo hermano; vLLM y TGI son compatibles con el backbone base, aunque la carga directa de adaptadores LoRA en vLLM no esta verificada en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo reporta el numero medio de tokens de salida (557,7), no tiempos por token ni peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 hard_test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismDuckDB | 26B totales / 3B activos (MoE) + LoRA | no disponible | 47,40 % | Apache-2.0 | HF (adaptador PEFT y GGUF) |
| Gemma-4-31B-IT | 31B densos | no disponible | 37,40 % | no disponible en la informacion proporcionada | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 33,20 % | no disponible en la informacion proporcionada | HF |
| Qwen3.6-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | 28,20 % | no disponible en la informacion proporcionada | HF |
| Base Inkling-2-Mini | 26B totales / 3B activos (MoE) | no disponible | 1,40 % | Apache-2.0 | HF |

El adaptador lidera la comparativa en Pass@1 y tasa de ejecucion limpia, con un coste en tokens de salida comparable al de modelos densos mas grandes y muy inferior al de GPT-OSS-120B.

## Limitaciones y advertencias

- El adaptador solo se ha evaluado en esquemas analiticos sinteticos en memoria; el I/O externo (S3, Parquet) y las extensiones de DuckDB quedan fuera de la distribucion evaluada, segun la propia model card.
- El corpus de entrenamiento es 100 % sintetico, generado por google/gemma-4-26b-a4b-it; esto puede introducir sesgos y estilos de consulta propios del generador y limitar la generalizacion a esquemas reales.
- La tasa de exito en el conjunto hard_test es del 47,40 %, de modo que mas de la mitad de las consultas no producen el resultado exacto esperado; no es un modelo fiable sin verificacion posterior.
- El modelo base tiene 26B parametros totales, por lo que el despliegue en produccion exige GPU de gama alta o cuantizacion agresiva; el adaptador por si solo no es autonomo y requiere cargar el backbone.
- No se especifican los idiomas soportados; la model card esta en ingles y no hay evidencia de buen rendimiento en castellano.
- No hay informacion sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad.
- La licencia Apache-2.0 cubre el adaptador y el corpus; conviene verificar por separado la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDuckDB
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDuckDB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
