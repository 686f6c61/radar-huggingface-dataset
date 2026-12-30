# JMNI-Labs/Muse-Glimmer-1.5-30B-Superalloy

## Resumen

Muse-Glimmer-1.5-30B-Superalloy es un "ingot" de Superalloy, un formato de distribucion firmado y listo para produccion, generado por JMNI-Labs a partir de `meta-models/Muse-Glimmer-1.5-30B` y su modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant`. El pack combina el modelo principal de 30B con el asistente de 5 capas para habilitar decodificacion especulativa integrada, todo compilado especificamente para Apple Silicon (M5 Ultra con 96 GB o mas de memoria unificada, macOS 27.x).

El artefacto principal emplea cuantizacion W8A8 (pesos y activaciones en 8 bits) con una huella de 29,97 GiB de pesos, carga en frio de aproximadamente 8 segundos y una ventana de contexto maxima de 1M tokens, con capacidad para 5,52M tokens de KV en FP8 en configuracion de 74 GB de limite de memoria. Existe ademas una variante de 4 bits (NVFP4-QAD v2) de 19,73 GiB en la rama `nvfp4-qad` del repositorio.

Su relevancia actual radica en que permite servir un modelo de 30B con contexto de un millon de tokens y concurrencia de hasta 32 flujos sobre un unico Mac Studio M5 Ultra, con rendimiento agregado de 859-917 tok/s a C=32 y una retencion del 92,6% de la velocidad de decodificacion entre 8K y 128K de contexto. La licencia Apache 2.0 facilita su uso comercial, aunque el despliegue esta limitado al runtime Superalloy y a hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Muse-Glimmer-1.5-30B) con asistente especulativo de 5 capas; detalles arquitectonicos del modelo base no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | W8A8 (int8, build principal); NVFP4-QAD v2 de 4 bits (rama `nvfp4-qad`); KV cache en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (`LICENSE.md`) |
| Formato de pesos | Ingot de Superalloy (safetensors etiquetado en Hugging Face); repo de 52,6 GB |

## Arquitectura y entrenamiento

El paquete publicado no es un entrenamiento propio de JMNI-Labs, sino una compilacion firmada ("ingot") de dos modelos de meta-models: el modelo base `Muse-Glimmer-1.5-30B` y su asistente `Muse-Glimmer-1.5-30B-assistant`. La innovacion principal reside en el runtime Superalloy, orientado a Apple Silicon, que integra un asistente especulativo de 5 capas para acelerar la decodificacion mediante decodificacion especulativa y soporta hasta C=32 flujos concurrentes con KV cache en FP8 gestionada por memoria.

El ingot principal cuantiza pesos y activaciones a 8 bits (W8A8), reduciendo la huella a 29,97 GiB, mientras que la rama alternativa `nvfp4-qad` ofrece un build de 4 bits (QAD v2) de 19,73 GiB. La carga en frio del W8A8 es de unos 8 segundos sin crecimiento de swap medido (0,00 MB). No se han publicado datos sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en dominios de prosa, negocios, STEM y programacion (los benchmarks de decodificacion cubren explicitamente esas cuatro categorias).
- Razonamiento de contexto muy largo: ventana de 1M tokens con 5,52M tokens de KV en FP8 en el build W8A8 (7,62M en NVFP4-QAD v2).
- Decodificacion especulativa integrada mediante asistente de 5 capas.
- Servicio concurrente multiusuario de hasta 32 flujos simultaneos.
- Capacidades del modelo base (tool calling, agentes, vision, thinking mode) no disponibles en la informacion proporcionada; la model card no las documenta para este ingot.
- Soporte multilingue no disponible.
- Compatibilidad con el runtime Superalloy, que expone un servidor HTTP local con opciones de limite de memoria y concurrencia.

## Casos de uso

- Analisis de documentos extensos (informes legales, manuals tecnicos, libros completos): la ventana de 1M tokens y la alta retencion de velocidad en contexto profundo (97,6 tok/s a 128K, 92,6% respecto a 8K) permiten procesar documentos enteros sin troceado ni tecnicas de RAG complejas.
- Asistentes de programacion sobre repositorios completos: con 1M de contexto el modelo puede recibir un arbol de codigo amplio en una sola pasada; en el benchmark de categoria Coding alcanza 176,0 tok/s en regimen C=1.
- Servidores de chatbots para equipos pequenos en entorno local: a C=8 sostenido entrega 462-521 tok/s agregados (57,8-65,1 tok/s por peticion), suficiente para equipos de trabajo sin depender de la nube.
- Generacion con latencia reducida en escritorio: TTFT de 92-101 ms con prefijo caliente y 12,7-15,3x de aceleracion por decodificacion especulativa en entradas de 4K.
- Inferencia en borde o sin conectividad: el build NVFP4-QAD v2 de 19,73 GiB con 7,62M tokens de KV cabe en un Mac Studio de 96 GB, permitiendo despliegue completamente local con datos sensibles.
- Procesamiento por lotes en estaciones de trabajo Apple Silicon: a C=32 el modelo sostiene 859-917 tok/s agregados con W8A8 (hasta 1.148 tok/s con NVFP4-QAD v2), adecuado para pipelines de extraccion y resumen masivos.
- Validacion de coherencia en contextos muy largos: las pruebas needle-checksum (4/4) y estonia con ~135K de contexto (4/4) muestran que el modelo mantiene la informacion enterrada en ventanas largas.

## Benchmarks y rendimiento

Rendimiento en un Mac Studio M5 Ultra de 96 GB con `--memory-limit 74G`:

| Metrica | Valor |
|---|---:|
| Prefill en frio a 8K | 3.700 tok/s (TTFT 2,20 s) |
| Prefill en frio a 128K | 2.621 tok/s (TTFT 50,0 s) |
| Decodificacion en contexto profundo C=1 (8K) | 105,4 tok/s |
| Decodificacion en contexto profundo C=1 (128K) | 97,6 tok/s (retencion 92,6%) |
| TTFT con prefijo caliente a 4K | 92-101 ms |
| Decodificacion C=1 (Prose / Business / STEM / Coding) | 113,5 / 151,7 / 126,5 / 176,0 tok/s |
| Agregado C=4 sostenido (W8A8) | 267,3-323,5 tok/s |
| Agregado C=8 sostenido (W8A8) | 462,2-520,8 tok/s |
| Agregado C=16 sostenido (W8A8) | 602,5-633,1 tok/s |
| Agregado C=32 sostenido (W8A8) | 859,3-860,9 tok/s |
| Agregado C=32 overlap (W8A8) | 888,1-917,1 tok/s |
| Agregado C=32 sostenido (NVFP4-QAD v2) | 991,7-1.066,6 tok/s |
| Agregado C=32 overlap (NVFP4-QAD v2) | 1.118,4-1.148,3 tok/s |

Sanity evals publicados:

| Eval | Resultado |
|---|---|
| needle-checksum | 4/4 (100%, 12,2 s) |
| lavd | 1/2 (50%) en el build actual con tope de 16K tokens; 2/2 en el build anterior |
| estonia (~135K de contexto) | 4/4 (100%) |
| hotel | 100% finalizado |

Comparativa publicada 1x Apple M5 Ultra vs 2x NVIDIA DGX Spark (GB10 TP=2):

| Metrica | 1x M5 Ultra | 2x DGX Spark | Delta |
|---|---:|---:|---:|
| Huella de pesos | 29,97 GiB (W8A8) / 19,73 GiB (NVFP4-QAD v2) | 25,66 GiB almacenados | No disponible |
| Arranque en frio | ~8 s | 21,8 s | ~2,7x mas rapido |
| Ancho de banda de memoria | ~1,12 TB/s | ~546 GB/s | ~2,0x |
| KV FP8 viva | 5,52M (W8A8) / 7,62M (NVFP4-QAD v2) | 30,56M solo VRAM | 4,01x GB10 |
| Agregado C=4 | W8A8 267,3-323,5; NVFP4-QAD v2 342,9-384,7 tok/s | 141,5 tok/s | M5 Ultra mas rapido |
| Agregado C=32 | W8A8 859,3-860,9; NVFP4-QAD v2 991,7-1.066,6 tok/s | 610,4 (post-TTFT) / 509,9 (wall) | 1,88x post / 2,25x wall (NVFP4-QAD v2) |

No hay datos de benchmarks estandar de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La nota de equidad del autor indica que la comparativa usa los mismos pesos NVFP4-QAD en ambos brazos, que el build DG10 incluye Vision de 50 capas activada y un sidecar de steering, y que los builds de M5 Ultra son solo texto dentro de `--memory-limit 74G`.

## Requisitos de hardware

- Hardware objetivo oficial: Apple Silicon M5 Ultra con 96 GB o mas de memoria unificada y macOS 27.x. No se documenta soporte para CUDA, ROCm ni CPU x86.
- Huella de pesos: 29,97 GiB en W8A8; 19,73 GiB en NVFP4-QAD v2.
- KV cache: 5,52M tokens FP8 en W8A8 y 7,62M en NVFP4-QAD v2 con `--memory-limit 74G` en un Mac de 96 GB. Para un millon de tokens de contexto completo no se indica el limite exacto de memoria.
- No cabe, en la configuracion publicada, en GPUs de consumo tipo RTX 4090 (24 GB): el build mas ligero son 19,73 GiB solo de pesos, pero el runtime requerido es Superalloy sobre Apple Silicon, no llama.cpp ni vLLM.
- Opciones de despliegue: exclusivamente el runtime Superalloy. El comando publicado es `superalloy run . --trust-file ./publisher.json --host 127.0.0.1 --port 8000 --memory-limit 74G --kv-cache-limit memory --max-concurrency 32`. No se documenta integracion con Ollama, TGI, vLLM ni llama.cpp.
- Latencia medida: TTFT 92-101 ms con prefijo caliente a 4K; ITL p95 de 38,4-38,7 ms en C=1 y 34,9-35,0 ms en C=32 sostenido.
- Throughput: 113,5-176,0 tok/s por peticion en C=1 y hasta 917,1 tok/s agregados (W8A8) o 1.148,3 tok/s (NVFP4-QAD v2) en C=32.
- Carga en frio: ~8 s sin crecimiento de swap (0,00 MB medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponible |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Superalloy (W8A8) | 30B | 1M tokens | 859-917 tok/s agregado C=32 en M5 Ultra; decodificacion 97,6-176,0 tok/s C=1 segun regimen | Apache 2.0 | Hugging Face + Superalloy (solo Apple Silicon) |
| Muse-Glimmer-1.5-30B-Superalloy (NVFP4-QAD v2) | 30B | 1M tokens | 991,7-1.148,3 tok/s agregado C=32; huella 19,73 GiB | Apache 2.0 | Rama `nvfp4-qad` del mismo repo |
| 2x NVIDIA DGX Spark (GB10 TP=2, build comparable) | No disponible | No disponible | 509,9-610,4 tok/s agregado C=32; arranque 21,8 s | No disponible | Referencia en la propia model card |
| Muse-Glimmer-1.5-30B (modelo base) | 30B | 1M tokens (heredado) | No disponible | Apache 2.0 (segun el ingot) | Hugging Face |

No se dispone de comparativas publicadas con modelos de 30B de otros fabricantes (Llama, Qwen, Mistral) ni con build estandar de llama.cpp o vLLM, ya que la model card solo mide frente al par de DGX Spark.

## Limitaciones y advertencias

- Hardware restringido: el ingot solo esta compilado para Apple Silicon (M5 Ultra, 96 GB+ UMA, macOS 27.x); no hay builds para NVIDIA, AMD ni x86.
- Cautividad de runtime: requiere el runtime Superalloy y un `publisher.json` de confianza; no es compatible con vLLM, llama.cpp, OLlama ni TGI segun la informacion disponible.
- La comparativa contra 2x DGX Spark no es estrictamente homogenea: el brazo GB10 incluye Vision de 50 capas y un sidecar de steering, y los builds de M5 Ultra son solo texto, lo que puede favorecer relativamente a uno u otro brazo.
- Eval `lavd` en regresion: el build actual obtiene 1/2 (50%) por truncamiento a 16.384 tokens, frente al 2/2 del build anterior; conviene verificar la longitud de salida en tareas que requieran respuestas largas.
- No se publican tamanos de entrenamiento, composicion del dataset, idiomas soportados ni si hubo RLHF/DPO; el riesgo de alucinacion y los sesgos heredados del modelo base no estan documentados.
- El recuento de parametros de 30B proviene del nombre y esta marcado como no verificado en la ficha de Hugging Face; no debe usarse para inferir VRAM de forma independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha (creado el 27 de diciembre de 2026), sin adopcion publica que permita contrastar las cifras de rendimiento.
- Aunque la licencia Apache 2.0 permite uso comercial, la dependencia del modelo base y del proyecto Superalloy puede introducir condiciones adicionales en los repositorios upstream que deben revisarse antes de produccion.
- La variante NVFP4-QAD v2 es de solo 4 bits, por lo que puede sufrir mayor degradacion de calidad que el build W8A8; no se han publicado comparativas de calidad entre ambos.

## Enlaces

- Hugging Face (repo principal W8A8): https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Superalloy
- Rama NVFP4-QAD v2: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Superalloy/tree/nvfp4-qad
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio Superalloy: https://github.com/nero-/superalloy
- Grafica W8A8 vs NVFP4-QAD v2 (M5 Ultra): `benchmark_w8a8_vs_nvfp4_qad_m5u.png` en el repositorio del modelo
- Grafica M5 Ultra vs 2x DGX Spark: `benchmark_m5u_vs_2x_gb10_tp2.png` en el repositorio del modelo
