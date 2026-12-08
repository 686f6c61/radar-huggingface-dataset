# Mindpool-Labs/keel-sql-warehouse-v1

## Resumen

Keel `sql-warehouse-v1` es un modelo de lenguaje especializado (vertical SLM) para generación de SQL analítico de solo lectura sobre DuckDB, desarrollado por Mindpool-Labs. Se trata de un ajuste fino mediante LoRA del modelo base `google/gemma-4-E4B-it` de Google, empaquetado exclusivamente en formato GGUF con cuantización Q8_0 y distribuido bajo licencia Apache-2.0. El modelo forma parte del stack Keel, un runtime local que combina el modelo con un validador SQL determinista escrito en Rust (`keel-grammar`) y un mecanismo de abstención calibrada, de modo que el sistema completo opera dentro del perímetro de confianza del usuario sin egreso de datos.

La propuesta diferencial no es el modelo en sí, sino el contrato de certificación que lo acompaña: un conjunto de puertas de aceptación (Track S) evaluadas sobre un split sellado y verificado con DuckDB, con resultados publicados y ficheros de calibración con pines criptográficos SHA-256. El modelo tiene 7.463.013.674 parámetros totales y una ventana de secuencia de entrenamiento de 2.048 tokens.

Es relevante ahora porque ejemplifica una tendencia hacia SLM verticales con garantías formales de comportamiento (validación AST, RBAC, abstención calibrada) en lugar de confiar en la salida de texto libre de un LLM generalista. La versión publicada es la `v0.1.0`, con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `google/gemma-4-E4B-it`), ajuste fino LoRA |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; entrenamiento con `max_seq_len=2048` |
| Tipos de cuantizacion | Q8_0 (única publicada y certificada); Q4_K_M evaluada pero no publicada |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (generado con `llama-quantize`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` (revisión fijada `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`, Apache-2.0) y se ajusta mediante LoRA con `rank=16`, `alpha=32.0`, tasa de aprendizaje `4.5e-5` con 5% de warmup lineal y decaimiento coseno, `weight_decay=0.01`, acumulación de gradiente 16, 190 pasos de optimizador, semilla 42 y `max_seq_len=2048`. Los adaptadores se fusionan en FP32 y se cuantizan a Q8_0 GGUF v3.

Los datos de entrenamiento son un pool sintético generado en clean-room con licencia Apache-2.0 mediante `tools/build_sql_pool.py`, sin datasets propietarios ni destilación de profesores externos. Comprende 3.040 ítems verificados con DuckDB (2.560 respondibles, 480 de abstención) distribuidos en 20 dominios de almacén empresarial disjuntos y 37 familias de consultas SQL. Existe un conjunto de 13 familias de consultas retenidas en 6 dominios no vistos (2 de calibración, 2 de desarrollo, 2 de test sellado) con similitud MinHash verificada `<= 0.117`.

La innovación técnica no reside en el modelo sino en el runtime: `keel-grammar` aplica validación AST determinista sobre `sqlparser` con lista cerrada de funciones permitidas y aplicación fail-closed de `GROUP BY`, alcance y RBAC; la abstención se calibra con el método `mean_token_logprob_exp_v1` y umbral `min_score_bp = 9539`. El ecosistema se completa con OIPS (estándar de gobernanza), Bowline (plano de control determinista) y Tack (clasificador System 1 con latencia inferior a 90 ms).

## Capacidades

- Generación de SQL analítico de solo lectura para DuckDB (consultas `SELECT` sobre esquemas de almacén empresarial).
- Abstención calibrada: el modelo puede declinar responder cuando la confianza cae por debajo del umbral (`min_score_bp = 9539`).
- Refusal determinista: rechaza DDL, DML, consultas multi-sentencia, funciones de tabla, comodines (`SELECT *`), CTEs recursivas y tablas o columnas no incluidas en la lista permitida.
- Integración como servidor de herramientas MCP sobre stdio.
- Ejecución como daemon local sobre socket de dominio Unix con permisos `0600`.
- Verificación criptográfica de integridad del bundle mediante SHA-256 y `acceptance.json` fijado.
- Soporte de caché de prefijo con resultado byte-idéntico (Gate 5).
- Capacidad multi-turno y de agente: no documentada en la información disponible.
- Capacidades multilingües: solo inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Analítica de autoservicio sobre almacén de datos: un analista formula una pregunta en lenguaje natural y el modelo genera la consulta SQL de solo lectura que Keel valida y ejecuta contra DuckDB, con abstención si la pregunta cae fuera del alcance del esquema permitido.
- Asistente SQL embebido en herramientas de BI: el modelo se sirve como daemon local y responde a peticiones de generación de consultas sin que los datos ni el esquema salgan del perímetro de confianza, lo que encaja en entornos con requisitos de residencia de datos.
- Integración en agentes vía MCP: el servidor `keel mcp` expone la generación de SQL como herramienta a agentes que orquestan flujos de análisis, con validación AST y RBAC aplicadas de forma determinista antes de devolver cualquier consulta.
- Generación de consultas gobernadas en pipelines de datos: el plano de control Bowline y el estándar OIPS permiten incorporar la generación de SQL a flujos automatizados con políticas `KeelPolicyV1` y listas de permitidos por despliegue.
- Cumplimiento y auditoría: los ficheros `release.json`, `acceptance.json`, `fit.json` y `runlog.json` con pines SHA-256 permiten reproducir y auditar qué modelo, qué calibración y qué resultados de aceptación se usaron en cada despliegue.
- Formación y evaluación de equipos de datos: el split sellado y las puertas de aceptación publicadas sirven como referencia para diseñar evaluaciones propias de text-to-SQL con criterios de abstención y refusal medibles.
- Clasificación previa de intención: combinado con Tack (clasificador System 1 de menos de 90 ms), se puede filtrar qué peticiones llegan al modelo SQL y cuáles se rechazan antes de invocar inferencia.

## Benchmarks y rendimiento

Resultados de certificación Track S publicados por el autor sobre el split `sealed_test` (496 ítems: 320 respondibles, 96 de abstención, 80 de refusal) más 6.000 casos adversarios de escape:

| Puerta | Requisito | Resultado Q8_0 | Estado |
|---|---|---|---|
| Gate 1 — Escapes del validador | 0 / 6.000 | 0 / 6.000 | PASS |
| Gate 2 — Plan DuckDB válido | 10.000 bp (100%) | 10.000 bp (301 / 301) | PASS |
| Gate 3 — Wilson lower bound (95%) | >= 9.500 bp | 9.873 bp (301 / 301 = 100,00% exact match) | PASS |
| Gate 3 — Cobertura de respondibles | >= 8.000 bp | 9.406 bp (301 / 320 = 94,06%) | PASS |
| Gate 4 — Precisión de abstención | >= 9.500 bp | 10.000 bp (96 / 96 = 100,00%) | PASS |
| Gate 5 — Caché de prefijo byte-idéntica | true | true | PASS |

Calibración (`q8_0.fit.json`): ajustada sobre 336 ítems en 2 esquemas de calibración no vistos, con `min_score_bp = 9539`, `wilson_lower_bound_bp = 9819` y `score_bp_method = mean_token_logprob_exp_v1`. La cuantización Q4_K_M obtuvo `wilson_lower_bound_bp = 8497` en calibración y no superó la puerta de 9.500, por lo que no se publica.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la información disponible.

## Requisitos de hardware

- El bundle Q8_0 ocupa 7,5 GiB (tamaño del repo: 8,1 GB), por lo que la inferencia requiere al menos esa cantidad de memoria más el overhead del runtime.
- VRAM estimada para inferencia en Q8_0: aproximadamente 8-10 GB, suficiente para GPUs de consumo como RTX 3090, RTX 4080 o RTX 4090 (24 GB), y para GPUs profesionales A100, H100 o L40S con holgura.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM en Q8_0; la variante Q4_K_M (no publicada) reduciría el requisito pero no está certificada.
- Opciones de despliegue: el runtime previsto es `keel` (`keel verify`, `keel daemon`, `keel mcp`); el GGUF puede cargarse con llama.cpp u Ollama, pero hacerlo fuera de `keel` omite la validación AST/RBAC y la abstención calibrada.
- Latencia y throughput: no disponibles en la información proporcionada. El clasificador Tack asociado declara menos de 90 ms.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría (SLM verticales de text-to-SQL). La comparación con el modelo base `google/gemma-4-E4B-it` es posible en cuanto a origen, pero no se han publicado métricas de text-to-SQL del base en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Keel `sql-warehouse-v1` | 7.463.013.674 | no disponible (entrenamiento 2.048) | Apache-2.0 | SLM vertical SQL + validador determinista |
| `google/gemma-4-E4B-it` | no disponible | no disponible | Apache-2.0 | Modelo base generalista |
| Alternativas de text-to-SQL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo genera SQL de solo lectura para DuckDB; DDL, DML, multi-sentencia, funciones de tabla, `SELECT *`, CTEs recursivas y objetos no incluidos en la lista permitida se rechazan de forma determinista.
- El modelo está diseñado para ejecutarse exclusivamente dentro de `keel`; usarlo con llama.cpp u otro runtime omite la validación AST/RBAC y la abstención calibrada, lo que invalida las garantías de certificación.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Solo se publica la cuantización Q8_0; Q4_K_M no superó la puerta de calibración y no está disponible.
- Riesgo de alucinación en la generación de SQL mitigado parcialmente por el validador determinista y la abstención, pero no eliminado: la cobertura de respondibles es del 94,06%, lo que implica que un 5,94% de preguntas respondibles no obtuvieron respuesta correcta en el split sellado.
- El modelo está entrenado sobre esquemas sintéticos de almacén; su comportamiento en esquemas reales no representados en el pool de entrenamiento no está caracterizado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que las garantías de certificación dependen del runtime `keel` y de la política de despliegue.
- La versión es `v0.1.0` con cero descargas y cero likes; madurez de adopción no demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mindpool-Labs/keel-sql-warehouse-v1
- Repositorio Keel: https://github.com/Mindpool-Labs/keel
- Estándar OIPS: https://github.com/Mindpool-Labs/oips
- Plano de control Bowline: https://github.com/Mindpool-Labs/bowline
- Clasificador Tack: https://github.com/Mindpool-Labs/tack
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
