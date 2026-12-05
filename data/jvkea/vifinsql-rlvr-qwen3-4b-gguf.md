# jvkea/ViFinSQL-RLVR-Qwen3-4B-GGUF

## Resumen

ViFinSQL-RLVR es un modelo especializado en text-to-SQL para el dominio financiero vietnamita, desarrollado por el usuario jvkea (repositorio en GitHub bajo el alias Vincent807759). Se trata de un ajuste fino del modelo base Qwen/Qwen3-4B, entrenado mediante una combinación de Supervised Fine-Tuning (SFT) y Group Relative Policy Optimization (GRPO), una técnica de reinforcement learning con verificación (RLVR) que emplea un oráculo de ejecución dual sobre bases de datos DuckDB. El objetivo es traducir preguntas cuantitativas y de divulgación corporativa en vietnamita a consultas SQL de solo lectura sobre DuckDB, con un contrato de salida estricto basado en bloques de razonamiento y SQL.

El modelo resuelve un problema muy concreto: la generación fiable de SQL analítico (CTEs, funciones de ventana, QUALIFY, ASOF JOIN) para bases de datos financieras vietnamitas, con capacidad de reparación autónoma en un segundo turno y abstención segura cuando la pregunta no es respondible con el esquema disponible. Con 4 mil millones de parámetros y una ventana de contexto configurada en 4096 tokens, está pensado para despliegue local offline, incluyendo CPU, como demuestran las métricas de servicio publicadas.

La relevancia actual radica en su enfoque RLVR con doble snapshot de base de datos para evitar el sobreajuste a un único esquema, y en su distribución en formato GGUF cuantizado Q4_K_M (unos 2,5 GB), lo que permite ejecución en hardware de consumo con coste de API nulo. Es un caso de estudio de especialización vertical de un modelo pequeño mediante refuerzo verificado por ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4 mil millones (aproximado, heredado de Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en el Modelfile; el modelo base Qwen3-4B soporta más, pero el ajuste se sirve con num_ctx 4096) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF, pero solo se documenta Q4_K_M |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo qwen3-4b-vifinsql-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de 4 mil millones de parámetros. Sobre esa base se aplica un pipeline de dos fases: primero Supervised Fine-Tuning (SFT) sobre pares pregunta-SQL, y después Group Relative Policy Optimization (GRPO), una variante de RLHF sin modelo de recompensa separado que utiliza la ejecución real de las consultas como señal de verificación (RLVR). La recompensa se calcula contra un oráculo de ejecución dual compuesto por dos snapshots de DuckDB (vn_quant_primary.duckdb y vn_quant_fuzz.duckdb), lo que introduce variabilidad controlada de esquema y datos para reducir el sobreajuste a un único estado de la base de datos.

La innovación técnica principal es el contrato de salida estricto: el modelo debe producir exactamente dos bloques XML, uno de razonamiento (etiquetas reasoning) y otro con una única consulta SQL de solo lectura dentro de etiquetas sql, sin backticks de Markdown. Además, incorpora reparación autónoma en un segundo turno (Turn-2 traceback repair) y abstención segura mediante el comentario -- UNANSWERABLE cuando la pregunta no es derivable del esquema. El entrenamiento se realizó contra dialectos DuckDB y SQLite, priorizando sintaxis idiomática de DuckDB (CTEs, window functions, QUALIFY, ASOF JOIN, DATE_TRUNC, ILIKE). No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de SQL analítico de solo lectura para DuckDB (y SQLite) a partir de preguntas en vietnamita e inglés.
- Razonamiento estructurado previo a la consulta mediante un bloque de razonamiento acotado (menos de 200 palabras) que mapea esquema, joins y comprobaciones point-in-time.
- Uso de construcciones SQL avanzadas: CTEs, funciones de ventana, QUALIFY, ASOF JOIN, DATE_TRUNC, ILIKE.
- Reparación autónoma en segundo turno a partir del traceback de error de ejecución.
- Abstención segura (-- UNANSWERABLE) ante preguntas no respondibles con el esquema proporcionado.
- Restricción de seguridad: rechazo de sentencias de escritura o DDL (DROP, DELETE, UPDATE, INSERT, COPY, ATTACH, PRAGMA, READ_CSV).
- Capacidades multilingües limitadas a vietnamita e inglés.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo thinking más allá del bloque de razonamiento del contrato.

## Casos de uso

- Análisis financiero offline sobre bases DuckDB locales: un analista formula preguntas en vietnamita sobre métricas de mercado o divulgaciones corporativas y el modelo genera la consulta SQL ejecutable sin enviar datos a la nube, lo que es adecuado por su despliegue local y coste de API nulo.
- Copiloto SQL para equipos de datos en mercados emergentes: integrado en la UI ViFinSQL Copilot, permite a usuarios no técnicos obtener consultas válidas sobre esquemas financieros vietnamitas, aprovechando el contrato de salida estricto que evita Markdown y garantiza SQL limpio.
- Generación de informes regulatorios point-in-time: el uso de ASOF JOIN y comprobaciones temporales permite construir consultas que respetan el estado de los datos en una fecha concreta, útil para auditoría y divulgación corporativa.
- Automatización de pipelines de extracción de datos: el modelo puede generar consultas de solo lectura que alimentan dashboards o procesos ETL, con la garantía de que nunca emitirá sentencias de escritura.
- Asistencia en entornos con restricciones de privacidad: al ejecutarse en CPU con unos 3,9 GB de RAM y sin llamadas a API, es apto para organizaciones que no pueden exportar datos financieros sensibles.
- Educación y formación en SQL analítico: el bloque de razonamiento explícito sirve como material didáctico para explicar la lógica de joins y ventanas en consultas financieras.
- Investigación en RLVR y text-to-SQL: el código, benchmark y notebook de entrenamiento publicados permiten reproducir y extender el enfoque de recompensa por ejecución dual.

## Benchmarks y rendimiento

Resultados sobre la suite bloqueada de 100 consultas ViFinSQL-DuckDB:

| Variante | Strict EX | Forward Sem EX | Bidir Subset EX | Exec Rate | Tier5 Abstain |
|---|---:|---:|---:|---:|---:|
| Base Qwen/Qwen3-4B | 14,0% | 14,0% | 22,0% | 59,0% | 50,0% |
| Ref Base Qwen/Qwen2.5-Coder-7B-Instruct | 22,0% | 24,0% | 29,0% | 70,0% | 80,0% |
| SFT v1 (Qwen3-4B) | 22,0% | 22,0% | 27,0% | 82,0% | 70,0% |
| SFT+GRPO v1 (campeón) | 25,0% | 25,0% | 31,0% | 94,0% (99,0% en 2 turnos) | 90,0% |
| SFT+GRPO v2 (ablación negativa controlada) | 20,0% | 22,0% | 27,0% | 83,0% | 90,0% |

Métricas de servicio local en CPU con Q4_K_M (unos 2,5 GB de GGUF), sobre subconjunto Tier-1 de n=20:

- Tasa de ejecutabilidad: 100,0% (20/20, con 1 reparación automática en segundo turno).
- Exact Match dual-DB: 10,0% (2/20, frente al 12,0% del bf16 en Blackwell sobre Tier 1).
- Latencia CPU: p50 = 17,75 s, p95 = 34,92 s, media = 8,67 tok/s, con unos 3,9 GB de RAM y coste de API de 0 dólares.

## Requisitos de hardware

- VRAM/RAM para inferencia: el GGUF Q4_K_M ocupa unos 2,5 GB en disco y requiere aproximadamente 3,9 GB de RAM en CPU según las métricas publicadas.
- GPU recomendadas: no se especifican en la información disponible; el modelo se ha validado en CPU y se menciona una ejecución bf16 en Blackwell como referencia comparativa.
- Cabe en GPU de consumo: por tamaño (4B en Q4_K_M) es plausible en GPUs de consumo con 8 GB o más de VRAM, aunque no se documentan pruebas específicas.
- Opciones de despliegue: Ollama (con Modelfile proporcionado, num_ctx 4096, temperature 0.0), y el paquete vifinsql con el servidor ViFinSQL Copilot (pip install -e ".[serve]"). No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: en CPU, p50 de 17,75 s y p95 de 34,92 s, con 8,67 tok/s de media sobre el subconjunto Tier-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict EX (ViFinSQL-DuckDB) | Exec Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ViFinSQL-RLVR (SFT+GRPO v1) | 4B | 4096 | 25,0% | 94,0% | MIT | GGUF en Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | 14,0% | 59,0% | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct (referencia) | 7B | no disponible en esta ficha | 22,0% | 70,0% | no disponible en esta ficha | Hugging Face |

No se dispone de comparaciones con otros especialistas text-to-SQL financieros en vietnamita en la información proporcionada.

## Limitaciones y advertencias

- Exact Match estricto limitado: el 25,0% en la suite de 100 consultas indica que tres de cada cuatro consultas no coinciden exactamente, aunque la tasa de ejecución es alta (94,0%).
- Riesgo de alucinación de tablas o columnas: el propio contrato intenta mitigarlo, pero persiste; conviene validar el esquema antes de ejecutar.
- Contexto efectivo de 4096 tokens: esquemas grandes o preguntas con mucho contexto pueden truncarse.
- Idiomas limitados a vietnamita e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Especialización estrecha: no es un modelo generalista; su uso fuera de text-to-SQL financiero sobre DuckDB/SQLite no está validado.
- Dependencia del oráculo dual y del esquema: el rendimiento puede degradarse con esquemas muy distintos a los snapshots de entrenamiento.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3-4B puede tener sus propias condiciones que conviene revisar.
- Sin datos publicados sobre sesgos demográficos o culturales; al ser un modelo de dominio técnico, el riesgo principal es de corrección SQL más que de contenido sensible.
- El repositorio y el modelo tienen 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por la comunidad es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/jvkea/ViFinSQL-RLVR-Qwen3-4B-GGUF
- Repositorio GitHub (código, benchmark, notebook y UI): https://github.com/Vincent807759/ViFinSQL-RLVR
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
