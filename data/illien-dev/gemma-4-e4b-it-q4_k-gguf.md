# illien-dev/gemma-4-E4B-it-Q4_K-GGUF

## Resumen

`illien-dev/gemma-4-E4B-it-Q4_K-GGUF` es una cuantizacion GGUF del modelo `google/gemma-4-E4B-it` de Google, publicada por el usuario illien-dev. Se trata de una version en precision Q4_K homogenea de todos los pesos, pensada para su uso con llama.cpp en equipos sin GPU. El modelo base es un transformer de la familia Gemma 4, con 7.518.069.290 parametros totales segun los datos de safetensors, y una licencia Apache-2.0.

La particularidad de esta cuantizacion es que aplica Q4_K a todas las capas, mientras que un archivo `Q4_K_M` convencional mantiene algunas capas en Q6_K. Ademas, conserva el vocabulario completo de 262.144 tokens y mantiene la tabla de embeddings por capa en Q5_K, ya que se consulta por indice y no se lee entera. El autor la utiliza en Tiro, una herramienta de limpieza de texto dictado que funciona en ordenadores sin GPU.

El interes de esta ficha es doble: por un lado documenta una cuantizacion concreta con mediciones de velocidad y calidad frente a la alternativa de Unsloth; por otro, sirve de referencia para quien necesite ejecutar Gemma 4 E4B en CPU con llama.cpp y quiera saber que compromisos implica bajar a Q4_K puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Gemma 4), modelo base `google/gemma-4-E4B-it` |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (todos los pesos), tabla de embeddings por capa en Q5_K |
| Idiomas soportados | espanol e ingles medidos por el autor; resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo `gemma-4-E4B-it-Q4_K.gguf`, 4.638.575.712 bytes) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E4B-it`, un transformer de la familia Gemma 4 con 7.518.069.290 parametros totales. La model card de esta cuantizacion no detalla la arquitectura interna del modelo original (numero de capas, dimension del modelo, mecanismo de atencion, etc.), por lo que esos datos no estan disponibles en la informacion proporcionada. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. Se parte de `gemma-4-E4B-it-BF16.gguf` y de la matriz de importancia `imatrix_unsloth.gguf_file` de `unsloth/gemma-4-E4B-it-GGUF`, y se usa llama.cpp b12904 con el comando `llama-quantize --imatrix imatrix_unsloth.gguf_file --pure --tensor-type per_layer_token_embd=q5_k ... Q4_K_M`. La opcion `--pure` fuerza Q4_K en todas las capas, evitando la mezcla con Q6_K que introduce `Q4_K_M`. La tabla de embeddings por capa se mantiene en Q5_K porque se consulta por indice y su tamano no penaliza el tiempo de lectura.

## Capacidades

- Generacion de texto conversacional: el modelo base es una variante instruct (`-it`), por lo que esta orientado a seguir instrucciones y mantener dialogos multi-turno.
- Limpieza y correccion de texto dictado: es el caso de uso medido por el autor en la herramienta Tiro, con 198 casos de prueba en espanol e ingles.
- Soporte multilingue: el autor solo ha medido espanol e ingles; el resto de idiomas no esta evaluado.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Limpieza de texto dictado en local: el caso de uso original del autor. El modelo procesa transcripciones de voz y las corrige sin GPU, con un rendimiento medido de 42,7 tokens por segundo en cuatro nucleos de un Ryzen 9 7950X3D. Es adecuado porque el cuello de botella es el ancho de banda de lectura de pesos, y Q4_K puro reduce los bytes leidos por token.
- Asistentes de escritorio sin GPU: cualquier aplicacion que necesite un modelo instruct de ~7.500 millones de parametros en un portatil o equipo de oficina sin acelerador grafico, integrado mediante llama.cpp.
- Procesamiento por lotes de textos en servidores sin acelerador: tareas de reescritura, resumen o normalizacion de documentos donde el throughput importa mas que la latencia interactiva.
- Prototipado y evaluacion de la familia Gemma 4: permite probar el modelo base en hardware modesto antes de invertir en infraestructura con GPU.
- Integracion en herramientas de dictado y accesibilidad: correccion en tiempo real de subtitulos o transcripciones en aplicaciones de accesibilidad que deben funcionar offline.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del equipo, lo que encaja en entornos con datos sensibles.

## Benchmarks y rendimiento

El autor publica una medicion comparativa frente a la cuantizacion `Q4_K_M` de Unsloth con su cabecera draft `mtp-gemma-4-E4B-it.gguf`, sobre cuatro nucleos de un Ryzen 9 7950X3D sin AVX-512, con los 198 casos de limpieza de Tiro en espanol e ingles:

| Metrica | `Q4_K_M` (Unsloth) | Este archivo (Q4_K) |
|---|---|---|
| Tiempo total (dos pasadas) | 315 s y 313 s | 294 s y 285 s |
| Tokens por segundo | 37,6 | 42,7 |
| Casos correctos de 198 | 189 | 188 |

El autor indica que en GPU esta cuantizacion no es mas rapida. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser una cuantizacion GGUF para CPU, no requiere VRAM; el archivo ocupa 4,6 GB en disco y debe caber en memoria RAM.
- RAM recomendada: al menos 6-8 GB libres para cargar el modelo y el contexto; el autor no especifica una cifra exacta.
- GPU recomendadas: no aplica para el caso de uso principal; el autor senala que en GPU no es mas rapido que la alternativa `Q4_K_M`.
- Cabe en GPU de consumo: tecnicamente si, por tamano (4,6 GB), en tarjetas con 6-8 GB de VRAM o mas, pero sin ventaja de rendimiento segun el autor.
- Opciones de despliegue: llama.cpp (herramienta usada para crearlo, version b12904). Otros motores compatibles con GGUF no se mencionan en la informacion disponible.
- Latencia y throughput medidos: 42,7 tokens por segundo en cuatro nucleos de un Ryzen 9 7950X3D sin AVX-512. No hay datos de latencia por peticion ni de throughput en otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este archivo (`illien-dev/gemma-4-E4B-it-Q4_K-GGUF`) | 7.518.069.290 | no disponible | Q4_K puro, 4,6 GB | Apache-2.0 | 42,7 tok/s en CPU, 188/198 casos |
| `unsloth/gemma-4-E4B-it-GGUF` (`Q4_K_M`) | 7.518.069.290 (mismo base) | no disponible | Q4_K_M mixta | Apache-2.0 | 37,6 tok/s en CPU, 189/198 casos |
| `google/gemma-4-E4B-it` (BF16) | 7.518.069.290 | no disponible | BF16 | Apache-2.0 | Modelo original; requiere mas memoria y hardware con GPU para uso practico |

La comparativa se limita al mismo modelo base en distintas cuantizaciones, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con los que contrastar.

## Limitaciones y advertencias

- Solo se han medido espanol e ingles; el rendimiento en otros idiomas no esta evaluado y puede degradarse.
- La cuantizacion Q4_K pura introduce una perdida de calidad medible: 188 casos correctos frente a 189 de `Q4_K_M` en la prueba del autor. Es una diferencia pequena en esa muestra, pero conviene validarla en el dominio de uso propio.
- No hay datos publicados sobre sesgos, alucinacion, contexto maximo ni capacidades de tool calling del modelo base en la informacion disponible.
- La model card no documenta el proceso de entrenamiento del modelo original ni sus datos, por lo que no se puede evaluar su composicion.
- El autor advierte que en GPU esta cuantizacion no aporta velocidad frente a `Q4_K_M`; su ventaja es especifica de inferencia en CPU limitada por ancho de banda de memoria.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones de `google/gemma-4-E4B-it` en su propia model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/illien-dev/gemma-4-E4B-it-Q4_K-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Herramienta Tiro del autor: https://github.com/illien-dev/tiro
