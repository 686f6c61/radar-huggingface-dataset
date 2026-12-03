# flintglass/PrismSQL-27B

## Resumen

PrismSQL-27B es un ajuste fino de Qwen/Qwen3.8-27B especializado en generación de consultas SQL para SQLite a partir de esquemas y preguntas en lenguaje natural (text-to-SQL). Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0. El modelo resuelve el problema de traducir preguntas sobre datos a SQL ejecutable y limpio, verificando cada predicción mediante ejecución real contra una base de datos SQLite en memoria. Es relevante porque aplica aprendizaje por refuerzo con recompensa verificable (RLVR) sobre ejecución real, en lugar de destilación o SFT sintético, y consigue mejoras medibles en SQL complejo.

El modelo tiene 27.781.427.952 parámetros (unos 27,8 mil millones) y un tamaño de repositorio de 55,6 GB en precisión bf16. Se distribuye en formato safetensors para la librería transformers y dispone de cuantizaciones GGUF publicadas aparte. La ventana de contexto no se detalla en la información disponible.

La propuesta diferencial es doble: por un lado, una mejora de precisión de ejecución en SQLite (+2,40 puntos en exactitud global y +5,01 en SQL complejo frente al modelo base); por otro, una mejora muy marcada en la limpieza de la salida, pasando de un 4,0% a un 88,5% de SQL crudo limpio y reduciendo un 27% los tokens de salida. Esto lo hace atractivo para integrarlo en pipelines automatizados donde la salida debe ser directamente ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (unos 27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M y Q6_K (repositorio separado); bf16 para transformers |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio de cuantizaciones |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de 27,8 mil millones de parámetros, y se ajusta mediante PPO-Clipped GRPO en modo puramente on-policy. Los hiperparámetros indicados son r=32, 25 pasos de entrenamiento y K=8 rollouts por prompt. La recompensa se obtiene ejecutando cada predicción contra una base de datos SQLite en memoria, poblada con el DDL del esquema y filas de muestra, y verificando la equivalencia del conjunto de resultados normalizado frente al SQL de referencia. El autor declara explícitamente cero SFT sintético y cero destilación de modelos propietarios.

El conjunto de evaluación consta de 1.000 esquemas retenidos (held-out) con verificación de fuga cero. La evaluación se realiza con decodificación greedy y con las etiquetas think desactivadas (enable_thinking=False). La innovación técnica principal es el uso de ejecución real en SQLite como señal de recompensa durante el RL, lo que premia tanto la corrección semántica como la produccion de SQL directamente ejecutable, sin envoltorios ni texto adicional.

## Capacidades

- Generación de consultas SQL para SQLite a partir de un esquema DDL y una pregunta en lenguaje natural.
- Producción de SQL crudo limpio: el 88,5% de las salidas son SQL ejecutable sin envoltorios ni explicaciones, frente al 4,0% del modelo base.
- Manejo de SQL complejo: agregaciones, operaciones de conjuntos, joins simples y múltiples, subconsultas y funciones de ventana.
- Reducción de tokens de salida (media de 27,0 frente a 37,1 del base), lo que abarata la inferencia en producción.
- Modo conversacional mediante plantilla de chat de transformers, con opción de desactivar las etiquetas think para obtener respuestas directas.
- Capacidad multimodal heredada del modelo base (etiqueta image-text-to-text), aunque la model card no detalla su uso para text-to-SQL.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Asistentes de analítica de datos: el modelo recibe el DDL de las tablas y una pregunta del usuario y devuelve una consulta SQLite ejecutable, lo que permite construir interfaces de consulta en lenguaje natural sobre bases de datos locales o embebidas.
- Generación de SQL en pipelines de CI/CD: gracias a la alta tasa de SQL crudo limpio (88,5%), la salida puede insertarse directamente en un ejecutor sin post-procesado de extracción, reduciendo fallos en automatizaciones.
- Herramientas de BI y dashboards: para traducir preguntas de negocio sobre agregaciones (75,00% de exactitud en la categoría de agregación) en consultas que alimenten gráficos y métricas.
- Agentes de datos multi-paso: el modelo puede actuar como componente de generación de consultas dentro de un agente mayor que planifica, ejecuta y valida resultados, combinándose con los otros modelos de la familia (PrismAgent-27B y PrismVerify-27B).
- Educación y onboarding de SQL: generar consultas de referencia a partir de esquemas didácticos, con salida limpia y directa que el usuario puede estudiar y ejecutar.
- Migración y exploración de esquemas: dado un esquema desconocido, formular consultas de exploración (joins, subconsultas) para inspeccionar datos rápidamente.
- Procesamiento por lotes de preguntas sobre SQLite: con salidas más cortas (27 tokens de media), el coste por consulta en despliegues de alto volumen es menor que el del modelo base.

## Benchmarks y rendimiento

Resultados de ejecución verificada en SQLite sobre 1.000 esquemas retenidos, decodificación greedy y etiquetas think desactivadas:

| Categoria SQL | Tareas | Qwen/Qwen3.8-27B (base) | PrismSQL-27B | Delta |
|---|---:|---:|---:|---:|
| Exactitud global de ejecución SQLite | 1.000 | 79,50% | 81,90% | +2,40 pts |
| SQL complejo (no básico) | 459 | 68,85% | 73,86% | +5,01 pts |
| Media macro de complejidad (7 categorías) | 1.000 | 61,01% | 65,03% | +4,02 pts |
| Aggregation | 224 | 67,41% | 75,00% | +7,59 pts |
| Set operations | 7 | 28,57% | 42,86% | +14,29 pts |
| Multiple joins | 17 | 52,94% | 58,82% | +5,88 pts |
| Single join | 140 | 79,29% | 83,57% | +4,28 pts |
| Basic SQL | 541 | 88,54% | 88,72% | +0,18 pts |
| Window functions | 22 | 40,91% | 40,91% | 0,00 pts |
| Subqueries | 49 | 69,39% | 65,31% | -4,08 pts |
| Tasa de SQL crudo limpio | 1.000 | 4,0% | 88,5% | +84,5 pts |
| Tokens de salida medios | 1.000 | 37,1 | 27,0 | -27% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un entorno con 64-80 GB de VRAM.
- Con cuantización GGUF Q4_K_M: los pesos bajan a unos 16-17 GB aproximados, lo que permite ejecución en GPUs de consumo con 24 GB.
- GPUs recomendadas: A100 80 GB o H100 para bf16 completo; RTX 4090 (24 GB) viable con cuantizaciones Q4_K_M o Q5_K_M; Q6_K requiere alrededor de 24 GB y puede quedar justo.
- Cabe en GPU de consumo: sí, con las cuantizaciones GGUF indicadas (Q4_K_M y Q5_K_M en tarjetas de 24 GB).
- Opciones de despliegue: transformers (con device_map auto), llama.cpp y Ollama para los GGUF; vLLM y TGI no se confirman en la información disponible.
- Latencia y throughput: no disponibles; la reducción del 27% en tokens de salida sugiere menor tiempo de generación por consulta frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud global SQLite | SQL complejo | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| PrismSQL-27B | 27,8 mil millones | no disponible | 81,90% | 73,86% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.8-27B (base) | 27,8 mil millones | no disponible | 79,50% | 68,85% | Apache-2.0 | Hugging Face |
| PrismAgent-27B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (familia Flintglass) |
| PrismVerify-27B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (familia Flintglass) |

No se dispone de datos de otros modelos text-to-SQL comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en SQLite; su comportamiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no está validado en la información disponible.
- Solo declara soporte de inglés; el rendimiento en preguntas en castellano u otros idiomas no está evaluado.
- Retroceso en subconsultas: -4,08 puntos frente al modelo base (65,31% frente a 69,39%), por lo que conviene validar este tipo de consultas.
- Las funciones de ventana no mejoran (40,91% en ambos), lo que indica margen de error relevante en esa categoría.
- Las operaciones de conjuntos mejoran pero siguen en un 42,86%, con solo 7 tareas evaluadas, por lo que la métrica es poco robusta estadísticamente.
- Riesgo de alucinación de tablas o columnas inexistentes: aunque la recompensa por ejecución reduce este problema, no lo elimina; se recomienda validar contra el esquema antes de ejecutar en producción.
- El autor no documenta sesgos conocidos ni evaluación de seguridad; al ser un ajuste de un modelo base, puede heredar sesgos de este.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del modelo base Qwen3.8-27B.
- Con solo 102 descargas y 0 likes, la validación por parte de la comunidad es muy limitada; el modelo es reciente (diciembre de 2026) y su robustez en dominios distintos al conjunto de evaluación no está contrastada.
- No se especifica la longitud de contexto, lo que dificulta planificar el uso con esquemas muy grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismSQL-27B-GGUF
- PrismAgent-27B: https://huggingface.co/flintglass/PrismAgent-27B
- PrismVerify-27B: https://huggingface.co/flintglass/PrismVerify-27B
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
