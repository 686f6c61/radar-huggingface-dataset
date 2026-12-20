# manuelgscom/esanon-gemma-4-e2b

## Resumen

`esanon-gemma-4-e2b` es un modelo afinado mediante LoRA sobre `google/gemma-4-E2B-it` especializado en la deteccion y localizacion de datos personales (PII) en textos en castellano de Espana y America. Forma parte de la coleccion esanon, un conjunto de siete modelos (cuatro generativos y tres clasificadores) entrenados sobre los mismos datos y evaluados con el mismo banco de pruebas, `esanon-bench`, orientados al cumplimiento del RGPD y a la anonimizacion previa de textos antes de almacenarlos, compartirlos o enviarlos a servicios en la nube.

El modelo detecta hasta 18 tipos de datos personales, entre ellos nombres, DNI, NIE, CIF, IBAN, telefonos y direcciones, y devuelve las posiciones donde aparecen para que un paso posterior pueda eliminarlos o enmascararlos. Segun los datos declarados por el autor, alcanza un F1 estricto de 0,998 en la parte sintetica del banco, 0,995 en la parte generada por otro LLM y 0,930 en la parte basada en MEDDOCAN, sin falsas alarmas en 307 textos sin datos personales.

Se distribuye con licencia Apache 2.0, admite espanol e ingles, y esta disponible en formato PEFT (adaptador LoRA en safetensors) y GGUF para su ejecucion con llama.cpp. Su relevancia actual radica en que ofrece una alternativa afinada y ligera frente a detectores genericos como GLiNER2-PII (F1 de 0,746 en la parte B) o modelos grandes sin ajuste como Qwen3.5-9B (0,898 en la misma parte).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E2B-it`) con adaptador LoRA (PEFT) |
| Parametros totales | 5,1B (2,3B efectivos, segun la model card) |
| Parametros activos | 2,3B (modelo base de tipo MoE segun el dato de parametros efectivos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible); otras cuantizaciones no disponibles |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo generativo de arquitectura transformer con 5,1B de parametros totales y 2,3B efectivos (indicativo de un diseno Mixture of Experts o de una arquitectura con parametros activos reducidos). Sobre esa base se ha aplicado un ajuste fino con LoRA (Low-Rank Adaptation) para una unica tarea: la deteccion y localizacion de datos personales en texto en castellano. El adaptador se distribuye en formato PEFT y el repositorio ocupa 3,5 GB.

El entrenamiento se ha realizado sobre datos propios del autor, que tambien publica como `esanon-bench` en tres variantes: la parte A con textos sinteticos, la parte B con textos escritos por otro LLM distinto al que genero los datos de entrenamiento, y la parte C basada en el corpus MEDDOCAN (documentos clinicos en espanol). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo generativo devuelve una lista JSON de valores que un codigo posterior localiza en el texto, a diferencia de los clasificadores de la misma coleccion, que etiquetan token a token.

## Capacidades

- Deteccion de datos personales en textos en castellano de Espana y America, con 18 tipos distintos: nombres, DNI, NIE, CIF, IBAN, telefonos, direcciones y doce tipos adicionales.
- Localizacion de las entidades detectadas mediante posiciones (offsets) en el texto original.
- Generacion de una lista JSON de valores detectados, que un paso posterior de codigo mapea a posiciones en el texto.
- Capacidad multilingue limitada a espanol e ingles (el ajuste especifico es para castellano).
- Soporte de conversacion (pipeline `text-generation`, etiqueta `conversational`).
- Ejecucion con llama.cpp gracias a la version GGUF publicada.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No hay informacion sobre soporte de tool calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Anonimizacion previa a envio a LLM en la nube: el modelo detecta nombres, DNI, IBAN y telefonos en un texto antes de reenviarlo a una API externa, de modo que se pueden enmascarar o eliminar y cumplir con el RGPD.
- Cumplimiento normativo en atencion al cliente: en transcripciones de chats o correos se identifican datos personales para redactar registros antes de almacenarlos en un CRM o en un data lake sujeto a auditoria.
- Procesamiento de documentos clinicos: la parte C del banco (MEDDOCAN) indica que el modelo funciona sobre textos medicos en espanol, util para anonimizar informes antes de compartirlos con investigadores.
- Enriquecimiento de pipelines de DLP (Data Loss Prevention): el modelo puede actuar como capa de analisis en un pipeline que inspecciona correos o formularios y bloquea o etiqueta mensajes con datos sensibles.
- Preparacion de datasets de entrenamiento: antes de publicar un corpus en abierto, el modelo localiza entidades personales para sustituirlas por marcadores sinteticos y evitar fugas de datos.
- Revision de contratos y formularios: en documentos administrativos con DNI, CIF e IBAN, el modelo devuelve las posiciones de cada entidad para que un script las redacte antes de archivar la copia.
- Integracion en herramientas de escritorio con llama.cpp: la version GGUF permite ejecutar la deteccion en local, sin GPU dedicada, en flujos donde el texto no debe salir del equipo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el modelo `esanon-gemma-4-e2b` sobre `esanon-bench` (F1 estricto, textos en espanol, 18 tipos):

| Parte del banco | Descripcion | F1 estricto |
|---|---|---|
| Parte A | Textos sinteticos | 0,998 |
| Parte B | Textos escritos por otro LLM | 0,9949 |
| Parte C | MEDDOCAN | 0,9297 |

Comparativa con los otros modelos de la coleccion esanon y con las mejores lineas base, segun la model card:

| Modelo | Tipo | F1 parte A | F1 parte B | F1 parte C | Tiempo/texto (GPU) | Tiempo/texto (CPU) |
|---|---|---:|---:|---:|---:|---:|
| esanon-qwen3.5-4b | generativo | 0,999 | 0,998 | 0,940 | 656 ms | — |
| esanon-qwen3.5-2b | generativo | 0,997 | 0,996 | 0,928 | 329 ms | — |
| esanon-gemma-4-e2b (este modelo) | generativo | 0,998 | 0,995 | 0,930 | 458 ms | — |
| esanon-mmbert-base | clasificador | 0,986 | 0,984 | 0,914 | 26 ms | 149 ms |
| esanon-mrbert-es | clasificador | 0,991 | 0,981 | 0,925 | 25 ms | 131 ms |
| esanon-mmbert-small | clasificador | 0,985 | 0,974 | 0,899 | 28 ms | 88 ms |
| esanon-qwen3.5-0.8b | generativo | 0,965 | 0,954 | 0,898 | 239 ms | 1.575 ms |
| Mejor linea base sin ajuste (Qwen3.5-9B) | generativo | 0,876 | 0,898 | 0,888 | 939 ms | — |

Tiempos medidos en una RTX 5070 y, para CPU, en 28 hilos de un AMD EPYC 7B13. El modelo no produce falsas alarmas en 307 textos sin datos personales, segun la model card. La mejor linea base dedicada, GLiNER2-PII, obtiene 0,746 en la parte B.

## Requisitos de hardware

- El repositorio ocupa 3,5 GB; el modelo base declara 5,1B de parametros totales y 2,3B efectivos.
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, un modelo de 2,3B parametros efectivos en cuantizacion de 4 bits suele requerir del orden de 2-4 GB de VRAM, pero este dato no esta confirmado por el autor.
- GPU recomendadas: la model card reporta mediciones en una RTX 5070 (458 ms por texto). No se especifican otras GPU.
- Cabe en GPU de consumo: si, segun la medicion en RTX 5070. No se detallan otros modelos de GPU de consumo.
- Opciones de despliegue: llama.cpp (version GGUF publicada), PEFT con el adaptador LoRA sobre el modelo base, y endpoints compatibles de Hugging Face.
- Latencia y throughput: 458 ms por texto en GPU (RTX 5070). No se ha medido en CPU segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 parte B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-gemma-4-e2b | 5,1B totales / 2,3B efectivos | No disponible | 0,995 | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| esanon-qwen3.5-2b | No disponible | No disponible | 0,996 | Apache 2.0 | Hugging Face |
| esanon-qwen3.5-4b | No disponible | No disponible | 0,998 | Apache 2.0 | Hugging Face |
| GLiNER2-PII | No disponible | No disponible | 0,746 | No disponible | No disponible |
| Qwen3.5-9B sin ajuste | 9B (aproximado) | No disponible | 0,898 | No disponible | No disponible |

El modelo se situa en la misma banda de precision que `esanon-qwen3.5-2b` (0,995 frente a 0,996 en la parte B) pero sobre una base distinta (Gemma 4) y con mayor latencia (458 ms frente a 329 ms). Frente a los clasificadores de la coleccion (mmbert, mrbert), el modelo generativo es mas preciso pero entre 16 y 18 veces mas lento en GPU.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no estan verificados (`verified: false` en el model-index).
- La evaluacion se limita a textos en castellano; el soporte de ingles existe en el modelo base, pero no hay datos de rendimiento en ingles para esta tarea.
- El ajuste se ha realizado sobre datos del propio autor; el rendimiento en dominios distintos a los del banco (por ejemplo, textos legales o tecnicos muy especializados) no esta medido.
- El modelo es generativo y devuelve una lista JSON de valores que un codigo posterior debe localizar en el texto; esto introduce una dependencia del postprocesado y puede fallar si el modelo alucina valores que no aparecen en el texto original.
- La parte C (MEDDOCAN) obtiene el F1 mas bajo (0,930), lo que sugiere menor rendimiento en dominios clinicos.
- No se dispone de informacion sobre sesgos, longitud de contexto maxima ni restricciones adicionales de licencia mas alla de Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`google/gemma-4-E2B-it`) puede tener sus propios terminos que conviene revisar antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-gemma-4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de evaluacion: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Coleccion esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Modelo hermano esanon-qwen3.5-4b: https://huggingface.co/manuelgscom/esanon-qwen3.5-4b
- Modelo hermano esanon-qwen3.5-2b: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b
- Modelo hermano esanon-mmbert-base: https://huggingface.co/manuelgscom/esanon-mmbert-base
- Modelo hermano esanon-mrbert-es: https://huggingface.co/manuelgscom/esanon-mrbert-es
- Modelo hermano esanon-mmbert-small: https://huggingface.co/manuelgscom/esanon-mmbert-small
- Modelo hermano esanon-qwen3.5-0.8b: https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b
- Demo en video: https://huggingface.co/manuelgscom/esanon-gemma-4-e2b/resolve/main/assets/demo.mp4
- llama.cpp: https://github.com/ggml-org/llama.cpp
