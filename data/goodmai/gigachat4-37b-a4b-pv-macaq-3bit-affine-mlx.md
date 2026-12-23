# goodmai/GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX

## Resumen

GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX es una cuantizacion de 3 bits del modelo GigaChat4-37B-A4B en formato MLX, publicada por el usuario goodmai y orientada a ejecucion en Apple Silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 37B parametros totales y aproximadamente 4B parametros activos, segun indica el propio nombre del checkpoint. Esta version aplica la tecnica PV-MACaQ (block-64 Walsh-Hadamard rotation, normalizacion pre_scale, barrido de clipping MSE, pulido V-step y refit por minimos cuadrados) para reducir el peso del checkpoint a 18,2 GB en 24 shards.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo MoE de 37B en un equipo de consumo con Apple Silicon (M4 Pro de 24 GB) mediante streaming desde SSD y un cabezal de decodificacion especulativa integrado (DFlash2), alcanzando 26,33 tok/s en decodificacion con una tasa de aceptacion de borradores del 70,2%. Es, por tanto, un ejemplo practico de cuantizacion agresiva combinada con tecnicas de aceleracion de inferencia para hardware de gama alta de consumo.

No se dispone de informacion publicada sobre la arquitectura detallada del modelo base, los datos de entrenamiento ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun el nombre del checkpoint (37B-A4B) |
| Parametros totales | 37B (segun el nombre del checkpoint; no verificado en la model card) |
| Parametros activos | Aproximadamente 4B (segun el nombre del checkpoint; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit routed con PV-MACaQ (4,21 bpw de media); capas densas/GDN/shared expert a 4-bit PV-MACaQ (g64, WHT-64); embed y LM head a 6-bit affine (g64) |
| Idiomas soportados | No disponible |
| Licencia | Noncommercial License 1.0 (heredada del modelo base ai-sage/GigaChat4-37B-A4B-bf16) |
| Formato de pesos | MLX safetensors (24 shards, 18,2 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base `ai-sage/GigaChat4-37B-A4B-bf16`, que por su nomenclatura corresponde a un transformer de tipo mixture-of-experts con 37B parametros totales y unos 4B activos por token. La cuantizacion se realizo con PV-MACaQ, una tecnica que aplica una rotacion Walsh-Hadamard por bloques de 64, normalizacion `pre_scale = std^0.5` con media 1, barrido de clipping por MSE, pulido V-step de +-1 y un refit de `pre_scale` por minimos cuadrados. El resultado es un checkpoint de 3 bits enrutados con 4,21 bits por peso de media y un SQNR medio de 19,85 dB, frente a 18,68 dB de una cuantizacion affine RTN ingenua.

El checkpoint incluye ademas un cabezal de borrador especulativo DFlash2 (`dflash_draft`) integrado, que permite decodificacion especulativa con el flag `--mtp`. La model card reporta que las capas densas, GDN y shared expert se cuantizaron a 4 bits PV-MACaQ (g64, WHT-64), mientras que el embedding y el LM head se mantuvieron a 6 bits affine (g64). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y modo conversacional (pipeline_tag: text-generation, conversational).
- Razonamiento y generacion de codigo, inferidos de la categoria del modelo base; no hay evaluaciones publicadas en la informacion disponible.
- Soporte de tool calling: la model card verifica una llamada forzada a herramienta (`read_file("Package.swift")`) con respuesta HTTP 200.
- Soporte de agentes y razonamiento multi-paso: el servidor Basalt expone endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Decodificacion especulativa integrada mediante DFlash2 (`--mtp`), con verificacion de `shift_label` y del orden `attention_conv`/`mlp_conv`.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Apple Silicon: el modelo puede servirse en un M4 Pro de 24 GB mediante Basalt con streaming desde SSD, gestionando conversaciones multi-turno con un consumo de GPU pico de 9,7-11,1 GB. Es adecuado para entornos donde no se quiere depender de la nube.
- Agente de codigo con tool calling: la verificacion de llamadas a herramientas y la compatibilidad con MCP permiten integrar el modelo en flujos de agentes que leen ficheros, ejecutan comandos o consultan APIs locales, con la ventaja de que la decodificacion especulativa reduce la latencia en tareas de generacion larga.
- Prototipado de pipelines con API compatible con OpenAI y Anthropic: el servidor Basalt expone `/v1/*` y `/v1/messages`, lo que permite sustituir clientes existentes por un endpoint local sin reescribir el codigo de integracion.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar PV-MACaQ de 3 bits frente a affine RTN (19,85 dB frente a 18,68 dB de SQNR) y para medir el impacto de la decodificacion especulativa en throughput.
- Servicio de inferencia con presupuesto de memoria ajustado: con 18,2 GB de checkpoint y streaming desde SSD, es posible ejecutar un MoE de 37B en equipos con 24 GB de memoria unificada, algo inviable con el modelo en bf16.
- Investigacion sobre decodificacion especulativa: el cabezal DFlash2 integrado y las metricas de aceptacion (309/440 borradores aceptados) permiten estudiar el equilibrio entre tasa de aceptacion, lectura de SSD y latencia final.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento de inferencia (no de benchmarks de calidad como MMLU o HumanEval) en Apple M4 Pro de 24 GB con Basalt `764d80a`, cache de GPU de 6 GB y streaming desde SSD:

| Modo | Decode SLO (tok/s) | Ultima peticion (tok/s) | Prefill (tok/s) | Aceptacion de borradores | Lectura SSD | Fallos de cache | GPU pico | Estado |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Base (`--expert-cache-gb 6`) | 17,23 | 19,66 | 117,9 | — | 140,8 GB | 107.971 | 9,70 GB | 0 NaN, 0 sat, 24/24 |
| SIEVE + RoutePrior + PSR + RAM 2G | 19,23 | 15,97 | 119,6 | — | 75,1 GB | 50.353 | 9,84 GB | 0 NaN, 0 sat, 24/24 |
| SIEVE + RoutePrior + PSR + RAM 2G + `--mtp` | 26,33 | 35,76 | 124,2 | 309/440 (70,2%) | 57,4 GB | 74.207 | 11,08 GB | 0 NaN, 0 sat, 24/24 |

Verificaciones adicionales reportadas: coincidencia exacta greedy entre base 6G y 3G (245/245 tokens), acierto de cache de prefijo (`cached_tokens: 34`) y llamada forzada a herramienta con HTTP 200. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 18,2 GB; en la medicion con M4 Pro de 24 GB el pico de GPU fue de 9,70-11,08 GB con cache de expertos de 6 GB y streaming desde SSD.
- GPU recomendadas: Apple M4 Pro de 24 GB (medido); no hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Compatibilidad con GPU de consumo: disenado para Apple Silicon mediante MLX; no se reporta compatibilidad con CUDA.
- Opciones de despliegue: Basalt (Swift 6.4 / MLX) con `basalt serve --model goodmai/GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX --rest`, con soporte para OpenAI `/v1/*`, Anthropic `/v1/messages` y MCP (`basalt serve --mcp`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,23 tok/s en decodificacion base, hasta 26,33 tok/s con SIEVE + RoutePrior + PSR + RAM 2G + `--mtp`; prefill de 117,9-124,2 tok/s; ultima peticion hasta 35,76 tok/s con `--mtp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX | 37B totales / ~4B activos | No disponible | 26,33 tok/s decode en M4 Pro 24 GB (con `--mtp`) | Noncommercial License 1.0 | Hugging Face (MLX) |
| GigaChat4-37B-A4B-bf16 (modelo base) | 37B totales / ~4B activos | No disponible | No disponible | Noncommercial License 1.0 | Hugging Face |
| Alternativas MoE de ~30-40B en MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Licencia noncomercial: el checkpoint hereda la Noncommercial License 1.0 del modelo base `ai-sage/GigaChat4-37B-A4B-bf16`, por lo que no se permite uso comercial sin autorizacion expresa.
- Cuantizacion agresiva: 3 bits enrutados (4,21 bpw) implican una perdida de calidad frente al bf16 original; la model card solo verifica coincidencia greedy en 245 tokens, no una evaluacion exhaustiva de calidad.
- Dependencia de hardware: el formato MLX y el servidor Basalt estan orientados a Apple Silicon; no hay soporte reportado para CUDA ni para otros runtimes.
- Streaming desde SSD: el rendimiento medido depende de la lectura desde SSD (57,4-140,8 GB leidos) y de la cache de expertos; en discos mas lentos o con menos RAM el throughput caera.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas y contexto: no se dispone de informacion sobre idiomas soportados ni sobre la longitud de contexto efectiva.
- Estado del repositorio: 55 descargas y 0 likes en el momento de la consulta; el modelo se creo el 15 de diciembre de 2026 y se actualizo el 22 de diciembre de 2026, por lo que la validacion comunitaria es limitada.
- El recuento de parametros del checkpoint no esta verificado; el tamano de 37B-A4B proviene del nombre del modelo y no de metadatos confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/GigaChat4-37B-A4B-PV-MACaQ-3bit-Affine-MLX
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (`llms.txt`): https://bas-alt.vercel.app/llms.txt
- ModelScope Index (`goodmai/Basalt`): https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
