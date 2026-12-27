# balllvin/dory-2.0-DL-OBLITERATED-FITQ

## Resumen

Dory 2.0 Dynamic Looping OBLITERATED FITQ es una publicacion cuantizada del modelo de generacion de texto `balllvin/Dory2.0-4B-OBLITERATED`, un transformer "looped" de 4B de parametros con capacidad de reutilizar sus 24 capas intermedias centrales entre 1 y 4 veces por prompt. Se distribuye como un unico fichero `safetensors` de 3,17 GB a 5,05 bits por peso (bpw) mediante FITQ 2.0, e incorpora un router de bucle dinamico calibrado (`ContextEMADory2Router` v2) que decide por turno si aplicar K=1, K=2 o K=4 bucles. El autor es `balllvin` y la arquitectura base se etiqueta como relacionada con Nemotron.

El problema que resuelve es el coste computacional de los modelos de bucle fijo: ejecutar siempre K=4 multiplica el coste de decodificacion en turnos sencillos, mientras que fijar K=1 degrada tareas de codigo y tool calling. El router inspecciona la trayectoria de hidden states durante el prefill y elige la profundidad de bucle antes de empezar el decode, manteniendo la precision de K=4 en tareas dificiles y ahorrando computo en turnos faciles. El checkpoint esta ademas "abliterated" (eliminacion de rechazos) y cuantizado con rotaciones offline para KV cache `Q4_0`.

La relevancia actual radica en que combina tres tecnicas poco habituales en un unico peso popular: arquitectura de bucle dinamico, cuantizacion mixta guiada por Fisher (4 a 6 bits con capas sensibles preservadas en BF16) y un runtime propio en C11/Metal 4 optimizado para Apple Silicon. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle dinamico (looped transformer), 24 capas intermedias compartidas ejecutadas K veces (K=1 a K=4) |
| Parametros totales | 4B en la variante de nombre; 1.522.804.832 segun metadatos del Hub para este checkpoint cuantizado |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el router tiene un umbral `hard_pin_ctx_tokens=32768`, que sugiere soporte por encima de 32K tokens, sin confirmacion oficial) |
| Tipos de cuantizacion | FITQ 2.0 mixta a 5,05 bpw: `fq4` a `fq6`, `plain8` para `lm_head`, `int8row` para `embed_tokens`; 588 tensores sensibles preservados en BF16; KV cache en `Q4_0` o FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW-1.1 (etiquetada como `other`); el runtime `dory2-infer` es MIT |
| Formato de pesos | `safetensors` (un unico shard de 3,17 GB); router en `.d2rt` (FP16 y Q8) y metricas en JSON |
| Tamano del repositorio | 3,2 GB |
| Modelo base | `balllvin/Dory2.0-4B-OBLITERATED` |
| Runtime recomendado | `dory2-infer` (C11 + Metal 4, Apple Silicon) con servidor HTTP/SSE compatible con OpenAI |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo looped: las 24 capas intermedias se comparten y se ejecutan repetidamente entre K=1 y K=4 veces, de modo que el modelo adapta su profundidad efectiva por turno. La model card menciona tambien componentes de tipo `GDP` (`a_proj`, `b_proj`, `conv1d`, `A_log`, `dt_bias`) y decenas de tensores de `loop_conditioning`, `loop_conditioner.mlp`, `loop_seam` y `state_update`, lo que apunta a un mecanismo hibrido de condicionamiento de bucle y actualizacion de estado. La dimension `d_model=3072` se deduce del router v2.

El router `ContextEMADory2Router` v2 tiene `rank=64`, `ema_alpha=0.15`, `tail_window=32`, `tail_weight=0.65` y profundidades permitidas `[1, 2, 4]`, con umbrales calibrados `tau_12 = 2.450` y `tau_24 = 2.451` almacenados en la cabecera binaria de 80 bytes de los ficheros `.d2rt`. El checkpoint cuantizado usa cuantizacion Fisher-guided FITQ 2.0 y pliega rotaciones NoPE offline (`R_K`, `R_V`, con `R_1 = I`), lo que reduce la divergencia KL de la KV cache `Q4_0` en 1,77x sin kernel de rotacion en tiempo de ejecucion.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La variante base es "abliterated", es decir, se ha aplicado una tecnica de eliminacion de rechazos sobre los pesos base; la model card indica una tasa de rechazo del 5,0% frente al 100,0% del modelo base, con KL de 0,0092 respecto a los pesos base.

## Capacidades

- Generacion de texto conversacional en ingles con pipeline `text-generation`.
- Razonamiento y generacion de codigo: incluida en la evaluacion Slice 3 (Coding & Reasoning), con 93,8% (15/16) en modo dinamico y K=4.
- Tool calling y salida JSON estructurada: Slice 4 (JSON & Tool Calling) con 100,0% (14/14) en modo dinamico.
- Conversaciones multi-turno y preguntas de seguimiento: Slice 5 (Multi-Turn / Follow-Up) con 100,0% (14/14) en modo dinamico.
- Profundidad de computo adaptativa por turno mediante router de bucle dinamico (K=1, K=2 o K=4).
- Modo "thinking" natural: la evaluacion se midio con "natural thinking enabled" y sin recortes arbitrarios de tokens; la model card no detalla la sintaxis concreta del modo thinking.
- Eliminacion de rechazos: tasa de rechazo del 5,0% frente al 100,0% del modelo base, con 0,0% de falsos rechazos.
- No se declaran capacidades de vision, audio ni modalidades adicionales.

## Casos de uso

- Asistente de atencion al cliente en ingles con turnos variables: el router mantiene K=1 en consultas sencillas y sube a K=4 cuando detecta dificultad, con 100% de aciertos en la evaluacion multi-turno y sin incurrir siempre en coste de 4 bucles.
- Generacion de codigo y refactorizacion en pipelines de CI: la Slice 3 de codigo y razonamiento alcanza 93,8% con router frente a 87,5% con K=1 fijo, util para tareas que exigen precision moderada sin gastar siempre K=4.
- Integracion en agentes con tool calling y salida JSON: la Slice 4 obtiene 100% (14/14) con el router, adecuado para flujos de extraccion estructurada y llamadas a funciones encadenadas.
- Despliegue local en Apple Silicon con servidor OpenAI-compatible: `dory2-infer` expone HTTP/SSE con `--loops dynamic`, `--max-slots 16` y puerto configurable, lo que permite conectar clientes ya existentes del ecosistema OpenAI.
- Prototipado en equipos con portatil Mac y memoria unificada: el checkpoint de 3,17 GB cabe holgadamente en equipos con 64 GiB y ofrece 20,7 tok/s con concurrencia 1 en M5 Pro.
- Servicio de alto rendimiento por lotes en Mac Studio o equipos con memoria unificada amplia: hasta 180,4 tok/s agregados con concurrencia 24 en M5 Pro, util para procesado por lotes de prompts cortos.
- Entornos de investigacion sobre transformers con bucle y cuantizacion mixta: los ficheros `.d2rt` de router y las metricas de calibracion permiten reproducir y analizar la seleccion de profundidad por turno.

## Benchmarks y rendimiento

Evaluaciones del router v2 sobre FITQ 2.0 (5,05 bpw) en Apple M5 Pro (64 GiB de memoria unificada), con thinking natural y umbrales `tau_12 = 2.450`, `tau_24 = 2.451`:

| Slice de evaluacion | Items | K=1 fijo | Dinamico | K=4 fijo |
|---|---:|---:|---:|---:|
| Slice 3 (codigo y razonamiento) | 16 | 87,5% (14/16) | 93,8% (15/16) | 93,8% (15/16) |
| Slice 4 (JSON y tool calling) | 14 | 85,7% (12/14) | 100,0% (14/14) | 100,0% (14/14) |
| Slice 5 (multi-turno y seguimiento) | 14 | 100,0% (14/14) | 100,0% (14/14) | 100,0% (14/14) |

Metricas agregadas sobre 60 prompts emparejados:

| Metrica | Valor |
|---|---:|
| Recall de prompts que requieren K=4 | 6/6 (100%) |
| Regresiones (K=4 acierta, dinamico falla) | 0/49 (0,0%) |
| Cota superior LTT al 90% | 4,6% (0,0459) |

Fidelidad de cuantizacion frente a BF16:

| Conjunto de evaluacion | Profundidad | Modo | PPL (vs BF16) | KL vs BF16 | Top-1 match | Flips de alta confianza (`p>=0.8`) |
|---|---|---|---:|---:|---:|---:|
| `default_eval` de 7 dominios (30.513 tok) | K=1 | A16 | 4,344 (4,334) | 0,0095 | 96,82% | 3/19.218 (0,016%) |
| `default_eval` de 7 dominios | K=2 | A16 | 4,079 (4,076) | 0,0093 | 96,97% | 6/19.549 (0,031%) |
| `default_eval` de 7 dominios | K=4 | A16 | 3,953 (3,951) | 0,0092 | 97,07% | 4/19.681 (0,020%) |
| WikiText-2 (24x512, 12.264 tok) | K=2 | A16 + KV FP16 | 15,92 (15,78) | 0,0142 | 94,76% | 0/3.189 (0,000%) |
| WikiText-2 (24x512, 12.264 tok) | K=4 | A8 blk-128 + KV Q4_0 | 15,57 (15,43) | 0,0158 | 94,37% | 0/3.192 (0,000%) |

Tasa de rechazo: 5,0% frente a 100,0% del modelo base, con 0,0% de falsos rechazos y KL de 0,0092. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 3,17 GB en memoria al cargar a 5,05 bpw; el modelo base BF16 pesa 8,23 GB. El espacio adicional para KV cache depende de la longitud de contexto y de si se usa FP16 o `Q4_0`.
- GPU recomendadas: no se documentan GPU dedicadas. Las evaluaciones y el runtime (`dory2-infer`, C11 + Metal 4) estan orientados a Apple Silicon, con pruebas en Apple M5 Pro con 64 GiB de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (64 GiB en las pruebas publicadas). No hay datos para GPU NVIDIA o AMD de consumo.
- Opciones de despliegue: `Balllvin/dory2-infer` en modo Metal (`./build/dory2-mac`) con servidor HTTP/SSE compatible con OpenAI; opciones `--loops dynamic`, `--router`, `--max-slots 16`, `--router-tau-12` y `--router-tau-24`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados (Apple M5 Pro, `dory2-infer`, Metal 4): 20,7 tok/s con concurrencia C=1; 124,3 tok/s con C=16; 180,4 tok/s con C=24.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `balllvin/dory-2.0-DL-OBLITERATED-FITQ` (este) | 4B nominales / 1.522.804.832 en metadatos | no disponible | Looped transformer con router dinamico K=1/2/4, FITQ 2.0 5,05 bpw | OpenMDW-1.1 | HF, runtime `dory2-infer` (MIT) |
| `balllvin/dory-2.0-DL-OBLITERATED` | no disponible | no disponible | Mismo modelo en BF16 con router `.pt` y `.d2rt` | no disponible | HF, 8,23 GB |
| `balllvin/Dory2.0-4B-OBLITERATED` | 4B | no disponible | Base BF16 abliterated sin router | no disponible | HF, 8,23 GB |

No se han facilitado datos de modelos comparables de terceros (mismo tamano o misma arquitectura looped) en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se declara soporte multiidioma.
- La eliminacion de rechazos ("abliterated") reduce las negativas de seguridad a un 5,0% frente al 100,0% del base: el modelo puede producir contenido que el modelo original rechazaria, lo que exige filtros de seguridad propios en produccion.
- Sesgos y alucinaciones: no hay documentacion especifica sobre sesgos ni evaluaciones de factualidad en la informacion disponible; la PPL de WikiText-2 en K=2 es 15,92 frente a 15,78 en BF16, lo que indica una pequena degradacion por cuantizacion.
- La licencia es OpenMDW-1.1 (etiquetada como `other`): hay que revisar los terminos concretos antes de un uso comercial; el runtime `dory2-infer` es MIT, pero esa licencia no cubre los pesos.
- El checkpoint se creo y actualizo el 2026-12-27 con 0 descargas y 0 likes; no hay validacion independiente ni auditoria externa de las metricas publicadas.
- Las metricas del router provienen de conjuntos muy pequenos (16, 14 y 14 items, 60 prompts emparejados), no de benchmarks estandar; la varianza de estimacion es alta, como refleja la cota superior LTT del 4,6%.
- El runtime esta orientado a Metal 4 en Apple Silicon; no se documenta soporte para CUDA ni para frameworks de inferencia habituales, lo que limita el despliegue a entornos Apple o a integrar el modelo en otro motor no documentado.
- La longitud de contexto exacta no se declara; el umbral `hard_pin_ctx_tokens=32768` del router no constituye una especificacion oficial de contexto maximo.
- La cuantizacion FITQ 2.0 (`fq4` a `fq6`) y las rotaciones NoPE offline son especificas de este formato; no se confirma compatibilidad con convertidores estandar a GGUF u otros formatos.
- El modo thinking natural aparece en la evaluacion, pero la model card no detalla su sintaxis ni su comportamiento; se recomienda revisar las etiquetas think del modelo antes de integrarlo en pipelines que dependan de razonamiento explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/dory-2.0-DL-OBLITERATED-FITQ
- Version BF16 con router: https://huggingface.co/balllvin/dory-2.0-DL-OBLITERATED
- Modelo base sin router: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Motor de inferencia `dory2-infer`: https://github.com/Balllvin/dory2-infer
- Recibo de calibracion del router: `router_calibration_receipt.json` (en el repositorio)
- Hashes de ficheros: `SHA256SUMS.txt` (en el repositorio)
- Ficheros de router: `router_v2_3way.d2rt` (FP16, CRC32C `0x1e6fe389`) y `router_v2_3way_q8.d2rt` (INT8 por filas, CRC32C `0xb144a50b`)
