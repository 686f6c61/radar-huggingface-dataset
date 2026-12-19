# flintglass/Gemma-4-E4B-PrismDB-GGUF

## Resumen

Gemma-4-E4B-PrismDB-GGUF es una cuantización GGUF en formato Q4_K_M del modelo flintglass/Gemma-4-E4B-PrismDB, un ajuste fino (fine-tuning) de google/gemma-4-e4b-it especializado en generación de SQL y código ORM para tres motores concretos: DuckDB (OLAP), PostgreSQL 16/17 (DDL, consultas y políticas RLS) y SQLAlchemy 2.0. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0. El problema que aborda es la baja fiabilidad de los modelos generalistas al generar SQL ejecutable y código ORM correcto en esquemas complejos; el ajuste se ha validado con ejecución real y verificación mediante parser C (libpg_query).

El modelo tiene 7.463.013.674 parámetros de pesos completos según los metadatos del Hub, aunque la model card lo describe como "8B (E4B)". El repositorio ocupa 5,3 GB y contiene un único GGUF Q4_K_M autónomo, listo para usar con llama.cpp u Ollama mediante `ollama run hf.co/flintglass/Gemma-4-E4B-PrismDB-GGUF:Q4_K_M`. La model card declara mejoras de +23,56 puntos en macro Pass@1 sobre 900 tareas held-out de los tres motores, con reducción del 24,6 % en longitud de salida.

Es relevante ahora porque demuestra un patrón de especialización vertical sobre modelos pequeños (rango 4-8B) con verificación por ejecución, lo que permite desplegar asistentes de bases de datos en hardware de consumo sin depender de modelos frontera de 30B o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-e4b-it; familia Gemma 4, variante E4B) |
| Parametros totales | 7.463.013.674 (metadatos del Hub); la model card indica "8B (E4B)" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se proporcionan detalles de la arquitectura interna en la información disponible. El modelo es un ajuste fino de google/gemma-4-e4b-it, etiquetado como "E4B" en la model card, con 7.463.013.674 parámetros de pesos completos según los metadatos del Hub. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones.

El entrenamiento se realizó exclusivamente sobre tres corpus Apache-2.0 de Flintglass: PrismSQL-DuckDB-Hard-Corpus, PrismPostgres-Hard-Corpus y PrismSQLAlchemy-Hard-Corpus. La model card declara protocolo idéntico de evaluación 1-shot con temperature=0.0 entre base y ajustado, y selección de checkpoint solo con validación. La verificación es por ejecución real: SQL OLAP de DuckDB se ejecuta sobre dos instantáneas de base de datos (muestra y base oculta de casos límite); DDL, RLS y consultas de PostgreSQL 16/17 se compilan con libpg_query (pglast); y el código SQLAlchemy 2.0 se ejecuta sobre dos bases SQLite con comprobación estricta de sintaxis 2.0. No se indica número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de SQL para DuckDB (consultas OLAP) y PostgreSQL 16/17 (DDL, consultas, políticas RLS).
- Generación de código ORM con SQLAlchemy 2.0.
- Razonamiento sobre esquemas de bases de datos y verificación por ejecución (execution-verified).
- Conversacional (tag conversational en el Hub).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en la información.

## Casos de uso

- Generación de consultas OLAP en DuckDB: el modelo produce SQL ejecutable verificado contra instantáneas de base de datos, adecuado para pipelines analíticos donde las consultas se generan dinámicamente a partir de preguntas en lenguaje natural y se validan antes de ejecutarse.
- Migraciones y DDL en PostgreSQL 16/17: puede redactar sentencias DDL y políticas RLS compilables con libpg_query, útil en herramientas de gestión de esquemas que necesitan validación sintáctica previa al despliegue.
- Asistencia en código SQLAlchemy 2.0: genera modelos y consultas ORM con sintaxis 2.0 estricta, apropiado para equipos que migran desde 1.4 o que quieren autogenerar capas de acceso a datos.
- Revisión y corrección de SQL existente: al estar entrenado sobre corpus "hard" con verificación por ejecución, puede señalar errores de sintaxis o semántica en consultas de DuckDB y PostgreSQL antes de llevarlas a producción.
- Integración en asistentes de IDE o chatbots internos de datos: el GGUF Q4_K_M de 5,3 GB cabe en GPUs de consumo, lo que permite desplegar un asistente especializado en SQL/ORM en estaciones de trabajo de desarrolladores sin depender de APIs externas.
- Automatización de tareas de análisis de datos con verificación: el patrón de ejecución dual (muestra + base oculta de casos límite) descrito en la model card sugiere su uso en pipelines que generan y validan consultas antes de exponer resultados.
- Generación de consultas con control de acceso: la especialización en RLS de PostgreSQL permite asistir en la redacción de políticas de seguridad a nivel de fila, aunque requiere revisión humana por el riesgo de fuga de datos.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 900 tareas held-out `hard_test` (n=300 por motor), protocolo 1-shot con temperature=0.0:

| Motor y verificador en vivo | Base google/gemma-4-e4b-it | Gemma-4-E4B-PrismDB | Ganancia | Mejor frontera zero-shot (n=500) |
|---|---:|---:|---:|---|
| PrismSQL-DuckDB (DuckDB OLAP SQL dual-DB) | 26,67 % | 42,33 % | +15,66 pts | no disponible |
| PrismPostgres (libpg_query PG16/17 + RLS estricto) | 100,00 % | 97,67 % | -2,33 pts | Gemma-4-31B-IT (99,80 %) |
| PrismSQLAlchemy (SQLAlchemy 2.0 ORM dual-DB) | 15,00 % | 72,33 % | +57,33 pts | no disponible |
| Macro 3 motores SQL/ORM (n=900) | 47,22 % | 70,78 % | +23,56 pts | no disponible |

Longitud media de salida: 636,9 → 480,1 tokens (-24,6 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_K_M ocupa 5,3 GB, por lo que se necesita aproximadamente 6-8 GB de VRAM para cargar el modelo completo con overhead de contexto.
- GPU recomendadas: no disponibles en la información; por tamaño, una RTX 4090 (24 GB) o una RTX 3060/4060 Ti (8-16 GB) deberían ser suficientes para Q4_K_M.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp y Ollama (comando explícito en la model card: `ollama run hf.co/flintglass/Gemma-4-E4B-PrismDB-GGUF:Q4_K_M`). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SQL/ORM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismDB-GGUF | 7.463.013.674 (metadatos) | no disponible | Macro 70,78 % (n=900) | Apache-2.0 | GGUF en HF |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | Macro 47,22 % (n=900) | Apache-2.0 (según base) | HF |
| Gemma-4-31B-IT | no disponible | no disponible | 99,80 % en PrismPostgres (n=500) | no disponible | HF |

La comparativa con alternativas especializadas en SQL de otros autores no está disponible en la información proporcionada. El único punto de comparación directo es la base google/gemma-4-e4b-it, sobre la que el ajuste gana +23,56 puntos de macro Pass@1.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información; al estar entrenado solo en inglés, el rendimiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: el modelo puede generar SQL sintácticamente plausible pero semánticamente incorrecto; la model card recomienda evaluar contra esquemas y dialectos propios antes de desplegar.
- Distribución sintética: los corpus de entrenamiento son sintéticos (PrismSQL-DuckDB, PrismPostgres, PrismSQLAlchemy), por lo que el rendimiento en esquemas de producción reales puede diferir.
- Regresión en PostgreSQL: el ajuste pierde 2,33 puntos frente a la base en PrismPostgres (100,00 % → 97,67 %), lo que indica que la especialización no es uniforme entre motores.
- Limitación de idioma: solo inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base google/gemma-4-e4b-it, ya que la model card solo declara Apache-2.0 para el ajuste.
- Caveat de producción: la verificación por ejecución se hizo sobre instantáneas de base de datos concretas; no sustituye a pruebas en el entorno real del usuario.
- Contexto: no se ha publicado la longitud de contexto soportada, lo que impide planificar tareas con esquemas extensos.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDB-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-E4B-PrismDB
- Modelo original: https://huggingface.co/google/gemma-4-e4b-it
- Dataset PrismSQL-DuckDB-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Dataset PrismPostgres-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset PrismSQLAlchemy-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
