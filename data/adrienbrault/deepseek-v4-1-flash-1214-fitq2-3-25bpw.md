# AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw es una cuantizacion completa en formato FITQ 2.0 del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit @8108c1f4, pesos nativos MXFP4 + FP8), publicada por el usuario AdrienBrault. El objetivo es reducir la huella de memoria GPU del modelo base manteniendo la fidelidad de distribucion de salida, mediante un esquema de cuantizacion a 3,25 bits por peso (3,26 bpw reales) con tablas Engram en `int8row` y un paso posterior de healing (`fitq heal`) de escalas por fila.

El modelo base tiene 271.313.750.196 parametros segun los metadatos del Hub y un pipeline image-text-to-text, por lo que conserva capacidades de vision junto con generacion de texto y conversacion. La cuantizacion reduce los pesos de texto en GPU de 277,96 GiB (oficial) a 210,75 GiB, y el total en disco de 475,24 GiB a 422,18 GiB, lo que permite servirlo en 4x CMP 170HX con vLLM en tensor parallelism de 4.

Es relevante ahora porque demuestra que un modelo de mas de 270.000 millones de parametros puede ejecutarse en hardware de 80 GB por GPU (no H100/A100) con una perdida medida de perplexity de solo +0,05% frente a los pesos oficiales y un acuerdo Top-1 del 97,30%, publicando ademas recetas de despliegue reproducibles y verificables por hash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer multimodal con tablas Engram y drafter MTP); detalles internos no disponibles |
| Parametros totales | 271.313.750.196 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark evaluado incluye documentos de 4K y 16K tokens) |
| Tipos de cuantizacion | FITQ 2.0 a 3,25 bpw; tablas Engram en `int8row` (u8 + escala FP16 por fila); bloque de activacion A8 (block-128); etiqueta 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (65 shards, 422,18 GiB en disco; 48.920 tensores) |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente el proceso de cuantizacion, no el entrenamiento del modelo base. Se sabe que el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 se distribuye con pesos nativos MXFP4 + FP8, que incorpora un drafter MTP (`fq6`, 26,50 GiB), un componente de vision (0,34 GiB) y tablas Engram en las capas 1 y 14 (`layers.1.engram.embed.weight`, `layers.14.engram.embed.weight`) que se almacenan en RAM de host o NVMe.

La cuantizacion FITQ 2.0 a 3,25 bpw aplica `int8row` a las tablas Engram (shards 00064-00065) con u8 y escala FP16 por fila, logrando 43,04 / 43,06 dB de SNR y 0,999976 de similitud coseno frente a BF16 sin perdida. Tras la cuantizacion se aplica `fitq heal` sobre las escalas `s_row`, con un delta en disco de 0 bytes y una validacion held-out que mejora la KL de 0,009099 a 0,008714 (-4,24%). Los shards de pesos GPU (00001-00063) quedan identicos byte a byte tras el repack de Engram.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Capacidades multimodales de entrada imagen + texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: el autor reporta evaluacion especifica en dominios `agentic`, `code` y `stem`.
- Salidas estructuradas: dominio `structured` evaluado con 99,15% de acuerdo Top-1 respecto al modelo oficial.
- Tareas agenticas tipo SWE: dominio `agentic_swe` evaluado con 99,63% de acuerdo Top-1.
- Razonamiento en contexto largo: evaluacion con documentos de 16K tokens y posiciones 2K-16K.
- Decodificacion especulativa mediante drafter MTP incluido en el repositorio.
- Tool calling, function calling y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en produccion: al conservar el pipeline image-text-to-text y requerir 237,60 GiB de pesos en GPU (incluyendo vision y drafter MTP), puede desplegarse en 4x CMP 170HX con vLLM TP=4 para atender consultas sobre imagenes y texto sin necesidad de H100.
- Evaluacion de modelos cuantizados en investigacion: el repositorio incluye `eval_report.json`, `heal_report.json` y `engram_int8row_repack.json`, lo que permite reproducir la comparacion KL y PPL frente a los pesos oficiales MXFP4 + FP8 con el mismo protocolo.
- Generacion de codigo y salidas estructuradas en pipelines automatizados: los dominios `code` (98,92% Top-1) y `structured` (99,15% Top-1) muestran que la cuantizacion mantiene la distribucion del modelo oficial para tareas de codigo y JSON/salidas tipadas.
- Tareas agenticas de ingenieria de software: el dominio `agentic_swe` con 99,63% de acuerdo Top-1 y 0,00109 de KL indica que el modelo es apto para bucles de agente sobre repositorios cuando no se dispone de hardware de datacenter.
- Procesamiento de documentos largos: la evaluacion incluye 12 documentos de 16K tokens y flechas HC nulas en todas las posiciones 2K-16K, lo que permite usar el modelo para resumen o analisis de documentos extensos dentro de los limites de contexto no especificados.
- Despliegue en nodos con 256 GB de RAM: las tablas Engram `int8row` ocupan 184,54 GiB en host RAM (`92,27 GiB × 2`), lo que encaja en un nodo de 256 GB con almacenamiento NVMe para el resto del repositorio.
- Reproducibilidad y auditoria de artefactos: el manifest `fitq_manifest.json.sha256` y `fitq verify .` permiten verificar 48.920 tensores y 920.446.146 escalas FP32/FP16, util en entornos regulados.

## Benchmarks y rendimiento

Evaluacion `fitq eval` sobre 84 documentos no vistos (90.115 tokens puntuados, 8 dominios, bloques de 128, activacion A8, batch_size=1), frente a los pesos oficiales MXFP4 + FP8:

| Metrica | FITQ 2.0 2.60 bpw | FITQ 2.0 3.25 bpw (este repo) | Oficial MXFP4 + FP8 |
|---|---:|---:|---:|
| Pesos de texto en GPU | 168,56 GiB | 210,75 GiB | 277,96 GiB |
| Pesos totales en GPU (+vision +MTP) | 195,41 GiB | 237,60 GiB | 286,12 GiB |
| Tablas Engram en host | 138,76 GiB (`fq6`) | 184,54 GiB (`int8row`) | 189,13 GiB (`MXFP8`) |
| Tamano total en disco | 334,22 GiB | 422,18 GiB | 475,24 GiB |
| KL geometrica por dominio | 0,01146 | 0,00614 | 0,00000 |
| KL macro por dominio (8 dominios) | 0,01515 | 0,00808 | 0,00000 |
| KL forward agrupada | 0,01679 | 0,00903 | 0,00000 |
| KL reverse agrupada | 0,01702 | 0,00904 | 0,00000 |
| Acuerdo Top-1 / Top-5 | 96,26% / 99,93% | 97,30% / 99,97% | 100,0% / 100,0% |
| HC flips (p >= 0,90) | 14 / 58.771 (0,024%) | 5 / 58.768 (0,0085%) | 0 |
| Perplejidad | 1,979 (+0,25%) | 1,975 (+0,05%) | 1,974 |

Desglose por dominio (seleccion disponible):

| Dominio | Docs | Tokens | KL 3.25 bpw | RevKL | Top-1 | Top-5 | HC flips | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `structured` | 10 | 5.068 | 0,00247 | 0,00253 | 99,15% | 99,98% | 0 / 4.280 | -0,08% |
| `code` | 10 | 7.322 | 0,00255 | 0,00259 | 98,92% | 100,00% | 1 / 6.316 | -0,03% |
| `stem` | 10 | 17.092 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen agregado de razonamiento y codigo (`agentic`/`code`/`stem`): KL media 0,00418, con `agentic_swe` en 0,00109 y 99,63% Top-1. Resultados de MMLU, HumanEval o GSM8K: no disponibles en la informacion proporcionada.

## Requisitos de hardware

- Pesos de texto en GPU: 210,75 GiB; total GPU incluyendo vision (0,34 GiB) y drafter MTP `fq6` (26,50 GiB): 237,60 GiB.
- Tablas Engram en RAM de host: 184,54 GiB (`92,27 GiB × 2`), cómodamente dentro de 256 GB de RAM; pueden residir en NVMe.
- Almacenamiento en disco: 422,18 GiB en 65 shards.
- Hardware objetivo declarado: 4x CMP 170HX (SM80) con vLLM TP=4, imagen Docker GHCR lista para ejecutar y kernels FITQ 2.0 para SM80.
- Compatibilidad con GPU de consumo (RTX 4090 de 24 GB u otras): no disponible; el tamano de pesos (237,60 GiB en GPU) lo descarta en configuraciones de una o dos tarjetas de consumo.
- Opciones de despliegue: vLLM (TP=4 verificado en SM80); llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque el repositorio de despliegue menciona benchmarks incluidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos en disco | KL pooled vs oficial | Licencia |
|---|---|---|---|---:|---|
| AdrienBrault/FITQ2 3.25 bpw (este repo) | 271,3 B | no disponible | 422,18 GiB | 0,00903 | MIT |
| Morrowmake/FITQ2 2.60 bpw | no disponible | no disponible | 334,22 GiB | 0,01679 | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (oficial MXFP4 + FP8) | 271,3 B | no disponible | 475,24 GiB | referencia | no disponible |

Otras alternativas comparables de la misma categoria y tamano: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce deriva de distribucion medible: KL forward agrupada de 0,00903 y 5 HC flips con p >= 0,90 en 58.768 tokens evaluados; para tareas de alta sensibilidad conviene validar contra el modelo oficial.
- Las metricas de fidelidad se miden contra los pesos oficiales MXFP4 + FP8, no contra un modelo BF16 de referencia.
- El benchmark de evaluacion incluye solo 84 documentos y 8 dominios; los resultados por dominio (10 documentos cada uno) tienen poca muestra.
- No se especifican idiomas soportados ni longitud de contexto del modelo base en la informacion disponible.
- El autor indica que la evaluacion se hizo con batch_size=1 y activacion A8 block-128; el rendimiento en otros esquemas de activacion no esta documentado.
- Licencia MIT declarada en el repositorio, pero la licencia de los pesos del modelo base (deepseek-ai/DeepSeek-V4.1-Flash-1214) no se detalla en la informacion proporcionada; conviene verificar condiciones de uso comercial del base.
- La inferencia requiere un nodo con al menos 256 GB de RAM de host ademas de ~237,60 GiB de memoria GPU, lo que excluye despliegues en workstation convencionales.
- Los kernels SM80 son especificos de FITQ 2.0; el soporte en otras arquitecturas (SM90/Hopper) no esta documentado.
- El tamano de repo en el Hub (846,6 GB) es aproximadamente el doble de los 422,18 GiB de payload en disco, por lo que la descarga completa consume mas espacio del indicado en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ2-3.25bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit @8108c1f4)
- Comparador FITQ 2.0 2.60 bpw: https://huggingface.co/Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw
- Receta de despliegue y benchmarks (vLLM TP=4 en 4x CMP 170HX): https://github.com/adrienbrault/deepseek-v4.1-flash-4x-cmp170hx
- Artefactos de evaluacion en el repositorio: `eval_report.json`, `heal_report.json`, `engram_int8row_repack.json`, `fitq_manifest.json.sha256`, `assets/categories.png`, `assets/pareto.png`
