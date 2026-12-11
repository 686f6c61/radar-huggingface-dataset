# bhargavis/duckdb-text2sql-qwen3.5-0.8b-lora

## Resumen

El modelo `bhargavis/duckdb-text2sql-qwen3.5-0.8b-lora` es un adaptador LoRA para el modelo base Qwen3.5-0.8B, desarrollado por el usuario bhargavis. Su propósito es convertir preguntas en inglés junto con un esquema de base de datos en consultas SQL ejecutables específicamente para DuckDB, un motor de base de datos analítico embebido. El adaptador se entrena exclusivamente con ejemplos cuyo SQL ha sido verificado mediante ejecución, y se evalúa con el mismo criterio: una predicción es correcta solo si se ejecuta sin error y devuelve las mismas filas que la consulta de referencia.

Este adaptador corresponde a la segunda iteración de un proyecto de ajuste supervisado (SFT) denominado duckdb-text2sql, y constituye la versión del lanzamiento v1.0 del proyecto. Existe también una versión fusionada y convertida a GGUF para su uso en navegador, así como una etapa posterior de aprendizaje por refuerzo con GRPO que continúa a partir de este adaptador. El modelo está pensado para aplicaciones de generación de SQL en entornos analíticos con DuckDB, donde la sintaxis específica (listas, structs, `QUALIFY`) difiere de otros dialectos SQL.

El adaptador tiene un tamaño de repositorio de 0.1 GB y se distribuye bajo licencia Apache 2.0. El modelo base Qwen3.5-0.8B es un transformer multimodal del que solo se utiliza la parte textual (aproximadamente 752 millones de parámetros) para esta tarea. El adaptador se integra mediante la librería PEFT y requiere desactivar el modo de razonamiento (thinking) del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (Qwen3.5-0.8B, solo parte textual) |
| Parametros totales | ~752M (modelo base textual); adaptador LoRA: r=16, alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (existe version GGUF del modelo fusionado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer multimodal del que se utiliza únicamente el componente textual (unos 752M de parámetros), descartando el codificador de visión. La configuración LoRA emplea r=16, alpha=32, dropout de 0.05 y se aplica sobre las capas de atención y atención lineal. El adaptador espera un prompt específico con un mensaje de sistema que define el rol de ingeniero de datos experto en DuckDB SQL, seguido del esquema en forma de sentencias `CREATE TABLE` y la pregunta del usuario. Es obligatorio desactivar el modo thinking del modelo base.

El entrenamiento se realizó con 7.827 ejemplos: 6.195 del conjunto de entrenamiento Spider-DuckDB v2 más 1.632 ejemplos del conjunto específico de DuckDB v2 repetidos cuatro veces. Se trata de un ajuste supervisado de una sola época. Los datos de entrenamiento provienen de dos datasets publicados por el mismo autor: `bhargavis/spider-duckdb` y `bhargavis/duckdb-text2sql-synth`. Todos los ejemplos de entrenamiento tienen SQL verificado por ejecución. No se menciona el uso de RLHF ni DPO en esta etapa; existe una etapa posterior de GRPO con recompensa de ejecución en un adaptador separado.

## Capacidades

- Generación de consultas SQL para el dialecto DuckDB a partir de una pregunta en inglés y un esquema de base de datos.
- Manejo de sintaxis específica de DuckDB: tipos lista (`VARCHAR[]`), structs, cláusula `QUALIFY` y funciones de ventana.
- Generación de consultas con ranking por grupos (top N por grupo con desempate) y agregaciones condicionales.
- Escritura de nombres de tabla explícitos en lugar de alias genéricos `T1`/`T2` (mejora respecto a la ejecución 1).
- Respuesta en formato de bloque de código SQL, sin texto adicional.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso; el modo thinking debe estar desactivado.
- Capacidad multilingüe limitada al inglés.
- No dispone de capacidades de visión, audio ni otras modalidades, a pesar de que el modelo base las tenga.

## Casos de uso

- Generación de SQL analítico en aplicaciones con DuckDB: el adaptador convierte preguntas de negocio en consultas ejecutables sobre esquemas de tablas DuckDB, lo que permite integrar un motor de consultas en lenguaje natural en herramientas de BI o cuadros de mando.
- Asistente de consultas para científicos de datos: dado un esquema de tablas analíticas, el modelo genera consultas con funciones de ventana y `QUALIFY` para calcular rankings por grupo, algo que la ejecución 2 acierta en 18 de 18 casos de "top N por grupo con desempate".
- Automatización de informes periódicos: el modelo puede generar consultas de agregación a partir de preguntas recurrentes sobre un esquema fijo, reduciendo el tiempo de escritura manual de SQL en pipelines de datos.
- Educación y formación en SQL: el adaptador sirve como herramienta de práctica para generar consultas de referencia sobre esquemas de ejemplo, con la ventaja de que las consultas generadas se validan por ejecución.
- Prototipado rápido de interfaces de consulta: al ser un adaptador ligero (0.1 GB) sobre un modelo de 752M de parámetros, se puede desplegar en entornos con recursos limitados para demostraciones de text-to-SQL en navegador, como la demo pública del autor.
- Generación de consultas para pruebas de regresión: el adaptador puede producir SQL de referencia para validar cambios en esquemas o en motores DuckDB, ya que las consultas se evalúan por ejecución y comparación de resultados.
- Integración en herramientas de análisis embebido: al ejecutarse sobre un modelo pequeño, puede incorporarse en aplicaciones de escritorio o notebooks donde no es viable un modelo grande, siempre que el esquema sea acotado y la pregunta esté en inglés.

## Benchmarks y rendimiento

Los resultados se miden por exactitud de ejecución (execution accuracy): una predicción es correcta solo si se ejecuta sin error y devuelve las mismas filas que la consulta de referencia. Todos los conjuntos de evaluación se puntuaron en la misma sesión, con precisión completa, decodificación greedy y thinking desactivado. Ninguna base de datos de evaluación se usó para entrenamiento.

| Conjunto de evaluación | Preguntas | Base | Run 1 | Run 2 (esta versión) |
|---|---|---|---|---|
| Preguntas escritas a mano sobre 4 bases DuckDB | 50 | 30,0% | 56,0% | 60,0% |
| Spider-DuckDB validación v2 (20 bases) | 895 | 33,2% | 66,3% | 66,5% |
| Validación específica DuckDB v2 (base `repos` no vista) | 220 | 3,6% | 80,5% | 84,1% |

Respecto al modelo base, la mayor parte de la mejora consiste en SQL que se ejecuta: en la validación de Spider, las consultas que fallan con error bajaron de 358 a 131. Respecto a la ejecución 1, las preguntas difíciles escritas a mano pasaron de 1 de 13 a 6 de 13; el ranking por grupos con desempate pasó de 6 de 18 a 18 de 18; "el más X de cada grupo" pasó de 0 de 9 a 9 de 9. La validación de Spider se mantiene plana (595 frente a 593 correctas, con 63 ganadas y 61 perdidas). La validación específica de DuckDB es optimista: sus preguntas provienen de las mismas plantillas que las de entrenamiento, sobre un esquema nuevo.

## Requisitos de hardware

- El adaptador LoRA pesa 0.1 GB; el modelo base textual tiene unos 752M de parámetros, por lo que en precisión completa (float32) requiere aproximadamente 3 GB de VRAM, y en float16 unos 1,5 GB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4 GB de VRAM en float32 o 2 GB en float16.
- GPU profesionales recomendadas para mayor throughput: A100, H100, L40S; no obstante, el tamaño reducido hace que una GPU de consumo sea suficiente para inferencia interactiva.
- Opciones de despliegue: transformers + PEFT (probado con transformers 5.23.0 y peft 0.21.3), llama.cpp u Ollama mediante la versión GGUF del modelo fusionado, y vLLM o TGI si se fusiona el adaptador en el modelo base.
- No se han publicado datos de latencia ni throughput en la información disponible.
- La demo pública en navegador utiliza la versión GGUF fusionada, lo que indica que el modelo puede ejecutarse en entornos con recursos muy limitados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duckdb-text2sql-qwen3.5-0.8b-lora (este) | ~752M (base) + LoRA r=16 | No disponible | Text-to-SQL para DuckDB, SFT | Apache 2.0 | Hugging Face |
| duckdb-text2sql-qwen3.5-0.8b-grpo | ~752M (base) + LoRA | No disponible | Text-to-SQL para DuckDB, GRPO sobre ejecución | Apache 2.0 | Hugging Face |
| duckdb-text2sql-qwen3.5-0.8b-gguf | ~752M (fusionado) | No disponible | Text-to-SQL para DuckDB, formato GGUF | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~752M (texto) | No disponible | Modelo generalista multimodal | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada. Las alternativas más directas son las otras versiones del mismo proyecto (run 1, GRPO y GGUF), cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- Nombres de columna incorrectos: el error más común en la validación de Spider es una columna que no existe en el esquema (90 de 131 errores), a menudo un nombre plausible sugerido por la pregunta (`pet_type` cuando la columna es `pettype`).
- Algunas preguntas sobre listas y structs de DuckDB empeoraron respecto a la ejecución 1: pertenencia a listas que devuelve filas 18 de 24 (run 1: 24), pertenencia a listas tras un join 0 de 8 (run 1: 2), filtros de campos de struct 1 de 6 (run 1: 4).
- La métrica específica de DuckDB es optimista: las preguntas de validación provienen de las mismas plantillas que las de entrenamiento, sobre un esquema nuevo; mide que el adaptador aprendió la sintaxis de listas, structs y `QUALIFY`, no que maneje preguntas libremente formuladas sobre ellas.
- El conjunto escrito a mano tiene solo 50 preguntas, por lo que 2 puntos equivalen a una pregunta; cada ejecución usó una única semilla.
- El modelo solo soporta inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Requiere desactivar el modo thinking del modelo base; usarlo con thinking activado puede degradar la calidad de las consultas.
- El adaptador espera un formato de prompt muy específico (mensaje de sistema, `Schema:` con `CREATE TABLE`, `Question:`); desviarse de este formato puede reducir la exactitud.
- No soporta tool calling ni agentes; está diseñado para una única generación de SQL.
- Riesgo de alucinación de nombres de tabla o columna cuando el esquema no se proporciona de forma completa o contiene nombres atípicos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que deben verificarse por separado.
- El adaptador se distribuye como pesos PEFT; para producción conviene fusionarlo con el modelo base y validar las consultas generadas por ejecución antes de usarlas en entornos críticos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión GGUF fusionada: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-gguf
- Adaptador GRPO: https://huggingface.co/bhargavis/duckdb-text2sql-qwen3.5-0.8b-grpo
- Demo en navegador: https://huggingface.co/spaces/bhargavis/duckdb-text2sql
- Repositorio del proyecto: https://github.com/bhargaviHQ/huggingface-projects/tree/main/duckdb-text2sql
- Hoja de ruta: https://github.com/bhargaviHQ/huggingface-projects/blob/main/duckdb-text2sql/ROADMAP.md
- Dataset Spider-DuckDB: https://huggingface.co/datasets/bhargavis/spider-duckdb
- Dataset sintético DuckDB text-to-SQL: https://huggingface.co/datasets/bhargavis/duckdb-text2sql-synth
