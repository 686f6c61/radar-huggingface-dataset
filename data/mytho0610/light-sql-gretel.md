# Mytho0610/light-sql-gretel

## Resumen

Light-SQL (Gretel) es un artefacto de inferencia para generación de SQL a partir de lenguaje natural, publicado por el usuario Mytho0610 en Hugging Face. No es un modelo entrenado: el repositorio contiene un banco de ejemplos extraído de `gretelai/synthetic_text_to_sql` (49.969 pares de pregunta, SQL y esquema reducido) junto con embeddings precalculados con `BAAI/bge-small-en` en float16, destinados a construir prompts few-shot mediante recuperación semántica.

La aproximación sigue el trabajo *Light-SQL: A Small Language Model Based Approach Using In-Context Learning for Natural Language to SQL* (Nguyen y Le, ICCIES 2026). El modelo de lenguaje subyacente es `microsoft/Phi-3-mini-4k-instruct`, que se utiliza sin modificar: no hay fine-tuning ni adaptadores. La relevancia práctica está en demostrar que un modelo pequeño de 3.800 millones de parámetros con recuperación de ejemplos puede abordar text-to-SQL sin coste de entrenamiento, siempre que se disponga de un banco de ejemplos y un pipeline de embeddings.

El repositorio ocupa 0,1 GB, no registra descargas ni likes en el momento de la consulta y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-3-mini-4k-instruct); el repo no entrena ni modifica pesos |
| Parametros totales | 3.800 millones (modelo base Phi-3-mini-4k-instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (ventana del modelo base) |
| Tipos de cuantizacion | no disponible en el repo; el modelo base admite cuantizaciones GGUF/INT4/INT8 en el ecosistema |
| Idiomas soportados | no disponibles (el modelo base Phi-3-mini es multilingüe limitado; el banco de ejemplos está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | El repo no contiene pesos del LLM; contiene `example_bank.jsonl` y `emb_question.npy` (float16). Los pesos se descargan de `microsoft/Phi-3-mini-4k-instruct` (safetensors) |

## Arquitectura y entrenamiento

No existe entrenamiento propio en este repositorio. El componente central es un banco de 49.969 ejemplos procedentes de `gretelai/synthetic_text_to_sql`, cada uno con pregunta, consulta SQL y esquema condensado. Sobre ese banco se han calculado embeddings con `BAAI/bge-small-en`, normalizados y almacenados en float16, para tres estrategias de selección de ejemplos: QTSS, MQSS y QRSS.

En tiempo de inferencia, la pregunta del usuario se embebe con `BAAI/bge-small-en`, se recuperan los tres ejemplos con mayor producto escalar y se construye un prompt con las secciones `### Instruction`, `### Schema`, `### Few-shot Examples`, `### Question` y `### Response`. El prompt se envía a `microsoft/Phi-3-mini-4k-instruct` con temperatura 0. No hay RLHF, DPO ni decodificación especulativa asociados a este artefacto; la innovación reside en el esquema de recuperación in-context.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural, condicionada por un esquema de base de datos incluido en el prompt.
- Recuperación semántica de ejemplos few-shot mediante embeddings de `BAAI/bge-small-en`.
- Tres estrategias de selección de ejemplos (QTSS, MQSS, QRSS) según el notebook adjunto.
- Aprendizaje en contexto: no requiere ajuste de pesos para adaptarse a un esquema nuevo.
- Generación determinista con temperatura 0, adecuada para pipelines reproducibles.
- No dispone de tool calling, modo de razonamiento extendido, visión, audio ni capacidades de agente multi-paso propias más allá de lo que ofrezca el modelo base Phi-3-mini.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el pipeline recupera ejemplos relevantes del banco y construye un prompt con el esquema de la tabla objetivo, permitiendo que usuarios no técnicos formulen preguntas en lenguaje natural sin escribir SQL.
- Generación de consultas analíticas en herramientas de BI: el modelo puede producir `SELECT` con agregaciones y `JOIN` a partir de descripciones, usando los ejemplos recuperados como guía de estilo.
- Prototipado rápido de interfaces text-to-SQL: al no requerir entrenamiento, un equipo puede desplegar el pipeline con el modelo base y el banco de ejemplos en pocas horas.
- Evaluación comparativa de estrategias de recuperación: las tres variantes (QTSS, MQSS, QRSS) permiten medir el impacto de la selección de ejemplos en la calidad del SQL generado.
- Automatización de informes periódicos: consultas recurrentes descritas en lenguaje natural se traducen a SQL y se ejecutan contra el almacén, con el modelo como capa de traducción.
- Educación y formación en SQL: el sistema muestra la consulta generada junto con los ejemplos recuperados, sirviendo como material didáctico para explicar patrones de consulta.
- Integración en pipelines de datos: el SQL generado puede validarse sintácticamente y ejecutarse en un entorno de solo lectura antes de su uso, con el modelo como primer borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base Phi-3-mini-4k-instruct: aproximadamente 8 GB en fp16, 4-5 GB en cuantización INT4/GGUF Q4.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso local en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 o superiores con cuantización; en RTX 4060 8 GB solo con cuantización agresiva.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers para el modelo base; el pipeline de recuperación requiere además un entorno Python con sentence-transformers o similar para `BAAI/bge-small-en`.
- Latencia y throughput: no disponibles en la información proporcionada. El coste adicional de la recuperación es bajo (búsqueda por producto escalar sobre 49.969 vectores de 384 dimensiones), pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Light-SQL (Gretel) | 3.800 M (base Phi-3-mini) | 4.096 | Recuperación few-shot sin fine-tuning | Apache 2.0 | Hugging Face (repo de artefactos) |
| Phi-3-mini-4k-instruct | 3.800 M | 4.096 | Modelo base generalista, sin pipeline SQL | MIT | Hugging Face |
| sqlcoder-7b | 7.000 M | 4.096 | Fine-tuning específico en text-to-SQL | No disponible | Hugging Face |
| CodeLlama-7b-Instruct | 7.000 M | 16.384 | Generación de código, no especializado en SQL | Llama 2 | Hugging Face |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: es obligatorio descargar `microsoft/Phi-3-mini-4k-instruct` por separado, lo que añade una dependencia externa y su propia licencia (MIT).
- El banco de ejemplos procede de un dataset sintético (`gretelai/synthetic_text_to_sql`); la calidad y diversidad de esquemas reales puede no estar cubierta.
- Los embeddings están calculados con `BAAI/bge-small-en`, un modelo orientado a inglés; preguntas en otros idiomas pueden recuperar ejemplos poco relevantes.
- La ventana de contexto de 4.096 tokens limita el tamaño del esquema y del número de ejemplos que caben en el prompt; esquemas grandes pueden truncarse.
- El modelo base Phi-3-mini puede alucinar nombres de tablas o columnas no presentes en el esquema; se recomienda validar el SQL generado antes de ejecutarlo.
- No hay métricas publicadas de precisión en ejecución (execution accuracy) ni de exactitud de coincidencia, por lo que el rendimiento real no está verificado.
- El repositorio tiene 0 descargas y 0 likes, sin señales de mantenimiento o validación por parte de la comunidad.
- La licencia Apache 2.0 del artefacto no cubre necesariamente los datos de entrenamiento del dataset sintético ni el modelo base, que tiene su propia licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mytho0610/light-sql-gretel
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Dataset utilizado: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Modelo de embeddings: https://huggingface.co/BAAI/bge-small-en
- Paper de referencia: *Light-SQL: A Small Language Model Based Approach Using In-Context Learning for Natural Language to SQL* (Kieu-Trang Nguyen, Quang-Hung Le, ICCIES 2026); no se ha encontrado enlace directo en la información proporcionada.
