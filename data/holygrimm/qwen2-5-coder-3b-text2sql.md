# holygrimm/qwen2.5-coder-3b-text2sql

## Resumen

Qwen2.5-Coder-3B-Text2SQL es un ajuste fino supervisado del modelo Qwen2.5-Coder-3B-Instruct de Alibaba, publicado por el usuario holygrimm en Hugging Face. Su proposito es convertir preguntas en lenguaje natural, junto con un esquema de base de datos expresado como sentencias `CREATE TABLE`, en consultas SQLite ejecutables. El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5 y sus 3.085.938.688 parametros (aproximadamente 3,09 mil millones).

El ajuste se realizo mediante QLoRA con rango 16 sobre todas las proyecciones lineales, usando la libreria Unsloth y el dataset publico `b-mc2/sql-create-context`, con 30.000 ejemplos de entrenamiento durante una sola epoca. Los adaptadores LoRA se fusionaron en pesos de 16 bits, por lo que el repositorio contiene el modelo completo listo para inferencia con `transformers`, no solo un adaptador.

La relevancia del modelo radica en su tamano reducido, que permite desplegarlo en GPUs de consumo, y en su especializacion: segun la model card, mejora la precision de ejecucion del modelo base del 83,8 % al 94,6 % en un conjunto de 500 consultas no vistas, reduciendo ademas la tasa de errores de sintaxis del 5,6 % al 2,4 %. Es una opcion practica para integrar generacion de SQL en herramientas de analitica o asistentes sobre bases de datos SQLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 3.085.938.688 (~3,09 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors en 16 bits, admite cuantizacion posterior con herramientas estandar (GPTQ, AWQ, GGUF) |
| Idiomas soportados | ingles (segun etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados en 16 bits) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only con atencion causal estandar de la familia Qwen2.5. El ajuste se realizo con QLoRA (cuantizacion del modelo base a 4 bits durante el entrenamiento) con rango `r=16`, `lora_alpha=16` y adaptadores aplicados a todas las proyecciones lineales. Se utilizo enmascaramiento de perdida solo sobre la respuesta (response-only loss masking) mediante Unsloth, de modo que el modelo aprende a generar la consulta SQL sin que el calculo de la perdida incluya el prompt de esquema y pregunta.

El dataset de entrenamiento fue `b-mc2/sql-create-context`, con 30.000 ejemplos, durante una epoca, con tamano de lote efectivo 16, programacion de tasa de aprendizaje coseno con valor inicial `2e-4` y optimizador `adamw_8bit`. La perdida final de entrenamiento fue de 0,0361. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El prompt de sistema recomendado instruye al modelo a emitir unicamente la consulta SQL en bruto, sin formato Markdown ni explicaciones.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en lenguaje natural y un esquema `CREATE TABLE`.
- Comprension de esquemas relacionales expresados como DDL de SQLite (tablas, columnas y tipos).
- Salida de SQL en bruto sin Markdown, segun el prompt de sistema recomendado en la model card.
- Razonamiento sobre operaciones SQL habituales: filtros, agregaciones, agrupaciones y joins implicitos en el esquema.
- Capacidad de codigo general heredada del modelo base Qwen2.5-Coder-3B-Instruct (no es el foco del ajuste).
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system y user.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada: el modelo esta etiquetado unicamente en ingles, aunque el modelo base podria conservar cierta competencia en otros idiomas no evaluada aqui.

## Casos de uso

- Asistente de consultas para bases de datos SQLite: el modelo recibe el esquema de la base y la pregunta del usuario y devuelve una consulta ejecutable, adecuado para herramientas de exploracion de datos locales o embebidas.
- Generacion de SQL en pipelines de analitica: integrado como paso previo a la ejecucion en un motor SQLite, permite automatizar informes ad hoc a partir de preguntas en lenguaje natural con un modelo de solo 3B que cabe en GPUs de consumo.
- Prototipado rapido de interfaces text-to-SQL: por su tamano y licencia Apache 2.0, sirve para validar productos de consulta en lenguaje natural antes de escalar a modelos mayores.
- Educacion y formacion en SQL: el modelo puede traducir preguntas a consultas y servir como referencia en entornos de aprendizaje, con la advertencia de validar siempre la salida.
- Automatizacion de tareas sobre datos estructurados en aplicaciones de escritorio o moviles: al ser un modelo pequeno y con pesos safetensors de 16 bits, puede desplegarse en entornos con recursos limitados mediante cuantizacion.
- Generacion de consultas en herramientas de BI ligeras: util para equipos que trabajan con SQLite y necesitan una capa de traduccion de lenguaje natural sin depender de APIs externas.
- Evaluacion de tecnicas de ajuste fino: el repositorio documenta el proceso QLoRA con Unsloth y las metricas, por lo que sirve como referencia reproducible para experimentos de especializacion de modelos de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 consultas no vistas de `b-mc2/sql-create-context` (semilla 42, indices 30000:30500), evaluadas ejecutando las consultas contra una base SQLite en memoria y comparando filas devueltas con la verdad de referencia:

| Modelo | Precision de ejecucion | Tasa de errores de sintaxis |
|---|---|---|
| Qwen2.5-Coder-3B-Instruct (base) | 83,8 % | 5,6 % |
| Qwen2.5-Coder-3B-Text2SQL (ajustado) | 94,6 % | 2,4 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: en torno a 6-7 GB solo para pesos, mas memoria para el contexto y el estado de activaciones; con cuantizacion a 8 bits baja a unos 3-4 GB y a 4 bits a unos 2 GB.
- GPU recomendadas: A100 o H100 para despliegues de produccion con alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en 16 bits con comodidad.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en 16 bits, y en tarjetas de 4-6 GB con cuantizacion a 4 u 8 bits.
- Opciones de despliegue: `transformers` (como muestra la model card), vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF, y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de 3B, la generacion de una consulta corta (menos de 128 tokens nuevos, segun el ejemplo de la model card) es rapida en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Text2SQL (este) | ~3,09 B | no disponible | Text-to-SQL especializado (SQLite) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct (base) | ~3,09 B | no disponible | Codigo general | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. variantes de 7B-14B) | 7-14 B | no disponible | Text-to-SQL generico | variable | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks de alternativas comparables; la unica comparacion cuantitativa documentada es frente al modelo base, con una mejora de 10,8 puntos porcentuales en precision de ejecucion.

## Limitaciones y advertencias

- El modelo esta especializado en SQLite; las consultas generadas pueden no ser validas en otros dialectos SQL (PostgreSQL, MySQL, etc.) sin adaptacion.
- El ajuste se realizo solo en ingles; el rendimiento en preguntas en castellano u otros idiomas no esta evaluado y puede degradarse.
- Riesgo de alucinacion: puede generar columnas o tablas inexistentes en el esquema, o consultas sintacticamente validas pero semanticamente incorrectas; se recomienda validar la ejecucion y el resultado.
- La evaluacion se limita a 500 consultas del mismo dataset de entrenamiento (`b-mc2/sql-create-context`), por lo que la generalizacion a esquemas reales mas complejos no esta demostrada.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y verificar las condiciones del modelo base Qwen2.5-Coder-3B-Instruct, tambien Apache 2.0.
- El prompt de sistema es critico para obtener SQL en bruto; sin el, el modelo podria devolver Markdown o explicaciones, lo que rompe pipelines automatizados.
- No se documentan sesgos especificos ni evaluaciones de seguridad; al ser un derivado de un modelo de codigo, puede reproducir sesgos presentes en los datos de entrenamiento del modelo base.
- El repositorio tiene un numero muy bajo de descargas (66) y ningun "like", por lo que carece de validacion comunitaria amplia; conviene tratarlo como un experimento reproducible mas que como un modelo de produccion consolidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/holygrimm/qwen2.5-coder-3b-text2sql
- Adaptadores LoRA: https://huggingface.co/holygrimm/qwen2.5-coder-3b-text2sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Unsloth (libreria de entrenamiento): https://github.com/unslothai/unsloth
