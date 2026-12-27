# flintglass/PrismDuckDB-9B

## Resumen

PrismDuckDB-9B es un adaptador LoRA (PEFT) de código abierto publicado por flintglass que convierte al modelo base Qwen/Qwen3.5-9B (9.000 millones de parámetros) en un especialista en SQL analítico para DuckDB. Se entrenó sobre el corpus sintético PrismDuckDB-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido), donde cada consulta se verificó ejecutándola en DuckDB contra bases de datos semilla visibles y bases adversarias ocultas (NULLs, empates exactos, joins sin coincidencia, marcas temporales límite y claves duplicadas).

El modelo resuelve un problema concreto de ingeniería de datos: la generación de consultas OLAP correctas sobre el dialecto de DuckDB, un terreno donde los modelos generalistas fallan con frecuencia por diferencias sintácticas respecto a PostgreSQL o MySQL. El adaptador eleva la tasa de acierto exacto Pass@1 en el conjunto hard_test del 16,80 % (base) al 38,20 %, y la tasa de ejecución limpia del 47,8 % al 79,0 %, con una reducción del 18,8 % en tokens de salida.

Es relevante ahora por su licencia Apache-2.0 completa, su tamaño compacto (el repositorio del adaptador ocupa 0,2 GB) y porque, según la model card, supera en esa tarea a modelos mucho mayores como Gemma-4-31B-IT, GPT-OSS-120B, DeepSeek-V3.2 o Qwen3.8-27B. Existe además una versión GGUF Q4_K_M standalone de 5,29 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | 9B (modelo base); tamano del adaptador: 0,2 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repo hermano PrismDuckDB-9B-GGUF (5,29 GB); no se detallan otras |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors, PEFT); GGUF Q4_K_M en el repo standalone |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B, un transformer causal de 9.000 millones de parámetros. No se modifica la arquitectura del modelo base: el adaptador se carga con PEFT y se aplica sobre los pesos originales, de modo que la inferencia puede hacerse en dos formatos (adaptador + base, o GGUF fusionado). La model card no detalla el rango del LoRA, los módulos objetivo ni hiperparámetros de entrenamiento.

El entrenamiento utilizó exclusivamente el dataset sintético flintglass/PrismDuckDB-Hard-Corpus, generado con google/gemma-4-26b-a4b-it y verificado en vivo con DuckDB. Cada consulta se comprobó contra bases de datos semilla visibles y bases adversarias ocultas diseñadas para forzar errores típicos: NULLs, empates exactos en ordenaciones, joins sin coincidencia, marcas temporales en fronteras y claves duplicadas. La selección de checkpoint fue estricta sobre validación (best_epoch=2); no se menciona RLHF ni DPO.

## Capacidades

- Generación de SQL analítico (OLAP) específicamente para el dialecto de DuckDB.
- Razonamiento sobre esquemas de datos en memoria y consultas de agregación, ventanas y joins.
- Verificación de resultados frente a casos adversarios: manejo de NULLs, empates, duplicados y fronteras temporales.
- Salida más concisa que el modelo base (456,2 tokens de media frente a 562,1).
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües, visión o audio: no documentadas en la información disponible.
- Modo thinking: no documentado en la información disponible.

## Casos de uso

- Generación de consultas analíticas en pipelines de BI: el modelo traduce preguntas de negocio a SQL de DuckDB con mayor tasa de ejecución limpia (79,0 %) que el base (47,8 %), reduciendo reintentos en producción.
- Asistente de exploración de datos: integrado en un notebook o herramienta de análisis, permite escribir consultas sobre tablas Parquet locales o vistas en memoria sin que el analista conozca el dialecto DuckDB.
- Migración de SQL desde PostgreSQL/MySQL a DuckDB: el adaptador conoce las particularidades de DuckDB y puede reescribir consultas con funciones analíticas y tipos específicos.
- Validación automática de consultas en CI/CD: como generador de SQL de referencia en tests de regresión de modelos de datos, aprovechando su exec rate del 79 %.
- Educación y formación en SQL analítico: genera consultas comentadas sobre esquemas de ejemplo, útil en entornos de aprendizaje donde se ejecuta contra DuckDB embebido.
- Detección de consultas problemáticas: gracias al entrenamiento con casos adversarios, puede usarse para proponer reescrituras que eviten errores por NULLs, duplicados o joins incompletos.
- Procesamiento local en portátil: la versión GGUF Q4_K_M de 5,29 GB permite ejecutar el especialista en Ollama o llama.cpp sin GPU de gama alta, útil para equipos de datos con requisitos de privacidad.

## Benchmarks y rendimiento

Resultados en el conjunto hard_test (n=500), según la model card:

| Modelo | Pass@1 exacto | Exec rate | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismDuckDB-9B | 38,20 % | 79,0 % | 52,0 % | 38,2 % | 456,2 |
| Gemma-4-31B-IT | 37,40 % | 78,4 % | 54,2 % | 37,4 % | 586,5 |
| GPT-OSS-120B | 33,80 % | 69,8 % | 48,4 % | 33,8 % | 1855,2 |
| DeepSeek-V3.2 | 33,20 % | 72,2 % | 45,6 % | 33,2 % | 502,5 |
| Qwen3.8-27B | 32,20 % | 75,2 % | 49,8 % | 32,2 % | 573,6 |
| Qwen3.6-35B-A3B | 28,20 % | 64,2 % | 40,2 % | 28,2 % | 696,6 |
| Qwen3.5-9B (base) | 16,80 % | 47,8 % | 26,0 % | 16,8 % | 562,1 |

La mejora frente al base es de +21,40 puntos en Pass@1 exacto. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB sobre el modelo base de 9B. En fp16/bf16, Qwen3.5-9B requiere aproximadamente 18-20 GB de VRAM; en cuantización 4 bits (GGUF Q4_K_M de 5,29 GB) caben en torno a 6-8 GB de VRAM o RAM.
- GPU recomendadas: A100 40/80 GB, H100 y L40S para fp16 con batch alto; RTX 4090 (24 GB) para fp16 con holgura; RTX 3090 (24 GB) equivalente.
- GPU de consumo: sí, la versión GGUF Q4_K_M cabe en GPUs de 8 GB y en equipos con 8-16 GB de RAM mediante inferencia en CPU.
- Opciones de despliegue: PEFT + transformers para el adaptador; llama.cpp, Ollama y cualquier runtime GGUF para el repo standalone; vLLM y TGI no se documentan en la información disponible.
- Latencia y throughput: no disponibles. El único dato indirecto es la longitud media de salida (456,2 tokens), inferior a la del base (562,1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 DuckDB (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDuckDB-9B | 9B (LoRA) | No disponible | 38,20 % | Apache-2.0 | HF (adaptador + GGUF) |
| Gemma-4-31B-IT | 31B | No disponible | 37,40 % | No disponible en la información | google/gemma-4-31b-it |
| GPT-OSS-120B | 120B | No disponible | 33,80 % | No disponible en la información | openai/gpt-oss-120b |
| DeepSeek-V3.2 | No disponible | No disponible | 33,20 % | No disponible en la información | deepseek/deepseek-v3.2 |
| Qwen3.5-9B (base) | 9B | No disponible | 16,80 % | Apache-2.0 (base) | Qwen/Qwen3.5-9B |

La comparación se limita a la métrica de la tarea declarada por el autor. No hay datos de contexto, licencia de los modelos comparados en la información proporcionada ni de otros benchmarks que permitan una comparativa más amplia.

## Limitaciones y advertencias

- Distribución sintética: los benchmarks cubren esquemas analíticos en memoria; el I/O externo (S3, Parquet remoto) y las extensiones de DuckDB quedan fuera de la distribución evaluada.
- Pass@1 del 38,20 %: pese a la mejora, más de la mitad de las consultas no producen el resultado exacto; el modelo necesita validación o reintentos en producción.
- Sesgos conocidos: no se han documentado en la información disponible.
- Riesgo de alucinación: no se documenta explícitamente, pero la generación de SQL es propensa a errores de nombre de columna y funciones; los datos de exec rate (79,0 %) implican un 21 % de consultas que no ejecutan limpiamente.
- Limitaciones idiomáticas: no se declaran idiomas soportados; no consta soporte multilingüe verificado.
- Licencia: Apache-2.0 declarada para el adaptador; conviene verificar que la licencia del base Qwen/Qwen3.5-9B es compatible para el uso comercial previsto.
- Contexto: no se ha publicado la longitud de ventana; no se debe asumir capacidad de esquemas de datos extensos.
- Repositorio recién creado (0 descargas, 0 likes a fecha de la ficha): sin validación de la comunidad ni issues conocidos; el autor declara una "Wave 54" de modelos, lo que sugiere publicación masiva y poca madurez por versión.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismDuckDB-9B
- Versión GGUF Q4_K_M: https://huggingface.co/flintglass/PrismDuckDB-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
