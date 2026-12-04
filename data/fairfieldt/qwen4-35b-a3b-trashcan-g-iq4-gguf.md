# fairfieldt/Qwen4-35B-A3B-trashcan-G-iq4-GGUF

## Resumen

Qwen4-35B-A3B-trashcan-G-iq4-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario fairfieldt. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros nominales, aunque el checkpoint real en safetensors contiene 55.518.065.792 parametros totales. Esta version concreta esta pensada para ejecutarse en el proyecto trashcan, un runtime de inferencia sobre Vulkan que el autor distribuye en GitHub.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantizacion mixta poco habitual: los expertos enrutados y compartidos usan IQ4_XS en las matrices gate/up e IQ4_NL en las down, mientras que las matrices densas, embeddings y cabecera de salida se mantienen en Q8_0 o Q6_K. Por otro, incluye sidecars MTP (multi-token prediction) para decodificacion especulativa, lo que permite acelerar la generacion sobre hardware modesto.

El resultado practico es un unico fichero GGUF de 42,1 GB que, segun el autor, alcanza entre 41,7 y 44,5 tokens por segundo en decodificacion simple sobre cuatro GPU FirePro D700 repartidas en dos Mac Pro de 2013, y entre 48,1 y 50,3 tok/s con MTP activado. Es, por tanto, un ejemplo de despliegue de un MoE de gran tamano sobre hardware de consumo antiguo mediante cuantizacion agresiva y tensor parallelism.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados y compartidos; incluye bloque MTP para decodificacion especulativa |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona una KV cache de 32K en la configuracion de prueba) |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), IQ4_NL (down de expertos y MTP reducido), Q8_0 (matrices densas, embeddings, token embedding, MTP recomendado), Q6_K (cabecera de salida), BF16/F32 (normas, gates y pesos del indexer) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero principal de 42.112.143.008 bytes) mas dos sidecars MTP en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con expertos enrutados y compartidos, segun se deduce de los nombres de tensor que el autor cuantiza (`ffn_(gate|up)_(exps|shexp)` y `ffn_down_(exps|shexp)`). La presencia de un tensor `ple_conv1d` sugiere componentes convolucionales en el bloque de embeddings por capa, y el bloque MTP anadido confirma que el modelo soporta prediccion multi-token para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion mixta con importance matrix: se parte del release Q8_0 de ggml-org y se recuantiza con `llama-quantize --allow-requantize --imatrix`, preservando en alta precision las matrices densas y los embeddings mientras se comprimen los expertos. Los dos sidecars MTP permiten activar decodificacion especulativa con `--mtp`: uno de 1.044 MiB residentes en Q8_0 (recomendado) y otro de 660 MiB en IQ4_NL.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Razonamiento multi-paso y respuesta a instrucciones, heredado del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante bloques MTP, que acelera la generacion entre un 15 y un 20 por ciento segun las cifras del autor.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integracion en servicios HTTP de inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE grande sobre hardware de segunda mano: el autor demuestra que cuatro FirePro D700 de 2013 con 5.602 MiB por GPU pueden servir el modelo con tensor parallelism sobre Vulkan, lo que lo hace adecuado para laboratorios con equipos antiguos y presupuesto limitado.
- Inferencia conversacional de baja concurrencia: con 41,7 a 44,5 tok/s en decodificacion simple, el modelo es util para asistentes de chat individuales o prototipos donde prima la calidad del modelo base sobre el throughput agregado.
- Aceleracion mediante decodificacion especulativa: los sidecars MTP permiten subir a 48,1-50,3 tok/s sin cambiar el fichero principal, lo que resulta practico en entornos interactivos donde la latencia percibida importa.
- Prefill por lotes para procesamiento de documentos: el prefill de 561-574 tok/s con `batch=512` permite digerir prompts largos o lotes de entrada moderados antes de la generacion.
- Experimentacion con cuantizacion mixta: el esquema IQ4_XS/IQ4_NL en expertos con Q8_0 en densas y Q6_K en la cabeza sirve como referencia reproducible para quienes quieran replicar la receta con `llama-quantize` e importance matrix.
- Integracion en pipelines compatibles con endpoints: el tag `endpoints_compatible` sugiere que puede exponerse detras de servidores de inferencia compatibles con la API de endpoints, util para pruebas de integracion en aplicaciones existentes.
- Evaluacion comparativa de runtimes: al estar empaquetado para trashcan, sirve para medir el rendimiento de un MoE de 55.500 millones de parametros frente a llama.cpp u otros backends en el mismo hardware.

## Benchmarks y rendimiento

La model card proporciona cifras de rendimiento de inferencia, no de calidad en benchmarks academicos. Se recogen a continuacion:

| Metrica | Valor |
|---|---|
| Decodificacion simple (TP4 en trashcan) | 41,7 - 44,5 tok/s |
| Decodificacion con MTP | 48,1 - 50,3 tok/s |
| Prefill a batch=512 | 561 - 574 tok/s |
| KV cache configurada | 32K en Q8 |
| Memoria por GPU en la prueba | 5.602 MiB |
| Hardware de prueba | 2x Mac Pro 6,1, 4x FirePro D700, Vulkan, 3 enlaces Thunderbolt 2 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal ocupa 42,1 GB, por lo que se necesita al menos esa cantidad de memoria de GPU distribuida; con los sidecars MTP se anaden 1.044 MiB (Q8_0) o 660 MiB (IQ4_NL) residentes.
- GPU recomendadas: el autor valida cuatro AMD FirePro D700 con 5.602 MiB por GPU en tensor parallelism. Cualquier GPU con soporte Vulkan y memoria agregada suficiente puede servir el modelo, aunque no se han publicado pruebas con A100, H100 o RTX 4090.
- Cabe en consumer GPU: no en una sola. La configuracion validada requiere cuatro GPU, y no se dispone de datos para configuraciones con una o dos GPU de consumo.
- Opciones de despliegue: el runtime trashcan del autor sobre Vulkan; al ser un GGUF estandar, es compatible con llama.cpp y potencialmente con otros backends que soporten GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput: 41,7-44,5 tok/s en decodificacion simple y 561-574 tok/s en prefill a batch=512 sobre el hardware descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-trashcan-G-iq4-GGUF | 55.518.065.792 totales | no disponible | Apache 2.0 | GGUF (42,1 GB) | Cuantizacion mixta con MTP, optimizada para trashcan |
| ggml-org/Qwen4-35B-A3B-GGUF | mismo modelo base | no disponible | Apache 2.0 | GGUF Q8_0 | Release de referencia del que parte esta cuantizacion; mayor precision y tamano |
| Qwen/Qwen4-35B-A3B | 55.518.065.792 totales | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar; requiere mucha mas memoria |

No se dispone de datos de benchmarks de calidad para establecer una comparacion de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion IQ4_XS/IQ4_NL en los expertos puede degradar la calidad respecto al modelo base en tareas sensibles a precision numerica, como matematicas o generacion de codigo exacta; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El modelo base Qwen4-35B-A3B puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; esta cuantizacion no los corrige.
- La longitud de contexto real no esta documentada en la model card; la unica referencia es una KV cache de 32K en la configuracion de prueba, que no equivale necesariamente al maximo soportado.
- No hay informacion sobre idiomas soportados ni sobre rendimiento en castellano.
- El hardware validado es muy especifico (FirePro D700 con Vulkan y Thunderbolt 2); el rendimiento en otras configuraciones no esta documentado y podria diferir sustancialmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, que podrian incluir terminos adicionales no reflejados en esta cuantizacion.
- El tag `trashcan` hace referencia a un runtime concreto; usarlo fuera de ese ecosistema requiere confirmar la compatibilidad del GGUF con otros backends.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fairfieldt/Qwen4-35B-A3B-trashcan-G-iq4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release GGUF de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Runtime trashcan: https://github.com/fairfieldt/trashcan
