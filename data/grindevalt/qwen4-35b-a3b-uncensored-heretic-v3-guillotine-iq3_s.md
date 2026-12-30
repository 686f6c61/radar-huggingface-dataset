# GrinDeValt/Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-IQ3_S

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-IQ3_S es una version cuantizada y podada por expertos de un modelo MoE de la familia Qwen4 (35B totales, 3B activos), publicada por el usuario GrinDeValt sobre el checkpoint ya "abliterated"/decensored de OS-Software. Se distribuye en formato GGUF de 3 bits (`IQ3_S`) y ha sido recortada con la herramienta gguf-guillotine, que elimina expertos de las capas MoE sin recuantizar los bloques supervivientes (copia byte a byte).

El objetivo del artefacto es llevar un MoE de 35B a un consumo de memoria compatible con 12 GB de VRAM o 16 GB de RAM unificada (Apple Silicon), manteniendo la calidad en dominios concretos: codigo, matematicas y uso de herramientas. Ofrece dos variantes de poda (`160E` y `192E` expertos por capa frente a los 256 originales) que comparten un segundo shard sin modificar de 11,52 GB, que reside en RAM/mmap.

Es relevante ahora porque demuestra que la poda selectiva de expertos en modelos MoE puede reducir el core del modelo un 20-30% con una perdida de calidad marginal en las pruebas del autor (43/50 en el suite de 50 tareas con razonamiento desactivado, identico al modelo sin podar), aunque con degradacion notable en idiomas distintos del ingles y el ruso. Los pesos en `IQ3_S` suman unos 23-24,7 GB en disco segun variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, 35B-A3B), poda de expertos por capa |
| Parametros totales | 43.987.044.224 (metadatos del Hub); 35B nominales, A3B activos |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo del autor; contexto nativo no disponible) |
| Tipos de cuantizacion | IQ3_S (3 bits, GSQ-RCO-IQ3_S), con matriz de importancia (imatrix) |
| Idiomas soportados | Ingles y ruso (mejor en ingles; ruso degradado por la poda) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards por variante) |

## Arquitectura y entrenamiento

Modelo base de arquitectura MoE tipo Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto conversacional y uso de herramientas. El checkpoint original ha sido modificado en dos fases: primero un proceso de "abliteration"/decensored que reduce los rechazos del modelo (Heretic-v3), y despues una poda estructural de expertos con gguf-guillotine que elimina expertos por debajo de un umbral de enrutado en cada capa MoE.

Segun la model card, la poda elimina un 37,5% de expertos en la variante `160E` (160 de 256 por capa) y un 25% en `192E` (192 de 256), descartando hasta el 66,33% (160E) y el 54,91% (192E) de la masa del router correspondiente a caracteres CJK/extranjeros. Los bloques cuantizados supervivientes se copian literalmente sin recuantizar, por lo que se conserva la cuantizacion original `IQ3_S` calibrada con imatrix. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base; la etiqueta `qwen4exp` sugiere una variante experimental de Qwen4. El modelo soporta un modo de razonamiento controlado mediante `enable_thinking` (etiquetas think, aunque la model card no muestra su contenido literal).

## Capacidades

- Generacion de texto conversacional en ingles (principal) y ruso (con perdida de recall factual).
- Razonamiento en modo explicito (`think=on`) y modo directo (`think=off`) controlable por parametro de chat template.
- Generacion de codigo: Python (HumanEval), y segun el autor mejor rendimiento en Go, Java, C#, Swift y Kotlin tras la poda.
- Uso de herramientas y function calling: BFCL v4 con soporte de tool y no-tool.
- Ejecucion de agentes locales multi-paso (tareas de agente local con salida JSON).
- Matematicas y tareas de frontend UI, destacadas como dominios preservados.
- Soporte de decodificacion especulativa via `--mtp --draft 2` en `bmoe-server`.
- Conversacional multi-turno con contexto de hasta 32.768 tokens en las configuraciones recomendadas.
- No incluye vision, audio ni otras modalidades segun la informacion disponible.

## Casos de uso

- Asistente de codigo en local sobre portatil Apple Silicon: con 16 GB de RAM unificada y `bmoe-server`, el modelo `160E` genera a 26-35 tok/s y puede usarse como copiloto de codigo en Go, Java, C#, Swift o Kotlin sin enviar datos a la nube.
- Agente de automatizacion con tool calling: la BFCL v4 tool resolve 14/15 en `160E` y `192E` con `think=off`, suficiente para agentes que ejecutan funciones locales como consulta de ficheros o llamadas HTTP controladas.
- Pipeline de generacion de codigo en entornos con GPU de 12 GB: el `-ngl 99 -ot per_layer_token_embd=CPU` con KV cache `q8_0` permite cargar el modelo en una RTX 3060 de 12 GB dejando embeddings en CPU.
- Chat conversacional sin censura en ingles: el modelo original "uncensored/abliterated" se orienta a usuarios que necesitan respuestas sin rechazos heuristicos en entornos de investigacion o redaccion creativa, con la advertencia de que la poda puede haber alterado la coherencia.
- Evaluacion de tecnicas de poda de expertos: el repo es un caso reproducible de comparativa `256E` frente a `192E` y `160E` con el mismo conjunto de 50 tareas, util para investigacion sobre compresion de MoE.
- Generacion de interfaces frontend (`frontend_ui`): segun el autor, tanto `160E` como `192E` mantienen su rendimiento en este dominio, por lo que puede emplearse para prototipado rapido de HTML/CSS/JS en maquinas modestas.
- Soporte multilingue limitado (ingles + ruso) en sistemas embebidos con cuantizacion agresiva: util si el corpus de atencion al cliente esta solo en esos idiomas y el presupuesto de memoria es 6-8 GB de VRAM + 16-32 GB de RAM usando `--n-cpu-moe`.

## Benchmarks y rendimiento

Resultados del autor sobre MacBook Pro 14 M1 Pro (16 GB), `bmoe-server -c 32768`, suite de 50 tareas (15 BFCL tool + 5 BFCL no-tool + 15 HumanEval + 15 agente local/ruso/JSON), todos con `n=1` (una sola ejecucion, sin intervalos de confianza).

| Metrica | 256E (stock) | 160E | 192E |
|---|---|---|---|
| Total 50 tareas (`think=off`) | 43/50 (86,0%) | 43/50 (86,0%) | 43/50 (86,0%) |
| BFCL v4 Tool (15) | 13/15 | 14/15 | 14/15 |
| BFCL v4 No-Tool (5) | 4/5 | 3/5 | 4/5 |
| HumanEval Python (15) | 11/15 | 12/15 | 12/15 |
| Agente local / RU / JSON (15) | 15/15 | 14/15 | 13/15 |
| Total 50 tareas (`think=on`) | 42/50 (84,0%) | 40/50 (80,0%) | 39/50 (78,0%) |
| BFCL v4 Tool (`think=on`) | 13/15 | 12/15 | 13/15 |
| BFCL v4 No-Tool (`think=on`) | 4/5 | 3/5 | 4/5 |
| HumanEval Python (`think=on`) | 13/15 | 12/15 | 13/15 |
| Agente local / RU / JSON (`think=on`) | 12/15 | 13/15 | 9/15 |

Rendimiento declarado en M1 Pro 16 GB: 26,4 tok/s en decodificacion corta y 30,8-34,9 tok/s en decodificacion larga para `160E`; 25,2 tok/s en decodificacion corta para `192E`; `avg_tps=22,4 tok/s` en el run `160E` con `think=on`. No hay MMLU, GSM8K ni otros benchmarks estandar publicados en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: `160E` ocupa 11,49 GB de core + 11,52 GB del shard 2 (23,01 GB en total, en GB decimales), pensado para 12 GB de VRAM o 16 GB de RAM unificada; `192E` ocupa 13,20 + 11,52 GB (24,72 GB); el stock `256E` ocupa 16,61 + 11,52 GB (28,13 GB).
- GPU recomendadas: segun el autor, GPUs de 24 GB o Mac con 24 GB+ para cargar el modelo completo con `llama-server`; el shard 2 se deja en RAM/mmap con `-ot per_layer_token_embd=CPU`.
- Consumer GPU: cabe en RTX 4090 (24 GB) y en configuraciones de 12 GB (RTX 3060 12 GB, 4070 con `--n-cpu-moe N`); con 6-8 GB de VRAM funciona usando `--n-cpu-moe N` para descargar expertos a CPU, a costa de latencia.
- Apple Silicon: 16 GB de M1 Pro verificado por el autor con `bmoe-server`; tambien soporta `--mtp --draft 2` para decodificacion especulativa.
- Despliegue: `llama.cpp` (PR #33626 o superior) mediante `llama-server`, y `bmoe-server` (BigMoeOnEdge) para Apple Silicon; no se menciona soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia/throughput: 25-35 tok/s medidos en M1 Pro 16 GB (decodificacion); no hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Suite 50 tareas (`think=off`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3 `256E` (stock) | 35B MoE (~43,99B totales, 3B activos) | 32K (recomendado) | 43/50 | Apache 2.0 | GGUF en HF (OS-Software) |
| Qwen4-35B-A3B-Heretic-v3 `192E` (este repo) | 35B MoE, 192/256 expertos | 32K (recomendado) | 43/50 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-Heretic-v3 `160E` (este repo, default) | 35B MoE, 160/256 expertos | 32K (recomendado) | 43/50 | Apache 2.0 | GGUF en HF |
| Modelos de ~32B densos (comparativa generica) | ~32B densos | variable | no disponible | variable | no disponible |

No hay comparativas publicadas frente a otros modelos de terceros (Llama, Mistral, etc.) en la informacion disponible.

## Limitaciones y advertencias

- La poda de expertos descarta el 66,33% (160E) y el 54,91% (192E) de la masa del router para idiomas no latin/CJK; cualquier uso fuera de ingles o ruso degrada notablemente.
- El ruso pierde recall factual y calidad en chat casual respecto al original, segun el propio autor.
- Benchmarks `n=1` sin intervalos de confianza; no son rankings estables y pueden variar entre ejecuciones.
- El modo `think=on` degrada al `192E` de forma notoria en tareas de agente local (9/15 frente a 13/15 en 160E).
- Modelo "abliterated/decensored": no tiene las salvaguardas habituales, por lo que puede generar contenido sensible o inapropiado sin filtros; el uso en produccion requiere moderacion externa.
- Riesgo de alucinacion: al ser un modelo base de 3B parametros activos y 3 bits, la fidelidad factual es limitada; la cuantizacion IQ3_S reduce precision numerica.
- Los pesos GGUF son dos shards que deben descargarse conjuntamente; hay que verificar que `Shard 1` y `Shard 2` son de la misma variante (`160E` o `192E`).
- El PR de llama.cpp #33626 es necesario para cargar el modelo; versiones antiguas no soportan esta arquitectura.
- Se recomienda `presence_penalty=0.0` y `repeat_penalty=1.0`; el uso de penalizaciones positivas degrada las salidas segun la model card.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones legales del proceso "abliterated" y la eliminacion de expertos no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrinDeValt/Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-IQ3_S
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Herramienta gguf-guillotine: https://github.com/disneyyensid6-cmyk/gguf-guillotine
- Runtime BigMoeOnEdge: https://github.com/Helldez/BigMoeOnEdge
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
