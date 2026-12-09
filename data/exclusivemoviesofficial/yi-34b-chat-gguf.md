# ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF

## Resumen

Yi-34B-Chat-GGUF es una cuantizacion en formato GGUF del modelo Yi-34B-Chat desarrollado originalmente por 01.AI. El repositorio, publicado por el usuario ExclusiveMoviesOfficial, contiene una unica version del modelo re-codificada a 4 bits por peso (Q4_K_M) mediante llama.cpp, con el objetivo de reducir el espacio en disco y los requisitos de memoria para facilitar su despliegue en maquinas con recursos limitados. No se trata de un modelo nuevo ni de un fine-tune: son los mismos pesos del modelo original, unicamente re-codificados.

El modelo base Yi-34B-Chat es un transformer denso de aproximadamente 34.400 millones de parametros, con 60 bloques, una dimension de embedding de 7168 y una longitud de contexto de 4096 tokens segun la geometria leida del propio archivo f16 generado. Esta orientado a conversacion y soporta ingles y chino. La licencia Apache 2.0 del modelo original se hereda en esta cuantizacion.

La relevancia de esta publicacion es principalmente practica: permite ejecutar un modelo de 34B en hardware consumer o en servidores modestos mediante llama.cpp, a costa de una perdida de precision inherente a la cuantizacion de 4 bits. El autor documenta de forma inusualmente detallada el proceso de conversion, verificacion de integridad y consumo de memoria, aunque advierte que el archivo cuantizado no ha sido ejecutado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura `llama` en llama.cpp), 60 bloques, embedding 7168, feed-forward 20480, 56 cabezas de atencion de dimension 128, 8 cabezas key/value, RoPE base 5.000.000 |
| Parametros totales | 34.388.917.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (segun geometria del archivo f16 generado) |
| Tipos de cuantizacion | Q4_K_M (4 bits por peso); el repositorio solo incluye esta variante |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `yi-34b-chat-q4_k_m.gguf`, 20.658.711.360 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso decoder-only con 60 capas, dimension de embedding de 7168, capa feed-forward de 20480 y atencion multi-cabeza con 56 cabezas de consulta y 8 cabezas key/value (GQA), lo que reduce el coste de memoria de la cache KV. El vocabulario es de 64000 tokens y la base RoPE es 5.000.000, un valor elevado que en el modelo original se asocia a contextos largos, aunque la geometria leida en este archivo f16 indica una longitud de contexto de 4096.

Esta ficha corresponde exclusivamente a la cuantizacion: no se ha realizado ningun entrenamiento, fine-tune ni modificacion de comportamiento. El proceso documentado por el autor consistio en convertir los 15 shards safetensors del repositorio canonico `01-ai/Yi-34B-Chat` (revision `cf02cb50f2a03dead2fe205766a1c5598a90bf80`) a f16 con llama.cpp (commit `307ffd87481d64aea413003ac9e798669f06d4ce`), verificando el sha256 y el tamano de los 15 shards contra los digests del repositorio upstream (15 de 15 coinciden), y posteriormente cuantizar a Q4_K_M con `llama-quantize --max-buffer-size 256`. La conversion se realizo en una maquina de 1 vCPU y 1993 MB de RAM sin swap, con `CHUNK_TENSORS=1` y `CHUNK_TENSOR_BYTES=268435456`, lo que permitio procesar un modelo de 68 GB con memoria anonima pico de 852 MB. No se dispone de informacion sobre los datos de entrenamiento del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a instrucciones en formato de dialogo (modelo chat).
- Generacion de codigo y matematicas: capacidad heredada del modelo base Yi-34B-Chat, aunque no se documentan resultados especificos en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware consumer: gracias a la cuantizacion Q4_K_M (20,7 GB), el modelo puede ejecutarse en equipos con 24-32 GB de RAM o VRAM mediante llama.cpp, algo inviable con los 68 GB del modelo en f16. Adecuado para prototipado local y pruebas de concepto.
- Asistente conversacional en ingles o chino: el modelo mantiene el comportamiento de dialogo del Yi-34B-Chat original y puede gestionar conversaciones multi-turno dentro de su ventana de 4096 tokens, suficiente para interacciones de asistencia general.
- Generacion de texto en entornos con GPU de gama alta consumer: una RTX 4090 (24 GB) puede alojar el archivo Q4_K_M completo en VRAM, permitiendo inferencia rapida sin offloading a CPU.
- Experimentacion e investigacion: util para investigadores que necesitan evaluar el comportamiento de un modelo de 34B sin disponer de infraestructura de datacenter, dado el bajo coste de almacenamiento del archivo cuantizado.
- Integracion en pipelines de llama.cpp u Ollama: el formato GGUF es compatible con llama.cpp, Ollama y otros runners basados en GGML, lo que facilita su inclusion en flujos de trabajo existentes.
- Servicio de inferencia en CPU: en servidores sin GPU, el modelo puede ejecutarse con llama.cpp en CPU con suficiente RAM (32 GB o mas recomendable), aunque con latencia alta; adecuado para tareas por lotes no interactivas.
- Fine-tuning ligero o evaluacion comparativa: como punto de partida para comparar el impacto de la cuantizacion frente al modelo original en tareas de generacion y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el archivo cuantizado no ha sido ejecutado en su maquina, por lo que no se han observado salidas de esta cuantizacion. No se deben asumir los resultados del modelo base como validos para esta version sin verificacion previa.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 20,7 GB solo para los pesos en Q4_K_M; anadir la cache KV, que con 4096 tokens de contexto, 60 capas, 8 cabezas KV de dimension 128 y f16 supone del orden de 0,5-1 GB adicional, mas overhead del runtime. Se recomienda un minimo de 24 GB de memoria total.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para alojar el modelo completo en VRAM; A100 40 GB, H100 o L40S para mayor margen y throughput. En GPUs de 16 GB seria necesario offloading parcial a CPU.
- Cabe en consumer GPU: si, en RTX 4090 y RTX 3090 (24 GB) con margen ajustado; en GPUs de 16 GB o menos requiere offloading.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversion a otro formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen fuertemente del hardware y de la configuracion de offloading.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yi-34B-Chat-GGUF (esta ficha) | 34,4B | 4096 | GGUF Q4_K_M | Apache 2.0 | Hugging Face (1 descarga) |
| 01-ai/Yi-34B-Chat (original) | 34,4B | no disponible en esta ficha | safetensors f16/bf16 | Apache 2.0 | Hugging Face (repositorio canonico) |
| Modelos de ~30-34B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa rigurosa. La comparacion principal es con el modelo original Yi-34B-Chat, del que esta cuantizacion deriva: misma arquitectura y licencia, pero con un tamano de archivo reducido de 68,8 GB a 20,7 GB a costa de precision.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: Q4_K_M introduce degradacion en la calidad de las respuestas respecto al modelo en f16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El autor no ha ejecutado el archivo cuantizado: no hay evidencia empirica de que la cuantizacion produzca salidas correctas. Se recomienda validar antes de usar en produccion.
- Ventana de contexto limitada a 4096 tokens segun la geometria del archivo, lo que restringe tareas que requieran contexto largo.
- Cobertura idiomatica limitada a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base, no documentados aqui.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene verificar la procedencia y los terminos del repositorio original antes de un despliegue comercial.
- Repositorio con muy baja traccion (1 descarga, 0 likes) y publicado por un usuario no oficial; la trazabilidad del proceso esta documentada por el autor pero no auditada de forma independiente.
- Compatibilidad limitada: al ser GGUF, no es directamente utilizable con frameworks que requieran safetensors (por ejemplo, vLLM o TGI sin conversion).

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat-GGUF
- Modelo base original: https://huggingface.co/01-ai/Yi-34B-Chat
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs o demos.
