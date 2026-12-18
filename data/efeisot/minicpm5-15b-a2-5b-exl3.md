# efeisot/minicpm5-15b-a2.5b-exl3

## Resumen

MiniCPM5-15B-A2.5B EXL3 es una cuantizacion en formato EXL3 (ExLlamaV3, techado QTIP trellis) del modelo base `openbmb/MiniCPM5-15B-A2.5B`, publicada por el usuario `efeisot`. No se trata de un GGUF: los pesos se cargan mediante la libreria `exllamav3` sobre AMD ROCm (medido en una RX 9060 XT de 16 GB, arquitectura gfx1200) y tambien sobre NVIDIA CUDA tras recompilar la extension para la tarjeta correspondiente.

El modelo base es un MoE de 15.000 millones de parametros totales con 2.500 millones activos, lo que explica el nombre. La publicacion ofrece tres variantes con el mismo tokenizer y plantilla de chat pero distinto presupuesto de pesos: `balanced` (4,07 bpw, 7,62 GiB), `mini` (3,13 bpw, 5,79 GiB) y `nano` (2,29 bpw, 4,37 GiB). La variante `balanced` reproduce exactamente la perplejidad del modelo en BF16, mientras que `mini` y `nano` sacrifican calidad a cambio de reducir el consumo de VRAM.

Su relevancia actual radica en que permite ejecutar un MoE de 15B en tarjetas de gama media (6-12 GB) con contexto verificado de hasta 128k tokens, incluyendo un runtime precompilado con API compatible con OpenAI y soporte de decodificacion especulativa mediante un drafter DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer; cuantizacion EXL3 con QTIP trellis |
| Parametros totales | 15B (segun el nombre del modelo base) |
| Parametros activos | 2,5B (segun el nombre del modelo base) |
| Longitud de contexto | Hasta 256k en configuracion; fiable hasta ~200k, solido a 128k |
| Tipos de cuantizacion | EXL3: `balanced` 4,07 bpw, `mini` 3,13 bpw, `nano` 2,29 bpw; KV cache en fp16, k8v8, k8v4 y k4v4 |
| Idiomas soportados | Ingles (en), turco (tr), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, 6 shards por variante) |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM5-15B-A2.5B` emplea una arquitectura MoE con 15B de parametros totales y 2,5B activos por token. Esta publicacion no entrena el modelo desde cero: aplica cuantizacion post-entrenamiento con ExLlamaV3 en formato EXL3 (QTIP trellis), que comprime los pesos a 4,07, 3,13 o 2,29 bits por peso segun la variante.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se valida con perplejidad sobre wiki2 (16x2048): `balanced` obtiene 9,5168, identico al BF16; `mini` 9,7751; `nano` 10,3838. La divergencia KL respecto a `balanced` es 0 para la referencia, 0,039 para `mini` y 0,132 para `nano`, medida sobre 8 filas de 1024 tokens (3 de wiki, 3 en turco, 2 de codigo). La publicacion incluye un drafter DSpark para decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles, turco y chino.
- Razonamiento y matematicas: `nano` obtiene 77,33% en GSM8K (1319 items, prompt crudo, greedy, sin plantilla de chat).
- Generacion de codigo: la divergencia KL de `mini` en codigo es de 0,006, practicamente nula.
- Modo de razonamiento con etiquetas think, desactivable mediante el parametro `no_think` en la API.
- Contexto largo verificado: recuperacion 7/7 en needle-in-a-haystack hasta 128k tokens en las tres variantes y hasta 192k en `balanced`.
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`, `/props`, `/slots`, `/health`).
- Compatibilidad con flags de llama-server (`-c`, `-ctk`, `-ctv`, `--draft`, `--port`).
- Decodificacion especulativa opcional con drafter DSpark (`DRAFT_WINDOW=3`).
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en tarjetas de 6-12 GB: la variante `nano` cabe en 6,54 GiB de VRAM con contexto de 6144 tokens, y `balanced` en 10,03 GiB, con rendimiento de decodificacion de 113-142 tok/s en una RX 9060 XT, lo que permite servir un chat interactivo en hardware de consumo.
- Procesamiento de documentos largos: con contexto solido de 128k tokens y recuperacion 7/7 en needle-in-a-haystack, el modelo puede resumir o responder preguntas sobre contratos, informes o codebases completos sin fragmentar el texto.
- Analisis de codigo y generacion asistida: la cuantizacion `mini` apenas degrada la distribucion en codigo (KL 0,006), por lo que es adecuada para autocompletado, explicacion de funciones y generacion de tests en pipelines locales.
- Evaluacion multilingue en turco e ingles: el modelo soporta ambos idiomas y la publicacion reporta metricas especificas (TurkishMMLU 38,89%, XCOPA-TR 56,20% en `nano`), util para prototipos de NLP en turco.
- Despliegue como backend compatible con OpenAI: el runtime precompilado expone una API OpenAI que puede conectarse a Open WebUI, SillyTavern, LibreChat o el SDK de `openai`, integrandose en aplicaciones existentes sin cambios de codigo.
- Servicio en red local para equipos pequenos: con `HOST=0.0.0.0` el servidor puede exponerse en la LAN (sin autenticacion, solo en redes de confianza) para dar acceso a un asistente compartido sobre una unica GPU AMD.
- Razonamiento matematico de nivel escolar: con 77,33% en GSM8K, es viable para tutoria o resolucion automatica de problemas aritmeticos en entornos sin conexion.

## Benchmarks y rendimiento

| Metrica | nano | mini | balanced |
|---|---:|---:|---:|
| Perplejidad wiki2 (16x2048) | 10,3838 | 9,7751 | 9,5168 |
| KLD vs balanced | 0,132 | 0,039 | 0 (referencia) |
| Decodificacion (tok/s, RX 9060 XT) | 141,8 | 125,7 | 113,1 |
| Prefill 2048 (tok/s) | 1480 | 2994 | 2914 |
| VRAM a contexto 6144 | 6,54 GiB | 8,42 GiB | 10,03 GiB |
| GSM8K (1319 items) | 77,33% | no disponible | no disponible |
| TurkishMMLU (9 materias) | 38,89% | no disponible | no disponible |
| XCOPA-TR (500 items) | 56,20% | no disponible | no disponible |

Needle-in-a-haystack (7 codigos, exact-match, greedy):

| Tokens | nano | mini | balanced | Prefill balanced (tok/s) |
|---:|---|---|---|---:|
| 8k | 7/7 | 7/7 | 7/7 | 2698 |
| 32k | 7/7 | 7/7 | 7/7 | 1957 |
| 64k | 7/7 | 7/7 | 7/7 | 1387 |
| 128k | 7/7 | 7/7 | 7/7 | 888 |
| 192k | - | - | 7/7 | 650 |
| 256k | - | 4/7 | 4/7 | 515 |

VRAM a 128k con KV cuantizado (kv8): `nano` 6,7 GiB, `mini` 8,1 GiB, `balanced` 9,7 GiB. Prefill de 131k tokens en 148 s sobre `mini` y `balanced`.

## Requisitos de hardware

- VRAM para inferencia: 6,54 GiB (`nano`), 8,42 GiB (`mini`) y 10,03 GiB (`balanced`) con contexto de 6144 tokens. A 128k tokens con KV en k8v8: 6,7 / 8,1 / 9,7 GiB respectivamente.
- GPU recomendadas: AMD RX 9060 XT 16 GB (gfx1200, plataforma medida); NVIDIA CUDA tras recompilar la extension para la tarjeta objetivo.
- Cabe en GPU de consumo: si, desde 6 GB (`nano`), 8 GB (`mini`) y 12 GB o mas (`balanced`).
- Opciones de despliegue: runtime precompilado `minicpm5-exl3-runtime-v4.zip` (61 MB) con motor ExLlamaV3, API OpenAI y extension HIP compilada; tambien compilacion desde el fork `github.com/Efeisot/exllamav3` rama `exl3-minicpm5`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion single-stream greedy de 113-142 tok/s y prefill de 1480-2994 tok/s a 2048 tokens en RX 9060 XT. En contexto largo, prefill de 888 tok/s a 128k en `balanced` y 515 tok/s a 256k. `nano` es 2-3 veces mas lento en prefill largo (908 tok/s a 8k frente a 2702 de `mini`).
- Requisitos de software: Linux x86_64, ROCm 7.13, Python 3.13, PyTorch 2.11.0+rocm7.13; la extension esta compilada para `cpython-313` y gfx1200.
- Tamano del repositorio: 20,3 GB (incluye las tres variantes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B EXL3 (esta ficha) | 15B totales / 2,5B activos | ~200k fiable, 128k solido | EXL3 (exllamav3) | Apache-2.0 | Tres variantes de bpw; ROCm y CUDA; runtime con API OpenAI |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B totales / 2,5B activos | no disponible | safetensors BF16 | Apache-2.0 | Modelo base sin cuantizar; mayor huella de VRAM |
| Modelos MoE de ~15B en GGUF | no disponible | no disponible | GGUF | no disponible | No hay datos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion `nano` degrada la perplejidad un 9% y concentra la divergencia en turco (KL 0,19); para trabajo intensivo en turco se recomienda `mini`.
- A 256k tokens, `mini` y `balanced` solo recuperan 4 de 7 codigos y llegan a fabricar codigos; el techo practico es ~200k.
- `nano` es 2-3 veces mas lento en prefill largo que `mini`, pese a ser el mas rapido en decodificacion.
- El servidor API no tiene autenticacion; exponerlo con `HOST=0.0.0.0` solo es seguro en redes de confianza.
- El runtime precompilado esta compilado para gfx1200 y `cpython-313`; otras GPU requieren recompilar la extension.
- Los flags de llama-server `-np`, `-ngl`, `-t`, `-b` y `-fa` se aceptan pero se ignoran (un solo slot, modelo completo en GPU); no hay interfaz web ni guardado de KV por slot.
- El modelo solo cubre ingles, turco y chino; no hay datos sobre otros idiomas.
- Riesgo de alucinacion en contextos muy largos (256k) y en tareas de recuperacion de informacion exacta.
- Los benchmarks de tareas solo estan completos para `nano`; las puntuaciones de `mini` y `balanced` estaban pendientes en el momento de la publicacion.
- No se han publicado datos sobre sesgos del modelo base en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se hereda cualquier restriccion del modelo base `openbmb/MiniCPM5-15B-A2.5B`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efeisot/minicpm5-15b-a2.5b-exl3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Fork de ExLlamaV3 con soporte MiniCPM5: https://github.com/Efeisot/exllamav3 (rama `exl3-minicpm5`)
- Runtime precompilado: `runtime/minicpm5-exl3-runtime-v4.zip` (en el repositorio del modelo)
- Documentacion de uso: `docs/USAGE.md` (en el repositorio del modelo)
