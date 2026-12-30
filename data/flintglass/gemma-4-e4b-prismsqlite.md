# flintglass/Gemma-4-E4B-PrismSQLite

## Resumen

`flintglass/Gemma-4-E4B-PrismSQLite` es un adaptador LoRA PEFT, publicado bajo licencia Apache-2.0, que especializa el modelo `google/gemma-4-e4b-it` en tareas de sistemas de bases de datos SQLite 3.40 o superiores. Lo desarrolla el usuario flintglass y se distribuye como adaptador (`adapter_model.safetensors`) que debe cargarse sobre el modelo base, o bien como GGUF independiente en un repositorio hermano para su uso con llama.cpp y Ollama.

El adaptador se ha entrenado sobre el corpus sintético `flintglass/PrismSQLite-Hard-Corpus` con un esquema de verificación por ejecución: cada consulta y script DDL/DML/trigger se ejecuta en vivo contra dos bases de datos SQLite aisladas, una visible y otra oculta adversarial, lo que fuerza al modelo a generalizar en lugar de memorizar el esquema de ejemplo. Esta metodología lo orienta a cubrir SQLite avanzado: claves foráneas con `PRAGMA foreign_keys = ON`, FTS5, JSON1, funciones ventana, CTE recursivas, tablas `STRICT`, `UPSERT ... RETURNING` y disparadores.

El modelo base Gemma 4 E4B es un modelo de aproximadamente 4B de parámetros efectivos orientado a inferencia local. El adaptador ocupa 0,3 GB en el repositorio y, según la evaluación del autor sobre un conjunto `hard_test` de 500 casos con selección estricta por validación (mejor época = 2), eleva el Pass@1 combinado de visible y oculta del 44,60 % al 67,80 %, reduciendo además la longitud media de salida de 861,1 a 450,8 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT (adaptador de bajo rango) sobre el modelo base `google/gemma-4-e4b-it` |
| Parametros totales | No disponible (el repositorio contiene únicamente el adaptador, 0,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el GGUF hermano se publica en Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`); GGUF Q4_K_M en el repositorio hermano |

## Arquitectura y entrenamiento

Se trata de un ajuste fino con LoRA sobre `google/gemma-4-e4b-it`, un modelo de aproximadamente 4B de parámetros efectivos. El repositorio no detalla el rango, el alpha, los módulos adaptados ni los hiperparámetros del entrenamiento más allá del checkpoint seleccionado en la época 2 mediante selección estricta sobre el conjunto de validación. La arquitectura subyacente del modelo base (atención, capas, mecanismos de contexto) no se describe en la información disponible.

Los datos proceden íntegramente del corpus sintético `flintglass/PrismSQLite-Hard-Corpus`, generado con el modelo Apache-2.0 `google/gemma-4-26b-a4b-it` y verificado en vivo con SQLite 3.40 o superior sobre bases visible y oculta adversarial. No se indica si hubo fases de RLHF, DPO u otro alineamiento posterior. La innovación destacable del proceso es ese doble banco de pruebas por ejecución, que penaliza cualquier consulta que pase sobre el esquema visible pero falle en cambios de esquema y restricciones del entorno oculto, y un filtro de higiene con un 100 % de cumplimiento.

## Capacidades

- Generación de SQL y scripts SQLite 3.40 o superiores: DDL, DML, disparadores y `UPSERT ... RETURNING`.
- Uso de características avanzadas: FTS5, JSON1, funciones ventana y CTE recursivas.
- Cumplimiento de restricciones del motor: `PRAGMA foreign_keys = ON`, tablas `STRICT` y verificación de integridad.
- Producción de consultas más concisas: la longitud media de salida baja un 47,6 % respecto al modelo base.
- Generalización a esquemas no vistos: el rendimiento en la base oculta adversarial es prácticamente igual al de la base visible (67,8 % frente a 68,4 %).
- Capacidades de conversación y razonamiento heredadas del modelo instructivo base `google/gemma-4-e4b-it`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no se especifican).
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Migración y generación de esquemas SQLite: el modelo produce DDL con tablas `STRICT`, claves foráneas y restricciones compuestas, lo que es adecuado porque se entrenó con verificación de ejecución sobre esquemas cambiantes entre base visible y oculta.
- Creación de disparadores y automatización de integridad: genera scripts de triggers que se ejecutan correctamente bajo SQLite 3.40+, aprovechando el entrenamiento específico en triggers y en la comprobación de claves foráneas activas.
- Búsqueda de texto completo con FTS5: permite construir tablas virtuales FTS5, índices y consultas de rango o ponderación; FTS5 forma parte explícita del corpus de entrenamiento.
- Consultas sobre documentos JSON almacenados: redacta consultas con JSON1 (`json_extract`, caminos anidados) para aplicaciones que guardan cargas JSON en columnas de SQLite.
- Informes analíticos en aplicaciones de escritorio o móviles: usa funciones ventana y CTE recursivas para agregaciones y jerarquías con un modelo de ~4B ejecutable en local sin GPU de servidor.
- Sustitución de bases de datos en pipelines de CI: la evaluación de doble base reduce el riesgo de consultas que solo funcionan con un esquema concreto, lo que encaja en pruebas automatizadas con SQLite en memoria como referencia.
- Asistente SQL en herramientas de administración local: el adaptador puede cargarse con PEFT en un entorno Python y agilizar sustituciones o depuraciones de consultas existentes, con salida un 47,6 % más corta que el base.

## Benchmarks y rendimiento

Resultados de `hard_test` (`n=500`) con selección por validación, según el autor:

| Modelo | All-SQLite Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismSQLite` | 67,80 % | 100,0 % | 68,4 % | 67,8 % | 450,8 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 67,00 % | 100,0 % | 67,6 % | 67,0 % | 452,4 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 57,80 % | 100,0 % | 58,6 % | 57,8 % | 568,1 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 52,20 % | 100,0 % | 52,4 % | 52,2 % | 699,3 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 51,20 % | 100,0 % | 51,6 % | 51,2 % | 612,0 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 48,40 % | 100,0 % | 49,2 % | 48,4 % | 642,9 |
| Base idéntico (`google/gemma-4-e4b-it`) | 44,60 % | 100,0 % | 44,8 % | 44,6 % | 861,1 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación es auto-contenida en tareas SQLite en memoria sin extensiones C cargables ni adjuntos en disco, y está declarada como sintética por el propio autor.

## Requisitos de hardware

- VRAM para el adaptador: 0,3 GB de pesos LoRA sobre el modelo base, que requiere cargarse íntegro (`google/gemma-4-e4b-it`, ~4B de parámetros efectivos). No se detalla el consumo del base en la información disponible.
- GPU recomendadas: no disponibles. Para un modelo de ~4B en `torch_dtype="auto"` son habituales tarjetas consumer de 8 GB a 16 GB en bf16/fp16, pero el autor no confirma cifras.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del base; el autor no especifica qué tarjetas concretas han sido probadas.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base) y, para inferencia local, llama.cpp u Ollama mediante el GGUF hermano `flintglass/Gemma-4-E4B-PrismSQLite-GGUF` en Q4_K_M (4,94 GB).
- Latencia y throughput: no disponibles. El autor reporta como indicador indirecto una longitud media de salida de 450,8 tokens frente a 861,1 del base, es decir, unos 410 tokens menos por respuesta en el conjunto de evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 SQLite (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismSQLite` | ~4B (base Gemma 4 E4B) | No disponible | 67,80 % | Apache-2.0 | Adaptador PEFT + GGUF |
| `qwen/qwen3.8-27b` | 27B | No disponible | 67,00 % | No disponible | No disponible |
| `google/gemma-4-31b-it` | 31B | No disponible | 57,80 % | No disponible | No disponible |
| `openai/gpt-oss-120b` | 120B | No disponible | 52,20 % | No disponible | No disponible |
| `deepseek/deepseek-v3.2` | No disponible | No disponible | 48,40 % | No disponible | No disponible |
| `google/gemma-4-e4b-it` (base sin adaptar) | ~4B | No disponible | 44,60 % | No disponible | No disponible |

La comparación en parámetros y contexto no está publicada en la información disponible; las cifras de Pass@1 proceden del propio autor y están evaluadas con su protocolo de doble base visible y oculta.

## Limitaciones y advertencias

- La evaluación está declarada como sintética y en memoria: no cubre extensiones C cargables, adjuntos en disco, conexiones remotas ni bases SQLite con datos reales de producción.
- Los resultados son autoinformados por el autor; no hay evaluación independiente ni contrastación del protocolo `hard_test`.
- La especialización es estrecha: el adaptador está ajustado exclusivamente a SQLite 3.40+ y puede degradar el rendimiento en dialectos PostgreSQL, MySQL o T-SQL.
- No se indican idiomas soportados, sesgos conocidos ni tasas de alucinación medidas fuera del conjunto de evaluación.
- El repositorio no puede usarse solo: requiere el modelo base `google/gemma-4-e4b-it`, cuyas condiciones de uso deben cumplirse además de la Apache-2.0 del adaptador.
- Para uso comercial en dependencias de `llama.cpp` u Ollama, es necesario verificar la licencia del GGUF hermano, que se publica por separado.
- El modelo no incluye soporte documentado de tool calling ni de razonamiento multi-paso de agentes; no conviene asumir esas capacidades heredadas del base sin verificarlas.
- Las métricas de higiene del 100 % se refieren a la generación de consultas válidas en el protocolo del autor, no a la ausencia de errores en otros contextos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQLite
- GGUF Q4_K_M para llama.cpp / Ollama: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQLite-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Generador del corpus (referenciado en la model card): https://huggingface.co/google/gemma-4-26b-a4b-it
