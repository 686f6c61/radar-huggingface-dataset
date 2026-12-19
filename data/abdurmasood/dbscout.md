# abdurmasood/dbscout

## Resumen

dbscout es un ajuste fino de Qwen3-4B (4.411 millones de parametros, licencia Apache-2.0) desarrollado por Abdur Rafey Masood para la tarea de text-to-SQL sobre bases de datos que el modelo no ha visto durante el entrenamiento. El modelo escribe una consulta SQL, la ejecuta contra el esquema real, lee las filas devueltas o el mensaje de error, y a partir de esa observacion produce la consulta final. La propuesta es relevante porque introduce un bucle de ejecucion real dentro del razonamiento del modelo, en lugar de limitarse a generar SQL a ciegas desde el esquema en el prompt.

Se entrena con aprendizaje por refuerzo (GRPO) sobre 3.505 preguntas: 2.283 de 58 bases de datos de entrenamiento de BIRD y 1.222 de 135 bases de Spider. El resultado reportado es un 60,3 % de acierto en el split dev de BIRD (1.534 preguntas sobre 11 bases de datos no vistas), frente al 58,5 % del Qwen3-4B sin entrenar. La mejora es modesta y el propio autor la reconoce como limitada: una segunda ejecucion con la misma receta alcanzo 60,6 %, y el modelo base sin entrenar iguala el 60,6 % si se le permite responder cinco veces y se toma la mayoria.

El modelo esta disenado para usarse a traves del arnes `dbscout` (repositorio de GitHub del autor), no como generador de texto autonomo, porque su entrenamiento depende del bucle de ejecutar consultas antes de responder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible; los pesos publicados estan en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo de 17,6 GB en float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.411 millones de parametros, y se ajusta con todos los pesos (no se emplea LoRA ni adaptacion de bajo rango). El entrenamiento se realiza con aprendizaje por refuerzo en SkyRL: para cada pregunta de entrenamiento se generan cinco respuestas, y aquellas cuya puntuacion supera la media de las cinco se hacen mas probables, siguiendo la formulacion de GRPO. Se ejecutaron 70 pasos sobre 8 GPU H100.

El conjunto de entrenamiento consta de 3.505 preguntas: 2.283 procedentes de 58 bases de datos de entrenamiento de BIRD y 1.222 de 135 bases de datos de entrenamiento de Spider. Los textos de esquema provienen de `seeklhy/OmniSQL-datasets` y el prompt de sistema esta copiado del dataset `NovaSky-AI/SkyRL-SQL-653-data-newfmt`. La innovacion tecnica principal no esta en la arquitectura, sino en el protocolo de entrenamiento: el modelo aprende a emitir una consulta, observar su resultado o error y corregir, integrar la ejecucion real en el bucle de razonamiento.

## Capacidades

- Generacion de SQL (text-to-SQL) sobre esquemas de bases de datos no vistas durante el entrenamiento.
- Ejecucion de consultas intermedias y lectura de filas devueltas o mensajes de error para refinar la consulta final.
- Razonamiento iterativo de varios pasos dentro del bucle de `dbscout`.
- Generacion de texto conversacional heredada de Qwen3-4B.
- Etiquetas think heredadas de la familia Qwen3 (el modelo base las emplea; la model card no detalla su comportamiento tras el ajuste).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling generico: no documentado para este ajuste; la interaccion con la base de datos se gestiona desde el arnes `dbscout`.
- Vision y audio: no disponibles.

## Casos de uso

- Analitica de negocio sobre bases de datos nuevas: el modelo recibe el esquema de una base de datos no vista, prueba consultas, lee las filas y entrega la consulta final. Es adecuado porque el entrenamiento refuerza precisamente el ciclo de ejecutar y corregir.
- Evaluacion de pipelines text-to-SQL en investigacion: el arnes `dbscout eval` permite reproducir el benchmark de BIRD dev (1.534 preguntas) y comparar recetas de RL con una linea de comandos.
- Generacion asistida de consultas en herramientas internas de BI: integrado en un asistente que conecta a una base de datos de solo lectura, el modelo puede validar sus propias consultas antes de devolverlas al usuario.
- Depuracion de consultas SQL: el modelo lee el mensaje de error de una consulta fallida y propone una version corregida, aprovechando el bucle de ejecucion.
- Educacion y formacion en SQL: un tutor que muestra el proceso de escribir, ejecutar y corregir una consulta, con la consulta final como respuesta verificable.
- Prototipado de agentes de datos: como componente de un agente mayor que delega la generacion de SQL sobre esquemas desconocidos y verifica resultados contra la base de datos.
- Investigacion sobre RL para agentes con herramientas: el modelo y su receta (GRPO con cinco muestras por pregunta, 70 pasos en 8 H100) sirven como referencia reproducible para experimentos de refuerzo con ejecucion real.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al split dev de BIRD (1.534 preguntas sobre 11 bases de datos no presentes en BIRD train; se considera acierto si la SQL final devuelve las mismas filas que la SQL correcta).

| Modelo | BIRD dev (exact match por filas) | Notas |
|---|---|---|
| Qwen3-4B sin entrenar | 58,5 % | Una respuesta por pregunta |
| dbscout | 60,3 % | Una respuesta por pregunta |
| dbscout (segunda ejecucion, misma receta) | 60,6 % | Modelo no conservado |
| Qwen3-4B sin entrenar, mayoria de 5 respuestas | 60,6 % | 5 veces el coste de computo |

No se han publicado resultados en BIRD test ni en Spider test. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados estan en float32 (17,6 GB), por lo que la carga completa requiere aproximadamente 18 GB de VRAM mas el espacio de activaciones y KV cache. Con cuantizacion a 8 bits o 4 bits (no publicada por el autor, pero aplicable a un modelo de 4.411 millones de parametros) el peso baja a unos 4,5-9 GB.
- GPU recomendadas: el entrenamiento se ejecuto en 8 GPU H100. Para inferencia, una A100 40 GB, H100 o L40S cubren los pesos en float32 con margen; una RTX 4090 de 24 GB puede cargar los pesos en float32 pero con poco margen para contexto largo.
- GPU de consumo: en float32 cabe en RTX 4090 (24 GB) y en tarjetas de 24 GB o mas. En cuantizaciones de 4-8 bits cabria en GPUs de 8-12 GB, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: el uso previsto es a traves del arnes `dbscout` (`uv run dbscout eval --model abdurrafeymasood/dbscout`). Al ser un modelo de transformers con safetensors, es compatible con vLLM y TGI en principio, pero el bucle de ejecucion de consultas debe gestionarse desde el arnes, no desde el servidor de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BIRD dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbscout | 4.411 M | no disponible | 60,3 % (una respuesta) | Apache-2.0 | Hugging Face, requiere arnes `dbscout` |
| Qwen3-4B (base) | 4.411 M | no disponible | 58,5 % (una respuesta); 60,6 % con mayoria de 5 | Apache-2.0 | Hugging Face |
| Modelos text-to-SQL especializados de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa y documentada es con su propio modelo base: dbscout mejora 1,8 puntos sobre Qwen3-4B con una sola respuesta, pero el modelo base iguala el 60,6 % con cinco respuestas y mayoria, a cinco veces el coste. No se dispone de datos de otros modelos text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora sobre el modelo base es pequena (1,8 puntos) y el autor la califica explicitamente como limitada; el muestreo repetido del modelo base iguala el resultado.
- Solo se ha evaluado en BIRD dev; no hay resultados en BIRD test ni en Spider test, por lo que la generalizacion fuera de ese split no esta verificada.
- El modelo esta entrenado para el bucle de `dbscout` (ejecutar consultas antes de responder); usarlo como generador de texto o SQL autonomo fuera de ese arnes no esta respaldado por la evaluacion.
- Los pesos se publican en float32 (17,6 GB), lo que encarece el despliegue; no hay versiones cuantizadas oficiales.
- Riesgo de alucinacion en SQL: el modelo puede generar consultas sintacticamente validas pero semanticamente incorrectas, especialmente en esquemas grandes o ambiguos.
- Sesgos: no se documentan sesgos especificos, pero el modelo hereda los de Qwen3-4B y los de los datasets BIRD y Spider.
- Idiomas: no se especifican; el entrenamiento se centra en preguntas y esquemas en ingles.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- La model card menciona la etiqueta de modelo `abdurmasood/dbscout` en el Hub, mientras que los comandos de ejemplo usan `abdurrafeymasood/dbscout`; conviene verificar el identificador correcto antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdurmasood/dbscout
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio dbscout: https://github.com/abdurmasood/dbscout
- Informe de entrenamiento: https://github.com/abdurmasood/dbscout/blob/main/docs/report.md
- Grafico de resultados: https://raw.githubusercontent.com/abdurmasood/dbscout/main/docs/img/bird_dev_before_after.svg
- SkyRL: https://github.com/NovaSky-AI/SkyRL
- Dataset SkyRL-SQL-653-data-newfmt: https://huggingface.co/datasets/NovaSky-AI/SkyRL-SQL-653-data-newfmt
- Dataset OmniSQL: https://huggingface.co/datasets/seeklhy/OmniSQL-datasets
- Paper BIRD: https://arxiv.org/abs/2305.03111
- Paper Spider: https://arxiv.org/abs/1809.08887
