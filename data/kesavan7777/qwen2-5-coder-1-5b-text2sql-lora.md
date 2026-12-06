# kesavan7777/qwen2.5-coder-1.5b-text2sql-lora

## Resumen

El modelo `kesavan7777/qwen2.5-coder-1.5b-text2sql-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario kesavan7777. Su propósito es convertir preguntas en lenguaje natural a consultas SQL (text-to-SQL) para esquemas de una sola tabla. El adaptador se ha entrenado sobre el dataset público b-mc2/sql-create-context.

Se trata de un adaptador de bajo rango, no de un modelo completo: los pesos publicados son los del adaptador (formato safetensors, librería PEFT), y requieren cargar el modelo base Qwen2.5-Coder-1.5B-Instruct para funcionar. El repositorio ocupa aproximadamente 0,1 GB. La relevancia de esta ficha radica en que documenta un caso de especialización vertical de un modelo pequeño (1,5B parámetros) para una tarea concreta, con métricas declaradas por el autor que muestran una mejora sustancial frente al modelo base sin adaptar.

El autor reporta mejoras en un conjunto de 500 preguntas reservadas: el exact match pasa del 4 % al 76 %, y la execution accuracy del 39,8 % al 84,0 %. Estas cifras son las únicas disponibles y no se han verificado de forma independiente. El modelo está pensado exclusivamente para preguntas de una sola tabla, con un formato de prompt específico (system + "Schema:\n...\n\nQuestion: ...").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct); entrenamiento QLoRA |
| Parametros totales | No disponible (el adaptador LoRA no declara rango ni numero de parametros entrenables); modelo base: 1,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el entrenamiento fue QLoRA, pero no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. El entrenamiento se realizó con QLoRA, técnica que congela los pesos del modelo base cuantizados en 4 bits y entrena únicamente matrices de bajo rango inyectadas en las capas. El dataset empleado es b-mc2/sql-create-context, un corpus público de pares pregunta-esquema-consulta SQL. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, el rango del adaptador, el valor de alpha ni si hubo fases de RLHF o DPO.

La innovación principal es la especialización vertical: un modelo pequeño se adapta a una tarea estrecha (text-to-SQL de una sola tabla) con un coste de entrenamiento bajo. El formato de prompt exigido es un mensaje de sistema seguido de "Schema:\n...\n\nQuestion: ...", lo que implica que el adaptador espera el esquema de la tabla en el contexto. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural y un esquema de tabla proporcionado.
- Especialización en preguntas de una sola tabla (el autor restringe explícitamente este alcance).
- Formato de prompt fijo: mensaje de sistema, seguido de "Schema:\n...\n\nQuestion: ...".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no declaradas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de consultas sobre bases de datos internas: el adaptador traduce preguntas de negocio ("¿cuántos pedidos se cancelaron en marzo?") a SQL ejecutable contra una tabla concreta, siempre que se le pase el esquema en el prompt.
- Generación de SQL en herramientas de BI: integrado en un panel de analítica, permite a usuarios no técnicos formular consultas sin escribir SQL, limitado a esquemas de una sola tabla.
- Automatización de informes ad hoc: en pipelines de datos, el modelo puede generar consultas de agregación y filtrado sobre tablas planas para alimentar dashboards.
- Prototipado rápido de interfaces de lenguaje natural a base de datos: al ser un adaptador pequeño (0,1 GB), se puede desplegar junto al modelo base en entornos de desarrollo con recursos limitados.
- Evaluación de técnicas QLoRA: sirve como referencia reproducible para comparar el efecto de la especialización sobre un modelo base de 1,5B en una tarea concreta.
- Filtrado y enriquecimiento de datos: generar consultas SQL de validación sobre tablas de staging para comprobar la calidad de los datos antes de cargas ETL.

## Benchmarks y rendimiento

El autor declara resultados sobre 500 preguntas reservadas (held-out), comparando el modelo base con el adaptador:

| Metrica | Modelo base | Adaptador LoRA |
|---|---|---|
| Exact match | 4 % | 76 % |
| Execution accuracy | 39,8 % | 84,0 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador añade una sobrecarga mínima sobre el modelo base de 1,5B. En cuantización de 4 bits, el modelo base completo cabría en GPUs consumer de 8 GB o menos; en fp16, en torno a 3-4 GB.
- GPU recomendadas: no documentadas por el autor. Por tamaño del modelo base, una RTX 3060/4060 o superior sería suficiente; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, previsiblemente, al tratarse de un modelo base de 1,5B más un adaptador LoRA.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), vLLM, llama.cpp, Ollama o TGI mediante fusión del adaptador con el modelo base; no se documentan configuraciones probadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, se puede comparar con el propio modelo base sin adaptar y con otros adaptadores text-to-SQL publicados, pero no se dispone de sus métricas para una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kesavan7777/qwen2.5-coder-1.5b-text2sql-lora | 1,5B (base) + adaptador | No disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible | apache-2.0 | Hugging Face |
| Otros adaptadores text-to-SQL | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Restricción de alcance: solo preguntas de una sola tabla; no se ha entrenado para joins ni esquemas multi-tabla.
- Formato de prompt rígido: requiere el mensaje de sistema y la estructura "Schema:\n...\n\nQuestion: ..."; desviarse de este formato puede degradar los resultados.
- Métricas declaradas por el autor y no verificadas de forma independiente; el conjunto de evaluación es de 500 preguntas.
- Riesgo de alucinación: como todo modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto, especialmente con esquemas ambiguos.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: no se declaran idiomas soportados; el dataset de entrenamiento (sql-create-context) está en inglés, por lo que el rendimiento en castellano es incierto.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct, que también es apache-2.0 según la información disponible.
- Para producción: es imprescindible validar las consultas generadas antes de ejecutarlas contra bases de datos reales (por ejemplo, con un parser SQL y permisos de solo lectura).

## Enlaces

- Hugging Face: https://huggingface.co/kesavan7777/qwen2.5-coder-1.5b-text2sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/b-mc2/sql-create-context
- Librería PEFT: https://huggingface.co/docs/peft
