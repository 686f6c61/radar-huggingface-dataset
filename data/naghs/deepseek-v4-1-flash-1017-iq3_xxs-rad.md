# naghs/DeepSeek-V4.1-Flash-1017-IQ3_XXS-rad

## Resumen

`naghs/DeepSeek-V4.1-Flash-1017-IQ3_XXS-rad` es una cuantización de 3 bits en formato `.rad` para el runtime Radiance del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`. Lo publica el usuario `naghs` el 14 de diciembre de 2026, con licencia MIT heredada del modelo original. Es una variante de su build IQ2_XXS en la que los expertos enrutados pasan de `iq2_xxs` a `iq3_xxs` (unos 3,06 bits por peso), manteniendo el resto de la receta idéntica.

El objetivo es reducir el peso del modelo hasta unos 321,78 GiB (345.507.889.408 bytes) para poder ejecutarlo en configuraciones de consumo o prosumer con varias GPU de 32 GB y memoria de host fijada (pinned). El autor reporta 51,4 tok/s en decodificación de un chat y 92,6 tok/s con 8 chats simultáneos sobre 3 AMD Radeon AI PRO R9700 con 256 GB de DDR5.

Es relevante porque demuestra que un modelo de la familia DeepSeek V4.1 puede servirse en un rig de tres GPU de consumo mediante streaming de expertos desde memoria de host, aunque el propio autor advierte de que la calidad no está medida y de que el modelo es solo texto (sin torre de visión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados y expertos compartidos, más un drafter DSpark y tablas Engram (según la receta de Radiance) |
| Parametros totales | no disponible (el repo ocupa 345,5 GB en cuantización de 3 bits; el número de parámetros del modelo base no se indica) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuración de referencia (`max-model-len: 65536`); el autor menciona ejecuciones con contexto de 1M en un build de investigación |
| Tipos de cuantizacion | `iq3_xxs` (expertos enrutados, ~3,06 bits/peso), `iq4_nl` (drafter y tabla Engram), `q6_K`/`q5_K` (atención), `q6_K`/`q8_0` (expertos compartidos), `q6_K` (embeddings, output, engram_kv), f32/bf16 (norms, routers, compresores) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), dividido en 8 partes de menos de 50 GB |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1017`, presumiblemente un transformer con mezcla de expertos (MoE) según la estructura de la cuantización: 40 capas con expertos enrutados (`gate_up` y `down`), expertos compartidos, un drafter DSpark en los bloques 40-42, tablas Engram (`per_layer_token_embd`) y un `engram_kv`. La model card no detalla la arquitectura del modelo original ni sus datos de entrenamiento.

La cuantización se generó con `rad-convert` de Radiance 2.9.0 en CPU (3 h 2 min) a partir de la revisión oficial `08c8657f02291e11b6f6b63e0e16014f8e748518`. Los expertos enrutados se cuantizaron desde el MXFP4 publicado por DeepSeek usando una matriz de importancia (`imatrix_unsloth.gguf_file` de `unsloth/DeepSeek-V4.1-Flash-1017-GGUF`, con entradas fusionadas de `gate_up` mediante `imatrix_merge.py`). Las tablas Engram provienen de `engram_tables.py` reformateado por `engram_tables_2d.py`. La torre de visión no se incluye: el modelo es solo texto. El drafter DSpark sí está incluido pero el autor indica que no lo usa.

## Capacidades

- Generación de texto en modo chat, con plantilla de chat que admite `enable_thinking: true` (etiquetas think).
- Razonamiento multi-paso y modo de pensamiento activable mediante `chat-template-kwargs`.
- Ejecución con decodificación no especulativa en la configuración de referencia (`num-speculative-tokens: 0`), aunque el drafter DSpark está presente en el fichero.
- Soporte de contexto largo: 65.536 tokens en la configuración medida; el autor reporta 1M en un build de investigación no publicado.
- Capacidades de visión: no (torre de visión excluida en esta cuantización).
- Idiomas soportados: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat de un solo usuario en rig prosumer: con 3 GPU de 32 GB y ~176 GiB de memoria de host fijada, el modelo entrega 51,4 tok/s en una respuesta de ~3.000 tokens, suficiente para uso interactivo personal o de un equipo pequeño.
- Atención al cliente o asistente interno con concurrencia moderada: la configuración de referencia con `max-num-seqs: 8` sostiene 8 chats simultáneos a 92,6 tok/s totales, adecuado para cargas de trabajo de baja concurrencia.
- Procesamiento de documentos largos: el prefill de 62K tokens a ~1.201 tok/s permite analizar contratos, informes o código extenso en una sola pasada dentro de la ventana de 65.536 tokens.
- Generación de código asistida en equipo: el autor menciona un `expert-profile` grabado a partir de prompts de código, lo que indica que el modelo se ha probado en tareas de programación; puede integrarse en un servidor local compatible con API OpenAI (`api-key-env`).
- Investigación sobre cuantización extrema: el fichero sirve como referencia reproducible (receta `.recipe`, comandos en `convert.sh`, SHA256SUMS) para estudiar el impacto de `iq3_xxs` frente a `iq2_xxs` e `iq4_nl` en modelos MoE grandes.
- Despliegue con memoria jerárquica: la opción `placement: expert_tiered` con `weights-disk-tier: true` y `ngram-placement: disk` permite ejecutar el modelo aunque los expertos no quepan en VRAM, manteniendo la tabla Engram en disco.
- Experimentación con contexto de 1M: en el build de investigación del autor (no publicado) se alcanzan 59,4 tok/s con un chat y 123,9 tok/s con 8 chats a 1M de contexto, útil para prototipos de agentes de contexto largo.

## Benchmarks y rendimiento

El autor no publica benchmarks de calidad (MMLU, HumanEval, GSM8K, perplejidad) y advierte explícitamente: "Quality has not been measured". Los únicos datos medidos son de rendimiento de inferencia en 3 AMD Radeon AI PRO R9700 (32 GB cada una, dos en PCIe 5.0 x8 y una en PCIe 5.0 x4), 256 GB DDR5, tensor parallel 3, sin especulación:

| Metrica | Radiance 2.9.0 stock | Build del autor |
|---|---|---|
| Decode, 1 chat (~3.000 tokens) | no medido | 51,4 tok/s |
| Decode, 8 chats simultáneos | no medido | 92,6 tok/s totales |
| Prefill, prompt de 17,8K tokens | 1.058 tok/s | 1.000 tok/s |
| Prefill, prompt de 62K tokens | 1.288 tok/s | 1.201 tok/s |

En un build de investigación no publicado, con split `148,148,88` y mapa experto-a-tarjeta, el autor reporta 59,4 tok/s (1 chat) y 123,9 tok/s (8 chats, contexto 1M). La salida del build del autor es byte-idéntica a Radiance 2.9.0 stock sobre este fichero con esta configuración (comprobado en seis prompts fijos y en los dos prompts largos).

## Requisitos de hardware

- VRAM: 3 GPU de 32 GB (96 GB totales) en la configuración medida; el resto de expertos enrutados se sirve desde memoria de host.
- Memoria de host: ~176 GiB de pinned host memory (`host-pool-mib: 180224`); el autor indica que en su máquina de 256 GB quedaron ~45 GiB libres con el modelo cargado.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB) en la configuración medida; no se han probado otras GPU ni configuraciones con menos RAM o menos tarjetas.
- Consumer GPU: no cabe en una sola GPU de consumo; requiere al menos 3 GPU de 32 GB más gran cantidad de RAM.
- Opciones de despliegue: Radiance 2.9.0 (runtime nativo del formato `.rad`); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: ver tabla de benchmarks; el prefill ronda 1.000-1.288 tok/s y el decode 51,4 tok/s (1 chat) o 92,6 tok/s (8 chats).
- Disco: el fichero ocupa 345,5 GB; unirlo tras la descarga requiere ~346 GB adicionales de espacio libre.
- Configuración de referencia: `tp: 3`, `expert-split: "140,140,104"`, `kv-cache-dtype: fp8`, `prefix-cache-mib: 2048`, `max-num-batched-tokens: 8192`, `checkpoint-interval: 8192`, `expert-pin-top: 0.20`, `p2p: off`, `tp-wire: exact`.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamano | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `naghs/DeepSeek-V4.1-Flash-1017-IQ3_XXS-rad` | `.rad`, `iq3_xxs` en expertos | 345,5 GB (321,78 GiB) | 65.536 (1M en build de investigación) | MIT | Publicado |
| `naghs/DeepSeek-V4.1-Flash-1017-IQ2_XXS-rad` | `.rad`, `iq2_xxs` en expertos | no disponible | no disponible | MIT | Publicado por el mismo autor |
| `naghs/DeepSeek-V4.1-Flash-1017-IQ4_NL-rad` | `.rad`, `iq4_nl` en expertos | no disponible | no disponible | MIT | Publicado por el mismo autor |
| `unsloth/DeepSeek-V4.1-Flash-1017-GGUF` | GGUF | no disponible | no disponible | no disponible | Publicado; usado como fuente de la matriz de importancia |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` | Pesos oficiales (MXFP4 en expertos) | no disponible | no disponible | no disponible | Modelo base oficial |

Los tres builds `.rad` del mismo autor comparten receta salvo el tipo de cuantización de los expertos enrutados; la comparación de calidad entre ellos no está medida.

## Limitaciones y advertencias

- Calidad no medida: no hay perplejidad ni benchmarks que comparen este fichero con la versión oficial ni con el build IQ2_XXS.
- Solo texto: la torre de visión no está incluida en esta cuantización.
- Requisitos de memoria muy altos: ~176 GiB de memoria de host fijada más 3 GPU de 32 GB; no se ha probado con menos RAM o menos tarjetas.
- Configuración dependiente del entorno: el autor usa `expert-profile`, `expert-stats` y `override-chat-template` de su propio setup; la configuración sin esas líneas no se ha probado.
- El orden de asignación de ranks a GPU afecta al rendimiento: los ranks 0 y 1 (que hacen más streaming de expertos) necesitan los enlaces PCIe más anchos; el autor usa `ROCR_VISIBLE_DEVICES=0,2,1`.
- Cambiar el split o el mapa experto-a-tarjeta altera los últimos bits de la salida.
- El drafter DSpark está incluido pero el autor no lo utiliza; la decodificación especulativa está desactivada en la configuración de referencia.
- Las tablas Engram generadas con `engram_tables.py` de Radiance 2.9.0 no se han verificado byte a byte frente a las incluidas en el fichero.
- Licencia MIT heredada del modelo base; conviene verificar las condiciones del modelo original antes de uso comercial.
- Idiomas soportados: no disponible.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1017-IQ3_XXS-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build IQ2_XXS del mismo autor: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1017-IQ2_XXS-rad
- Build IQ4_NL del mismo autor: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1017-IQ4_NL-rad
- GGUF de Unsloth (fuente de la matriz de importancia): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
