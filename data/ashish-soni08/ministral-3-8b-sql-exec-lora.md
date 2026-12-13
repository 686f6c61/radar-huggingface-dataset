# ashish-soni08/ministral-3-8b-sql-exec-lora

## Resumen

Ministral 3 8B SQL-exec LoRA es un adaptador LoRA de rango 32 entrenado sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 para la tarea de text-to-SQL con evaluación por ejecución. Lo desarrolla ashish-soni08 como parte de su participación en la White Circle Halo Competition (pista ft-mistral), y emplea GRPO offline de la plataforma Halo sobre respuestas SQL calificadas por su ejecución real contra la base de datos.

El adaptador se presenta como la ronda 1 de un envío en dos fases: el modelo finalmente presentado a la competición apila este adaptador con un segundo adaptador de ronda 2 (ministral-3-8b-sql-exec-lora-r2). Este repositorio contiene únicamente el adaptador de la primera ronda, en el step 80 de 160, seleccionado según la semilla de evaluación 0.

Su relevancia es acotada pero concreta: demuestra una mejora medible sobre el modelo base en generación de SQL ejecutable (43,68 frente a 39,14 de pass@1 en su evaluación interna de 485 ítems, y 67,31 frente a 60,74 en Spider 1.0 dev), con un coste de almacenamiento de solo 0,2 GB al ser un adaptador PEFT y no un modelo completo. No es un modelo autónomo: requiere cargar el modelo base Ministral 3 8B Instruct y aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Ministral 3 8B Instruct |
| Parametros totales | No disponible (el adaptador es de rango 32; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 que se aplica sobre Ministral 3 8B Instruct, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento utiliza GRPO offline (Group Relative Policy Optimization) de la plataforma Halo, con recompensas derivadas de la ejecución real de las consultas SQL generadas: las respuestas se califican según si el SQL produce el resultado correcto al ejecutarse contra la base de datos, en lugar de compararse textualmente con una referencia.

El adaptador publicado corresponde al step 80 de un total de 160, seleccionado mediante la semilla de evaluación 0. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases adicionales de ajuste. La innovación principal es el uso de recompensas basadas en ejecución (execution-graded) combinadas con GRPO offline para alinear la generación de SQL hacia consultas funcionalmente correctas, no solo sintácticamente plausibles.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural (text-to-SQL) sobre esquemas de base de datos.
- Producción de SQL orientado a ejecución correcta, gracias al entrenamiento con recompensas de ejecución.
- Razonamiento y generación de texto general heredados del modelo base Ministral 3 8B Instruct.
- Cumplimiento de instrucciones de formato, con una puntuación IFEval strict de 64,3 (frente a 61,2 del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el adaptador traduce preguntas en lenguaje natural a SQL ejecutable contra el esquema de una base de datos corporativa, reduciendo la necesidad de que el usuario conozca el modelo relacional.
- Herramientas de analítica self-service: integrado en un panel de BI, permite a analistas no técnicos formular preguntas y obtener consultas SQL válidas que se ejecutan directamente sobre el almacén de datos.
- Generación de SQL en pipelines de datos: el adaptador puede producir transformaciones SQL para procesos ETL o dbt, con la ventaja de que el entrenamiento por ejecución favorece consultas que realmente corren sin error.
- Evaluación y benchmarking de text-to-SQL: sirve como referencia reproducible de un ajuste LoRA con GRPO sobre Ministral 3 8B, útil para investigadores que comparan estrategias de alineamiento con recompensas de ejecución.
- Educación y formación en SQL: un tutor puede usar el adaptador para generar ejemplos de consultas correctas sobre un esquema didáctico y explicar su lógica.
- Prototipado rápido de interfaces conversacionales sobre bases de datos: al ser un adaptador de 0,2 GB, se puede desplegar junto al modelo base en entornos con recursos limitados para validar un producto de consulta en lenguaje natural antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador (ronda 1, step 80) |
|---|---|---|
| Evaluación interna (485 ítems), pass@1 | 39,14 | 43,68 |
| Spider 1.0 dev, pass@1 | 60,74 | 67,31 |
| IFEval strict | 61,2 | 64,3 |

Datos aportados por el autor del modelo en su model card. No se dispone de resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- El adaptador en sí ocupa 0,2 GB en safetensors; el requisito real de VRAM lo determina el modelo base Ministral 3 8B Instruct.
- Para el modelo base en BF16 se estiman aproximadamente 16 GB de VRAM, lo que requiere GPU de clase A100, H100, L40S o similares; no cabe en GPUs de consumo con 8-12 GB en precisión completa.
- Con cuantización de 4 bits del modelo base, la inferencia podría caber en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB); en 8 bits, en torno a 8-10 GB, posible en RTX 4070 Ti o superiores.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería peft sobre transformers; para servir en producción se puede integrar con vLLM (soporte de adaptadores LoRA), TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertirlo a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B SQL-exec LoRA (este) | Adaptador LoRA r=32 sobre 8B | No disponible | Text-to-SQL con GRPO y recompensa de ejecución | Apache 2.0 | Hugging Face (21 descargas) |
| Ministral 3 8B Instruct (base) | 8B | No disponible | Modelo general de instrucciones | Apache 2.0 | Hugging Face (oficial de Mistral) |
| Ministral 3 8B SQL-exec LoRA r2 | Adaptadores apilados sobre 8B | No disponible | Text-to-SQL, ronda 2 | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16 no es utilizable.
- El repositorio corresponde solo a la ronda 1; el envío completo de la competición apila un segundo adaptador, por lo que el rendimiento final difiere del mostrado aquí.
- Los benchmarks reportados son internos del autor (evaluación de 485 ítems) y Spider 1.0 dev; no hay validación independiente publicada.
- Riesgo de alucinación en esquemas: puede generar columnas o tablas inexistentes si el esquema no se proporciona con precisión en el prompt.
- No se especifican sesgos conocidos, idiomas soportados ni limitaciones de contexto en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base Ministral conviene verificar los términos del modelo base de Mistral.
- El modelo se entrenó para SQL con evaluación por ejecución; su uso fuera de ese dominio se limita a las capacidades heredadas del modelo base, sin garantías adicionales.
- Fecha de creación del repositorio (2026-12-12) y bajo número de descargas (21): ecosistema de validación muy reducido.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ashish-soni08/ministral-3-8b-sql-exec-lora
- Adaptador de ronda 2 (envío completo): https://huggingface.co/ashish-soni08/ministral-3-8b-sql-exec-lora-r2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
