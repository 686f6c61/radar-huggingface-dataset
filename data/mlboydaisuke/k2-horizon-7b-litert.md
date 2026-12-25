# mlboydaisuke/K2-Horizon-7B-LiteRT

## Resumen

K2-Horizon-7B-LiteRT es una distribucion cuantizada en formato LiteRT-LM del modelo base IFM/K2-Horizon-7B, publicada por el usuario mlboydaisuke. Empaqueta el modelo en un unico fichero `.litertlm` con todos los pesos lineales y el embedding de tokens en int8, pensado para ejecutarse en la GPU de un Mac con Apple silicon (via WebGPU sobre Metal) o en la CPU de un equipo Linux x86-64. El autor es mlboydaisuke y la licencia declarada es Apache 2.0.

El modelo base tiene capacidad de razonamiento previo a la respuesta: genera primero un bloque de pensamiento en un canal separado (etiquetas think) y despues produce la respuesta final. La distribucion ocupa 9.074.130.944 bytes (9,07 GB) y esta verificada en dos configuraciones: GPU de Apple M4 Max con 128 GB de RAM y CPU Intel Xeon E5-2620 v3 bajo Linux. Su relevancia practica es que permite desplegar un modelo de 7B en un unico fichero con LiteRT-LM sin servidor de inferencia dedicado, aunque con una ventana de contexto muy reducida (4.096 tokens) y solo en ingles.

Existe una alternativa mas pequena del mismo base model (litert-community/K2-Horizon-7B, 6,66 GB) con pesos MLP en int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base IFM/K2-Horizon-7B; la model card no detalla la arquitectura) |
| Parametros totales | 8.999.178.240 (segun los pesos del autor en la revision 4e551ff2) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (compartidos entre entrada y respuesta) |
| Tipos de cuantizacion | int8 en todos los pesos lineales y en el embedding de tokens |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (fichero unico LiteRT-LM; sha256 f09a238b612ad58a69eff00ac498ab97bf10f9b28eab61a760ce127c7dbab2d1) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico conocido es que el modelo base es IFM/K2-Horizon-7B, con aproximadamente 9.000 millones de parametros y comportamiento de razonamiento previo a la respuesta: el pensamiento se emite por un canal separado y se refleja mediante etiquetas think en la plantilla de chat.

La innovacion de esta distribucion es el empaquetado para LiteRT-LM: un unico fichero con cuantizacion int8 uniforme en pesos lineales y embedding, compatible con el acelerador WebGPU sobre Metal en macOS y con ejecucion en CPU bajo Linux. El flujo de razonamiento se gestiona con el mecanismo `filter_channel_content_from_kv_cache` (activo por defecto en LiteRT-LM 0.21.0), que rebobina la KV cache tras una respuesta con pensamiento y rehace el prefill en segundo plano, aunque la plantilla de chat del fichero reescribe el pensamiento en el contexto.

## Capacidades

- Generacion de texto autoregresiva en ingles con modo de razonamiento previo a la respuesta (etiquetas think en un canal separado).
- Razonamiento aritmetico y de sentido comun basico: la verificacion del autor acierta 4 de 4 preguntas simples (capital de Francia, 12+30, dia siguiente a lunes, formula del agua).
- Soporte de conversaciones multi-turno mediante el objecto `create_conversation` de LiteRT-LM, limitado por la ventana de 4.096 tokens.
- Control del presupuesto de salida via `max_output_tokens` (el pensamiento consume parte de ese presupuesto).
- No disponible: tool calling, function calling, capacidades de agente, vision, audio, capacidades multilingues distintas del ingles.

## Casos de uso

- Asistente local en Mac con Apple silicon: ejecutar el modelo en la GPU via WebGPU sobre Metal usando el fichero `.litertlm` unico, sin servidor de inferencia externo, para consultas de texto en ingles con respuesta razonada.
- Procesamiento por lotes en CPU Linux x86-64: invocar LiteRT-LM desde Python en un servidor sin GPU para tareas de generacion de texto con entradas cortas y presupuesto de memoria conocida (RSS maximo medido de 17,8 GB para el fichero de 9,07 GB).
- Cuestiones aritmeticas y de razonamiento de una sola interaccion: el modelo resuelve correctamente calculos como duraciones entre horas (ejemplo verificado: 9:40 a 13:15 = 3 h 35 min), util como componente de validacion o borrador en pipelines documentales.
- Prototipado de aplicaciones LiteRT-LM: sirve como referencia funcional de la API `Engine`, `create_conversation` y `send_message_stream` en Python 3.11+ con `litert-lm==0.21.0`.
- Clasificacion y extraccion de respuestas cortas: preguntas con formato de respuesta restringido (una frase, una palabra, un numero) donde el modelo responde de forma precisa con decodificacion greedy.
- Educacion y demostracion de razonamiento visible: activando `--show-thought` se imprime la cadena de pensamiento del modelo, util para depurar como llega a la respuesta en un entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, perplejidad) en la informacion disponible para este fichero. El autor indica explicitamente que no ejecuto GSM8K, ni perplejidad, ni chat multi-turno, y que ninguna de las puntuaciones de la ficha de litert-community/K2-Horizon-7B se midio sobre este fichero.

La unica evaluacion reportada es una comprobacion manual de cuatro preguntas en ambas maquinas (decodificacion greedy, razonamiento desactivado, maximo 1.024 tokens de salida), con 4/4 respuestas correctas e identicas en Mac GPU y Linux CPU:

| Pregunta | Respuesta |
|---|---|
| What is the capital of France? (una frase corta) | The capital of France is Paris. |
| What is 12 plus 30? (solo el numero) | 42 |
| What day comes after Monday? (una palabra) | Tuesday |
| What is the chemical formula of water? (solo la formula) | H₂O |

## Requisitos de hardware

- Fichero de pesos: 9.074.130.944 bytes (9,07 GB), cuantizacion int8 uniforme.
- Memoria en Linux CPU: RSS maximo medido de 17,8 GB durante la ejecucion con el fichero de 9,07 GB (Intel Xeon E5-2620 v3).
- Memoria en Apple M4 Max: el autor no midio la memoria usada en GPU; el fichero no se probo en Mac con menos de 128 GB de memoria.
- GPU recomendadas: Apple M4 Max (probado con macOS 27.0, Python 3.14.6); no se probo en GPU bajo Linux ni en telefonos.
- Cabe en consumer GPU: no disponible (no se probo en GPU dedicadas tipo RTX 4090). En equipos con 16 GB de RAM la ejecucion en CPU no es viable segun los 17,8 GB de RSS observados.
- Opciones de despliegue: LiteRT-LM 0.21.0 via PyPI (`pip install litert-lm==0.21.0 huggingface_hub`), backend GPU o CPU. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publicaron medidas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mlboydaisuke/K2-Horizon-7B-LiteRT (este) | 8.999.178.240 | 4.096 tokens | .litertlm unico | int8 | Apache 2.0 | Hugging Face, 82 descargas |
| litert-community/K2-Horizon-7B | no disponible | no disponible en la informacion | .litertlm unico (6,66 GB) | int4 en pesos MLP | no disponible en la informacion | Hugging Face |
| IFM/K2-Horizon-7B (modelo base) | no disponible en la informacion | no disponible en la informacion | no disponible | pesos originales | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto de solo 4.096 tokens compartidos entre entrada y respuesta: una prompt de 9.016 tokens provoca el error `RESOURCE_EXHAUSTED` (`Input token ids are too long`); tras ese error hay que iniciar una conversacion nueva.
- El bloque de pensamiento consume parte de `max_output_tokens`: con un limite de 48 tokens en Mac GPU la respuesta fue solo pensamiento sin respuesta final.
- En chats multi-turno los pensamientos previos permanecen en el contexto y consumen los 4.096 tokens; el mecanismo `filter_channel_content_from_kv_cache` no evita que la plantilla de chat reescriba el pensamiento.
- Solo soporta ingles (`language: en`).
- Consumo de memoria elevado: 17,8 GB de RSS en CPU Linux para un fichero de 9,07 GB.
- Sin pruebas de accuracy extendidas: no hay GSM8K, perplejidad ni chat multi-turno; los 4 casos correctos no son evidencia de rendimiento general.
- No se probo en CPU de Mac, Windows, GPU bajo Linux ni moviles.
- No hay documentacion de sesgos, riesgo de alucinacion ni restricciones adicionales de la licencia Apache 2.0 en la informacion disponible; el autor debe verificar la idoneidad del modelo base para su caso de uso.

## Enlaces

- Ficha del modelo: https://huggingface.co/mlboydaisuke/K2-Horizon-7B-LiteRT
- Modelo base IFM/K2-Horizon-7B: https://huggingface.co/IFM/K2-Horizon-7B
- Variante int4 de la comunidad: https://huggingface.co/litert-community/K2-Horizon-7B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
