# FujitsuPolycom/Hy4.1-Flash-220B-NVFP4-TP2-FLARE

## Resumen

Hy4.1-Flash-220B-NVFP4-TP2-FLARE es un empaquetado de inferencia multimodal (vision + texto + tool calling en paralelo y razonamiento con esfuerzo configurable) del modelo Tencent `Hy4.1-flash`, cuantizado en NVFP4 y preparado por FujitsuPolycom para ejecutarse en un par de 2x NVIDIA DGX Spark (GB10, `sm_121a`) sobre RoCEv2 directo de 2 carriles con ConnectX-7 200GbE. No es un modelo nuevo: es un core de runtime HyperFlare (`gb10-tp2-202701010012`) con particionado tensor-parallel de 2 GPUs, tablas Engram shardeadas de 16 cabezas, decodificacion especulativa adaptativa DFly2.1 con MTP=7 y decodificacion de vision SigLIP2.

El problema que resuelve es servir un modelo de aproximadamente 220.000 millones de parametros (indicado por el nombre del repositorio, aunque la model card no desglosa parametros totales ni activos) en hardware de escritorio con memoria unificada, manteniendo `VmSwap = 0 kB` y una cache KV de 43-44 GiB por par de Sparks (aproximadamente 5,5-5,7 millones de tokens). La relevancia es practica: demuestra que un modelo MoE multimodal de ese tamano puede servirse en 2 nodos GB10 con 229,28 tok/s agregados en rafagas de concurrencia 16 usando escalado a 4 Sparks con dos pares TP2.

La ficha se apoya en la model card del repositorio y en la informacion de Hugging Face; cualquier dato no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer con componentes MoE (inferidos de las tablas Engram de expertos y del etiquetado `dfly`), vision SigLIP2 `RowNewline` y decodificacion especulativa MTP |
| Parametros totales | 220B segun el nombre del repositorio; desglose no disponible en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; la cache KV verificada de 43-44 GiB por par equivale a ~5,5M-5,7M tokens agregados en servidor |
| Tipos de cuantizacion | NVFP4 (pesos y tablas Engram `NVFP4_E4M3_GLOBAL`), MXFP8 (KV de SWA, LM-head y activaciones densas del target), escalas de experto inline `csf` |
| Idiomas soportados | no disponible |
| Licencia | `tencent-hy-license-1.0` (campo `license: other`, fichero `LICENSE.md` en el repositorio) |
| Formato de pesos | Core propietario del runtime HyperFlare/`flare` (libreria `flare`); repositorio de 128,1 GB; no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El core combina un modelo base multimodal de Tencent (`tencent/Hy4.1-flash`) con una cuantizacion NVFP4 derivada (`timbuksu/Hy4.1-flash-NVFP4-FLARE-src`). Sobre esa base se aplican optimizaciones especificas de despliegue: prefill en bloques de 8192 tokens, decodificacion especulativa adaptativa DFly2.1 con `MTP=7` (opcion `--include-no-mtp`), tablas Engram de 16 cabezas en formato `NVFP4_E4M3_GLOBAL` repartidas en 16,60 GiB por Spark en RAM unificada, escalas de experto inline `csf`, precision MXFP8 para KV de atencion SWA, LM-head y activaciones densas del target, y vision SigLIP2 con `image-concurrency=4`.

El runtime usa tensor parallelism de grado 2 entre dos DGX Spark comunicados por Pure Mesh RoCEv2 de dos carriles (ConnectX-7 200GbE, sin `--roce-ring` ni `--roce-proxy`), con `--transfer-streams 16`, `--max-concurrency 32`, `--scheduler-policy balanced` y `--embedding-table-storage ram`. El arranque en caliente tarda unos 15-20 s; el primer arranque transfiere los shards del rank 1 por CX7 en unos 35 s. No hay informacion sobre el dataset de entrenamiento original, el numero de tokens, la composicion de datos ni sobre si se aplicaron RLHF o DPO: todo ello es no disponible.

## Capacidades

- Generacion de texto y razonamiento con nivel de esfuerzo configurable (la model card menciona `Effort::Xhigh` y `reasoning_effort="none"`).
- Procesamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con encoder de vision SigLIP2 y concurrencia de imagenes de 4.
- Tool calling en paralelo, mediante el parser de herramientas `HY_ARGUMENT_TAGS`.
- Decodificacion especulativa con MTP adaptativo, con verificacion adaptativa y hasta 7 tokens borrador.
- Ejecucion distribuida en dos GPUs con sharding de tablas de embeddings y de expertos en memoria unificada.
- Escalado a 4 Sparks mediante dos pares TP2 independientes con cache de prefijo compartida (Selene) y front-end `iris`.
- Idiomas soportados: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto en la misma sesion, lo que permite atender consultas con capturas de pantalla o productos fotografiados; la cache KV verificada de 43-44 GiB por par (~5,5M-5,7M tokens) sostiene conversaciones multi-turno muy largas y una concurrencia sostenida de 32 peticiones.
- Asistente de programacion en local: en las pruebas verificadas, la generacion de codigo Python en un flujo alcanza 70,97 tok/s con MTP=7 (105,67 tok/s con cache LRU) y Rust 64,66 tok/s (104,21 tok/s con RingBuf), frente a 32,39 y 32,48 tok/s sin especulacion; es un caso realista para entornos de desarrollo sin salida a la nube.
- Agentes con tool calling en paralelo: el parser `HY_ARGUMENT_TAGS` permite emitir varias llamadas a herramientas en una sola respuesta, util para orquestar APIs en pipelines de automatizacion.
- Procesamiento por lotes de imagenes y documentos: con `image-concurrency=4` y escalado a 4 Sparks con `iris` (`max_concurrency=64`) se pueden encolar tandas de imagen-texto con reparto de carga entre dos pares TP2.
- Razonamiento con esfuerzo variable: la configuracion `reasoning_effort` permite activar modos de pensamiento profundo (`Effort::Xhigh`) para tareas de analisis y desactivarlos (`none`) para respuestas rapidas de baja latencia.
- Servicio con cache de prefijo compartida: en despliegues de 4 Sparks, el pool Selene comparte prefijos entre pares; la model card verifica un 99,83 % de aciertos de cache (20.182 de 20.216 tokens) entre el par 2 y el par 1, lo que reduce el coste de prompt en cargas con prefijos repetidos.
- Entorno de investigacion sobre cuantizacion: el core sirve como banco de pruebas reproducible de NVFP4/MXFP8, escalado TP2 y decodificacion especulativa en GB10, con tiempos de arranque medidos de 15-20 s en caliente.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de inferencia en vivo sobre 2x DGX Spark GB10 con `--memory-limit=-6G` y `VmSwap = 0 kB`, a 512 tokens generados y `reasoning_effort="none"`.

| Carga | Temperatura | MTP=0 (tok/s) | MTP=7 adaptativo (tok/s) | Tokens confirmados por ronda | Aceleracion |
|---|---:|---:|---:|---:|---:|
| Prosa | 0,0 | 31,66 | 44,06 | 1,81 | 1,39x |
| Prosa | 0,9 | 31,65 | 38,92 | 1,49 | 1,23x |
| Codigo Python | 0,0 | 32,39 | 70,97 (LRU: 105,67) | 3,49 | 2,19x |
| Codigo Rust | 0,0 | 32,48 | 64,66 (RingBuf: 104,21) | 3,18 | 1,99x |

A escala de 4 Sparks con `iris` y `policy=soft-pd`: 229,28 tok/s agregados en rafaga `C=16`, equivalente a 21,89 tok/s medios por flujo, frente a 15,03 tok/s de un unico par en `C=16`. La presupuestacion de cache KV asciende a ~88,6 GiB de VRAM pura (11,35M tokens) en los cuatro nodos.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el repositorio pesa 128,1 GiB y se sirve en un par de DGX Spark con memoria unificada; la cache KV verificada ocupa 43-44 GiB por par, y las tablas Engram consumen 16,60 GiB por Spark en RAM unificada.
- GPU recomendadas: 2x NVIDIA DGX Spark con GB10 (`sm_121a`), enlazados por ConnectX-7 200GbE con RoCEv2 directo de dos carriles. Una configuracion de 4 Spark (dos pares TP2) eleva la cache a ~88,6 GiB.
- Consumer GPU: no disponible; el core esta preparado exclusivamente para el perfil Blackwell GB10 declarado en las etiquetas.
- Opciones de despliegue: runtime HyperFlare/`flare` (binario ARM64 `flare-linux-aarch64-roce` o compilacion desde `FujitsuPolycom/flare-local-inference@hy41-tp2-spark`); incluye scripts de arranque por rango, rendezvous en el puerto 29962 y fichero de claves de publisher. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 44,06 tok/s en prosa y hasta 70,97 tok/s en codigo Python en un solo flujo con MTP=7; 229,28 tok/s agregados en 4 Sparks con concurrencia 16; arranque en caliente de 15-20 s y primer arranque de ~35 s.
- Requisitos adicionales: `ulimit -l unlimited` recomendado en ambos Sparks y fichero de token de rendezvous para autenticacion multi-host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-220B-NVFP4-TP2-FLARE | 220B (total, segun repositorio) | no disponible | 44,06 tok/s prosa, 70,97 tok/s codigo Python (C=1, verificado) | tencent-hy-license-1.0 | Hugging Face, 0 descargas y 0 likes en la fecha de consulta |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | no disponible | tencent-hy-license-1.0 | Hugging Face |
| timbuksu/Hy4.1-flash-NVFP4-FLARE-src | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otra familia; la comparativa queda limitada a los derivados directos del mismo modelo base.

## Limitaciones y advertencias

- El core exige un binario preview de `flare` no publicado en el repositorio oficial `NVIDIA/hyperflare-inference`, con ABI RoCE-16 y soporte especifico de tablas Engram particionadas de 16 cabezas, parser `HY_ARGUMENT_TAGS`, vision `RowNewline` y `Effort::Xhigh`. Sin el, el modelo no arranca.
- Funciona unicamente en GB10 (`sm_121a`) con un par de DGX Spark enlazados por RoCEv2 directo; no debe pasarse `--roce-ring` ni `--roce-proxy`.
- La licencia `tencent-hy-license-1.0` es de tipo propietario; no se detallan en el repositorio las condiciones de uso comercial, que deben revisarse en `LICENSE.md`.
- No se documentan los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los benchmarks publicados miden rendimiento, no calidad de las respuestas.
- Los datos de especulacion (motores borrador MTP) pueden degradar la calidad o la coherencia en tareas con salida muy sensible; el sistema usa verificacion adaptativa, pero no se publican metricas de fidelidad.
- No hay datos sobre el dataset de entrenamiento, capacidades de agente multi-paso validadas ni evaluacion de seguridad.
- Un solo par TP2 no sostiene la concurrencia de 64 del front-end `iris`; para ese nivel se requiere el montaje de 4 Sparks con cache de prefijo compartida.
- El repositorio no tiene descargas ni likes registrados y la model card no incluye resultados de benchmarks academicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FujitsuPolycom/Hy4.1-Flash-220B-NVFP4-TP2-FLARE
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Fuente de cuantizacion NVFP4: https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE-src
- Runtime HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Release preview `hy41-tp2-spark-preview`: https://github.com/FujitsuPolycom/flare-local-inference/releases/tag/hy41-tp2-spark-preview
- Rama de compilacion: https://github.com/FujitsuPolycom/flare-local-inference/tree/hy41-tp2-spark
- Recetas: https://github.com/FujitsuPolycom/hyperflare-recipes/tree/hy41-tp2-spark
- FlashInfer `b12x`: https://github.com/FujitsuPolycom/flashinfer/tree/hy41-tp2-base
