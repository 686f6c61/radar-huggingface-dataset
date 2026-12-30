# flintglass/Gemma-4-26B-A4B-PrismSQLite

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismSQLite` es un adaptador LoRA PEFT (Wave 61) especializado en sistemas de bases de datos SQLite 3.40+, desarrollado por el usuario flintglass y obtenido mediante ajuste fino supervisado sobre el modelo base `google/gemma-4-26b-a4b-it`. El modelo base es un transformer MoE de 26.000 millones de parámetros totales con 4.000 millones activos por token, y el adaptador le añade capacidades específicas para generar consultas SQL, DDL, DML y triggers correctos en SQLite.

El problema que resuelve es la baja fiabilidad de los LLM generalistas al generar SQL ejecutable en un dialecto específico como SQLite, que soporta características particulares (FTS5, JSON1, funciones ventana, CTEs recursivas, tablas `STRICT`, `UPSERT ... RETURNING`). Según la model card, el adaptador eleva la tasa de aprobación Pass@1 en pruebas duales (base visible + base oculta adversarial) del 46,40 % al 79,20 %, y reduce la longitud media de salida de 1144 a 413,6 tokens.

Su relevancia radica en que todos los scripts se verifican mediante ejecución real contra SQLite 3.40+ en bases visible y oculta durante el entrenamiento, y en que el adaptador se distribuye con licencia Apache 2.0, al igual que el checkpoint GGUF cuantizado independiente para `llama.cpp` y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma-4-26B-A4B-IT) + adaptador LoRA PEFT |
| Parametros totales | 26.000 millones (modelo base) |
| Parametros activos | 4.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (checkpoint independiente, 15,64 GB); adaptador PEFT en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y GGUF (checkpoint cuantizado) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA PEFT sobre el modelo base `google/gemma-4-26b-a4b-it`, un transformer MoE con 26B parámetros totales y 4B activos. El adaptador se entrena únicamente con el corpus sintético `flintglass/PrismSQLite-Hard-Corpus`, generado con el propio modelo base (licencia Apache 2.0) y verificado mediante ejecución real contra SQLite 3.40+ con `PRAGMA foreign_keys = ON`, FTS5, JSON1, funciones ventana, CTEs recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y triggers. Cada consulta y script DDL/DML/trigger se ejecuta contra una base de datos visible y otra oculta adversarial.

La selección de checkpoint se realizó estrictamente sobre el conjunto de validación, resultando `best_epoch=2`. No se detallan datos de RLHF, DPO ni otras técnicas de alineación en la información disponible.

## Capacidades

- Generación de consultas SQL ejecutables para SQLite 3.40+.
- Generación de scripts DDL (definiciones de esquema, tablas `STRICT`), DML y triggers.
- Uso de características específicas de SQLite: FTS5, JSON1, funciones ventana, CTEs recursivas, `UPSERT ... RETURNING`.
- Verificación dual contra bases de datos visibles y ocultas adversariales durante el entrenamiento.
- Cumplimiento de higiene de formato (100,0 % de cumplimiento según la tabla de benchmarks de la model card).
- Razonamiento multi-turno y contexto largo: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistentes de bases de datos SQLite embebidas: el adaptador genera consultas y esquemas ejecutables para aplicaciones de escritorio y móviles que integran SQLite, con tasas de aprobación del 79,20 % en pruebas duales.
- Generación de migraciones y DDL en pipelines de despliegue: el modelo produce scripts de esquema con tablas `STRICT` y triggers, verificados contra el motor real durante entrenamiento.
- Análisis de datos con búsqueda de texto completo: aprovecha FTS5 y JSON1 para construir consultas sobre datos estructurados y documentos JSON dentro de SQLite.
- Automatización de tareas de mantenimiento de bases: generación de triggers y operaciones `UPSERT ... RETURNING` para procesos sincronizados en aplicaciones con SQLite.
- Integración en entornos locales y offline: al disponer de un GGUF Q4_K_M de 15,64 GB, se puede desplegar en estaciones de trabajo con `llama.cpp` u Ollama para asistencia SQL sin conexión.
- Reducción de coste de inferencia en producción: la reducción del 63,8 % en longitud media de salida (1144 a 413,6 tokens) disminuye latencia y coste por consulta frente al modelo base.

## Benchmarks y rendimiento

| Modelo | All-SQLite Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismSQLite (26B MoE, 4B activos) | 79,20 % | 100,0 % | 79,8 % | 79,2 % | 413,6 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 67,00 % | 100,0 % | 67,6 % | 67,0 % | 452,4 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 57,80 % | 100,0 % | 58,6 % | 57,8 % | 568,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 52,20 % | 100,0 % | 52,4 % | 52,2 % | 699,3 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 51,20 % | 100,0 % | 51,6 % | 51,2 % | 612,0 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 48,40 % | 100,0 % | 49,2 % | 48,4 % | 642,9 |
| Gemma-4-26B-A4B-IT base (google/gemma-4-26b-a4b-it) | 46,40 % | 100,0 % | 46,6 % | 46,4 % | 1144,0 |

Los resultados provienen del conjunto `hard_test` con n=500 sobre el mismo modelo base sin entrenar y con el adaptador entrenado. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador PEFT en safetensors ocupa 0,1 GB, pero requiere cargar el modelo base de 26B parámetros totales. No se especifica VRAM exacta en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible. El checkpoint GGUF Q4_K_M de 15,64 GB podría caber en GPU con al menos esa VRAM, pero no se especifica en la información.
- Opciones de despliegue: `llama.cpp` y Ollama (mediante el GGUF independiente `flintglass/Gemma-4-26B-A4B-PrismSQLite-GGUF`); PEFT/LoRA para bibliotecas compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 SQLite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismSQLite | 26B totales, 4B activos (LoRA) | no disponible | 79,20 % | Apache 2.0 | Hugging Face + GGUF |
| Qwen3.8-27B | no disponible | no disponible | 67,00 % | no disponible | Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 57,80 % | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 48,40 % | no disponible | Hugging Face |

No se dispone de datos de contexto, licencias ni cuantizaciones de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en SQL: la tasa de aprobación es del 79,20 %, lo que implica aproximadamente un 20,8 % de fallos en consultas de prueba; no se debe asumir ejecución correcta sin validación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; el corpus de entrenamiento es sintético y centrado en SQLite.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el adaptador hereda las obligaciones del modelo base cuando sea aplicable.
- Caveat de producción: los benchmarks se realizan sobre SQLite en memoria, sin adjuntos externos ni extensiones C cargables; el rendimiento en escenarios con extensiones o ficheros externos no está verificado.
- El adaptador es LoRA PEFT (0,1 GB) y requiere el modelo base para funcionar; no es un modelo independiente salvo mediante el checkpoint GGUF.
- Repositorio con 0 descargas y 0 "likes" en la fecha de consulta; madurez de la comunidad no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQLite
- Checkpoint GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQLite-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
