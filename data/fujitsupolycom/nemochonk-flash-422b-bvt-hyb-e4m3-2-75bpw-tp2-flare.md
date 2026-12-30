# FujitsuPolycom/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw-TP2-FLARE es una distribucion cuantizada del modelo multimodal NemoChonk-Flash-422B, publicada por FujitsuPolycom a partir del checkpoint de Eidonix. El modelo combina un nucleo de lenguaje denso/MoE de gran escala (arquitectura Mistral 5) con un codificador de vision Pixtral, y esta empaquetado en un formato propietario denominado HyperFlare para ejecutarse sobre GPUs Blackwell de NVIDIA (SM120 / gb202) con paralelismo de tensor TP=2.

La publicacion es un artefacto puro de inferencia: cuantizacion post-entrenamiento (PTQ) en formato BVT v4 con precisión hibrida E4M3 en modo hyb_n32k64 a 2,75 bits por peso, sin QAD, y extrapolacion MXFP8 para las capas densas, el head de lenguaje y el GDP. Incluye un draft head MTP-5 en NVFP4 para decodificacion especulativa y un plan de cache KV completamente residente en VRAM.

Es relevante ahora porque demuestra que un modelo de la familia de 400B+ parametros puede servirse en dos GPUs de estacion de trabajo (2x RTX PRO 6000 Blackwell de 96 GB) con capacidades muy concretas y medidas: 2.523.136 tokens de cache KV sin spill a RAM del host, decodificacion de 225,83 tok/s a C=1 y 1.352,85 tok/s agregados a C=16 con 16 streams concurrentes, ademas de un scorecard propio de 59/60 en AIME y 176/198 en GPQA Diamond heredado de la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 con mezcla de expertos (MoE) y vision Pixtral; exportacion `gb202-tp2` (SM120, TP=2, DCP=2) |
| Parametros totales | 422B (segun el nombre del modelo); peso en disco de 156,22 GiB tras cuantizacion a 2,75 bpw |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; la cache KV verificada soporta 2.523.136 tokens en VRAM pura, con pruebas NIAH entre 17K y 545K |
| Tipos de cuantizacion | BVT v4 `hyb_n32k64` (`hyb_e4m3`, 2,75 bpw) en expertos MoE; MXFP8 en densas, GDP y LM head; NVFP4 en draft head MTP-5 |
| Idiomas soportados | no disponible (las pruebas NIAH se ejecutaron con 0 CJK) |
| Licencia | other |
| Formato de pesos | Formato propietario HyperFlare (`flare`), con 4 firmas y 114 ficheros companion; build Core ID `da9a18cf3e7634d8...` |

## Arquitectura y entrenamiento

La arquitectura base es Mistral 5 con bloque de mezcla de expertos y vision Pixtral integrada, tal como se indica en la model card ("Base Architecture & Vision: Mistral AI"). La exportacion de FujitsuPolycom es un despliegue TP=2 con DCP=2 orientado a GPUs Blackwell SM120, con kernels de prefill auto-generados `M96/M192` sin spill (22/22 kernels MoE con `STACK=0, LOCAL=0`), prefill empaquetado y mixto en fragmentos de 4096 tokens, y `max_active=16`.

El proceso de cuantizacion es PTQ puro (0 QAD) sobre el checkpoint de Eidonix, con `KL_lumped = 0.038492`. La decodificacion usa un draft head MTP-5 en NVFP4 con `speculative_token_capacity=64` y anchos de aceptacion `[1, 2, 3, 4, 5, 6]`, combinado con verificacion adaptativa. No se dispone de detalles sobre datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni sobre el metodo de alineacion; esos datos corresponden a la base Mistral/Eidonix y no estan publicados en este artefacto.

## Capacidades

- Generacion de texto multimodal image-text-to-text mediante el pipeline declarado en el repositorio.
- Razonamiento matematico heredado de la base: 59/60 en AIME 2024+2025 (98,33%) y 176/198 en GPQA (88,89% GPQA Diamond) segun el scorecard auditado.
- Vision con OCR verificada: la auditoria reporta "Pixtral Vision OCR" aprobado dentro del bloque de calidad 7/7.
- Contexto largo muy extenso en ejecucion: cache KV verificada de 2.523.136 tokens en VRAM y aciertos NIAH en 6/6 pruebas entre 17K y 545K tokens.
- Concurrencia de 16 streams simultaneos con scheduler `balanced`.
- Decodificacion especulativa con MTP-5 y verificacion adaptativa.
- Tool calling, function calling, uso de agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos (apilamientos legales, normativa, expedientes): con 2,5 millones de tokens de cache KV en VRAM y prefill de 9.371-9.913 tok/s, el modelo puede ingestarse corpus completos sin chunking ni RAG intermedio y responder sobre ellos con decodificacion estable (220-266 tok/s a C=1 con 17K-545K tokens de contexto).
- Atencion al cliente automatizada en produccion: la cache KV de 2.523.136 tokens y la concurrencia verificada de 16 streams permiten mantener miles de sesiones activas simultaneamente con E2E de 1.032 tok/s agregados.
- Procesamiento de imagenes con texto (OCR y extraccion estructurada): el pipeline es image-text-to-text y la auditoria concreta pruebas de OCR con Pixtral Vision; adecua para facturas, formularios y capturas con salida JSON, donde se midio 374,83 tok/s en modo JSON a C=1.
- Razonamiento matematico y cientifico de alto nivel: con un 98,33% en AIME y un 88,89% GPQA Diamond heredados de la base, sirve para generacion de soluciones, revision de demostraciones y tareas de benchmarking interno.
- Servicio de generacion local o privada de alta gama: al caber en 2 GPUs Blackwell de 96 GB con 82,72 GiB/GPU cargados, es viable un despliegue on-premise sin nube para sectores regulados, con arranque en frio de 29,3 s.
- Evaluacion comparativa de cuantizacion: la publicacion incluye KPIs de integridad, calidad y kernels que permiten comparar este artefacto 2,75 bpw frente a la base Eidonix o a cuantizaciones alternativas, con `KL_lumped = 0.038492` como metrica objetiva de degradacion.
- Sustitucion de modelos cerrados en pipelines con necesidad de contexto muy largo y decodificacion rapida: throughput de 1.352 tok/s agregados a C=16 permite ofrecer respuestas en JSON o prosa a muchos usuarios sobre un unico par de GPUs.

## Benchmarks y rendimiento

| Metrica | Resultado auditado | Notas |
|---|---:|---|
| Tamano del nucleo en disco | 156,22 GiB | 4 firmas verificadas, 114 companions, 0 faltantes |
| Capacidad KV en VRAM | 2.523.136 tokens | 251 slots de snapshot, 0 spill a RAM, 82,72 GiB/GPU, 29,3 s de arranque en frio |
| Decodificacion C=1 (T=0,0, 512 tok) | 225,83 tok/s (prosa) | Rust 208,31 tok/s, Python 209,57 tok/s, JSON 374,83 tok/s |
| Escalado C=4 (agg / E2E) | 531,28 / 480,68 tok/s | 256 tok/stream, T=0,0, 1.024/1.024 tokens |
| Escalado C=8 (agg / E2E) | 890,97 / 781,59 tok/s | 256 tok/stream, T=0,0 |
| Escalado C=16 (agg / E2E) | 1.352,85 / 1.032,14 tok/s | 256 tok/stream, T=0,0 |
| Prefill NIAH en frio (17K-545K) | 9.371-9.913 tok/s | 9.555 @ 17K, 9.913 @ 70K, 9.371 @ 545K |
| Decodificacion C=1 en contexto profundo | 220,2-266,1 tok/s | 266,1 @ 133K, 220,2 @ 259K, 220,2 @ 545K |
| Correctitud y auditoria de kernels | 7/7 + 6/6 NIAH | 7/7 Quality + OCR Pixtral, 6/6 Cold NIAH (0 CJK), 22/22 kernels MoE `STACK=0, LOCAL=0` |
| Calidad de la base Eidonix | 59/60 AIME, 176/198 GPQA | 98,33% AIME 24+25, 88,89% GPQA Diamond, `KL_lumped = 0.038492` (0 QAD) |

## Requisitos de hardware

- Hardware medido: 2x NVIDIA RTX PRO 6000 Blackwell Workstation Edition de 96 GB (SM120 / gb202), PCIe Gen5 P2P, limite de potencia 600 W, reloj de memoria 17.001 MHz con offset +6000.
- VRAM por GPU: 82,72 GiB cargados en el reparto TP=2; el artefacto ocupa 156,22 GiB en disco y requiere un SSD NVMe local para almacenamiento.
- No cabe en GPUs de consumo: el minimo realista es un par de Blackwell SM120 de 96 GB; no es ejecutable en RTX 4090, 5090 ni A6000 por capacidad conjunta y por requerimiento de la ruta SM120 de HyperFlare.
- Despliegue: runtime propietario `flare` (HyperFlare, ignition, helios) con FlashInfer `b12x`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 29,3 s de arranque en frio; 225,83 tok/s a C=1 en prosa y 374,83 tok/s en JSON; 1.352,85 tok/s agregados a C=16 con 16 streams.
- Vision: `image_concurrency=2` habilitado con el codificador Pixtral.
- Memoria del host: el comando de referencia usa `--memory-limit -512M` y `--kv-cache-limit memory`, lo que evita residir la cache KV en RAM del host.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de benchmarks del autor frente a modelos comparables de la misma clase (por ejemplo otros MoE de 400B o distribuciones cuantizadas equivalentes). Los unicos puntos de referencia internos son la base de Eidonix (`eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw`) y la arquitectura Mistral 5 / Pixtral, sin cifras comparativas publicadas.

## Limitaciones y advertencias

- Formato y runtime propietarios: requiere HyperFlare (`flare`), Blackwell SM120 y el reparto TP=2/DCP=2; no hay evidencia de ejecucion en GPUs no Blackwell ni en runtimes estandar.
- Licencia `other`: no se detallan condiciones de uso comercial en la model card; hay que revisar los terminos enlazados antes de un despliegue en produccion, y ademas revisar la licencia de la base Mistral/Eidonix.
- Cuantizacion agresiva: 2,75 bpw en expertos MoE con PTQ puro de 0 QAD y `KL_lumped = 0.038492`; el scorecard de calidad (7/7) es limitado y conviene evaluar tareas propias, especialmente fuera del dominio medido.
- Idiomas: la prueba NIAH del scorecard se ejecuto con "0 CJK", por lo que el comportamiento en idiomas no latinos o en chino/japones/coreano no esta verificado.
- Cache KV en VRAM: la configuracion que ofrece 2,52M tokens consume 82,72 GiB por GPU; cualquier ajuste de contexto o concurrencia compite contra los 96 GB disponibles por unidad.
- Concurrencia maxima declarada: `max_active=16`; el throughput cae a 1.032 tok/s E2E a C=16, y no hay datos mas alla de ese punto.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad ni de generacion con citas; con contexto de hasta 545K tokens la precision real sobre el contenido se limita a las pruebas NIAH realizadas.
- Publicacion de terceros: la firma corresponde a `FujitsuPolycom` con `development: false` y 0 descargas / 0 likes en el momento de la consulta; no es una distribucion oficial de Mistral AI ni de Eidonix.
- El README no documenta datos de entrenamiento, idiomas, parametros activos ni el detalle completo del metodo de cuantizacion; los detalles tecnicos se limitan a los del bloque Key Export Settings.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw-TP2-FLARE
- Modelo base: https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw
- Perfil del autor de cuantizacion (Eidonix): https://huggingface.co/eidonix
