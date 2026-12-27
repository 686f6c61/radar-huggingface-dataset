# flintglass/Gemma-4-E4B-PrismDuckDB

## Resumen

`flintglass/Gemma-4-E4B-PrismDuckDB` es un adaptador LoRA de tipo PEFT (Wave 54) publicado por el usuario flintglass, especializado en generación y depuración de SQL analítico para DuckDB. Se construye sobre el modelo base `google/gemma-4-e4b-it` y se entrena exclusivamente con el corpus sintético `flintglass/PrismDuckDB-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido), donde cada consulta se verifica en instancias reales de DuckDB contra bases de datos visibles y bases adversarias ocultas (NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas).

El objetivo es mejorar la fiabilidad de consultas analíticas OLAP en un modelo pequeño: según la model card, el adaptador eleva la tasa de acierto exacto Pass@1 en el conjunto `hard_test` del 19,60 % del base al 37,60 %, reduce un 29,2 % los tokens de salida medios (de 752,6 a 532,9) y mejora la tasa de ejecución limpia del 50,8 % al 77,6 %. Es relevante ahora porque demuestra que un ajuste LoRA de bajo coste (repo de 0,3 GB) sobre un modelo de alrededor de 4,5B de parámetros efectivos puede igualar en este dominio especializado a modelos mucho mayores como Gemma-4-31B-IT (37,40 %) o GPT-OSS-120B (33,80 %), manteniendo una licencia completamente Apache-2.0.

La información disponible no detalla la arquitectura interna del modelo base ni la longitud de contexto; estos datos figuran como "no disponible" en la tabla de especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre `google/gemma-4-e4b-it` (arquitectura del base no detallada) |
| Parametros totales | No disponible (el adaptador pesa 0,3 GB; el base se describe en la model card como "4.5B effective") |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe una variante GGUF `Q4_K_M` en el repo `flintglass/Gemma-4-E4B-PrismDuckDB-GGUF` (4,94 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA (`adapter_model.safetensors`); GGUF `Q4_K_M` en el repositorio hermano |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de PEFT que se carga sobre el modelo base `google/gemma-4-e4b-it`. La model card no especifica el rango del LoRA, los módulos adaptados, la tasa de aprendizaje ni la configuración de entrenamiento; únicamente indica que la selección del checkpoint se realizó estrictamente sobre el conjunto de validación (`best_epoch=2`).

Los datos de entrenamiento provienen del corpus sintético `flintglass/PrismDuckDB-Hard-Corpus`, generado con `google/gemma-4-26b-a4b-it` y verificado en vivo con DuckDB. La división es de 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido (`hard_test`). Cada consulta se valida contra bases de datos semilla visibles y contra bases adversarias ocultas que introducen NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas. No se menciona RLHF, DPO ni otros pasos de alineación sobre el adaptador.

## Capacidades

- Generación de consultas SQL analítico para DuckDB (OLAP), verificadas frente a esquemas en memoria.
- Robustez ante casos adversariales: NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas.
- Depuración y corrección de consultas SQL: ejecución limpia del 77,6 % en `hard_test` según la model card.
- Razonamiento de datos: el modelo produce consultas más concisas tras el ajuste (532,9 tokens de media frente a 752,6 del base).
- Capacidades heredadas del modelo base `google/gemma-4-e4b-it`: no detalladas en la información proporcionada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el corpus de ajuste es sintético y orientado a SQL).

## Casos de uso

- Generación de SQL analítico en entornos DuckDB: el modelo puede convertir preguntas de negocio en consultas OLAP ejecutables sobre esquemas en memoria, con una tasa de ejecución limpia del 77,6 % en el conjunto `hard_test`.
- Asistente de exploración de datos en notebooks: integrado con `duckdb` en Python, el modelo propone consultas para agregaciones, ventanas y joins, reduciendo la longitud media de la respuesta un 29,2 % respecto al base.
- Revisión y corrección de consultas existentes: el ajuste sobre casos adversariales (NULLs, empates, joins sin coincidencia) lo hace adecuado para auditar SQL que falla en fronteras conocidas.
- Pipelines ETL de validación: puede generar consultas de comprobación de integridad (claves duplicadas, timestamps límite) como parte de una batería de tests de calidad en CI.
- Formación y benchmarking interno: sirve como referencia de que un LoRA de bajo coste sobre un modelo de ~4,5B efectivos puede competir en un dominio acotado con modelos 30B+ en SQL DuckDB.
- Prototipado en local con `llama.cpp` u Ollama: usando la variante GGUF `Q4_K_M` (4,94 GB), puede desplegarse en estaciones de trabajo para experimentar con generación SQL sin depender de servicios externos.
- Generación de documentación de esquemas y consultas de ejemplo: el base `gemma-4-e4b-it` está orientado a instrucciones; el adaptador refuerza la salida en dialecto DuckDB, lo que facilita producir ejemplos coherentes para catálogos de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor en `hard_test` (n=500), con evaluación idéntica para base y modelo ajustado:

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismDuckDB` (4.5B effective) | 37,60 % | 77,6 % | 51,6 % | 37,6 % | 532,9 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 37,40 % | 78,4 % | 54,2 % | 37,4 % | 586,5 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 33,80 % | 69,8 % | 48,4 % | 33,8 % | 1855,2 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 33,20 % | 72,2 % | 45,6 % | 33,2 % | 502,5 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 32,20 % | 75,2 % | 49,8 % | 32,2 % | 573,6 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 28,20 % | 64,2 % | 40,2 % | 28,2 % | 696,6 |
| Base idéntico (`google/gemma-4-e4b-it`) | 19,60 % | 50,8 % | 31,8 % | 19,6 % | 752,6 |

La model card también reporta la mejora agregada frente al base: +18,00 puntos en Pass@1 All-DuckDB, +26,8 puntos en ejecución limpia y una reducción del 29,2 % en tokens de salida. No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador: 0,3 GB adicionales sobre el modelo base; el base se describe como "4.5B effective", por lo que la memoria total depende de la precisión elegida.
- Variante GGUF `Q4_K_M` (4,94 GB): apta para GPU de consumo con 8 GB de VRAM o más; también ejecutable en CPU con `llama.cpp` u Ollama, a costa de mayor latencia.
- GPU recomendadas: no se especifican en la información disponible; por tamaño del modelo, encajan GPUs consumer de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) en cuantización Q4, y GPUs de datacenter (A100, H100) para lote grande en precisión completa.
- Opciones de despliegue: `transformers` + `peft` (cargando el adaptador sobre `google/gemma-4-e4b-it`), `llama.cpp` y Ollama mediante el repo GGUF. No se mencionan vLLM, TGI ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Pass@1 DuckDB Hard | Exec Rate | Avg Tokens | Tamaño | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| `flintglass/Gemma-4-E4B-PrismDuckDB` | 37,60 % | 77,6 % | 532,9 | ~4,5B efectivos | Apache-2.0 | Hugging Face (LoRA + GGUF) |
| `google/gemma-4-31b-it` | 37,40 % | 78,4 % | 586,5 | 31B | No disponible en la información | Hugging Face |
| `openai/gpt-oss-120b` | 33,80 % | 69,8 % | 1855,2 | 120B | No disponible en la información | Hugging Face |
| `qwen/qwen3.5-27b` | 32,20 % | 75,2 % | 573,6 | 27B | No disponible en la información | Hugging Face |
| `google/gemma-4-e4b-it` (base) | 19,60 % | 50,8 % | 752,6 | ~4,5B efectivos | No disponible en la información | Hugging Face |

El adaptador iguala en Pass@1 al Gemma-4-31B-IT en este dominio, con menos tokens medios de salida, y supera a GPT-OSS-120B y a Qwen3.5-27B en el conjunto `hard_test` publicado por el autor. Las cifras son del propio autor y la evaluación está restringida a un dominio sintético de SQL en memoria.

## Limitaciones y advertencias

- Los resultados son autoinformados por el autor y se limitan a esquemas analíticos sintéticos en memoria; el I/O externo de S3/Parquet y las extensiones de DuckDB quedan fuera de la distribución evaluada.
- El corpus de entrenamiento es sintético (generado con `google/gemma-4-26b-a4b-it`), lo que puede introducir sesgos de estilo y limitar la generalización fuera del patrón de consultas del corpus.
- Riesgo de alucinación de nombres de tablas, columnas o funciones de DuckDB no vistas en el entrenamiento; no se ha medido fuera del conjunto `hard_test`.
- No se especifican idiomas soportados; el ajuste está orientado a inglés técnico y SQL, y no hay datos sobre calidad en castellano.
- La licencia del adaptador es Apache-2.0, pero el uso comercial depende también de los términos del modelo base `google/gemma-4-e4b-it` y de los modelos generadores del corpus sintético, no detallados aquí.
- No se detallan la longitud de contexto ni capacidades de tool calling, agentes o visión; no deben asumirse en producción sin validación.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, lo que refleja un estado muy temprano de publicación.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDuckDB
- Variante GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDuckDB-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
