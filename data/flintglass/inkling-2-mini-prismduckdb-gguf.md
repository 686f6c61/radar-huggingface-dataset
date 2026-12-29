# flintglass/Inkling-2-Mini-PrismDuckDB-GGUF

## Resumen

Inkling-2-Mini-PrismDuckDB-GGUF es la version cuantizada en GGUF (Q4_K_M) de un ajuste fino especializado en SQL analitico para DuckDB, derivado del modelo base thinkingmachines/Inkling-2-Mini. Lo publica el usuario flintglass y se distribuye con licencia Apache-2.0. El repositorio pesa 17,5 GB y los metadatos del Hub indican 26.070.385.152 parametros totales, con arquitectura MoE de 26B-A3B (3B activos) segun la model card.

El problema que resuelve es concreto: la generacion de consultas analiticas complejas en DuckDB (ASOF JOIN, QUALIFY, funciones de ventana, agregaciones con NULLs, empates exactos y joins no correspondidos) que requieren ejecucion correcta sobre el motor real. El ajuste se realizo sobre el corpus sintetico flintglass/PrismDuckDB-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 en un conjunto hard_test reservado), con verificacion en vivo contra DuckDB.

Es relevante para equipos de data engineering y analitica que necesitan un modelo pequeño, ejecutable en local con llama.cpp u Ollama, que reduzca errores de ejecucion y verbosidad en consultas DuckDB sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (26B-A3B), transformer, segun model card |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | 3B (A3B, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado, 16,28 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, una arquitectura Mixture of Experts de 26.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (26B-A3B). Sobre ese base se aplico un ajuste mediante un adaptador PEFT LoRA (flintglass/Inkling-2-Mini-PrismDuckDB), posteriormente fusionado y cuantizado a GGUF Q4_K_M.

El entrenamiento utilizo exclusivamente el dataset sintetico flintglass/PrismDuckDB-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado ejecutando cada consulta en DuckDB contra bases de datos semilla visibles y bases ocultas adversariales (NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas). La seleccion de checkpoint fue estricta sobre validacion (best_epoch=2). No se indica en la informacion disponible si hubo RLHF, DPO u otras etapas de alineamiento adicionales fuera de este ajuste supervisado.

## Capacidades

- Generacion de SQL analitico para DuckDB: joins (incluido ASOF JOIN), QUALIFY, funciones de ventana y agregaciones complejas.
- Resolucion de casos adversariales: NULLs, empates exactos, joins no correspondidos, timestamps en frontera y claves duplicadas.
- Reduccion notable de verbosidad en la respuesta (de 1192,5 a 557,7 tokens de media segun la model card).
- Inferencia local con llama.cpp y Ollama, y compatibilidad con endpoints (tag endpoints_compatible).
- Uso conversacional (tag conversational).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Generacion de consultas analiticas en DuckDB para notebooks y scripts de analitica: el modelo produce SQL directamente ejecutable, con tasas de ejecucion limpia del 86,4 % en el conjunto hard_test, lo que reduce iteraciones manuales.
- Validacion y reparacion de consultas SQL existentes: dado un error de syntax o un resultado vacio por NULL o empates, el ajuste esta entrenado en esos patrones adversariales, por lo que puede proponer correcciones especificas para DuckDB.
- Pipelines de data engineering en CI: integrar el modelo en un paso que genere consultas de comprobacion o transformaciones sobre tablas Parquet en memoria antes de desplegar cambios de esquema.
- Asistentes para analistas de negocio: el modelo responde en 557 tokens de media, lo que permite ciclos de conversacion rapidos en herramientas tipo chat sin salir del entorno local.
- Extraccion de metricas y atribucion de conversiones: la model card ejemplifica casos con ASOF JOIN y QUALIFY para atribucion por cliente usando el ultimo evento, un patron frecuente en analitica de producto.
- Prototipado de cuadros de mando sin salida a red: al ejecutarse con Ollama o llama.cpp, el modelo es apto para entornos con datos sensibles donde no se permite enviar consultas a APIs externas.
- Formacion y documentacion interna: generar consultas de ejemplo comentadas sobre esquemas propios para guiar a equipos menos familiarizados con la sintaxis de DuckDB.

## Benchmarks y rendimiento

Resultados en el conjunto hard_test (n=500) segun la model card, comparados con los modelos que el autor incluye en la propia ficha:

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismDuckDB (26B-A3B MoE) | 47,40 % | 86,4 % | 63,6 % | 47,4 % | 557,7 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 37,40 % | 78,4 % | 54,2 % | 37,4 % | 586,5 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 33,80 % | 69,8 % | 48,4 % | 33,8 % | 1855,2 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 33,20 % | 72,2 % | 45,6 % | 33,2 % | 502,5 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 32,20 % | 75,2 % | 49,8 % | 32,2 % | 573,6 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 28,20 % | 64,2 % | 40,2 % | 28,2 % | 696,6 |
| Identical Base (thinkingmachines/Inkling-2-Mini) | 1,40 % | 3,2 % | 1,8 % | 1,4 % | 1192,5 |

Nota: estos datos provienen exclusivamente de la model card del autor y estan restringidos a consultas SQL analiticas en memoria; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 16,28 GB en disco; se requiere al menos ~16-20 GB de VRAM/ memoria unificada para cargarlo completo con contexto moderado, mas overhead de KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para produccion; una RTX 4090 (24 GB) entra justo en cuantizacion Q4_K_M con contexto limitado.
- Consumer GPU: si cabe en RTX 4090 (24 GB) y en configuraciones con 32 GB de memoria unificada tipo Mac con Apple Silicon (con margen para contexto); no cabe en GPUs de 16 GB o menos con esta cuantizacion.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run hf.co/flintglass/Inkling-2-Mini-PrismDuckDB-GGUF:Q4_K_M), y backends compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SQL DuckDB (Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Inkling-2-Mini-PrismDuckDB-GGUF (este) | 26B-A3B | no disponible | 47,40 % | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | 26B-A3B | no disponible | 1,40 % | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 37,40 % | no disponible | Hugging Face (google/gemma-4-31b-it) |
| Qwen3.6-35B-A3B | 35B-A3B | no disponible | 28,20 % | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 33,20 % | no disponible | API / pesos abiertos |

Los datos de rendimiento de la comparativa proceden de la model card del autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- La evaluacion se limita a SQL analitico en memoria; el autor declara explicitamente que la E/S externa a S3/Parquet y las extensiones de DuckDB quedan fuera de la distribucion evaluada.
- Los benchmarks comparativos estan auto-contenidos en esquemas sinteticos generados con un modelo (google/gemma-4-26b-a4b-it); los resultados pueden no trasladarse a esquemas reales con mayor variabilidad.
- No hay datos de sesgos conocidos ni de cobertura idiomatica; la ficha del repositorio no declara idiomas soportados.
- Riesgo de alucinacion en consultas fuera del dominio DuckDB: el ajuste puede degradar capacidades generales del base al estar centrado en un dominio estrecho.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos completos; no hay comparativa publicada entre Q4_K_M y el adaptador original en precision superior.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben verificarse con la licencia de thinkingmachines/Inkling-2-Mini, dato no disponible en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Inkling-2-Mini-PrismDuckDB-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Inkling-2-Mini-PrismDuckDB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Modelo de generacion del corpus: https://huggingface.co/google/gemma-4-26b-a4b-it
- Otros modelos citados en los benchmarks: https://huggingface.co/google/gemma-4-31b-it, https://huggingface.co/openai/gpt-oss-120b, https://huggingface.co/deepseek/deepseek-v3.2, https://huggingface.co/qwen/qwen3.5-27b, https://huggingface.co/qwen/qwen3.6-35b-a3b
