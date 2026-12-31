# darioooooo0o/Muse-Glimmer-1.5-30B-Frank

## Resumen

Muse-Glimmer-1.5-30B-Frank es una cuantizacion de precision mixta del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario darioooooo0o el 31 de diciembre de 2026. El trabajo emplea la libreria y el formato Frank (contenedor FRK1), con la variante denominada "near-lossless", que asigna FP8-row a las capas de atencion y a las capas extremas (L0 y L51) y NVFP4 a las capas MLP internas (L1 a L50), complementado con 200 compensadores residuales SVD en BF16 de forma cerrada.

El objetivo del proyecto es reducir la huella del modelo base de 59,55 GB en BF16 a 23,57 GB en su contenedor multimodal completo (un factor de 2,53x) manteniendo una calidad cercana al maestro exacto, medicion que el autor verifica con una divergencia KL media de 8,21 mnat frente a los 19,80 mnat de AWQ-W4A16. El repo incluye unicamente pesos cuantizados y su manifiesto, con 23,6 GB de tamano total y cero descargas en el momento de la consulta.

Su relevancia ahora reside en que permite servir en una unica GPU de 24 GB (por ejemplo, una NVIDIA L4 con sm_89) un modelo de 30B multimillonario, con 260 kernels Marlin PTX activos y hasta 169,51 tok/s en decodificacion con lote 16, cifra imposible para el modelo en BF16, que agota la memoria (55,7 GB en OOM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (detalle de arquitectura no disponible; el base_model soporta vision y texto) |
| Parametros totales | 30B (segun denominacion del modelo base) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8-row (atencion Q/K/V/O + output_gate_proj, y capas L0 y L51); NVFP4 con 4/6 + ScaleSearch en MLP interno (gate_proj, up_proj, down_proj, L1..L50); embeddings y LM head con escalado Zipf-tiered (no_mode_c_tail); 200 compensadores residuales SVD BF16 (375,2 MB, rango 64 en down_proj, rango 32 en gate/up) |
| Idiomas soportados | No disponibles |
| Licencia | Other |
| Formato de pesos | Contenedor unico model.frk1 (SHA-256 verificado) + frank_manifest.json; compatible con vLLM (load-format frank, quantization frank) y Marlin PTX |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del base_model meta-models/Muse-Glimmer-1.5-30B. No se dispone de informacion sobre el entrenamiento original del modelo base (datos, numero de tokens, composicion del dataset, RLHF/DPO) ni sobre el procedimiento de cuantizacion de extremo a extremo. Lo que si se detalla es el esquema de asignacion de precision: las capas de atencion y las capas extremas se mantienen en FP8-row para preservar la estabilidad del modelo, mientras que las proyecciones MLP internas se cuantizan a NVFP4 con busqueda de escalas y se acompañan de 200 compensadores residuales SVD BF16 de rango bajo (64 en down_proj, 32 en gate/up) que corrigen el error de cuantizacion. Los embeddings y la LM head usan un esquema Zipf-tiered sin cola mode_c.

La innovacion tecnica principal es el formato Frank FRK1 (commit a1cb997 de la libreria riceharvest/frank) y su integracion en vLLM con kernels Marlin PTX (vLLM 0.36.0, commit 117a5a3), ademas de la variante de decodificacion especulativa UniSpec y la compresion de KV-cache ManifoldKV, que se listan como proyectos asociados. Como referencia, el modelo ocupa 16,23 GB sin embeddings (5,16 bpw), 19,72 GB con texto y embeddings, y 23,57 GB en multimodal completo, frente a 59,55 GB en BF16 (2,53x de reduccion total). El contenedor es de un solo fichero y el repo pesa 23,6 GB.

## Capacidades

- Generacion de texto y razonamiento en prosa, segun las evaluaciones del autor sobre dominios de razonamiento.
- Generacion de codigo y resolucion de problemas matematicos (dominios "Python" y "math proof" evaluados en el benchmark).
- Soporte de llamadas a herramientas (tool calling) y salida estructurada en JSON, evaluado en el dominio "JSON tool calls".
- Capacidad agentica multi-turno, verificada con una trayectoria de 100 turnos (1.600 tokens) con un unico falso giro de confianza (0,000% cflip).
- Multimodalidad heredada del base_model; el contenedor FRK1 de 23,57 GB incluye el peso completo multimodal, aunque la evaluacion publicada se hizo en modo language_model_only.
- Capacidad de despliegue productivo en vLLM con kernels Marlin PTX para entornos sm_89.
- No hay informacion sobre thinking mode, audio u otras capacidades especiales.

## Casos de uso

- Despliegue en produccion sobre una unica GPU de 24 GB: el modelo cabe en 20,94 GiB de VRAM con vLLM 0.36.0, lo que permite servir un 30B sin recurrir a sharding ni a multi-GPU.
- Asistente de codigo en entornos CI/CD: dado que soporta tool calling y JSON estructurado, puede integrarse como backend de agentes que generan parches, ejecutan comandos o consultan APIs.
- Atencion al cliente multi-turno: la evaluacion de 100 turnos con 0,000% de giros de confianza y un KL de 1,30 mnat indica estabilidad suficiente para conversaciones largas.
- Evaluacion de modelos en investigacion: al ser una cuantizacion "near-lossless" con un KL medio de 8,21 mnat frente al maestro, sirve como baseline de comparacion para tecnicas de compresion.
- Pruebas de inferencia con decodificacion especulativa: al estar alineado con el proyecto UniSpec, permite validar pipelines de decodificacion especulativa sobre un modelo cuantizado.
- Servicio de documentacion tecnica y resumen de sistemas distribuidos: los dominios evaluados incluyen "distributed systems" y "debug RCA", con un 97,40% de top-1 frente al BF16 exacto.
- Prototipado de pipelines RAG con KV-cache comprimida: la compatibilidad con ManifoldKV del mismo autor permite emplear compression de KV-cache sin cambiar el modelo.
- Despliegue en edge/on-prem con presupuesto de memoria reducido: la huella de 16,23 GB sin embeddings permite alojar el modelo en GPUs de 20-24 GB.

## Benchmarks y rendimiento

Calidad frente al maestro BF16 exacto (perplexity de referencia = 2,5334, ensamblado sobre NVIDIA L4; 6 dominios retenidos de 1.536 tokens y 1.600 tokens en la prueba agentica):

| Modelo | `no_emb` GB | bpw | KL media (mnat) | TV media | CVaR 1% TV | Flips conf. (>=1 nat) | Top-1 | Top-5 | Geomean LDD | 100-turn KL (mnat) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Frank near-lossless (este repo) | 16,23 | 5,16 | 8,21 | 0,0248 | 0,2289 | 0,000% | 97,40% | 100,00% | 38,03 | 1,30 (0,000% cflip) |
| Frank near-lossless v1 (pre-SVD) | 15,73 | 5,00 | 11,34 | 0,0291 | 0,2696 | 0,000% | 97,07% | 100,00% | 45,36 | 0,81 (0,000% cflip) |
| RTN NVFP4 | 14,15 | 4,50 | 15,56 | 0,0350 | 0,2799 | 0,158% | 96,35% | 99,87% | 52,05 | — |
| AWQ-W4A16 (stelterlab) | 15,77 | 5,01 | 19,80 | 0,0393 | 0,3256 | 0,158% | 96,75% | 99,87% | 57,60 | — |

Rendimiento en inferencia con vLLM 0.36.0 sobre una NVIDIA L4 de 24 GB (sm_89), con language_model_only=True y grafos CUDA FULL_DECODE_ONLY [1, 4, 8, 16] (2 s de captura, 0,14 GiB):

| Runtime | Kernels activos | Arranque | VRAM cargada | B=1 tok/s | B=4 tok/s | B=8 tok/s | B=16 tok/s |
|---|---|---:|---:|---:|---:|---:|---:|
| Stock BF16 | cuBLAS | — | OOM (55,7 GB) | OOM | OOM | OOM | OOM |
| Frank near-lossless (este repo) | 260/260 Marlin PTX + 150 capas SVD | 142,84 s | 20,94 GiB | 12,01 | 44,91 | 89,07 | 169,51 |
| Frank v1 (pre-Marlin) | 260/260 Triton | 155,8 s | 19,27 GiB | 8,45 | 31,35 | 60,26 | 112,71 |
| AWQ-W4A16 (stelterlab) | 260/260 Marlin INT4 | 304,4 s | 17,59 GiB | 15,56 | 59,21 | 115,52 | 214,61 |

El modelo logra un 2,41x de reduccion de KL frente a AWQ-W4A16 (8,21 vs 19,80 mnat), un arranque 2,13x mas rapido (142,84 s vs 304,4 s) y una decodificacion 1,50x mas rapida que Frank v1 (169,51 vs 112,71 tok/s a B=16). No se publican resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,94 GiB en vLLM 0.36.0 con language_model_only y grafos CUDA B=1..16 (19,27 GiB en la version v1 pre-Marlin). La huella de pesos es 16,23 GB sin embeddings y 23,57 GB en multimodal completo, por lo que en modalidad multimodal completa no cabe en una GPU de 24 GB con margen de KV-cache.
- GPU recomendadas: NVIDIA L4 (24 GB, sm_89) es la plataforma de referencia; cualquier GPU Ampere/Ada/Hopper compatible con Marlin PTX (RTX 4090, L40S, A100, H100) es apta; las sm_89 son las que el autor valida.
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB en modo lenguaje (20,94 GiB en uso). No cabe en GPUs de 16 GB (RTX 4080, 4090 recortada) ni en modelos consumer de menor VRAM.
- Opciones de despliegue: vLLM 0.36.0 con `--quantization frank --load-format frank --dtype bfloat16`; completamente compatible con kernels Marlin PTX. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 12,01 tok/s (B=1), 44,91 tok/s (B=4), 89,07 tok/s (B=8) y 169,51 tok/s (B=16) en L4. Arranque del servidor en 142,84 s.
- La decodificacion BF16 exacta del modelo no es viable en L4 (OOM con 55,7 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Huella no_emb | Calidad (KL media) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Frank near-lossless (este repo) | 30B | 16,23 GB | 8,21 mnat | other | Hugging Face (darioooooo0o) |
| Frank near-lossless v1 | 30B | 15,73 GB | 11,34 mnat | (no indicada) | Version previa del mismo repo |
| RTN NVFP4 (mismo base) | 30B | 14,15 GB | 15,56 mnat | (no indicada) | Referencia de quantization en la model card |
| AWQ-W4A16 (stelterlab) | 30B | 15,77 GB | 19,80 mnat | (no indicada) | Cite en la model card |

Frente a la alternativa mas cercana en tamano (AWQ-W4A16 de stelterlab) este repo obtiene 2,41x mejor KL con 0,46 GB mas de huella y un throughput inferior en decodificacion pura (169,51 vs 214,61 tok/s a B=16), pero con un arranque 2,13x mas rapido. Frente a la cuantizacion NVFP4 por redondeo (RTN) del mismo base, el repo gana en fidelidad (8,21 vs 15,56 mnat) con 2,08 GB mas de peso. No se dispone de informacion sobre alternativas comparables de otra familia.

## Limitaciones y advertencias

- Licencia "other" sin texto de licencia publico en la model card: no se puede confirmar si permite uso comercial; el usuario debe consultar la licencia del modelo base antes de emplearlo en produccion.
- La model card no declara idiomas soportados ni longitud de contexto: no hay datos verificables de multilingue ni de ventanas largas.
- Riesgo de alucinacion: no se midio; la cuantizacion reduce fidelidad frente al BF16 exacto (KL media 8,21 mnat, Top-5 100% pero Top-1 97,40%).
- Los benchmarks reportados son del autor sobre 6 dominios retenidos de 1.536 tokens y una trayectoria agentica de 1.600 tokens, con una NVIDIA L4: son corpus pequenos y no sustituyen evaluaciones estandar (MMLU, HumanEval, GSM8K) que no se han publicado.
- La cuantizacion depende de kernels Marlin PTX (sm_89) y del commit `117a5a3` de vLLM; en arquitecturas no soportadas o versiones distintas el comportamiento no esta verificado.
- Los 200 compensadores residuales SVD anaden 375,2 MB y 150 capas de compensacion en tiempo de ejecucion, con coste no cuantificado en latencia.
- La evaluacion se realizo en modo language_model_only; no hay datos publicados sobre el rendimiento multimodal completo ni sobre la calidad del encoder de vision.
- El repo tiene 0 descargas y 0 likes: no hay validacion independiente de la comunidad.
- La aparicion de "50 capas internas (L1..L50)" y la capa L51 sugiere 52 capas, pero la arquitectura exacta del base_model no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/Muse-Glimmer-1.5-30B-Frank
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Frank (Weight Quantization): https://github.com/riceharvest/frank
- ManifoldKV (KV-Cache Compression): https://github.com/riceharvest/manifold-kv
- UniSpec (Universal Speculative Decoding): https://github.com/riceharvest/unispec
- X / Twitter del autor: https://x.com/imdariotoo
