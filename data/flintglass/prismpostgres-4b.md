# flintglass/PrismPostgres-4B

## Resumen

`flintglass/PrismPostgres-4B` es un adaptador LoRA PEFT de 0,4 GB de tamaño de repositorio, entrenado sobre el modelo base `Qwen/Qwen3.5-4B`, especializado en la síntesis de esquemas, indexación y Row-Level Security (RLS) multi-inquilino para PostgreSQL 16/17 en entornos de producción. Lo desarrolla el autor `flintglass` y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El problema que resuelve es concreto: generar DDL y políticas RLS de PostgreSQL sintácticamente válidas y semánticamente correctas, verificadas contra el parser oficial C de PostgreSQL (`pglast` / `libpg_query`). Según la model card, el adaptador eleva el All-Pass@1 de un 61,40 % en el modelo base a un 98,00 % en un conjunto de test de 500 dominios empresariales no vistos, con un coste medio de 709,6 tokens por respuesta (solo un 3,1 % más que el base).

Es relevante ahora porque demuestra que un adaptador LoRA de bajo coste sobre un modelo de 4B puede igualar o acercarse a modelos frontera de 27B-120B en una tarea vertical muy técnica, con verificación automática por parser y sin necesidad de inferencia en hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA PEFT sobre `Qwen/Qwen3.5-4B`) |
| Parametros totales | No disponible (el adaptador pesa ~0,4 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en `flintglass/PrismPostgres-4B-GGUF` (llama.cpp / Ollama); cuantizaciones concretas no especificadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-4B`. El entrenamiento se realizó mediante LoRA SFT sobre el corpus `flintglass/PrismPostgres-Hard-Corpus`, que contiene 3.200 ejemplos de entrenamiento, 300 de validación y 500 de test retenido (`hard_test`) en dominios empresariales no vistos.

La innovación técnica principal es la verificación por oráculo: tanto el corpus de entrenamiento como el conjunto de test se generaron con un pipeline de doble modelo y verificación mediante `libpg_query` (`pglast`), el parser oficial en C de PostgreSQL. El checkpoint se seleccionó estrictamente sobre validación (mejor época 2, All-Pass@1 de validación del 98,00 %). La model card advierte explícitamente de que entrenamiento y `hard_test` proceden del mismo pipeline sintético, con dominios empresariales estrictamente disjuntos, por lo que las métricas deben interpretarse con esa cautela.

## Capacidades

- Generación de DDL de PostgreSQL 16/17: creación de tablas, restricciones, tipos, extensiones y objetos de esquema.
- Diseño de índices y estrategias de indexación (incluidos índices parciales y compuestos, según los tags del modelo).
- Síntesis de políticas de Row-Level Security (RLS) multi-inquilino estrictas.
- Cumplimiento de higiene de PostgreSQL (PG Hygiene), evaluado como métrica separada.
- Generación de código SQL con verificación sintáctica por parser oficial.
- Conversacional y text-generation (pipeline declarado).
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Tool calling, agentes, visión, audio y modo de razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso

- Generación de migraciones DDL en CI/CD: el modelo produce sentencias de creación y alteración de esquema que pueden validarse automáticamente con `pglast` antes de aplicarse a un entorno de staging, reduciendo errores de sintaxis en pipelines de despliegue.
- Diseño de políticas RLS multi-inquilino: útil para aplicaciones SaaS que necesitan aislar datos por tenant; el modelo sintetiza políticas `CREATE POLICY` y las verifica contra el parser oficial.
- Asistente de revisión de esquemas: integrado en un flujo de revisión de pull requests para señalar índices ausentes, restricciones mal definidas o políticas RLS permisivas en exceso.
- Generación de consultas de indexación: a partir de una descripción de cargas de trabajo, propone índices concretos con justificación técnica.
- Documentación técnica de bases de datos: convierte esquemas existentes en descripciones y recomendaciones de mejora de higiene de PostgreSQL.
- Formación y evaluación interna: como referencia de adaptadores LoRA especializados verificados por oráculo para equipos que quieran replicar el pipeline en otros dominios SQL.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,4 GB sobre un base de 4B, puede ejecutarse en GPUs de consumo con cuantización GGUF mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

Resultados en `hard_test` (n = 500 dominios empresariales no vistos, decodificación greedy con temperatura 0,0), según la model card:

| Modelo | All-Pass@1 | PG17 Parse | Schema/Idx | Strict RLS | PG Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| `flintglass/PrismPostgres-4B` (entrenado) | 98,00 % | 99,60 % | 98,60 % | 99,60 % | 99,00 % | 709,6 |
| `Qwen/Qwen3.5-4B` (base) | 61,40 % | 96,00 % | 72,60 % | 81,00 % | 94,80 % | 688,5 |
| `Gemma-4-31B-IT` | 99,80 % | 99,80 % | 99,80 % | 99,80 % | 99,80 % | 815,0 |
| `GPT-OSS-120B` | 99,00 % | 99,20 % | 99,00 % | 99,20 % | 99,20 % | 849,9 |
| `Qwen3.8-27B` | 98,80 % | 99,00 % | 98,80 % | 99,00 % | 99,00 % | 752,0 |
| `DeepSeek-V3.2` | 98,60 % | 99,60 % | 99,40 % | 99,60 % | 98,80 % | 808,8 |
| `Qwen3.6-35B-A3B` | 98,40 % | 99,60 % | 98,60 % | 99,40 % | 99,60 % | 711,1 |

El adaptador mejora al base en +36,60 puntos de All-Pass@1 y queda a 1,8 puntos del mejor modelo frontera evaluado (`Gemma-4-31B-IT`), con un coste de tokens muy inferior al de los modelos de mayor tamaño.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador LoRA sobre un base de 4B, la VRAM depende del modelo base y de la cuantización elegida.
- GPU recomendadas: no especificadas. Por el tamaño del base (4B), es razonable esperar ejecución en GPUs de consumo, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: previsiblemente sí en cuantización GGUF (repo `flintglass/PrismPostgres-4B-GGUF`), aunque no se detallan modelos concretos de GPU.
- Opciones de despliegue: llama.cpp y Ollama (vía GGUF); PEFT/safetensors para carga con la librería `peft`. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismPostgres-4B` | Base 4B + LoRA | No disponible | 98,00 % | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| `Qwen/Qwen3.5-4B` (base) | 4B | No disponible | 61,40 % | No disponible | Hugging Face |
| `Gemma-4-31B-IT` | 31B | No disponible | 99,80 % | No disponible | Hugging Face |
| `Qwen3.8-27B` | 27B | No disponible | 98,80 % | No disponible | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 98,60 % | No disponible | Hugging Face |

La comparativa es en la tarea específica de síntesis PostgreSQL/RLS; los modelos frontera se evaluaron zero-shot sin fine-tuning sobre este corpus, según la propia model card.

## Limitaciones y advertencias

- Sesgo de distribución sintética: entrenamiento y `hard_test` se generaron con el mismo pipeline de oráculo `libpg_query`, con dominios disjuntos pero misma metodología; los resultados pueden no transferirse a esquemas reales de producción.
- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Longitud de contexto: no disponible, lo que impide garantizar el manejo de esquemas muy extensos.
- Riesgo de alucinación: aunque la verificación por parser reduce errores sintácticos, no garantiza corrección semántica de negocio ni seguridad de las políticas RLS generadas.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar la licencia del modelo base `Qwen/Qwen3.5-4B`, que no se detalla en la información proporcionada.
- Uso en producción: el adaptador está pensado para PostgreSQL 16/17; versiones anteriores pueden no ser compatibles con las construcciones generadas.
- Métricas autoinformadas por el autor y sin revisión independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPostgres-4B
- Versión GGUF: https://huggingface.co/flintglass/PrismPostgres-4B-GGUF
- Corpus de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismPostgres-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
