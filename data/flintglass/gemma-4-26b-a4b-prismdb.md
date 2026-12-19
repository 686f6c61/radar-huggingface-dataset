# flintglass/Gemma-4-26B-A4B-PrismDB

## Resumen

Gemma-4-26B-A4B-PrismDB es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it, un modelo de arquitectura MoE con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token. El adaptador especializa el modelo en tres motores de bases de datos: SQL OLAP sobre DuckDB, PostgreSQL 16/17 con Row-Level Security (RLS) estricta y ORM moderno con SQLAlchemy 2.0. El objetivo es convertir un modelo generalista en un especialista local de SQL y ORM con licencia Apache-2.0.

El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador LoRA en formato safetensors, no los pesos completos del modelo base. El autor reporta mejoras en una evaluación de 600 tareas held-out verificadas mediante ejecución real: la macro Pass@1 pasa del 61,50 % al 76,33 % (+14,83 puntos) y la longitud media de salida se reduce un 42,8 % (de 825,1 a 471,8 tokens). Es relevante porque propone un flujo de evaluación verificado por ejecución (DuckDB en vivo, parser C libpg_query para PostgreSQL y ejecución dual en SQLite para SQLAlchemy) frente a benchmarks sintéticos estáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, heredada de google/gemma-4-26b-a4b-it |
| Parametros totales | 26B (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | ~4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repo; existe una version GGUF publicada por el autor |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) entrenado sobre google/gemma-4-26b-a4b-it, un modelo MoE con 26B parámetros totales y ~4B activos. El adaptador se ha entrenado con tres corpus propietarios del autor, todos declarados Apache-2.0: flintglass/PrismSQL-DuckDB-Hard-Corpus, flintglass/PrismPostgres-Hard-Corpus y flintglass/PrismSQLAlchemy-Hard-Corpus. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación metodológica destacada es la verificación por ejecución real: las consultas DuckDB OLAP se ejecutan sobre dos instantáneas de base de datos (muestra y base oculta con casos límite); las consultas y DDL de PostgreSQL 16/17 con RLS se compilan con el parser C oficial libpg_query (vía pglast); y el código SQLAlchemy 2.0 se ejecuta sobre dos bases SQLite con comprobación estricta de sintaxis 2.0. La selección de checkpoint se realizó únicamente sobre validación, con protocolo 1-shot y temperature=0.0 idéntico para base y modelo ajustado.

## Capacidades

- Generación de consultas SQL OLAP para DuckDB, incluyendo agregaciones, ventanas y consultas analíticas.
- Generación de DDL, consultas y políticas de Row-Level Security (RLS) estricta para PostgreSQL 16/17.
- Generación de código ORM moderno con SQLAlchemy 2.0, con sintaxis estricta verificada.
- Especialización multibase de datos: un único adaptador cubre los tres motores sin cambiar de modelo.
- Reducción de verbosidad: la longitud media de salida cae un 42,8 % respecto al base, lo que sugiere respuestas más concisas y directas.
- Capacidades generales heredadas del modelo base (razonamiento, código, tool calling) no verificadas específicamente tras el ajuste; no disponibles en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente en la información.

## Casos de uso

- Generación de consultas analíticas en DuckDB para pipelines de datos locales: el adaptador produce SQL OLAP ejecutable verificado contra dos instantáneas de base de datos, lo que reduce errores de sintaxis y de referencia a columnas en entornos de análisis embebido.
- Migración y diseño de esquemas PostgreSQL con RLS: el modelo puede generar DDL y políticas de seguridad a nivel de fila que compilan con libpg_query, útil para equipos que implementan multi-tenancy con aislamiento por fila.
- Generación de código SQLAlchemy 2.0 en aplicaciones Python: el adaptador escribe modelos ORM y consultas con la sintaxis estricta de la versión 2.0, verificable ejecutándolo contra SQLite en desarrollo.
- Asistente local de base de datos en IDE: al ser un adaptador LoRA sobre un MoE de 4B activos, puede desplegarse localmente con cuantización GGUF (existe versión publicada por el autor) para autocompletado y generación de SQL sin enviar esquemas a la nube.
- Automatización de tareas de bases de datos en CI/CD: la verificación por ejecución real del modelo encaja con pipelines que validan consultas generadas contra bases de datos de prueba antes de fusionar cambios.
- Reducción de coste de inferencia en producción: la caída del 42,8 % en longitud media de salida implica menos tokens generados por consulta, lo que abarata el despliegue en escenarios de alto volumen de generación de SQL.
- Evaluación comparativa de motores: el modelo conoce las diferencias entre DuckDB, PostgreSQL y SQLAlchemy, por lo que puede asistir en la traducción de consultas entre dialectos, aunque la verificación reportada es por motor individual.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 600 tareas held-out (`hard_test`), con verificación por ejecución real:

| Motor y verificador (n=200 cada uno) | Base google/gemma-4-26b-a4b-it | Gemma-4-26B-A4B-PrismDB | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (DuckDB OLAP SQL dual-DB) | 18,50 % | 47,00 % | +28,50 pts |
| PrismPostgres (libpg_query PG16/17 + RLS estricta) | 100,00 % | 100,00 % | +0,00 pts |
| PrismSQLAlchemy (SQLAlchemy 2.0 ORM dual-DB) | 66,00 % | 82,00 % | +16,00 pts |
| Macro 3-Engine SQL/ORM (n=600) | 61,50 % | 76,33 % | +14,83 pts |

Longitud media de salida: 825,1 tokens en el base frente a 471,8 tokens en el ajustado (-42,8 %). El autor menciona como referencia externa que Gemma-4-31B-IT obtiene un 99,80 % en PrismPostgres (n=500, zero-shot). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 26B parámetros totales y ~4B activos; en cuantización de 4 bits se situaría aproximadamente en el rango de 14-16 GB de VRAM, pero este dato es una estimación general no confirmada por el autor.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría esperar GPUs de 24 GB o superiores (RTX 4090, A6000) en cuantización agresiva, y A100/H100 para precisión completa; no confirmado.
- Cabe en consumer GPU: no disponible de forma confirmada; existe una versión GGUF publicada por el autor para Ollama, llama.cpp y LM Studio, lo que sugiere viabilidad en GPUs de consumo con cuantización.
- Opciones de despliegue: PEFT (librería declarada) para cargar el adaptador sobre el modelo base; GGUF mediante la versión flintglass/Gemma-4-26B-A4B-PrismDB-GGUF para Ollama, llama.cpp y LM Studio. vLLM y TGI no mencionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SQL/ORM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismDB | 26B totales / ~4B activos (LoRA) | no disponible | Macro 76,33 % (n=600, verificado por ejecución) | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| google/gemma-4-26b-a4b-it (base) | 26B totales / ~4B activos | no disponible | Macro 61,50 % (n=600) | Apache-2.0 (según el adaptador) | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 99,80 % en PrismPostgres (n=500, zero-shot) | no disponible | mencionado como referencia por el autor |

No se dispone de comparativas con otros especialistas SQL de código abierto (por ejemplo, modelos ajustados sobre Llama o Qwen) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés (idioma declarado: en); el rendimiento en castellano u otros idiomas no está verificado.
- El autor advierte explícitamente de que los datos de entrenamiento son sintéticos y recomienda evaluar contra esquemas y dialectos de producción propios antes de desplegar.
- El resultado en PrismPostgres es idéntico al del modelo base (100 % en ambos), por lo que la mejora en ese motor no está demostrada en la evaluación reportada.
- La evaluación se realiza con protocolo 1-shot y temperature=0.0; el comportamiento en few-shot, temperature mayor o conversaciones multi-turno no está caracterizado.
- El repositorio contiene solo el adaptador LoRA (0,3 GB); es necesario descargar el modelo base google/gemma-4-26b-a4b-it para su uso, con los requisitos de hardware y licencia que ello implique.
- El modelo tiene 2 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria muy limitada.
- No se han publicado datos de sesgos, tasas de alucinación ni límites de contexto en la información disponible.
- La licencia del adaptador es Apache-2.0, pero el uso comercial depende también de la licencia del modelo base, que no se detalla en la información proporcionada.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDB
- Versión GGUF para Ollama, llama.cpp y LM Studio: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDB-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset PrismSQL-DuckDB-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismSQLAlchemy-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
