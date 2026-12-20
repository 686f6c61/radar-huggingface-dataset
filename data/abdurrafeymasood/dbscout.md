# abdurrafeymasood/dbscout

## Resumen

dbscout es un ajuste fino de Qwen3-4B (4.411.424.256 parametros) orientado a text-to-SQL sobre bases de datos que el modelo no ha visto durante el entrenamiento. Lo desarrolla Abdur Rafey Masood y su propuesta no es solo generar SQL a partir de una pregunta en lenguaje natural, sino operar en un bucle agente: escribe la consulta, la ejecuta contra la base de datos, lee las filas devueltas o el mensaje de error, y a partir de esa observacion produce una consulta final. Es, por tanto, un modelo entrenado para un bucle concreto de herramienta y no para generacion de SQL en un unico paso.

El entrenamiento se hizo con aprendizaje por refuerzo (GRPO) en SkyRL, sobre 3.505 preguntas de los conjuntos de entrenamiento de BIRD (2.283 preguntas, 58 bases de datos) y Spider (1.222 preguntas, 135 bases de datos), ajustando todos los pesos durante 70 pasos en 8 H100. El resultado publicado es un incremento de 1,8 puntos en BIRD dev, de 58,5 % a 60,3 %, medido como coincidencia exacta de filas devueltas. Es relevante ahora porque documenta de forma transparente una receta reproducible de RL para agentes SQL, incluido el detalle de que la ganancia es pequena y que el modelo base sin entrenar alcanza 60,6 % con cinco muestras y voto mayoritario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 4.411.424.256 (4,41 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se publican pesos cuantizados; los pesos del repo son float32. Al derivar de Qwen3-4B, son aplicables esquemas estandar (GGUF, AWQ, GPTQ), pero no estan verificados por el autor |
| Idiomas soportados | No disponibles en la informacion proporcionada (el ajuste es en ingles, por los conjuntos BIRD y Spider) |
| Licencia | Apache-2.0 (hereda la de Qwen3-4B) |
| Formato de pesos | safetensors, un unico archivo de 17,6 GB en float32 |
| Modelo base | Qwen/Qwen3-4B |
| Tarea / pipeline | text-generation, especializado en text-to-SQL |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Tamano del repositorio | 17,7 GB |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-4B, un transformer decoder-only de 4,41 mil millones de parametros; la model card no aporta detalles adicionales sobre numero de capas, dimensiones o mecanismo de atencion. El ajuste no introduce cambios estructurales: se entrenan todos los pesos, sin LoRA ni adaptadores de bajo rango.

El entrenamiento es de aprendizaje por refuerzo con GRPO ejecutado en SkyRL. Para cada pregunta de entrenamiento el modelo genera cinco respuestas; aquellas cuya recompensa supera la media de las cinco se hacen mas probables. El conjunto de entrenamiento tiene 3.505 preguntas: 2.283 procedentes de 58 bases de datos de BIRD train y 1.222 de 135 bases de datos de Spider train. El texto de los esquemas proviene de seeklhy/OmniSQL-datasets y el prompt de sistema esta copiado del dataset NovaSky-AI/SkyRL-SQL-653-data-newfmt. El entrenamiento completo son 70 pasos sobre 8 GPU H100. La innovacion tecnica destacable no es arquitectonica sino de procedimiento: el modelo aprende a usar la ejecucion de la consulta como senal de retroalimentacion dentro del episodio, en lugar de aprender solo de la coincidencia final de la respuesta.

## Capacidades

- Generacion de SQL a partir de preguntas en lenguaje natural sobre esquemas que el modelo no ha visto en entrenamiento.
- Ejecucion de la consulta propuesta y lectura del resultado: filas devueltas o mensaje de error, usados para corregir la consulta en un paso posterior.
- Razonamiento multi-paso dentro del bucle agente (escribir, ejecutar, leer, reescribir, responder).
- Aprendizaje por refuerzo con GRPO, que premia las trayectorias con recompensa superior a la media del grupo.
- Capacidades heredadas de Qwen3-4B (generacion de texto, codigo, etiquetas think) no evaluadas ni documentadas por el autor para este ajuste.
- Soporte de tool calling generico: no documentado de forma explicita; el uso de herramientas esta integrado en el bucle propio de dbscout, no como API estandar de function calling.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Analitica conversacional sobre bases de datos internas: el modelo recibe un esquema y una pregunta, ejecuta una consulta de prueba, inspecciona las filas y entrega una consulta final. Es adecuado porque el bucle de ejecucion reduce errores de sintaxis y de nombres de columna en esquemas desconocidos.
- Integracion en pipelines de datos con validacion previa: antes de ejecutar una consulta en produccion, se lanza el bucle de dbscout contra una replica de solo lectura para que el modelo detecte y corrija errores de esquema.
- Generacion de consultas para informes recurrentes: a partir de una pregunta de negocio fija, el modelo produce SQL sobre tablas que cambian de nombre o estructura entre entornos, y la ejecucion intermedia actua como comprobacion.
- Evaluacion y benchmarking de text-to-SQL: el repositorio dbscout incluye un comando de evaluacion sobre las 1.534 preguntas de BIRD dev, util como linea base reproducible frente a otros modelos.
- Asistencia a analistas en exploracion de datos: el modelo puede formular una primera consulta, ver un error de tipo o de columna inexistente y reescribirla sin intervencion humana.
- Generacion de SQL para migraciones entre motores: al ejecutar la consulta contra el motor de destino, el modelo detecta incompatibilidades de sintaxis y las corrige en la iteracion siguiente.
- Prototipado de agentes de datos: sirve como referencia de receta RL (GRPO en SkyRL) para equipos que quieran entrenar su propio agente SQL sobre su dominio.

## Benchmarks y rendimiento

Unica metrica publicada: exactitud por coincidencia de filas devueltas en BIRD dev (1.534 preguntas sobre 11 bases de datos no presentes en BIRD train).

| Modelo | Metrica | Resultado |
|---|---|---|
| Qwen3-4B sin entrenar | BIRD dev, coincidencia de filas | 58,5 % |
| dbscout | BIRD dev, coincidencia de filas | 60,3 % |
| dbscout (segunda ejecucion, misma receta) | BIRD dev, coincidencia de filas | 60,6 % |
| Qwen3-4B sin entrenar, 5 muestras con voto mayoritario | BIRD dev, coincidencia de filas | 60,6 % |

No se han publicado resultados en BIRD test ni en Spider test. No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este ajuste.

## Requisitos de hardware

- Pesos en float32: 17,6 GB en un unico archivo safetensors; la VRAM necesaria para inferencia en esa precision es de al menos 18-20 GB, mas el espacio de la cache KV.
- Entrenamiento de referencia: 70 pasos en 8 GPU H100, segun la model card.
- GPU recomendadas: H100 (entrenamiento y evaluacion de referencia); para inferencia en float32, A100 40 GB o superiores.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en float32 con margen para cache KV; en cuantizaciones de 8 o 4 bits derivadas del modelo base seria viable, pero el autor no publica pesos cuantizados ni resultados verificados en ese formato.
- Despliegue: transformers, text-generation-inference y endpoints compatibles (segun los tags del Hub). El autor indica que el modelo debe usarse a traves del bucle de dbscout, no como generador de SQL aislado.
- Latencia y throughput: no disponibles. El coste practico es mayor que una generacion simple porque cada pregunta implica ejecutar consultas intermedias contra la base de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BIRD dev (coincidencia de filas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbscout (Qwen3-4B + RL GRPO) | 4,41 B | no disponible | 60,3 % | Apache-2.0 | Hugging Face (abdurrafeymasood/dbscout) |
| Qwen3-4B sin entrenar | 4,41 B | no disponible | 58,5 % (60,6 % con 5 muestras y voto mayoritario) | Apache-2.0 | Hugging Face (Qwen/Qwen3-4B) |
| Otros ajustes text-to-SQL sobre modelos de 4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye resultados de otros sistemas text-to-SQL en la misma metrica. La diferencia frente al base es de 1,8 puntos, y el propio autor senala que el base sin entrenar iguala el resultado con cinco muestras y voto mayoritario, a cinco veces el coste de computo.

## Limitaciones y advertencias

- La ganancia es pequena: 1,8 puntos sobre el modelo base, y el base sin entrenar alcanza 60,6 % con cinco muestras y voto mayoritario.
- Solo se ha evaluado BIRD dev; no hay resultados en BIRD test ni en Spider test, por lo que la generalizacion a otros conjuntos no esta verificada.
- El modelo esta entrenado para el bucle de ejecucion de dbscout; usarlo como generador de SQL en un unico paso no es el uso previsto y no hay metricas para ese caso.
- Pesos en float32 (17,6 GB), lo que encarece el despliegue y complica su uso en GPU de consumo sin cuantizar por cuenta propia.
- Idiomas no documentados; los conjuntos de entrenamiento (BIRD, Spider) estan en ingles, por lo que el rendimiento en preguntas en castellano no esta medido.
- Sesgos conocidos: no documentados por el autor. Al heredar Qwen3-4B, arrastra los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: no medido de forma especifica; el bucle de ejecucion mitiga errores de esquema, pero no garantiza que la consulta final responda a la intencion de la pregunta.
- Licencia Apache-2.0, permisiva para uso comercial, con la misma licencia que Qwen3-4B.
- Requiere acceso a una base de datos ejecutable durante la inferencia; sin ese entorno, el bucle que define al modelo no puede completarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdurrafeymasood/dbscout
- Repositorio dbscout: https://github.com/abdurmasood/dbscout
- Informe de entrenamiento: https://github.com/abdurmasood/dbscout/blob/main/docs/report.md
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- SkyRL: https://github.com/NovaSky-AI/SkyRL
- Dataset de prompt de sistema: https://huggingface.co/datasets/NovaSky-AI/SkyRL-SQL-653-data-newfmt
- Dataset de esquemas: https://huggingface.co/datasets/seeklhy/OmniSQL-datasets
- Paper BIRD: https://arxiv.org/abs/2305.03111
- Paper Spider: https://arxiv.org/abs/1809.08887
- Perfil del autor: https://github.com/abdurmasood
