# IQAQL/rewrite4-medium-w8a8-int8

## Resumen

rewrite4-medium-w8a8-int8 es una cuantizacion comunitaria en W8A8 INT8 del modelo beileng/rewrite4-medium-bf16, un modelo de lenguaje especializado en reescritura de texto en chino. Lo publica el usuario IQAQL y no debe confundirse con el autor original: la model card indica explicitamente que se trata de una version cuantizada de terceros. El modelo base emplea la arquitectura Qwen3_5ForCausalLM y cuenta con 27.320.697.856 parametros totales, lo que lo situa en la gama de 27B.

Su proposito es concreto: ajustar la formulacion y la estructura de frases de un texto en chino, es decir, reescritura estilistica y de parafrasis, sin cambiar el significado. El repositorio incluye un archivo INSTRUCTION.txt con indicaciones sobre como formular los prompts, lo que sugiere un modelo afinado para una tarea de instruccion muy delimitada mas que para uso generalista.

La relevancia de esta version radica en la cuantizacion: el formato compressed-tensors W8A8 reduce el peso en disco a unos 29,45 GB en dos safetensors principales, frente al BF16 del modelo original, manteniendo la licencia Apache-2.0. Es un modelo unicamente en chino, con cero descargas y cero likes en el momento de la consulta, lo que lo convierte en una opcion de nicho para pipelines de reescritura en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 (compressed-tensors); pesos lineales en INT8 simetrico estatico por canal de salida; activaciones INT8 dinamicas por token en inferencia; pesos MTP en BF16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), dos fragmentos principales (~29,45 GB en disco) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3_5ForCausalLM, un transformer decoder-only de la familia Qwen 3.5, con 27.320 millones de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no los detalla. El modelo esta orientado a la reescritura de texto en chino, lo que sugiere un ajuste fino supervisado sobre esa tarea concreta.

La innovacion tecnica de esta version es la cuantizacion W8A8 con compressed-tensors: las capas lineales usan pesos INT8 simetricos estaticos con granularidad por canal de salida, mientras que las activaciones de entrada se cuantizan dinamicamente por token durante la inferencia. Segun la model card, este esquema no requiere datos de calibracion y no cuantiza la cache KV. El repositorio incluye ademas pesos MTP (multi-token prediction) en BF16, lo que puede habilitar decodificacion especulativa en el modelo base.

## Capacidades

- Generacion de texto en chino con foco en reescritura: reformulacion de frases y ajuste de estilo manteniendo el contenido.
- Parafrasis controlada mediante instrucciones, segun el formato descrito en INSTRUCTION.txt.
- Conversacion multi-turno en chino (tag conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidad de decodificacion especulativa potencial gracias a los pesos MTP incluidos, aunque no se documenta su uso.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Reescritura editorial en chino: el modelo reformula parrafos de articulos o notas de prensa para ajustar tono y evitar repeticiones, aprovechando su especializacion en reescritura de cuerpo de texto.
- Adaptacion de contenido para distintas audiencias: dado un texto tecnico en chino, se le pide una version divulgativa y el modelo reescribe la formulacion manteniendo los hechos.
- Normalizacion de textos en pipelines de datos: reescritura de descripciones de producto o fichas para homogeneizar estilo antes de indexarlas en un buscador.
- Parafrasis en tareas de aumento de datos: generar variantes de frases en chino para entrenar clasificadores o sistemas de recuperacion con mas diversidad lexica.
- Post-edicion de traducciones automaticas al chino: el modelo reescribe la salida del traductor para que suene natural, ya que su tarea es precisamente ajustar frase y estilo.
- Moderacion y reescritura de respuestas: reformular respuestas de atencion al cliente en chino para suavizar el tono o cumplir guias de estilo, con la ventaja de que el modelo es compacto (INT8, ~29,45 GB en disco) frente a alternativas en BF16.
- Generacion de resumenes reescritos: condensar un texto y reformularlo en un registro determinado para boletines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los 29,45 GB de safetensors corresponden al peso en disco, no al pico de memoria en inferencia. Con pesos INT8 de 27,3B parametros, el peso ocupa unos 27,3 GB; hay que sumar cache KV, activaciones y overhead del runtime, por lo que se recomienda al menos 32-40 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB, L40S 48 GB. En GPUs de 24 GB (RTX 4090, RTX 3090) no cabe el modelo completo en INT8 sin offloading.
- Consumer GPU: no cabe en GPUs de 24 GB sin tecnicas de offloading a CPU o particionado; el peso INT8 ya supera esa cifra.
- Opciones de despliegue: transformers (libreria declarada), servidores compatibles con compressed-tensors y endpoints compatibles. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IQAQL/rewrite4-medium-w8a8-int8 | 27,3B | no disponible | W8A8 INT8 | Apache-2.0 | Hugging Face (0 descargas) |
| beileng/rewrite4-medium-bf16 | 27,3B (mismo base) | no disponible | BF16 | Apache-2.0 (segun base) | Hugging Face |
| Qwen3.5 equivalente en BF16 | 27,3B (familia Qwen3.5) | no disponible | BF16 | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas; la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Solo soporta chino; no se garantiza calidad en otros idiomas.
- Es una cuantizacion de terceros: el autor original es beileng y la model card advierte que no es una publicacion oficial.
- No hay datos de benchmarks ni de evaluacion de calidad tras la cuantizacion; el impacto del INT8 en la calidad de reescritura no esta medido.
- Riesgo de alucinacion y de alterar el significado al reescribir: la tarea de parafrasis puede introducir cambios semanticos no deseados, por lo que conviene validacion humana en produccion.
- No se documenta la longitud de contexto, lo que impide planificar el troceado de textos largos con precision.
- Cero descargas y cero likes: sin evidencia de uso en produccion ni de comunidad que reporte incidencias.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un derivado cuantizado conviene verificar las condiciones del modelo base.
- No se documenta soporte de tool calling ni de modo de razonamiento, por lo que no es adecuado para pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IQAQL/rewrite4-medium-w8a8-int8
- Modelo base: https://huggingface.co/beileng/rewrite4-medium-bf16
- Instrucciones de prompt: https://huggingface.co/IQAQL/rewrite4-medium-w8a8-int8/blob/main/INSTRUCTION.txt
- Formato compressed-tensors: no disponible en la informacion proporcionada.
