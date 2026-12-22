# abdurmasood/dbscout

## Resumen

dbscout es un modelo de generacion de texto especializado en text-to-SQL, derivado de Qwen/Qwen3-4B mediante ajuste fino por refuerzo. Lo desarrolla Abdur Rafey Masood y su proposito es responder preguntas sobre bases de datos que el modelo no ha visto durante el entrenamiento: escribe una consulta SQL, la ejecuta, lee las filas devueltas o el mensaje de error, y a partir de esa observacion emite la consulta final.

El modelo tiene 4.411.424.256 parametros y se distribuye en un unico archivo de pesos en float32 de 17,6 GB (17,7 GB de tamano de repositorio). Se entrena con un bucle de ejecucion de consultas integrado en la herramienta dbscout, por lo que debe usarse a traves de ese entorno y no como un generador de SQL aislado. Su relevancia reside en que aplica aprendizaje por refuerzo con evaluacion basada en ejecucion (GRPO) sobre un modelo de 4B, una tecnica cada vez mas comun para tareas verificables como SQL.

La mejora publicada es modesta: sobre BIRD dev, un Qwen3-4B sin entrenar acierta el 58,5 % de las preguntas y dbscout el 60,3 %, una ganancia de 1,8 puntos que el modelo base iguala con muestreo de 5 respuestas y voto mayoritario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo float32 de 17,6 GB) |

## Arquitectura y entrenamiento

dbscout parte de Qwen/Qwen3-4B, un transformer denso de 4.411.424.256 parametros. No se documentan cambios en la arquitectura base ni en la longitud de contexto; la model card solo indica que se entrenaron todos los pesos, sin adaptacion de bajo rango (LoRA).

El entrenamiento se realizo con aprendizaje por refuerzo en SkyRL. Para cada pregunta de entrenamiento el modelo genero 5 respuestas y se incremento la probabilidad de aquellas que obtuvieron una puntuacion superior a la media de las 5, un esquema de tipo GRPO. El conjunto de entrenamiento contiene 3.505 preguntas: 2.283 procedentes de 58 bases de datos de BIRD train y 1.222 de 135 bases de datos de Spider train. El proceso duro 70 pasos sobre 8 GPU H100. El prompt de sistema se copia del dataset NovaSky-AI/SkyRL-SQL-653-data-newfmt y el texto de esquemas proviene de seeklhy/OmniSQL-datasets. La evaluacion se realiza comparando las filas devueltas por la SQL final con las de la SQL correcta, no mediante coincidencia textual.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural sobre esquemas de bases de datos.
- Ejecucion de consultas intermedias y lectura de resultados o errores para refinar la consulta final (bucle de agente soportado por la herramienta dbscout).
- Razonamiento multi-paso dentro de ese bucle de ejecucion, con correccion a partir del error devuelto por el motor SQL.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B.
- Capacidad multilingue: no disponible; la model card no documenta idiomas.
- Tool calling y function calling genericos: no disponibles como caracteristica declarada; la interaccion con la base de datos depende del bucle de dbscout.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de bases de datos desconocidas: el modelo recibe un esquema que no ha visto durante el entrenamiento y produce una consulta SQL ejecutable, corrigiendose tras ejecutar consultas de prueba. Es el caso para el que fue entrenado.
- Asistentes de BI para analistas: integrado en dbscout, permite responder preguntas en lenguaje natural sobre una base de datos relacional devolviendo la SQL final y las filas resultantes, con la ventaja de que el bucle de ejecucion reduce errores sintacticos.
- Generacion de SQL en pipelines de datos: se puede usar como paso previo a la ejecucion en un entorno controlado, aprovechando que el modelo lee el error del motor y reescribe la consulta.
- Prototipado de consultas sobre esquemas nuevos: al estar entrenado para generalizar a bases de datos no vistas, sirve para explorar esquemas recien creados sin ejemplos especificos.
- Evaluacion de tecnicas de RL para tareas verificables: el modelo y su receta (GRPO con recompensa por ejecucion, 5 muestras por pregunta) son un caso de estudio reproducible para investigadores que trabajan en text-to-SQL.
- Educacion y soporte interno: como ayuda para redactar SQL en equipos con conocimiento limitado de un esquema concreto, siempre con revision humana de la consulta generada.
- Comparacion de estrategias de inferencia: permite medir el coste de un bucle con ejecucion frente al muestreo multiple con voto mayoritario en el modelo base.

## Benchmarks y rendimiento

| Modelo | BIRD dev (exactitud por ejecucion) | Notas |
|---|---|---|
| Qwen3-4B sin entrenar | 58,5 % | 1 respuesta |
| Qwen3-4B sin entrenar, 5 respuestas y voto mayoritario | 60,6 % | 5 veces el computo |
| dbscout | 60,3 % | primera ejecucion de entrenamiento |
| dbscout (segunda ejecucion, mismo receta) | 60,6 % | modelo no conservado |

BIRD dev contiene 1.534 preguntas sobre 11 bases de datos que no estan en BIRD train. Una respuesta se considera correcta si su SQL final devuelve las mismas filas que la SQL correcta. No se han publicado resultados en BIRD test ni en Spider test.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados en float32 ocupan 17,6 GB, por lo que se necesita aproximadamente esa cantidad mas el margen de activaciones y cache KV; no se documenta la longitud de contexto, por lo que no se puede estimar la cache KV.
- GPU recomendadas: el entrenamiento se realizo en 8 GPU H100. Para inferencia en float32 se requiere al menos una GPU con 24 GB o mas (A100 40/80 GB, H100, L40S); no se publican requisitos minimos.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (24 GB) en float32 sin cuantizar; no se han publicado pesos GGUF ni cuantizados.
- Opciones de despliegue: la model card indica el uso mediante la herramienta dbscout (comandos `uv run dbscout eval --model abdurmasood/dbscout`). El modelo es compatible con text-generation-inference y transformers segun los metadatos del Hub; no se documenta soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BIRD dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbscout | 4.411.424.256 | no disponible | 60,3 % | Apache-2.0 | Hugging Face, pesos float32 |
| Qwen/Qwen3-4B (base) | 4.411.424.256 | no disponible en esta ficha | 58,5 % (1 respuesta); 60,6 % (5 respuestas) | Apache-2.0 | Hugging Face |
| Otros modelos text-to-SQL de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base Qwen3-4B. No se dispone de datos de otros sistemas text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- La ganancia es pequena: 1,8 puntos sobre BIRD dev, y el modelo base sin entrenar iguala el 60,6 % con 5 respuestas y voto mayoritario a 5 veces el computo.
- Solo se ha evaluado en BIRD dev (1.534 preguntas, 11 bases de datos); no hay resultados en BIRD test ni en Spider test, por lo que la generalizacion fuera de ese conjunto no esta verificada.
- El modelo esta entrenado para el bucle de ejecucion de consultas de dbscout; usarlo como generador de SQL aislado no reproduce el comportamiento evaluado.
- Los pesos se publican en float32 (17,6 GB), lo que dificulta el despliegue en GPU de consumo sin cuantizar; no se ofrecen versiones cuantizadas.
- No se documentan sesgos, idiomas soportados ni longitud de contexto, lo que impide evaluar su comportamiento en entornos multilingues o con esquemas muy extensos.
- Riesgo de alucinacion en nombres de tablas y columnas no presentes en el esquema; el bucle de ejecucion mitiga parte del problema, pero no lo elimina.
- Licencia Apache-2.0, heredada de Qwen3-4B, permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios).
- No se han publicado datos de latencia, throughput ni requisitos minimos de hardware para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdurmasood/dbscout
- Repositorio dbscout: https://github.com/abdurmasood/dbscout
- Informe de entrenamiento: https://github.com/abdurmasood/dbscout/blob/main/docs/report.md
- Imagen de resultados BIRD dev: https://raw.githubusercontent.com/abdurmasood/dbscout/main/docs/img/bird_dev_before_after.svg
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- SkyRL: https://github.com/NovaSky-AI/SkyRL
- Dataset de prompt de sistema: https://huggingface.co/datasets/NovaSky-AI/SkyRL-SQL-653-data-newfmt
- Dataset de esquemas: https://huggingface.co/datasets/seeklhy/OmniSQL-datasets
- Paper BIRD: https://arxiv.org/abs/2305.03111
- Paper Spider: https://arxiv.org/abs/1809.08887
- Perfil del autor: https://github.com/abdurmasood
