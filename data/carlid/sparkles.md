# carlid/Sparkles

## Resumen

Sparkles es un repositorio de checkpoints cuantizados de `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token, publicado por el usuario `carlid`. El objetivo no es crear un modelo nuevo, sino ofrecer pesos pre-cuantizados en formato `Q4GB10` (mezcla de NVFP4 y FP8) optimizados para el motor de inferencia propio `devteapot/Sparkles`, escrito en CUDA 13.5 para la arquitectura Blackwell y, en concreto, para el NVIDIA DGX Spark (GB10, `sm_121a`, 128 GB de LPDDR5X unificada).

La relevancia de este repositorio es de ingenieria: frente a cuantizaciones externas que solo comprimen los expertos MoE enrutados y dejan las capas densas en BF16, Sparkles cuantiza tambien las proyecciones densas de GDN, QSA, expertos compartidos, Hyper-Connections y `lm_head`, manteniendo tres rutas criticas en FP8 por filas. Segun la model card, esto reduce el trafico activo de DRAM por token de entre 5,27 y 5,71 GB a 2,41 GB, es decir, unas 2,2 veces menos, con un pico de asignacion de GPU de unos 44 GB en el checkpoint de referencia.

El repositorio ocupa 64,3 GB e incluye cinco variantes (`Recipe B+ v2 (H2)`, `Recipe B+ v3 (H3)`, `Recipe B+ v1`, `Recipe B` y `Recipe C`), todas de 20 a 21 GB por fichero, mas una tabla PLE externa de 20,48B parametros que se carga aparte. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivada de Qwen4-35B-A3B, con capas GDN (recurrentes contractivas), QSA (atencion con indexer), Hyper-Connections de 4 flujos y capa MTP integrada para decodificacion especulativa |
| Parametros totales | 35B en el modelo base (32,21B en expertos enrutados, 125,8M en expertos compartidos, 503,3M en GDN, 251,7M en QSA, 339,7M en Hyper-Connections, 508,6M en `lm_head`, 858,6M en MTP, mas 20,48B en la tabla PLE externa) |
| Parametros activos | Aproximadamente 3B en el modelo base (1,01B activos en expertos enrutados) |
| Longitud de contexto | Hasta 1M tokens verificados en la model card (pruebas reales de 1M y 1,44M con servidor paginado); `--max-ctx 32768` como configuracion reducida |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, proyecciones seleccionadas), FP8_ROW (rutas criticas), BF16/F32 (controles, embeddings, routers, normas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros propietarios `.q4gb10` de un solo archivo; tabla PLE en safetensors del modelo base o en `qwen4_ple_fp8.bin` pre-generado |

## Arquitectura y entrenamiento

Sparkles no entrena un modelo desde cero: es una cuantizacion post-entrenamiento de `Qwen/Qwen4-35B-A3B`. La arquitectura subyacente combina capas MoE con expertos enrutados y compartidos, capas GDN (recurrentes con estado contractivo de 30 capas), capas QSA con proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` mas un indexer, Hyper-Connections de 4 flujos residuales y una capa MTP integrada para drafting especulativo. El modelo base incluye ademas una tabla PLE de n-gramas de 20,48B parametros que Sparkles mantiene externa mediante el flag `Q4GB10_HFLAG_PLE_EXTERNAL`.

La innovacion tecnica esta en la receta de cuantizacion. `Recipe B+ v2 (H2)` usa GPTQ denso NVFP4 con escalas block-16 UE4M3 en orden de barrido `128x4` para cuBLASLt, Hessian de activaciones y Cholesky inverso por bloques de 16; la model card reporta KL de 0,1367 (pm1) y 0,0966 (pm2), 95,54% top-1 y 100,0% top-5. `Recipe B+ v3 (H3)` anade Hessian equilibrado a 131K, descenso por coordenadas en bloques de 16 y GPTQ MoE con reduccion EB en `L00..L07`, con KL de 0,1513 en 3.072 tokens de seis dominios. La tabla PLE se puede pre-cocer en FP8 (`--save-ple-fp8`) y cargar en caliente en unos 2,8 s, ahorrando 20 GiB de RAM unificada con paridad `0.000e+00`. No se documenta en la informacion disponible si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto verificada de hasta 1M tokens.
- Razonamiento multi-paso y modo de pensamiento del modelo base (etiquetas think), no documentado de forma explicita en esta model card.
- Generacion de codigo: la model card reporta pruebas de servidor OpenCode con 45/45 casos en cuatro niveles y decodificacion de 164,7 tok/s en `c1` y 444,2 tok/s en `c4` con 400 tokens de codigo.
- Generacion de JSON estructurado: 784,3 tok/s en `c4` con el checkpoint `Recipe B+ v2`.
- Decodificacion especulativa mediante la capa MTP integrada (`--mtp 1`), con grafo unico en `c1` y modo paginado por lotes en `c2..c16`.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card.
- Capacidades de agente: la model card menciona pruebas de servidor OpenCode con 45/45 casos, lo que sugiere uso agentico, aunque no se detalla el protocolo.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Servicio de codigo asistido en local sobre DGX Spark: el checkpoint `Recipe B+ v2` sirve peticiones OpenCode con 45/45 casos en cuatro niveles y decodificacion de 164,7 tok/s en `c1`, lo que permite ejecutar un asistente de programacion autonomo en una sola maquina sin GPU de datacenter.
- Generacion de JSON estructurado a alto rendimiento: con 784,3 tok/s en `c4` y 400 tokens de salida, es adecuado para pipelines de extraccion de datos o rellenado de formularios donde la latencia importa.
- Analisis de repositorios o documentos largos: la ventana verificada de 1M tokens permite pasar un repositorio completo o un corpus documental extenso en una sola peticion, con picos de memoria de 54,6 GB en CLI `c8192` y 60,56 GB en servidor `c32`.
- Razonamiento por lotes en un solo servidor: el modo paginado `c2..c16` con MTP permite atender varias conversaciones concurrentes con decodificacion especulativa, util para un backend interno de chat o de resumen.
- Despliegue en entornos con memoria unificada: al reducir el trafico activo por token a 2,41 GB, el modelo cabe en los 128 GB de LPDDR5X del GB10 con margen para el servidor y el sistema operativo, algo inviable con pesos BF16 completos.
- Evaluacion comparativa de recetas de cuantizacion: el repositorio incluye cinco recetas con metricas KL, top-1 y throughput documentadas, lo que sirve como banco de pruebas para investigar el impacto de NVFP4 frente a FP8 en modelos MoE.
- Prototipado de agentes con decodificacion especulativa: la capa MTP integrada y los modos `c1` y `c4` permiten medir el beneficio del drafting en flujos agenticos antes de llevarlos a produccion.

## Benchmarks y rendimiento

La model card incluye metricas de calidad de cuantizacion y de rendimiento del motor, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks academicos en la informacion disponible.

| Metrica | `Recipe B+ v2 (H2)` | `Recipe B+ v3 (H3)` | `Recipe B+ v1` | `Recipe B` | `Recipe C` |
|---|---|---|---|---|---|
| Tamano del fichero | 21 GB | 21 GB | 21 GB | 20 GB | 21 GB |
| KL (pm1 / pm2) | 0,1367 / 0,0966 | 0,1513 (3.072 tok, 6 dominios) | 0,2568 | No disponible | 0,121 |
| Top-1 / top-5 | 95,54% / 100,0% | No disponible | 88,39% / no disponible | No disponible | No disponible |
| Decodificacion `c1` | 81,6 tok/s | 81,1 tok/s | 79,3 tok/s | 86,7 tok/s | 70,0 tok/s |
| Decodificacion `mtp=1` | No aplica / 154,6 CLI 6p | No aplica / 152,0 CLI 6p | 97,3 tok/s | 108,8 tok/s | 97,2 tok/s |
| Decodificacion `c4` (400t code) | 444,2 tok/s | 346,8 tok/s | 453,4 tok/s NVFP4 | No disponible | No disponible |
| Prefill 1M | 7,74K tok/s | No disponible | No disponible | No disponible | No disponible |
| Pico de asignacion de GPU | 44,3 GB (54,6 GB a 1M CLI, 60,56 GB a 1M/c32) | 44,3 GB | 43,6 GB (52,1 GB a 1M CLI, 57,40 GB a 1,44M paged) | 43,3 GB (47,24 GB a c32) | 66,4 GB con PLE BF16 |
| Checks de integridad | 1046/1046 CRC32, 7/7 + 32K DF2 + 1M `M9X4V7KP`, 7,74K 1M prefill, 10,13K ragged `c4x2K`, 45/45 OpenCode | 1046/1046 CRC32, 7/7 + 3/3 needles | 7/7 + 1M needle, 191,9 s 1M OpenCode `seed=42` | No disponible | No disponible |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 43,3 a 44,3 GB de pico de asignacion de GPU para los checkpoints `Recipe B+` y `Recipe B` con `--ple-fp8-file --indexer-fp8`; 66,4 GB en `Recipe C` si la tabla PLE se mantiene en BF16. En contexto de 1M el pico sube a 54,6 GB en CLI y 60,56 GB en servidor con `c32`.
- GPU recomendadas: NVIDIA DGX Spark (GB10, `sm_121a`, 128 GB LPDDR5X) es el objetivo declarado y el unico entorno validado en la model card. La arquitectura Blackwell y CUDA 13.5 son requisitos del motor.
- Compatibilidad con GPU de consumo: no disponible. El motor esta escrito para Blackwell y no se documenta soporte para RTX 4090, RTX 5090 u otras GPU consumer.
- Opciones de despliegue: el motor propietario `devteapot/Sparkles` (repositorio GitHub) con servidor OpenAI-compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 81,6 tok/s en `c1` y 444,2 tok/s en `c4` con 400 tokens de codigo para `Recipe B+ v2`; 86,7 tok/s en `Recipe B`; prefill de 7,74K tok/s en 1M tokens; carga en caliente de la tabla PLE FP8 en unos 2,8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `carlid/Sparkles` (`Q4GB10` sobre Qwen4-35B-A3B) | 35B totales / ~3B activos | Hasta 1M verificado | NVFP4 + FP8_ROW + BF16/F32 | 81,6 tok/s `c1`, 444,2 tok/s `c4`, KL 0,1367 | Apache 2.0 | Hugging Face, motor Sparkles |
| `RadixArk/Qwen4-35B-A3B-NVFP4` | 35B totales / ~3B activos | No disponible | Solo expertos MoE en NVFP4, densas en BF16 | No disponible | No disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B-FP8` | 35B totales / ~3B activos | No disponible | Solo expertos MoE en FP8, densas en BF16 | No disponible | No disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / ~3B activos | No disponible | BF16 | No disponible | No disponible | Hugging Face |

La diferencia clave frente a las alternativas externas es que Sparkles cuantiza tambien las capas densas (GDN, QSA, expertos compartidos, Hyper-Connections y `lm_head`), lo que reduce el trafico activo por token de 5,27-5,71 GB a 2,41 GB. No se dispone de datos de rendimiento de las alternativas para comparar throughput.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al derivar de Qwen4-35B-A3B hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluado en la model card; las metricas reportadas son de calidad de cuantizacion (KL, top-1, top-5) y de pruebas de servidor, no de veracidad.
- Limitaciones de contexto o idioma: el contexto maximo verificado es de 1M tokens, pero el pico de memoria sube a 60,56 GB en servidor `c32`; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion; las licencias del modelo base y de los componentes derivados deben verificarse por separado.
- Dependencia de hardware: el motor requiere arquitectura Blackwell (`sm_121a`) y CUDA 13.5; no hay soporte documentado para GPU consumer ni para otros backends.
- Dependencia de software: los checkpoints solo son legibles por el motor `devteapot/Sparkles`; no son compatibles con vLLM, llama.cpp ni transformers sin conversion.
- Complejidad operativa: la tabla PLE externa de 20,48B parametros debe cargarse desde los safetensors del modelo base o pre-cocerse en FP8; omitirla incrementa el uso de memoria en unos 20 GiB.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y las pruebas reportadas son de un unico entorno (`spark-2b4e`) con `compute-sanitizer` v1.3.0; no hay evidencia de despliegue en produccion a escala.
- Riesgo de cuantizacion: `Recipe B+ v1` reporta KL 0,2568 y 88,39% top-1, frente a 0,1367 y 95,54% de `Recipe B+ v2`; elegir una receta incorrecta degrada la calidad de forma medible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/carlid/Sparkles
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia `devteapot/Sparkles`: https://github.com/devteapot/Sparkles
- Checkpoint NVFP4 externo de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Checkpoint FP8 externo de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
