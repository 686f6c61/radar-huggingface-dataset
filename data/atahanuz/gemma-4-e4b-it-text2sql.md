# atahanuz/gemma-4-E4B-it-text2sql

## Resumen

Gemma-4-E4B-it Text-to-SQL es un ajuste fino mediante LoRA del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario atahanuz en Hugging Face. El modelo está especializado en la tarea text-to-SQL: recibe un esquema de base de datos SQLite (sentencias `CREATE TABLE`) y una pregunta en inglés, y devuelve una única consulta SQL, sin explicaciones ni formato Markdown adicional. El adaptador LoRA está fusionado en los pesos publicados, y el adaptador aislado se distribuye en un repositorio separado.

El problema que aborda es la brecha entre modelos de propósito general y la generación de SQL correcto en esquemas reales. Según la model card, sobre 500 preguntas de un conjunto de test reservado del dataset gretelai/synthetic_text_to_sql, el ajuste eleva la exactitud de ejecución del 57,2 % al 70,8 % respecto al modelo base, con mejoras especialmente marcadas en agregaciones, subconsultas y funciones de ventana. La exactitud de ejecución se define como que la consulta generada, al ejecutarse, devuelve las mismas filas que la consulta de referencia.

El modelo cuenta con 7.941.100.832 parámetros totales según los pesos en safetensors, un repositorio de 15,9 GB, licencia Apache 2.0 declarada en la model card (con enlace a la licencia específica de Gemma 4 de Google) y soporte declarado únicamente para inglés. Es relevante para equipos que necesitan un generador de SQL ligero, desplegable con vLLM y con salida limpia lista para ejecutar, en lugar de un modelo generalista que requiere post-procesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en google/gemma-4-E4B-it, con adaptador LoRA fusionado |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan `max_model_len=4096` |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 15,9 GB |
| Pipeline | text-generation |
| Dataset de ajuste | gretelai/synthetic_text_to_sql |
| Modelo base | google/gemma-4-E4B-it |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de la familia Gemma 4 con capacidad image-text-to-text, y aplica sobre él un ajuste fino con LoRA para la tarea text-to-SQL. El adaptador resultante se ha fusionado en los pesos publicados, de modo que el repositorio principal contiene un modelo listo para cargar con transformers o vLLM sin necesidad de aplicar el adaptador por separado. El adaptador aislado se mantiene en atahanuz/gemma-4-E4B-it-text2sql-lora.

El entrenamiento se realizó sobre el dataset gretelai/synthetic_text_to_sql, compuesto por pares de esquema, pregunta y consulta SQL. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO; tampoco especifica hiperparámetros del LoRA (rango, alpha, capas objetivo). La innovación principal no es arquitectónica sino de formato: el modelo se entrena para responder únicamente con la consulta SQL, sin Markdown ni texto explicativo, y para ceñirse al esquema proporcionado en el prompt. La model card recomienda incluir solo el esquema (no los datos) y añadir comentarios de columna con valores categóricos para mejorar la coincidencia de literales de cadena.

## Capacidades

- Generación de consultas SQLite a partir de un esquema `CREATE TABLE` y una pregunta en inglés.
- Salida limpia: una sola consulta SQL, sin Markdown, sin explicaciones y sin texto adicional.
- Manejo de SQL básico: filtros, proyecciones, ordenaciones y límites.
- Agregaciones: `SUM`, `AVG`, `COUNT`, `GROUP BY`, con exclusión de filas según condiciones (por ejemplo, pedidos cancelados).
- Joins simples y múltiples entre tablas.
- Subconsultas.
- Funciones de ventana (mejora del 20,0 % al 46,7 % en la categoría de window functions según la model card).
- Uso de literales de cadena a partir de comentarios de columna con valores categóricos.
- Compatibilidad con el template de chat del modelo base (un turno de usuario).
- Compatibilidad con la API OpenAI a través de vLLM (`vllm serve`).
- No se documentan capacidades de tool calling, agentes, visión o audio en el contexto de esta especialización, aunque el modelo base sea multimodal.

## Casos de uso

- Asistentes de analítica de autoservicio: el modelo traduce preguntas de negocio en inglés a SQL ejecutable sobre un esquema SQLite, lo que permite a usuarios no técnicos consultar datos sin escribir SQL; su salida limpia elimina la necesidad de parsear Markdown o explicaciones.
- Generación de consultas en pipelines de BI: integrado como paso previo a la ejecución, convierte preguntas en consultas que se validan y ejecutan contra la base de datos; la tasa de consultas que fallan al ejecutarse baja de 13 a 2 sobre 500 según la model card, lo que reduce errores en producción.
- Herramienta de desarrollo para ingenieros de datos: genera borradores de consultas para esquemas nuevos, que el ingeniero revisa y ajusta; la mejora en joins y agregaciones (68,9 % y 66,4 % de exactitud de ejecución) lo hace útil como punto de partida.
- Enseñanza de SQL: dado un esquema didáctico, el modelo produce la consulta que responde a una pregunta planteada, sirviendo como solución de referencia en ejercicios y tutoriales.
- Automatización de informes periódicos: consultas de agregación mensual o por categoría (por ejemplo, ingresos mensuales excluyendo cancelaciones) generadas a partir de una plantilla de pregunta y un esquema estable.
- Migración y auditoría de esquemas: generación de consultas equivalentes sobre esquemas reformulados para verificar que los resultados coinciden, aprovechando la capacidad de manejar joins múltiples y subconsultas.
- Despliegue ligero en servidor: con vLLM y `max_model_len=4096`, se puede servir como endpoint compatible con OpenAI para integrarlo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

Resultados sobre el split de test reservado de gretelai/synthetic_text_to_sql: 500 preguntas `SELECT` aleatorias cuya consulta de referencia se ejecuta en SQLite y devuelve filas. Decodificación greedy con vLLM y el mismo prompt para ambos modelos. Cada consulta se ejecuta en una base SQLite en memoria construida a partir de las sentencias `CREATE`/`INSERT` del ejemplo. El orden de filas solo se compara cuando la referencia tiene `ORDER BY`.

| Categoria | n | Gemma-4-E4B-it | + este LoRA |
|---|---|---|---|
| Todas | 500 | 57,2 % | 70,8 % |
| SQL básico | 263 | 68,4 % | 78,3 % |
| Agregación | 113 | 46,9 % | 66,4 % |
| Join simple | 74 | 51,3 % | 68,9 % |
| Subconsultas | 21 | 23,8 % | 38,1 % |
| Funciones de ventana | 15 | 20,0 % | 46,7 % |
| Joins múltiples | 13 | 53,8 % | 53,8 % |
| Coincidencia exacta de cadena | 500 | 25,4 % | 41,2 % |
| Consultas que fallan al ejecutarse | 500 | 13 | 2 |

Según la model card, el modelo ajustado acierta en 88 preguntas en las que el modelo base falla y falla en 20 en las que el base acierta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de aproximadamente 15,9 GB en el repositorio, la inferencia en BF16 requiere del orden de 16 GB de VRAM solo para los pesos, más overhead de caché KV y activaciones; en cuantización de 8 bits se reduciría aproximadamente a la mitad, aunque no se publican variantes cuantizadas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para BF16 sin compromisos; una RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado para contexto corto, y con más holgura en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como la RTX 4090 en BF16 con contexto limitado, o en GPUs de 16 GB si se cuantiza (no se publican pesos cuantizados oficiales).
- Opciones de despliegue: vLLM (soporte explícito en la model card, con `max_model_len=4096` y `limit_mm_per_prompt={"image": 0, "audio": 0}`), servidor compatible con la API OpenAI mediante `vllm serve`, y transformers. No se documentan instrucciones para llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atahanuz/gemma-4-E4B-it-text2sql | 7.941.100.832 | no disponible (ejemplos con 4096) | 70,8 % exactitud de ejecución en 500 preguntas de gretelai/synthetic_text_to_sql | apache-2.0 | Hugging Face, safetensors, compatible con vLLM |
| google/gemma-4-E4B-it (base) | 7.941.100.832 | no disponible | 57,2 % en el mismo conjunto | licencia Gemma 4 de Google | Hugging Face |
| atahanuz/gemma-4-E4B-it-text2sql-lora | adaptador LoRA sobre el base | no disponible | mismas métricas que el modelo fusionado según la model card | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de text-to-SQL en la información proporcionada; la comparativa se limita al modelo base y al adaptador aislado del mismo autor.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre un dataset sintético en inglés, puede reproducir los sesgos y simplificaciones de ese corpus.
- Riesgo de alucinación: el modelo puede generar columnas o tablas inexistentes en el esquema, o funciones no soportadas por SQLite; la model card reporta que 2 de 500 consultas generadas fallan al ejecutarse, pero el fallo de ejecución no cubre los casos en que la consulta ejecuta y devuelve resultados incorrectos.
- Limitaciones de contexto: la model card no especifica la longitud de contexto nativa; los ejemplos de vLLM usan `max_model_len=4096`, lo que limita esquemas muy grandes o preguntas con mucho contexto adicional.
- Limitaciones de idioma: solo se declara soporte para inglés; las preguntas en castellano no están cubiertas por el entrenamiento ni por la evaluación.
- Restricciones de licencia: la model card declara apache-2.0 pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los términos de esa licencia para uso comercial, ya que pueden imponer condiciones adicionales a las de Apache 2.0.
- Formato de salida rígido: el modelo está entrenado para devolver solo la consulta SQL; usarlo en conversaciones multi-turno o esperar explicaciones en lenguaje natural puede producir resultados no deseados.
- Dependencia del esquema: la calidad depende de que el esquema se proporcione completo y con comentarios de columna para valores categóricos; sin ellos, la coincidencia de literales de cadena empeora.
- Dataset sintético: el entrenamiento y la evaluación se basan en gretelai/synthetic_text_to_sql, por lo que el rendimiento en esquemas reales de producción puede diferir del reportado.
- Sin cuantizaciones publicadas: no hay pesos GGUF, AWQ ni GPTQ oficiales, lo que limita el despliegue en hardware de gama baja.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atahanuz/gemma-4-E4B-it-text2sql
- Adaptador LoRA aislado: https://huggingface.co/atahanuz/gemma-4-E4B-it-text2sql-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
