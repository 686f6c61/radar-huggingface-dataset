# asifsyed67/qwen3-4b-text2sql-unsloth

## Resumen

qwen3-4b-text2sql-unsloth es un ajuste fino (fine-tuning) de Qwen/Qwen3-4B orientado a la generacion de consultas SQL a partir de un esquema de tabla y una pregunta en lenguaje natural (text-to-SQL). Lo publica el usuario asifsyed67 en Hugging Face y se entrena con la libreria Unsloth sobre el dataset b-mc2/sql-create-context.

El modelo parte de la arquitectura Qwen3-4B, un transformer denso de 4.000 millones de parametros con soporte de modo de razonamiento (etiquetas think), y se especializa mediante LoRA (r=16 en todas las capas lineales) durante una epoca sobre 78.377 ejemplos, tras lo cual el adaptador se fusiona en los pesos base. El resultado es un checkpoint de 8,1 GB en formato safetensors, listo para usar con la libreria transformers.

Su relevancia practica radica en la mejora reportada en exact match estricto sobre 200 preguntas reservadas del mismo dataset: pasa del 48,5% del Qwen3-4B base al 90,0% del modelo ajustado. Es una mejora sustancial para una tarea concreta de generacion de SQL en entornos donde se dispone de esquemas conocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con adaptador LoRA fusionado en los pesos |
| Parametros totales | 4.000 millones (modelo base Qwen/Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros. El entrenamiento se realizo con LoRA de rango 16 aplicado a todas las capas lineales mediante Unsloth, sobre 78.377 ejemplos del dataset b-mc2/sql-create-context, durante 1 epoca, con batch size 8 y tasa de aprendizaje 2e-4. Tras el ajuste, el adaptador LoRA se fusiono en los pesos base, de modo que el checkpoint resultante es un modelo denso estandar sin adaptadores separados.

El dataset sql-create-context contiene pares de esquema de tabla (sentencias CREATE TABLE), pregunta en ingles y consulta SQL de referencia. El modelo se especializa en la tarea de traducir esa entrada a SQL. No se documentan en la informacion disponible detalles adicionales sobre el preprocesado del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas propias mas alla del ajuste LoRA con Unsloth. El modelo base Qwen3-4B soporta modo de razonamiento mediante etiquetas think; en la model card se recomienda desactivarlo con enable_thinking=False durante la inferencia text-to-SQL, ya que de lo contrario la respuesta comienza con un bloque think vacio.

## Capacidades

- Generacion de consultas SQL a partir de un esquema de tabla y una pregunta en lenguaje natural.
- Modo conversacional con plantilla de chat (ChatML de Qwen) y rol de sistema para fijar la instruccion ("You write SQL...").
- Desactivacion del modo de razonamiento mediante enable_thinking=False para obtener respuestas directas en SQL.
- Soporte de generacion de texto con la libreria transformers y compatibilidad con text-generation-inference y endpoints compatibles.
- Idioma: ingles unicamente.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso especificas para este ajuste.

## Casos de uso

- Generacion de SQL en asistentes de analitica: el modelo recibe el esquema de una tabla (CREATE TABLE) y una pregunta en ingles y devuelve la consulta SQL, util para interfaces de consulta en lenguaje natural sobre bases de datos internas.
- Automatizacion de informes en BI: integrar el modelo en un pipeline que traduzca preguntas de usuarios de negocio a consultas ejecutables contra un almacen de datos, con validacion posterior.
- Educacion y formacion en SQL: usar el modelo como generador de consultas de referencia para ejercicios practicos, comparando la salida con la solucion del alumno.
- Prototipado de interfaces de consulta: construir rapidamente un chatbot que responda preguntas sobre tablas concretas cuyo esquema se inyecta en el prompt de sistema.
- Validacion de esquemas y consultas: generar consultas candidatas a partir de descripciones de tablas para tareas de QA de datos o generacion de tests de consulta.
- Integracion en herramientas de desarrollo: complemento en un IDE o notebook que, dado un esquema pegado, sugiere la consulta SQL para una pregunta formulada en ingles.
- Base para ajustes especificos de dominio: al estar bajo Apache-2.0 y en safetensors, se puede reajustar sobre esquemas propios de una organizacion para mejorar la precision en sus tablas.

## Benchmarks y rendimiento

Exact match estricto sobre 200 preguntas reservadas de b-mc2/sql-create-context (una consulta correcta escrita de forma distinta a la referencia cuenta como incorrecta):

| Modelo | Exact match |
|---|---|
| Qwen/Qwen3-4B | 48,5% |
| qwen3-4b-text2sql-unsloth | 90,0% |

Nota: las preguntas de test son una porcion aleatoria reservada del mismo dataset, por lo que se parecen a los datos de entrenamiento. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16) de un modelo de 4.000 millones de parametros: aproximadamente 8-9 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda GPU con 16 GB o mas.
- En cuantizacion de 4 bits (si se convierte a GGUF/AWQ, no se distribuye en ese formato en este repo) el modelo cabria en GPUs consumer de 8-12 GB, aunque la cuantizacion no esta publicada en la informacion disponible.
- GPUs recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) para desarrollo y pruebas.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en fp16/bf16; en 8-12 GB requeriria cuantizacion, no disponible en el repo actual.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles; vLLM, llama.cpp u Ollama no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-text2sql-unsloth | 4.000 M | No disponible | 90,0% exact match (200 preguntas, sql-create-context) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4.000 M | No disponible | 48,5% exact match (mismo test) | Apache-2.0 | Hugging Face |
| Otros modelos text-to-SQL de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que en la informacion proporcionada no se incluyen resultados de otros modelos text-to-SQL comparables.

## Limitaciones y advertencias

- El 90,0% de exact match se mide sobre preguntas reservadas del mismo dataset de entrenamiento (sql-create-context), por lo que el rendimiento en esquemas y preguntas de dominios distintos puede ser inferior; no hay evaluacion en datasets externos.
- La metrica de exact match es estricta: consultas semanticamente equivalentes pero escritas de forma distinta cuentan como incorrectas, lo que puede infravalorar la calidad real de las consultas generadas.
- Entrenado solo en ingles; no hay soporte documentado para preguntas o esquemas en castellano u otros idiomas.
- No se documenta la longitud de contexto del modelo base en la informacion proporcionada; esquemas muy largos podrian exceder la ventana.
- Riesgo de alucinacion en nombres de tablas o columnas no presentes en el esquema; conviene validar la consulta generada antes de ejecutarla en produccion.
- Requiere desactivar el modo de razonamiento (enable_thinking=False) durante la inferencia para evitar bloques think vacios en la respuesta.
- Licencia Apache-2.0: permite uso comercial y modificacion, con obligacion de mantener avisos de licencia y atribucion.
- El repositorio no publica versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de baja VRAM sin conversion previa.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/asifsyed67/qwen3-4b-text2sql-unsloth
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Libreria Unsloth: https://github.com/unslothai/unsloth
