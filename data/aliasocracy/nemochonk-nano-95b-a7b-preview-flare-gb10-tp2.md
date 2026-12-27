# aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2 es un nucleo de inferencia precompilado y cuantizado sobre el checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario aliasocracy para el runtime Hyperflare (`flare`) de NVIDIA. No es un modelo nuevo: es un paquete de pesos y grafos preparados para ejecutar el modelo base, de arquitectura Mixture-of-Experts con aproximadamente 95B parametros totales y 7B activos, en un cluster de 2 x NVIDIA DGX Spark (GB10, `sm_121`) conectadas por Dual-Rail 200GbE ConnectX-7 RoCEv2.

La relevancia tecnica del artefacto esta en el empaquetado de inferencia: paralelismo tensorial TP=2 mas data/context parallelism DCP=2, embeddings column-sharded, all-reduce coalescido de MoE sobre RoCE, decodificacion especulativa MTP-7 con cabecera draft en MXFP8, prefill empaquetado y mixto, y vision Pixtral fragmentada por TP. El repositorio ocupa 243.4 GB e incluye 56.9 GiB de pesos almacenados y 28.4 GiB por nodo.

Se trata de un artefacto muy de nicho, con 0 descargas y 1 like en el momento de la consulta, creado el 18 de diciembre de 2026 y actualizado el 24. Los idiomas, el pipeline y la mayoria de las capacidades del modelo base no estan documentados en la ficha proporcionada, y la licencia es "other" sin texto de licencia explicito.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con vision tower Pixtral y decodificacion especulativa MTP-7 (modelo base: `mistralai/NemoChonk-Nano-95B-A7B-Preview`) |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill 4.096 tokens) |
| Tipos de cuantizacion | Bit-exact BF12 `lm_head`; MXFP8-GDP con `w_decay_beta` en BF16; MXFP8 `draft_head` |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia explicito en la informacion disponible) |
| Formato de pesos | safetensors, libreria `flare`; precision BF12 (`lm_head`), MXFP8 (draft head y GDP); 56,9 GiB en disco |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts de Mistral (etiqueta `mistral5`), con 95B parametros totales y 7B activos, e incluye una torre de vision Pixtral de 30 capas activada. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO sobre el checkpoint base.

La innovacion esta en el runtime de inferencia, no en el entrenamiento. El core v4 (`gb10-tp2-202612232049`) incorpora all-reduce coalescido de expertos compartidos y enrutados sobre RoCE (PR #632), embeddings `tok_embeddings.weight` column-sharded (#619, ahorra 1,2 GiB en disco), busqueda binaria top-k rank-local para DCP (#629), prefill empaquetado y mixto (#609/#610) con 186 grafos preparados y 71,28 MiB de cubins podados, y vision fragmentada por TP con concurrencia de imagen 4. La decodificacion especulativa MTP-7 usa anchos adaptativos 1, 2, 4 y 8 tokens. El arranque en caliente es de 19,2 s y en frio de 60,2 s con `--verify-weights`.

## Capacidades
- Generacion de texto y modo de razonamiento de estilo Mistral 5, en la medida en que el checkpoint base los soporte (no documentado en la informacion proporcionada).
- Generacion de codigo en Python y otros lenguajes, medido en benchmarks propios del runtime (90,0 tok/s en C=1 Python).
- Generacion de JSON estructurado y conteo, con 113,0 tok/s en C=1.
- Vision multimodal via torre Pixtral de 30 capas, con OCR verificado en 247 ms.
- Centrado en contexto largo: recuperacion exacta de aguja a 631K tokens y prefill de 631K en 105,5 s.
- Concurrencia de hasta 32 peticiones simultaneas con `speculative_token_capacity = 128`.
- Soporte de tool calling, function calling y agentes: no documentado para este artefacto.
- Capacidades multilingues: no documentado.
- Etiquetas think: no documentadas.

## Casos de uso
- Analisis de documentos extensos (contratos, codigo fuente, expedientes): el modelo soporta 1.048.576 tokens de contexto y pasa pruebas de aguja exacta a 631K tokens con 5.981 tok/s de prefill, lo que permite procesar dossiers completos en una sola pasada.
- Inferencia multimodal con OCR en produccion: la torre Pixtral ejecuta OCR en 247 ms y admite 4 imagenes concurrentes, adecuada para digitalizacion de facturas o extraccion de tablas.
- Enrutado de extraccion a JSON: 113,0 tok/s en JSON en C=1 facilitan pipelines de extraccion estructurada hacia bases de datos o colas de eventos.
- Servicio de codigo asistido en interior con DGX Spark: 89,6 tok/s en Python permiten autocompletado interactivo en entornos con pocos usuarios.
- Chatbot de atencion al cliente con contexto largo: hasta 32 peticiones concurrentes a 19,9 tok/s por peticion y 78K de contexto a 80,0 tok/s para conversaciones multi-turno de gran historial.
- Despliegue en nodos duales aislados (roce, sin internet): el artefacto esta precompilado para 2 x GB10 con RoCEv2, pensado para entornos con requisitos de soberania de datos.
- Sintesis y conteo sobre corpus analiticos: 123,8 tok/s en tareas de conteo permiten tareas de analisis repetitivo sobre texto largo.

## Benchmarks y rendimiento
Mediciones propias del runtime sobre 2 x NVIDIA DGX Spark (GB10, 121,6 GiB unificados por nodo), con `temp=1.0` (muestreo realista) y `temp=0.0` (greedy):

| Carga | `temp=1.0` | `temp=0.0` |
|---|---:|---:|
| No-MTP (C=1) | 63,5 tok/s | 63,9 tok/s |
| C=1 Prosa (256 tokens) | 74,6 tok/s | 77,8 tok/s |
| C=1 Python / Codigo | 89,6 tok/s | 88,2 tok/s |
| C=1 JSON / Conteo | 118,4 tok/s | 117,2 tok/s |
| C=1 (78K de contexto) | 80,0 tok/s | 80,9 tok/s |
| C=4 Batch (por peticion) | 46,4 tok/s | 52,9 tok/s |
| C=8 Batch (por peticion) | 35,1 tok/s | 39,8 tok/s |
| C=16 Batch (por peticion) | 27,8 tok/s | — |
| C=32 Batch (por peticion) | 19,9 tok/s | 21,3 tok/s |

| Prefill en frio | Tokens/s | Tiempo | Nota |
|---|---:|---:|---|
| 19K de contexto | 6.735 | 2,85 s | aguja PASS |
| 74K de contexto | 6.709 | 10,99 s | aguja PASS |
| 314K de contexto | 6.278 | 50,07 s | aguja PASS |
| 631K de contexto | 5.981 | 105,5 s | aguja PASS |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: 2 x NVIDIA DGX Spark GB10 (`sm_121`), 121,6 GiB de memoria unificada por nodo, conectadas por Dual-Rail 200GbE ConnectX-7 RoCEv2.
- Memoria de pesos: 34,09 GiB por nodo con MTP, 33,10 GiB por nodo cargados en modo No-MTP; 28,4 GiB por nodo en almacenamiento.
- Pool KV: 25,71M tokens (155,4 GiB de KV en cluster, 3.562 snaps); 25,89M en modo No-MTP.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en una sola GB10: requiere TP=2 sobre dos DGX Spark. Existe variante TP=1 (`...-Flare-GB10-TP1`) para un solo Spark.
- Despliegue: runtime Hyperflare (`flare`) v0.7.6+ y v0.7.10+, con `--packed-prefill`, `--mixed-prefill`, `--roce-ring` y `--max-concurrency 32`.
- Arranque: 19,2 s en caliente, 60,2 s en frio con `--verify-weights` y transferencia CX7.
- No se documentan opciones en vLLM, llama.cpp, Ollama ni TGI; el formato es especifico de `flare`.
- Throughput: 98,1 tok/s medio en C=1 con MXFP8 (mejora del 6,1 %–7,6 % sobre v3), 113,0 tok/s en JSON y 643,3 tok/s agregados en C=32 a `temp=0.0`.
- Latencia de OCR Pixtral: 247 ms (3,4 veces mas rapido que v3, 851 ms).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2 (este) | 95B totales / 7B activos | 1.048.576 | 63,5–118,4 tok/s C=1; 643,3 tok/s C=32 | other | Publicado en HF, 0 descargas, 1 like |
| aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1 | 95B / 7B activos | no disponible | no disponible | other | Variante para 1 x GB10 |
| aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10 | 95B / 7B activos | no disponible | no disponible | other | Nucleo unificado TP=1 + TP=2, recomendado por el autor para v5+ |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | no disponible | no disponible | Checkpoint base `9cd610c3` |

## Limitaciones y advertencias
- Es un empaquetado de inferencia de un solo hardware y topologia: 2 x DGX Spark GB10 con RoCEv2. Fuera de esa configuracion no es portable sin recompilar.
- Licencia "other" sin texto explicito: no puede confirmarse el permiso de uso comercial. Hay que revisar las condiciones del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview` y del runtime Hyperflare antes de produccion.
- El artefacto no incluye datos sobre calidad del modelo base (benchmarks de MMLU, HumanEval, GSM8K) ni sobre sesgos o tasas de alucinacion.
- Idiomas soportados, chat template y comportamiento de tool calling no estan documentados en la ficha.
- El contexto real de 1.048.576 tokens esta validado con pruebas de aguja sinteticas; su rendimiento en tareas de razonamiento sobre contexto largo no esta medido.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en produccion ni de mantenimiento por terceros mas alla del autor.
- El propio autor marca esta variante TP=2 como mantenida solo por compatibilidad con v4 y recomienda el nucleo unificado para instalaciones nuevas; es probable que quede congelada en futuras versiones.
- Dependencia de versiones concretas del runtime (`flare` v0.7.6+ / v0.7.10+ y commits especificos de hyperflare-inference y flashinfer) que pueden romper la compatibilidad.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2
- Nucleo unificado recomendado: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10
- Variante de un solo Spark: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Recetas Blackwell: https://github.com/local-inference-lab/hyperflare-blackwell-recipes
- FlashInfer: https://github.com/local-inference-lab/flashinfer
