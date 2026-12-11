# Kakarot2812/qwen2.5-coder-1.5b-text2sql-qlora

## Resumen

El modelo `Kakarot2812/qwen2.5-coder-1.5b-text2sql-qlora` es un ajuste fino (fine-tuning) de tipo QLoRA sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, desarrollado por el usuario Kakarot2812. Su propósito es la traducción de lenguaje natural a SQL (text-to-SQL): dado un esquema de base de datos y una pregunta en lenguaje natural, el modelo genera la consulta SQL correspondiente. Se trata de un adaptador LoRA publicado en formato safetensors, no de un modelo completo reentrenado desde cero.

El modelo se entrena sobre el dataset público `dipanjanS/text2sql-dataset` con 78.077 ejemplos y se evalúa sobre 500 ejemplos reservados (semilla 42). Según la model card, el ajuste fino eleva la precisión de coincidencia exacta (exact-match) del 4,00% del modelo base al 81,00% del modelo ajustado, lo que supone una mejora sustancial para esta tarea concreta. El tamaño del repositorio es de 0,1 GB, coherente con un adaptador LoRA de rango 16.

Es relevante para desarrolladores que necesiten un componente ligero y desplegable en hardware modesto para generar SQL a partir de esquemas, aunque presenta limitaciones importantes: no hay información sobre licencia, idiomas soportados, ni datos de benchmarks más allá del exact-match reportado por el autor. El modelo es de nicho, con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1,5 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud maxima de secuencia usada en entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | QLoRA 4-bit durante entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1,5 mil millones de parámetros especializado en código. Sobre él se aplica un ajuste fino con QLoRA (cuantización 4-bit del modelo base) y adaptadores LoRA de rango 16, con `lora_alpha=32` y `use_rslora=True`. El entrenamiento se realiza con Unsloth y TRL, usando pérdida solo en las respuestas del asistente (`train_on_responses_only`) para evitar que el modelo aprenda a reproducir el esquema o la pregunta.

La configuración reportada incluye 1 época con early stopping (paciencia 3), tamaño de lote efectivo 32 (`per_device_train_batch_size=8`, `gradient_accumulation_steps=4`), tasa de aprendizaje 1e-4 con scheduler coseno y weight decay 0,01, y longitud máxima de secuencia de 1.024 tokens. El dataset de entrenamiento es `dipanjanS/text2sql-dataset`, con 78.077 ejemplos, y la evaluación se hace sobre 500 ejemplos reservados con semilla 42. No se mencionan fases de RLHF ni DPO, ni innovaciones técnicas adicionales más allá del uso de QLoRA y `rsLoRA`.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural y esquemas de base de datos.
- Traducción text-to-SQL en un único turno, con formato conversacional heredado del modelo base instruct.
- Ajuste especializado en la tarea text-to-SQL, con pérdida centrada en la respuesta SQL.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas; los idiomas soportados figuran como no disponibles.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Generación de SQL en asistentes de análisis de datos: el modelo recibe un esquema de tablas y una pregunta del usuario y devuelve la consulta SQL, adecuado para prototipos de BI conversacional dado su tamaño reducido y su entrenamiento específico en text-to-SQL.
- Automatización de consultas en herramientas internas: integrado en un servicio de backend que traduce preguntas de empleados a SQL sobre un esquema fijo, con validación posterior de la consulta antes de ejecutarla.
- Generación de consultas para pipelines ETL: el modelo puede producir sentencias SELECT complejas a partir de descripciones en lenguaje natural, útil para acelerar la creación de transformaciones en equipos de datos.
- Educación y formación en SQL: como generador de ejemplos de consultas a partir de enunciados, con la ventaja de que el adaptador es ligero y puede desplegarse localmente en un portátil con GPU de consumo.
- Prototipado rápido de interfaces text-to-SQL: al ser un adaptador de 0,1 GB sobre un modelo de 1,5B, permite iterar y desplegar en entornos con recursos limitados (por ejemplo, una RTX 3060 o incluso CPU con cuantización).
- Evaluación comparativa de técnicas de ajuste: sirve como referencia reproducible de QLoRA con Unsloth y `train_on_responses_only` para experimentos académicos sobre text-to-SQL, dado que el autor documenta la configuración y el conjunto de evaluación.

## Benchmarks y rendimiento

La model card reporta una evaluación de coincidencia exacta (exact-match) sobre 500 ejemplos reservados del dataset `dipanjanS/text2sql-dataset`:

| Modelo | Coincidencias exactas | Precisión exact-match |
|---|---:|---:|
| Modelo base | 20/500 | 4,00% |
| Modelo ajustado | 405/500 | 81,00% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, Spider, BIRD, etc.) en la información disponible. La métrica reportada es exact-match estricto, no basada en ejecución de la consulta ni en comparación semántica.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en FP16 requiere aproximadamente 3 GB; en 4-bit, alrededor de 1-1,5 GB. El adaptador LoRA añade un consumo mínimo (rango 16).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, como RTX 3050, RTX 3060, RTX 4060, T4 o superiores. Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores; también en GPUs integradas o CPU con cuantización GGUF (aunque no se publican pesos GGUF en el repositorio).
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), Transformers con PEFT para cargar el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kakarot2812/qwen2.5-coder-1.5b-text2sql-qlora | 1,5B + LoRA r16 | 1.024 tokens (entrenamiento) | Text-to-SQL especializado | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en la información | Código general | no disponible en la información | Hugging Face (modelo base) |
| Defog/sqlcoder-7b-2 | 7B | no disponible en la información | Text-to-SQL | no disponible en la información | Hugging Face |

La comparativa con alternativas especializadas en text-to-SQL de mayor tamaño (por ejemplo, sqlcoder-7b-2) no puede completarse con datos de rendimiento porque no se dispone de benchmarks comparables en la información proporcionada. El modelo base Qwen2.5-Coder-1.5B-Instruct sirve como referencia directa, ya que el ajuste fino mejora el exact-match del 4% al 81% según el autor.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Qwen2.5-Coder-1.5B-Instruct y del adaptador antes de usarlo en producción.
- Idiomas no disponibles: no se documenta qué idiomas soporta el ajuste fino; el entrenamiento con un dataset probablemente en inglés puede degradar el rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: el modelo puede generar SQL sintácticamente válido pero semánticamente incorrecto o referenciar tablas y columnas inexistentes; se recomienda validación y ejecución controlada.
- Contexto limitado: la longitud máxima de secuencia usada en entrenamiento es de 1.024 tokens, lo que limita esquemas de base de datos grandes o preguntas con mucho contexto.
- Evaluación limitada: el 81% de exact-match se mide sobre 500 ejemplos del mismo dataset de entrenamiento (held-out), no sobre benchmarks estándar como Spider o BIRD; el rendimiento en dominios distintos puede ser inferior.
- Métrica estricta: exact-match no equivale a corrección semántica; consultas equivalentes pueden contarse como fallos.
- Modelo de nicho con 0 descargas y 1 like: no hay evidencia de uso en producción ni validación independiente.
- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base y aplicar el adaptador con PEFT; no se publican pesos fusionados ni GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Kakarot2812/qwen2.5-coder-1.5b-text2sql-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/dipanjanS/text2sql-dataset
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
