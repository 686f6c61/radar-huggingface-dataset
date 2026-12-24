# botdevhq/Mistral-5-Nano-95B-MLX-48GB

## Resumen

Mistral-5-Nano-95B-MLX-48GB es una cuantizacion no oficial de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de Mistral AI y NVIDIA destilado del ecosistema Nemotron Coalition. Lo publica el usuario `botdevhq` en formato MLX para Apple Silicon, con el objetivo de que quepa integramente en RAM en Macs de 48 GB sin offloading a SSD ni swap. El modelo base es un MoE con 95B parametros totales y 7B activos (denominacion A7B), orientado a generacion de texto, razonamiento, codigo y uso de herramientas.

La release v4 comprime el modelo de 57,6 GiB a 32,78 GiB en disco (29,66 GiB de pesos de texto y 3,12 GiB de torre de vision Pixtral con carga perezosa). Segun la model card, la divergencia KL frente a la version sin perdida baja a 0,0601 (frente a 0,0871 en v3) y el top-1 match sube a 88,18 %, con mejoras en 15 de 16 dominios evaluados.

Es relevante porque demuestra que un MoE de 95B puede servirse en hardware de consumo Apple Silicon con perdida de calidad acotada y medible, e incluye soporte de vision, tool calling y razonamiento multi-paso. No es un lanzamiento oficial de Mistral AI ni de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso) con cabeza MTP nativa de 3 pasos y torre de vision Pixtral; inferencia via MLX |
| Parametros totales | 95B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 7B (denominacion A7B del modelo base) |
| Longitud de contexto | No disponible explicitamente; la model card menciona pruebas de tool checks con 32K |
| Tipos de cuantizacion | Cuantizacion mixta con columna vertebral en 8 bits y expertos comprimidos; tamano en disco 32,78 GiB |
| Idiomas soportados | 47 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 95B parametros totales y 7B activos, pero el detalle interno de capas, atencion y composicion exacta del dataset no esta disponible en la informacion proporcionada. La model card indica que fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition, pero no detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La cuantizacion de `botdevhq` mantiene una columna vertebral ("spine") en 8 bits identica byte a byte respecto a v3, la cabeza MTP nativa de 3 pasos y los shards de vision Pixtral con carga perezosa (no consumen memoria hasta que se envia una imagen). Segun la model card, todos los 512/512 expertos enrutados estan en RAM. La release v4 declara una reduccion del 31 % en divergencia KL frente a la version sin perdida respecto a v3, y mejoras destacadas en dominios de tool calling (52 %), codigo (30 %) y extraccion estructurada (30 %). No se describe decodificacion especulativa mas alla de la cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento multi-paso con soporte de modo thinking (la model card menciona `thinking: {"type": "disabled"}`).
- Generacion de codigo en varios lenguajes, con mejoras reportadas en Go (+67 %), Rust (+50 %) y codigo web (+64 %) frente a v3.
- Uso de herramientas y function calling: la model card reporta soporte de tool use y compatibilidad con la API `/v1/messages` de Claude Code y `/v1/messages/count_tokens`.
- Extraccion estructurada de informacion, evaluada con 20/20 tareas en la model card.
- Entrada de imagen mediante torre de vision Pixtral con carga perezosa; la model card reporta 48/49 comprobaciones superadas.
- Multilingue en 47 idiomas, con mejoras reportadas en chino (59 %).
- Despliegue local en Apple Silicon con servidor compatible OpenAI (`http://127.0.0.1:8080/v1`).
- Integracion con clientes como `pi`, Claude Code, Cursor, Cline y Open WebUI.

## Casos de uso

- Asistente de codigo local en Mac de 48 GB: sirve un endpoint compatible OpenAI y Claude API, por lo que se puede conectar Cline o Cursor a `http://127.0.0.1:8080/v1` sin enviar codigo a la nube.
- Extraccion estructurada de documentos: la model card reporta 20/20 tareas de extraccion con 3,62 s de mediana, util en pipelines que convierten PDFs o formularios en JSON sin servidores GPU dedicados.
- Revisiones de PR en local: la model card indica 4/8 PRs multi-archivo resueltos con 0 swapouts bajo limite de 36 GiB de GPU, aplicable a revisiones acotadas en repositorios privados.
- Agentes con tool calling de largo alcance: los 32K de contexto referidos en las pruebas de tool checks permiten cadenas de llamadas a herramientas en flujos multi-paso.
- Atencion al cliente multilingue: con 47 idiomas y soporte de tool calling, permite construir asistentes con llamadas a APIs internas para consultar pedidos o tickets.
- Analisis de imagenes en local: la torre Pixtral con carga perezosa permite procesar capturas o documentos escaneados sin consumir VRAM hasta que llega una imagen.
- Destilacion o investigacion sobre cuantizacion: la model card publica metricas de KL y top-k match frente al modelo sin perdida, lo que resulta util para estudiar el efecto de la compresion en MoE.

## Benchmarks y rendimiento

La model card publica metricas de calidad de la cuantizacion contra la conversion MLX sin perdida del modelo base, no benchmarks estandar como MMLU o HumanEval:

| Version | Disco / texto cargado | KL (cota inferior) | Top-1 match | Top-5 match | Confident flips |
|---|---:|---:|---:|---:|---:|
| v4 (este repo) | 32,78 / 29,66 GiB | 0,0601 | 88,18 % | 99,18 % | 3 / 518 |
| v3 | 32,78 / 29,66 GiB | 0,0871 | 84,05 % | 98,70 % | 3 / 519 |
| v2.1 (spine 8-bit) | 30,99 / 27,88 GiB | 0,1072 | 82,80 % | 98,15 % | 6 / 520 |
| v2 (spine BF16) | 34,11 / 31,00 GiB | 0,1062 | 82,45 % | 97,81 % | 6 / 520 |
| v1 | 34,11 / 31,00 GiB | 0,1665 | 79,16 % | 96,96 % | 18 / 518 |

Pruebas de tareas reales reportadas en M4 Pro con limite de 36 GiB: 4/4 tool checks de 32K, 20/20 tareas de extraccion (3,62 s mediana), 48/49 comprobaciones de imagen, 11/12 de codigo/razonamiento/tool y 4/8 PRs multi-archivo.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM: el modelo requiere 32,78 GiB en disco y aproximadamente 29,66 GiB de pesos de texto cargados en memoria; la release esta pensada para Macs de 48 GB sin offloading ni swap.
- GPU: Apple Silicon (M-series). Las pruebas publicadas se hicieron en un Mac mini M4 Pro de 64 GB con `--gpu-ceiling-gib 36` para simular el limite de 48 GB; la model card advierte que v4 no se ha probado en un Mac fisico de 48 GB.
- No esta soportado en GPU NVIDIA ni AMD en este formato; MLX es específico de Apple Silicon.
- Despliegue: runtime `botdevhq/mlx-serve` v26.12.4-botdev.12 y CLI `botdev-local` 0.2.7 o superior; expone API compatible OpenAI en `http://127.0.0.1:8080/v1` y soporta `/v1/messages` estilo Claude.
- Vision: los 3,12 GiB de torre Pixtral se cargan de forma perezosa y no consumen memoria hasta recibir una imagen; `--no-vision` desactiva el modo imagen.
- Latencia y throughput: no disponibles de forma agregada; la model card reporta 3,62 s de mediana para extraccion estructurada en M4 Pro bajo el limite de 36 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| botdevhq/Mistral-5-Nano-95B-MLX-48GB (v4) | 95B totales / 7B activos | 32K referido en checks, no especificado | KL 0,0601 vs lossless, top-1 88,18 % | mistral-5-ecosystem-open-weight-license | MLX, 32,78 GiB en disco |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | Referencia sin perdida | mistral-5-ecosystem-open-weight-license | HF, pesos originales (57,6 GiB) |
| v3 del mismo repo | 95B / 7B activos | 32K referido en checks | KL 0,0871, top-1 84,05 % | mistral-5-ecosystem-open-weight-license | MLX, mismo tamano que v4 |

No se dispone de comparativas frente a otros MoE del mismo rango (por ejemplo, variantes oficiales de Mistral o modelos NVIDIA Nemotron) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Mistral AI ni de NVIDIA; es una cuantizacion de terceros y la model card lo declara explicitamente.
- La licencia es `mistral-5-ecosystem-open-weight-license` (campo `license: other`). Hay que revisar el archivo `LICENSE.md` antes de uso comercial; las condiciones concretas no estan disponibles en el extracto.
- La cuantizacion introduce perdida medible: KL 0,0601 frente al modelo sin perdida, con 3 confident flips sobre 518 y 11,82 % de posiciones sin coincidencia top-1. No es intercambiable con el modelo base para tareas de muy alta precision.
- Solo funciona en Apple Silicon via MLX; no hay soporte GGUF, vLLM, TGI ni llama.cpp en este repo.
- La model card advierte de que v4 no se ha probado en un Mac fisico de 48 GB; las pruebas se hicieron en M4 Pro de 64 GB con limite artificial de 36 GiB, por lo que puede haber margen de memoria insuficiente en equipos reales de 48 GB.
- La puntuacion 4/8 en PRs multi-archivo indica que no es fiable para tareas de programacion complejas sin supervision humana.
- No se han publicado resultados de benchmarks estandar, por lo que la calidad absoluta en tareas generales no se puede comparar directamente con otros modelos.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, pero aplica el comportamiento estandar de un modelo de lenguaje cuantizado.
- El recuento de parametros 95B procede del nombre del modelo y no esta verificado, segun la propia metadata de Hugging Face.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-48GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime mlx-serve: https://github.com/botdevhq/mlx-serve
- Guia de instalacion y configuracion: https://bot.dev/local
- Guia de conexion de clientes: https://bot.dev/local#connect
- Tag v1: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-48GB/tree/v1
