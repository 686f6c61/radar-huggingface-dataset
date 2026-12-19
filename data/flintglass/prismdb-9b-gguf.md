# flintglass/PrismDB-9B-GGUF

## Resumen

PrismDB-9B-GGUF es la distribucion cuantizada en formato GGUF (`Q4_K_M`) de PrismDB-9B, un modelo especializado en generacion de SQL y codigo ORM desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B. Su proposito es resolver tareas de escritura de consultas y codigo de acceso a datos en tres motores concretos: DuckDB (SQL analitico OLAP), PostgreSQL 16/17 (DDL, consultas y politicas RLS) y SQLAlchemy 2.0 (ORM en Python), con verificacion por ejecucion real y por parser en C (`libpg_query`).

El modelo cuenta con 8.953.803.264 parametros y se distribuye bajo licencia Apache-2.0, con soporte exclusivo para ingles. Su relevancia actual radica en que el ajuste fino sobre tareas verificadas por ejecucion eleva el pass@1 macro de tres motores del 36,44% del base al 73,11%, con una reduccion del 18,6% en la longitud media de salida, lo que lo hace adecuado para integrarse en pipelines de generacion de codigo de base de datos donde la correccion sintactica y semantica es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_K_M` (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

PrismDB-9B-GGUF es una build cuantizada `Q4_K_M` del modelo fusionado flintglass/PrismDB-9B, que a su vez parte de Qwen/Qwen3.5-9B. No se dispone de informacion detallada sobre la arquitectura interna mas alla de su origen en la familia Qwen3.5, ni sobre el numero de tokens de entrenamiento o la composicion exacta del dataset.

El ajuste fino se realizo estrictamente sobre tres corpus Apache-2.0 de Flintglass: `PrismSQL-DuckDB-Hard-Corpus`, `PrismPostgres-Hard-Corpus` y `PrismSQLAlchemy-Hard-Corpus`. La seleccion de checkpoint se hizo solo con validacion, y la evaluacion compara base y modelo entrenado con un protocolo identico de 1-shot y `temperature=0.0`. La verificacion de resultados es por ejecucion real: SQL OLAP de DuckDB se ejecuta sobre dos instantaneas de base de datos (muestra y base oculta de casos limite); DDL, RLS y consultas de PostgreSQL se compilan con el parser oficial en C `libpg_query` mediante `pglast`; y el codigo SQLAlchemy 2.0 se ejecuta sobre dos bases SQLite con comprobacion estricta de sintaxis 2.0.

## Capacidades

- Generacion de SQL analitico OLAP para DuckDB con verificacion por ejecucion dual.
- Generacion de DDL, consultas y politicas de seguridad a nivel de fila (RLS) para PostgreSQL 16/17, validada con `libpg_query`.
- Generacion de codigo ORM en Python con SQLAlchemy 2.0, ejecutado sobre SQLite dual.
- Razonamiento y generacion de codigo en el dominio de bases de datos, con salidas mas concisas que el modelo base (419,9 frente a 515,7 tokens de media).
- Soporte conversacional (etiqueta `conversational` en metadatos del Hub).
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Generacion de consultas OLAP en DuckDB: el modelo produce SQL analitico verificado por ejecucion sobre dos instantaneas, lo que permite integrarlo en herramientas de analitica que traducen preguntas de negocio a consultas ejecutables.
- Migracion y revision de esquemas PostgreSQL: genera DDL y consultas que se compilan con `libpg_query`, adecuado para pipelines de CI que validan cambios de esquema antes de aplicarlos.
- Politicas de seguridad a nivel de fila (RLS): el ajuste especifico en PostgreSQL 16/17 con RLS estricta lo hace util para generar y auditar politicas de acceso en entornos multi-tenant.
- Generacion de codigo SQLAlchemy 2.0: con un pass@1 del 76,67% en tareas de ORM, sirve para asistentes de codigo que producen modelos y consultas ORM en Python.
- Asistente de desarrollo en IDE: al ejecutarse via Ollama o llama.cpp con cuantizacion `Q4_K_M`, puede desplegarse localmente para autocompletar consultas y codigo de acceso a datos.
- Evaluacion y benchmarking interno: el modelo sirve como referencia especializada para comparar la calidad de SQL generado por otros modelos en los mismos tres motores.
- Automatizacion de tareas de analisis de datos: generacion de consultas DuckDB en cuadernos o scripts para exploracion de datasets.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `n = 900` tareas `hard_test` retenidas, con verificacion por ejecucion real:

| Motor y verificador en vivo (`n=300` cada uno) | Base Qwen/Qwen3.5-9B | PrismDB-9B | Ganancia | Mejor frontera zero-shot (`n=500`) |
|---|---:|---:|---:|---|
| PrismSQL-DuckDB (SQL OLAP DuckDB dual) | 27,33% | 43,67% | +16,34 pts | No disponible |
| PrismPostgres (C libpg_query PG16/17 + RLS estricta) | 67,33% | 99,00% | +31,67 pts | Gemma-4-31B-IT (99,80%) |
| PrismSQLAlchemy (ORM SQLAlchemy 2.0 dual) | 14,67% | 76,67% | +62,00 pts | No disponible |
| Macro 3 motores SQL/ORM (`n=900`) | 36,44% | 73,11% | +36,67 pts | No disponible |

Longitud media de salida: 515,7 tokens en el base frente a 419,9 en PrismDB-9B (-18,6%).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 5,7 GB en `Q4_K_M`, por lo que se requiere aproximadamente 6-8 GB de VRAM para cargar el modelo completo en GPU con margen para el contexto.
- GPU recomendadas: RTX 3090/4090 (24 GB) para ejecucion comoda; A100/H100 para despliegues con mayor concurrencia o contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismDB-9B-GGUF:Q4_K_M`), y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDB-9B-GGUF | 8,95B | No disponible | Macro 3 motores 73,11%; Postgres 99,00% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (aprox.) | No disponible | Macro 3 motores 36,44%; Postgres 67,33% | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B (aprox.) | No disponible | Postgres 99,80% (zero-shot) | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en otros idiomas.
- El propio autor advierte de que la distribucion de entrenamiento es sintetica y recomienda evaluar contra esquemas y dialectos de produccion propios antes de desplegar.
- El pass@1 en DuckDB OLAP (43,67%) es notablemente inferior al de PostgreSQL (99,00%), por lo que la fiabilidad varia segun el motor.
- Riesgo de alucinacion en esquemas, nombres de columnas y sintaxis especifica no cubierta por los corpus de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B debe verificarse por separado si se redistribuye.
- Al ser una cuantizacion `Q4_K_M`, puede haber degradacion respecto al modelo original sin cuantizar; no se publican comparativas de precision entre ambas versiones.
- No se documentan capacidades de tool calling, agentes ni contexto largo, lo que limita su uso en flujos multi-paso complejos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismDB-9B-GGUF
- Modelo base fusionado: https://huggingface.co/flintglass/PrismDB-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Dataset PostgreSQL: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Dataset SQLAlchemy: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
