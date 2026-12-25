# gimhara/Qwen3.5-4B-SQL-Decision-LoRA

## Resumen

Qwen3.5-4B-SQL-Decision-LoRA es un adaptador LoRA publicado por el usuario gimhara sobre el modelo base Qwen/Qwen3.5-4B. Su funcion es actuar como una capa de decision previa a la generacion de SQL: ante una pregunta sobre una base de datos SQLite, el modelo clasifica la consulta en una de tres categorias (`ANSWER`, `CLARIFY` o `REFUSE`) y, solo en el primer caso, genera la consulta SQL correspondiente. El adaptador se distribuye como pesos PEFT en safetensors (0,1 GB) y se carga sobre el modelo base con la libreria `peft`.

El problema que aborda es el de las preguntas ambiguas o imposibles de responder en sistemas text-to-SQL: en lugar de producir siempre una consulta, el adaptador decide si la pregunta es clara, si necesita aclaracion o si la base de datos no puede responderla. En el conjunto de evaluacion del autor (200 preguntas sobre dos bases de datos no vistas durante el entrenamiento), el adaptador mejora la precision de decision de 141/200 a 175/200 y los valores SQL correctos de 30/100 a 48/100 respecto al modelo base.

Es relevante ahora por su enfoque de bajo coste: un adaptador LoRA entrenado en una unica GPU NVIDIA L4 durante menos de dos horas, con licencia Apache 2.0, que anade una capa de fiabilidad a un modelo de 4.000 millones de parametros sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32; modelo base de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El adaptador LoRA utiliza rango r=16, alpha=32 y dropout 0.05 sobre todas las capas lineales. El entrenamiento se realizo mediante supervised fine-tuning con TRL: 1 epoca, tamano de lote efectivo 8, tasa de aprendizaje 1e-4 con planificador coseno, precision bf16 y semilla 42, en una unica GPU NVIDIA L4 durante 1 hora y 54 minutos.

Los datos de entrenamiento son 900 ejemplos sinteticos generados a partir de siete bases de datos: 450 etiquetados como `ANSWER`, 225 como `CLARIFY` y 225 como `REFUSE`. El autor indica que los datos fueron escritos y revisados por agentes de IA, sin revision humana registro a registro, y que el dataset no esta publicado todavia. El formato de salida entrenado es un bloque estructurado con las lineas `DECISION`, `RESPONSE` y `SQL`, y el prompt espera fecha de referencia, esquema (`CREATE TABLE`), documentacion y glosario de negocio. Un adaptador anterior entrenado con 700 ejemplos obtuvo 169/200 en decisiones y 51/100 en valores correctos, diferencias no significativas respecto al adaptador final.

## Capacidades

- Clasificacion de preguntas sobre bases de datos en tres decisiones: `ANSWER`, `CLARIFY` y `REFUSE`.
- Generacion de consultas SQLite cuando la pregunta es clara.
- Generacion de preguntas de aclaracion cuando la pregunta admite mas de una interpretacion razonable.
- Generacion de explicaciones de rechazo cuando la base de datos no puede responder la pregunta.
- Uso de esquema de base de datos, documentacion y glosario de negocio como contexto en el prompt.
- Integracion con plantillas de chat de Qwen (`apply_chat_template`) con `enable_thinking=False`.
- Generacion determinista en modo greedy (`do_sample=False`) con limite de 512 tokens nuevos.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Atencion al cliente automatizada sobre bases de datos internas: el adaptador decide si la pregunta del usuario es respondible con el esquema disponible y, si es ambigua, solicita aclaracion antes de ejecutar SQL, reduciendo consultas incorrectas en produccion.
- Asistentes de analitica de negocio: con un glosario de negocio y el esquema como contexto, el modelo traduce preguntas de usuarios no tecnicos a SQLite y rechaza explicitamente las preguntas fuera del dominio de la base de datos.
- Validacion previa en pipelines de text-to-SQL: el adaptador puede colocarse como primera etapa para filtrar preguntas ambiguas o imposibles antes de invocar un modelo generador de SQL mas grande, ahorrando coste de inferencia.
- Prototipado de interfaces de consulta en lenguaje natural sobre bases SQLite pequenas: el formato de salida estructurado (`DECISION`/`RESPONSE`/`SQL`) facilita el parseo y la integracion en una UI que muestre aclaraciones o rechazos al usuario.
- Educacion y demostraciones de text-to-SQL con control de calidad: el modelo muestra explicitamente cuando una pregunta es ambigua, lo que ayuda a ilustrar los limites de los sistemas text-to-SQL.
- Evaluacion de la calidad de esquemas y glosarios: si el modelo rechaza o pide aclaracion con frecuencia sobre preguntas que deberian ser respondibles, puede indicar que falta documentacion o definiciones en el glosario.
- Ejecucion controlada en entornos de solo lectura: el autor recomienda ejecutar el SQL generado sobre conexiones de solo lectura, lo que encaja en entornos de analisis y sandbox.

## Benchmarks y rendimiento

El autor publica resultados sobre un conjunto de test de 200 preguntas about dos bases de datos no usadas en entrenamiento ni desarrollo (sanidad y telecomunicaciones), con el mismo prompt y decodificacion greedy para ambos modelos:

| Metrica | Qwen3.5-4B | Con el adaptador |
|---|---|---|
| Decisiones correctas | 141 / 200 | 175 / 200 |
| Preguntas ambiguas detectadas | 39 / 50 | 39 / 50 |
| Preguntas imposibles detectadas | 36 / 50 | 45 / 50 |
| Preguntas claras bloqueadas por error (menor es mejor) | 34 / 100 | 9 / 100 |
| SQL ejecutado sin error | 55 / 100 | 68 / 100 |
| SQL con valores correctos | 30 / 100 | 48 / 100 |

Las mejoras en decisiones correctas y en valores correctos son estadisticamente significativas (p < 0,001, test de signos por pares). La comparacion de valores ignora los nombres de columna. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 4.000 millones de parametros y el adaptador pesa 0,1 GB. El ejemplo de la model card carga el modelo base en bf16 con `device_map={"": 0}`, lo que requiere una GPU con capacidad suficiente para un modelo de 4B en bf16 (del orden de 8-10 GB de VRAM, estimacion no confirmada en la model card).
- GPU de entrenamiento utilizada: una NVIDIA L4, 1 hora y 54 minutos.
- GPU recomendadas para inferencia: no disponible; por el tamano del modelo base, cabe en GPU de consumo de gama alta (estimacion no confirmada en la model card).
- Cabe en GPU de consumo: no confirmado explicitamente por el autor.
- Opciones de despliegue: `transformers` (version probada 5.27.1) y `peft` (version probada 0.22.0). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion documentada es frente al modelo base Qwen/Qwen3.5-4B sin el adaptador (ver tabla de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-4B-SQL-Decision-LoRA | No disponible (base 4B) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- El autor advierte que aproximadamente la mitad de las preguntas respondibles obtienen una consulta incorrecta o ninguna consulta: de 68 consultas ejecutadas sin error, 20 devolvieron valores incorrectos.
- No detecta mas preguntas ambiguas que el modelo base (39/50 en ambos) y respondio sin pedir aclaracion a 10 de las 50 preguntas ambiguas del test.
- Los datos de entrenamiento son sinteticos, escritos y revisados por agentes de IA, sin revision humana de los registros individuales.
- El test cubre solo dos bases de datos pequenas; los resultados en bases reales o mas grandes pueden diferir.
- Entrenado solo con preguntas en ingles y SQLite; no hay soporte documentado para otros idiomas o dialectos SQL.
- Recomendacion explicita de ejecutar el SQL generado en una conexion de solo lectura.
- Las respuestas pueden variar ligeramente entre sesiones incluso con decodificacion greedy: al regenerar cinco respuestas guardadas, una produjo SQL distinto.
- Requiere usar el formato de prompt exacto con el que se entreno el adaptador (fecha de referencia, esquema, documentacion, glosario y pregunta), y pasar tanto `<|im_end|>` como `<|endoftext|>` como `eos_token_id`.
- Licencia Apache 2.0: no se identifican restricciones adicionales para uso comercial en la informacion proporcionada, aunque el modelo base tiene su propia licencia que debe respetarse.
- El adaptador tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/gimhara/Qwen3.5-4B-SQL-Decision-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
