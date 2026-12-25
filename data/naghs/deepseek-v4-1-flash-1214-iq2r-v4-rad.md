# naghs/DeepSeek-V4.1-Flash-1214-IQ2R-V4-rad

## Resumen

DeepSeek-V4.1-Flash-1214-IQ2R-V4-rad es una cuantizacion a 2 bits en formato `.rad` para Radiance del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario naghs el 24 de diciembre de 2026. El objetivo es reducir el peso del modelo a unos 333 GiB manteniendo la fidelidad a la distribucion original de DeepSeek, mejorando la cuantizacion IQ2_XXS previa del mismo autor. Emplea el formato de trellis de 2 bits de Radiance (IQ2R-V4) para los expertos enrutados de las capas 1 a 39, mientras conserva sin cuantizar la torre de vision y la tabla Engram en FP8 E4M3.

El modelo base es un MoE de DeepSeek con capacidades de vision (pipeline `image-text-to-text`), y esta cuantizacion incluye tanto la torre de vision como el drafter DSpark. El repo ocupa 357,8 GB repartidos en 8 ficheros por debajo de 50 GB. La licencia declarada es MIT, lo que facilita su uso comercial y de investigacion.

La relevancia de esta ficha radica en que demuestra que se puede ejecutar un modelo de este tamano (aproximadamente 333 GiB) en un servidor con 3 GPU de 32 GB y unos 104 GiB de memoria de host paginada, logrando 65 tokens/s en decodificacion de un chat y 147 tokens/s con 8 chats concurrentes. La informacion disponible no detalla parametros totales, activos ni longitud de contexto del modelo base, mas alla de que la configuracion de ejemplo fija `max-model-len: 1048576`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con torre de vision, bloque Engram y drafter DSpark (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens en la configuracion de ejemplo (`max-model-len: 1048576`) |
| Tipos de cuantizacion | IQ2R-V4 (expertos enrutados capas 1-39), iq2_xxs (expertos capa 0), iq4_nl (drafter DSpark), q6_K/q5_K (atencion), q6_K/q8_0 (expertos compartidos), q6_K (embeddings, engram_kv, output), FP8 E4M3 con escalas e8m0 (tabla Engram), f32/bf16 (normas, routers, compressors, indexers, linears del drafter), linears de vision sin cuantizar |
| Idiomas soportados | no disponibles (no se especifica en la model card) |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), repartido en 8 ficheros, 357.752.381.440 bytes (333,18 GiB) |

## Arquitectura y entrenamiento

La model card del cuantizador no describe la arquitectura del modelo base en detalle; se limita a indicar la composicion de la cuantizacion por partes. El modelo sigue un esquema MoE con expertos enrutados (`gate_up` y `down`) y expertos compartidos, atencion, un bloque Engram (`engram_kv`, `per_layer_token_embd`), una torre de vision y un drafter DSpark con bloques 40 a 42. La cuantizacion aplica el formato IQ2R-V4 de Radiance (codigos de 2 bits sobre un trellis calculado, una escala f32 por fila, rotacion Hadamard de 128 y GPTQ) a los expertos enrutados de las capas 1 a 39. La capa 0 mantiene `iq2_xxs` porque, segun el autor, con trellis en la capa 0 la respuesta a un prompt podia variar ligeramente segun el orden de las respuestas previas del servidor en Radiance 2.13.0; con `iq2_xxs` en la capa 0, 13 prompts repetidos en ordenes distintos dieron el mismo resultado.

El proceso de calibracion empleo GPTQ para los expertos de las capas 1 a 39 y un reajuste del `gate_up` de la capa 0 contra los datos de calibracion. La tabla Engram (`per_layer_token_embd`) se dejo tal cual la entrega DeepSeek en FP8 E4M3 con escalas e8m0, y la torre de vision con sus linears originales. El objetivo del autor era acercarse mas a la distribucion de DeepSeek que su build IQ2_XXS anterior: la KL media contra la API de DeepSeek paso de 0,2927 a 0,1949 nats, y la coincidencia del token mas probable paso de 85,49% a 88,91%.

## Capacidades

- Generacion de texto y razonamiento: el modelo base soporta respuestas conversacionales; el autor describe pruebas con `reasoning off` contra la API de DeepSeek.
- Processamiento de imagen: pipeline `image-text-to-text`; la torre de vision esta incluida en la cuantizacion y se verifico que la entrada de imagenes funciona.
- Tool calling / function calling: el autor indica explicitamente que se probaron las llamadas a herramientas y funcionan.
- Agentes y razonamiento multi-paso: no disponible como capacidad documentada mas alla de lo anterior.
- Control vectors: el autor indica que los control vectors se probaron y funcionan.
- Capacidades multilingues: no disponibles (el modelo base no documenta idiomas en esta ficha).
- Thinking mode: no documentado en la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo admite hasta 1.048.576 tokens de contexto en la configuracion de ejemplo y 53,6 tok/s de decodificacion con ~100K tokens de contexto, lo que permite mantener conversaciones multi-turno con historial largo en servidores con poca VRAM y memoria de host paginada.
- Analisis de documentos extensos: con 104 GiB de memoria de host paginada, la configuracion de ejemplo esta pensada para servir prompts de 17,8K a 62K tokens con prefill de 1.749 y 1.738 tok/s respectivamente, util para resumen y Q&A sobre documentacion tecnica o legal.
- Generacion de codigo asistida en produccion: el soporte de tool calling permite integrar el modelo en pipelines de CI/CD que invocan funciones deterministas (tests, linters, ejecucion de comandos) desde el chat.
- Procesamiento de entradas multimodales: la torre de vision incluida permite describir imagenes, extraer texto de capturas o documentacion escaneada y razonar sobre ellas en el mismo chat.
- Despliegue en servidores con GPU de 32 GB: el modelo cabe en 3 GPU Radeon AI PRO R9700 (32 GB cada una) con tensor parallel 3 y alcanza 147 tok/s con 8 chats concurrentes, lo que permite servir a varios usuarios a la vez.
- Evaluacion de cuantizaciones y estudio de degradacion: dado el metodo de evaluacion publicado (KL contra la API y contra un build casi full-precision sobre posiciones de prosa, codigo y documentacion), el modelo sirve para investigar el impacto de la cuantizacion a 2 bits en MoE y vision.
- Chat con contexto muy largo: la decodificacion cae de 65 tok/s a ~54 tok/s al pasar de contexto corto a ~100K, por lo que es viable para resumir librerias de codigo o transcripciones extensas en una sola pasada.

## Benchmarks y rendimiento

El autor no ejecuto benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) sobre este fichero. Los datos publicados son metricas de fidelidad frente a la API de DeepSeek y frente a un build casi full-precision, ademas de velocidad medidos en 3 x Radeon AI PRO R9700 (32 GB), 256 GB DDR5, tensor parallel 3, Radiance 2.13.0.

Calidad contra la API de DeepSeek (28.194 posiciones en 95 respuestas; KL en nats sobre top-20):

| Metrica | IQ2_XXS build | Este fichero |
|---|---|---|
| KL media | 0,2927 | 0,1949 |
| KL mediana | 0,0104 | 0,0016 |
| Percentil 99 | 3,622 | 2,736 |
| Percentil 99,9 | 6,274 | 5,279 |
| Coincidencia top-1 | 85,49% | 88,91% |
| Perplejidad sobre respuestas de DeepSeek (DeepSeek: 1,245) | 1,679 | 1,509 |

Calidad contra build casi full-precision (161.261 posiciones; expertos q8_0, densos bf16):

| Metrica | IQ2_XXS build | Este fichero |
|---|---|---|
| KL media, todo el texto | 0,1494 | 0,0969 (-35%) |
| KL media, prosa | 0,3328 | 0,2282 |
| KL media, codigo/documentacion/chat | 0,0568 | 0,0306 |

Velocidad medida (tp 3, sin especulacion, Radiance 2.13.0):

| Metrica | IQ2_XXS build | Este fichero |
|---|---|---|
| Decode, 1 chat | 68,4 tok/s | 65,0 tok/s |
| Decode, 1 chat (media de 8 prompts) | 61,4 tok/s | 60,7 tok/s |
| Decode, 8 chats concurrentes | 140,8 tok/s total | 147,4 tok/s total |
| Prefill, prompt de 17,8K | 1.563 tok/s | 1.749 tok/s |
| Prefill, prompt de 62K | 1.615 tok/s | 1.738 tok/s |
| Decode, 1 chat a ~60K de contexto | 55,5 tok/s | 53,9 tok/s |
| Decode, 1 chat a ~100K de contexto | 52,9 tok/s | 53,6 tok/s |

## Requisitos de hardware

- VRAM: no hay una cifra minima publicada; el autor reporta una configuracion probada con 3 GPU de 32 GB cada una (96 GB en total). Parte de los expertos enrutados se sirve desde memoria de host paginada.
- Memoria de host: aproximadamente 104 GiB de memoria fijada (`host-pool-mib: 106496`); la tabla Engram permanece en disco (`weights-disk-tier: true`, `ngram-placement: disk`).
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) en configuracion de 3 unidades; no se detallan otros modelos.
- GPU de consumo: no disponible; no se ha probado ni documentado con GPUs consumer.
- Opciones de despliegue: Radiance 2.13.0 con tensor parallel 3 y colocacion `expert_tiered`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 65 tok/s en decodificacion de un chat y 147,4 tok/s con 8 chats; prefill de 1.738-1.749 tok/s para 17,8K-62K tokens; KV cache en FP8 (`kv-cache-dtype: fp8`) y prefijo cacheado de 2048 MiB.
- Nota de configuracion: el reparto de expertos `"140,140,104"` asigna menos expertos al rango 2, recomendado para el enlace PCIe mas lento.

## Comparativa con modelos similares

| Modelo | Tamano del repo | Formato | Licencia | Rendimiento / fidelidad | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (IQ2R-V4) | 357,8 GB (333,18 GiB) | `.rad` (Radiance) | MIT | KL media 0,1949; top-1 88,91%; 65 tok/s 1 chat | Hugging Face |
| IQ2_XXS build (mismo autor) | mismo orden de magnitud | `.rad` | MIT | KL media 0,2927; top-1 85,49%; 68,4 tok/s 1 chat | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | referencia de calidad | Hugging Face |
| Build casi full-precision del autor | no disponible | no disponible | no disponible | referencia de calidad (KL media 0,0969 todo texto) | no publicada |

No se conocen otras cuantizaciones del mismo modelo base que permitan una comparativa de terceros. Los tres unicos puntos comparables son el modelo base original, el build IQ2_XXS del mismo autor y su build casi full-precision descrito en la model card.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada la distribucion frente al original: KL media de 0,1949 nats y coincidencia top-1 del 88,91% respecto a la API de DeepSeek; la degradacion afecta mas a la prosa (KL media 0,2282) que a codigo o documentacion (0,0306).
- El autor no ejecuto benchmarks de tareas sobre el fichero, por lo que no hay datos de MMLU, HumanEval ni GSM8K especificos de esta cuantizacion.
- El modelo solo se ha probado en Radiance 2.13.0; no hay verificacion en otros motores de inferencia ni en otros formatos.
- La configuracion de referencia exige unas 104 GiB de memoria de host paginada y 3 GPU de 32 GB; no se ha probado con menos RAM o menos GPU.
- El drafter DSpark se incluye pero el autor no lo usa: en su montaje la especulacion resulto mas lenta, por lo que `num-speculative-tokens: 0`.
- El evaluacion emplea datos de prosa que coinciden con las respuestas de DeepSeek en ambos tests, de modo que no es un test set completamente independiente.
- La capa 0 se deja en `iq2_xxs` en lugar de IQ2R-V4, lo que supone menor fidelidad teorica en esa capa a cambio de determinismo de resultados.
- Licencia MIT declarada por el cuantizador, pero no se detalla la licencia del modelo base DeepSeek-V4.1-Flash-1214 ni restricciones de uso del original.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un fichero recien publicado sin validacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2R-V4-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build IQ2_XXS del mismo autor: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1214-IQ2_XXS-rad
- Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
