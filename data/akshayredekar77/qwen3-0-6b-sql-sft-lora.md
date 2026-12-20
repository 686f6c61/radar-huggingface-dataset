# akshayredekar77/qwen3-0.6b-sql-sft-lora

## Resumen

`akshayredekar77/qwen3-0.6b-sql-sft-lora` es un ajuste fino supervisado (SFT) con LoRA del modelo Qwen3-0.6B de Alibaba, especializado en la tarea de text-to-SQL sobre el conjunto de datos Spider. El autor, akshayredekar77, parte del modelo base congelado y entrena un adaptador LoRA sobre 3.000 ejemplos de Spider (semilla 42), para después fusionar los pesos aprendidos en un checkpoint completo de Transformers. El resultado es un modelo de 0,6 mil millones de parámetros que, dado un esquema SQLite y una pregunta en inglés, genera una consulta SQL.

La relevancia de esta ficha radica en que documenta un caso de estudio reproducible de ajuste fino eficiente: con una sola GPU NVIDIA L4 y 34,5 minutos de entrenamiento, el modelo mejora la precisión de ejecución rápida del 37,0 % al 57,5 % sobre las mismas 600 preguntas de desarrollo (un incremento de 20,5 puntos porcentuales, con p de McNemar = 3,69 × 10⁻²²). Es un ejemplo práctico de cómo un modelo pequeño puede especializarse en una tarea concreta con recursos muy limitados, aunque su alcance queda restringido a prototipos, experimentación y aprendizaje.

El checkpoint publicado ocupa aproximadamente 2,38 GB en FP32 e incluye tokenizador, configuración, licencia y procedencia de la release. El adaptador original de 40 MB se conserva en el archivo de la ejecución. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA y fusión posterior |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en FP32; el autor usa BF16 en inferencia) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers); checkpoint fusionado de ~2,38 GB en FP32 |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. El autor aplica ajuste fino supervisado con LoRA: mantiene los pesos del modelo base congelados y entrena un adaptador de bajo rango sobre 3.000 ejemplos del dataset Spider (semilla 42), con el modo de razonamiento (thinking) desactivado. El entrenamiento se realizó en una única GPU NVIDIA L4 en Hugging Face Jobs durante 34,5 minutos. Posteriormente, los cambios aprendidos se fusionaron en los pesos base para publicar un checkpoint completo de Transformers, de modo que no es necesario adjuntar el adaptador por separado.

El formato de prompt es fijo y debe respetarse en inferencia: un bloque `Schema:` con las sentencias `CREATE TABLE` separadas por saltos de línea, seguido de `Question:` con la pregunta en inglés y la instrucción `Return only the SQL query.`. La plantilla de chat usa `enable_thinking=False` (sin etiquetas think) y la generación se realiza de forma greedy (`do_sample=False`) con `max_new_tokens=256`. El dialecto SQL objetivo es SQLite. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de consultas SQL a partir de un esquema de base de datos SQLite y una pregunta en inglés.
- Especialización en el dominio del dataset Spider (20 bases de datos de desarrollo, 600 preguntas evaluadas).
- Modo de razonamiento (thinking) desactivado de forma explícita para esta tarea.
- Generación determinista (greedy) orientada a salidas SQL limpias, sin explicaciones.
- Soporte de plantilla de chat de Qwen3 mediante `apply_chat_template`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Prototipado de asistentes text-to-SQL: el modelo puede recibir el esquema de una base SQLite y una pregunta en inglés y devolver la consulta SQL, lo que permite validar rápidamente ideas de interfaces de consulta en lenguaje natural antes de invertir en modelos mayores.
- Evaluación comparativa de técnicas de ajuste fino: sirve como referencia reproducible para medir el impacto de LoRA SFT sobre un modelo base de 0,6B, con métricas de precisión de ejecución y validez SQL documentadas.
- Educación y aprendizaje: su tamaño reducido y su licencia Apache 2.0 lo hacen adecuado para demostraciones en cursos sobre ajuste fino, LoRA y evaluación de modelos de lenguaje.
- Generación de SQL en entornos con recursos muy limitados: al caber en una GPU consumer y en configuraciones de cuantización, puede desplegarse en estaciones de trabajo locales para consultas sobre bases de datos pequeñas.
- Integración en pipelines de datos internos: para consultas recurrentes sobre esquemas conocidos, el modelo puede generar SQL que luego se valida y ejecuta en un entorno controlado.
- Investigación sobre evaluación de text-to-SQL: el autor documenta métricas de ejecución rápida, intervalos de Wilson y pruebas de McNemar, lo que facilita replicar experimentos y comparar variantes.

## Benchmarks y rendimiento

| Modelo | Correctas | Precisión de ejecución rápida | SQL válido |
|---|---|---|---|
| Qwen3-0.6B, zero-shot | 222 / 600 | 37,0 % | 71,0 % |
| Qwen3-0.6B + SQL LoRA (3k) | 345 / 600 | 57,5 % | 81,0 % |

Los resultados corresponden a las mismas 600 preguntas de desarrollo de Spider (20 bases de datos). El adaptador respondió correctamente 123 preguntas más que el modelo base. Los intervalos de Wilson al 95 % son 33,2–40,9 % para el modelo base y 53,5–61,4 % para el adaptador. En la comparación pareada, 149 fallos del base pasaron a ser correctos y 26 aciertos del base pasaron a ser incorrectos (McNemar p = 3,69 × 10⁻²²). Un adaptador anterior entrenado con 1.000 ejemplos obtuvo un 51 % sobre un subconjunto distinto de 200 preguntas. La puntuación de 600 preguntas se midió con el runtime original del adaptador en BF16; la release fusionada en FP32 superó dos comprobaciones de logits antes/después, comprobaciones de recarga y una prueba de humo de generación, pero no se evaluó por separado en las 600 preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint publicado ocupa ~2,38 GB en FP32 y el autor usa BF16 en inferencia, por lo que el peso en memoria es de aproximadamente 1,2 GB en BF16, más overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4; para inferencia cabe en GPUs consumer como RTX 3090, RTX 4090 o similares con 8 GB o más de VRAM en BF16.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM en BF16; en cuantización de 4 bits podría caber en GPUs con 4–6 GB.
- Opciones de despliegue: Transformers (carga directa con `AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akshayredekar77/qwen3-0.6b-sql-sft-lora | 0,6B | No disponible | 57,5 % precisión de ejecución rápida (Spider dev, 600 preguntas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible | 37,0 % precisión de ejecución rápida (mismas 600 preguntas) | Apache 2.0 | Hugging Face |
| Otros modelos text-to-SQL de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos especializados en text-to-SQL de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado con un formato de prompt fijo; cualquier variación en el formato puede degradar el rendimiento.
- El modo de razonamiento (thinking) está desactivado; no se ha evaluado su comportamiento con thinking activado.
- El alcance es el dialecto SQLite y el dominio del dataset Spider; no se garantiza generalización a otros dialectos SQL ni a esquemas fuera de distribución.
- La evaluación de 600 preguntas se realizó con el adaptador original en BF16; la release fusionada en FP32 no se evaluó por separado en todas las preguntas, solo con comprobaciones de logits y una prueba de humo.
- No se han documentado sesgos específicos, pero al ser un modelo pequeño entrenado con datos en inglés, su cobertura multilingüe es limitada.
- Riesgo de alucinación en consultas SQL complejas o esquemas ambiguos; se recomienda validar las consultas generadas antes de ejecutarlas en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a experimentación, aprendizaje y prototipos de investigación según el autor.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akshayredekar77/qwen3-0.6b-sql-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Código y documentación: https://github.com/Akshayredekar07/All-about-finetuning
- Write-up interactivo: https://huggingface.co/spaces/akshayredekar77/qwen3-sql-sft
