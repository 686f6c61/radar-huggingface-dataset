# eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE es una version cuantizada y empaquetada para produccion del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de mezcla de expertos (MoE) de 422.000 millones de parametros totales y 24.000 millones de parametros activos. La publica el usuario eidonix bajo el formato FLARE y el esquema de compresion BVT v3.1 (Korobov-Weyl Circular Viterbi Trellis, tasa efectiva de 2,499997 bits por peso, 100% e2m1, sin QAD), pensado para ejecutarse en dos NVIDIA RTX PRO 6000 Blackwell (sm_120a, gb202) con tensor parallelism TP=2 y context parallelism DCP=2.

El modelo combina un tronco MoE con un modulo de vision Pixtral (entrada de imagenes marcada como [IMG]) y una cabeza de borrador MTP-5 en NVFP4 para decodificacion especulativa. El payload total del nucleo ocupa 152,616 GiB, unos 76,3 GiB por GPU, sin extensiones externas. Su relevancia actual radica en que demuestra que un modelo MoE de 422B puede servirse en un nodo de dos GPU consumer/workstation Blackwell con >3 millones de tokens de cache KV en VRAM pura y mas de 1.000 tokens/s agregados en concurrencia 16.

La ficha se basa unicamente en la informacion publicada en la model card y en los metadatos de Hugging Face; varios campos (idiomas, pipeline, parametros activos exactos) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con modulo de vision Pixtral y cabeza de borrador MTP-5 |
| Parametros totales | 422B (segun el identificador del modelo base) |
| Parametros activos | 24B (segun el identificador A24B) |
| Longitud de contexto | No disponible de forma explicita; la card reporta 3.063.808 tokens de cache KV en VRAM pura con MTP-5 y 3.096.576 con MTP-0, y pruebas de aguja en 32K |
| Tipos de cuantizacion | BVT v3.1 (100% e2m1, 2,499997 bpw efectivos, mixed-rate all7 2,00-4,00 bpw); MXFP8 en GDP y capas densas compartidas; BF12+CSR en LM head; NVFP4 en cabeza MTP-5 |
| Idiomas soportados | No disponibles |
| Licencia | other (no se detallan terminos en la model card) |
| Formato de pesos | safetensors firmados con Ed25519 (repo de 163,9 GB) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de mistralai/NemoChonk-Flash-422B-A24B-Preview, con 422B parametros totales y 24B activos. La card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; toda esa informacion figura como no disponible. Lo que si se documenta es el proceso de compresion aplicado por eidonix: BVT v3.1 sobre los expertos enrutados, con asignacion asimetrica w1 > w2 para la activacion clamped_relu2 (w2_importance_mult = 0,35), proteccion de capas tempranas mediante lsqrt, plegado de ganancia H_mid(A_hat) y beta_e por experto, y una tasa efectiva de 2,499997 bpw con cero QAD.

El empaquetado FLARE incluye tensor parallelism TP=2 y context parallelism DCP=2 (context_parallel_size=2), con chunk de prefill de 4096 y concurrencia maxima de 16. La cabeza de borrador MTP-5 en NVFP4 permite decodificacion especulativa con verificacion adaptativa (--mtp-adaptive-verification, 5 tokens de borrador). El modulo de vision Pixtral se ejecuta tambien en TP2 con concurrencia de imagen 1. La integridad se garantiza con pesos safetensors firmados offline con Ed25519 y un publisher.json en la raiz del repositorio y en la carpeta @gb202.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 422B con 24B parametros activos.
- Codigo y matematicas: la suite Gate B reporta 5/5 en matematicas y 3/3 en Python, con KLD de codigo de 0,02888 nats.
- Soporte de tool calling / function calling: 2/2 en JSON exacto de herramientas, con KLD de tools de 0,01259 nats.
- Razonamiento multi-paso y agentes: la decodificacion especulativa MTP-5 con verificacion adaptativa esta orientada a cargas de agente y chat multi-turno.
- Capacidades multimodales: vision Pixtral con entrada de imagen [IMG], con prueba de OCR exacta en TP2 en 0,421 s.
- Contexto largo: prueba de aguja exacta a 32K y mas de 3 millones de tokens de cache KV en VRAM pura.
- Modo de pensamiento: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con mas de 3 millones de tokens de cache KV en VRAM pura y concurrencia de hasta 16, el modelo puede mantener conversaciones multi-turno con historiales largos sin desbordar a memoria host, lo que reduce la latencia de recuperacion de contexto.
- Generacion de codigo en produccion: el soporte de tool calling con JSON exacto (2/2 en la suite Gate B) y el KLD de codigo de 0,02888 nats permiten integrarlo en pipelines de CI/CD para revision, generacion de parches y llamadas a herramientas.
- Analisis de documentos con OCR: el modulo Pixtral en TP2 lee imagenes y texto con readback exacto en 0,421 s, adecuado para extraccion de datos de facturas, formularios o capturas.
- Agentes autonomos multi-paso: la decodificacion especulativa MTP-5 con verificacion adaptativa y mas de 1.000 tokens/s agregados en concurrencia 16 lo hacen viable para bucles de agente con muchas llamadas a herramientas.
- Razonamiento matematico asistido: la suite Gate B pasa 5/5 en matematicas y el KLD de math es 0,00738 nats, apropiado para tutoria o resolucion de problemas con verificacion.
- Servicio de chat de alto rendimiento en un nodo de dos GPU: con 165,19 tok/s en concurrencia 1 y 951,5 tok/s de comunicacion en concurrencia 16, encaja en despliegues on-premise de dos RTX PRO 6000 Blackwell.
- Analisis de codigo sobre repositorios largos: la ventana de contexto efectiva (prueba de aguja exacta a 32K y cache KV de millones de tokens) permite indexar y razonar sobre codebases extensos.

## Benchmarks y rendimiento

| Metrica | Resultado medido | Notas |
|---|---|---|
| EidoCat v2.2.0 ctrl32 KLD (0 rondas spec) | 0,031363 nats, 91,406% Top-1 | Supera a BVT v2.2 2,55 bpw Top-1 (90,63%) en +0,78 pp |
| KLD por dominio | code 0,02888 (-30,3%), tools 0,01259, math 0,00738 | Medido en vivo con flare 0.7.7 --verify-weights |
| Gate B Behavioral Suite | 100% PASS | 5/5 Math, 3/3 Python, 32K Needle exact, 2/2 Tools JSON exact |
| OCR Pixtral Vision [IMG] en TP2 | PASS en 0,421 s | Readback multimodal exacto |
| Cache KV en VRAM pura (0,0 GiB host, DCP=2) | 3.063.808 tokens (MTP-5) / 3.096.576 (MTP-0) | +394K (+14,8%) frente a BVT v2.7 (2,67M) |
| Prefill en frio 2K / 8K / 32K | 9.305 / 9.547 / 10.297 tok/s | TTFT a 32K de 3,31 s (+21%-66% frente a BVT v2.7) |
| Decode real-chat C=1 Std / Coding (384 tok) | 165,19 / 161,40 tok/s | MTP-5 Adaptive ON |
| Decode real-chat C=4 / C=8 / C=16 (384 tok) | 477,7 / 691,0 / 951,5 tok/s de comunicacion (492,4 / 734,0 / 1.044,1 tok/s suma) | >1.044 tok/s agregados en 422B a TP2 |

## Requisitos de hardware

- VRAM estimada: 152,616 GiB de payload del nucleo, aproximadamente 76,3 GiB por GPU en TP=2, sin extensiones externas.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell (sm_120a, gb202) con TP=2 y DCP=2; es el unico objetivo declarado en la model card.
- Cabe en GPU consumer: no en GPUs consumer convencionales; requiere el nodo Blackwell especificado (dos RTX PRO 6000).
- Opciones de despliegue: runtime FLARE 0.7.7 o superior, con el comando `flare run ...@gb202 --gpus 0,1 --mtp-draft-tokens 5 --mtp-adaptive-verification --verify-weights`.
- Latencia y throughput: prefill de 9.305-10.297 tok/s segun longitud; TTFT de 3,31 s a 32K; decode de 165,19 tok/s en C=1 y hasta 1.044,1 tok/s agregados en C=16.
- Memoria de contexto: mas de 3 millones de tokens de cache KV en VRAM pura con 0,0 GiB en host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE | 422B totales / 24B activos | No disponible; >3M tokens de cache KV en VRAM | 91,406% Top-1, KLD 0,031363 nats; 165,19 tok/s en C=1 | other | Hugging Face (eidonix) |
| BVT v2.2 2,55 bpw (variante previa del mismo base) | 422B / 24B | No disponible | Top-1 90,63% | other | Segun la card, referencia interna de eidonix |
| BVT v2.7 (variante previa del mismo base) | 422B / 24B | 2,67M tokens de cache KV | Prefill y decode inferiores en un 21%-66% | other | Segun la card, referencia interna de eidonix |

No se dispone de comparativas con modelos externos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin terminos detallados en la model card: es necesario revisar el repositorio del modelo base antes de cualquier uso comercial.
- Hardware muy especifico: el empaquetado depende de sm_120a (RTX PRO 6000 Blackwell) y del runtime FLARE 0.7.7+; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la KLD de 0,031363 nats indica degradacion respecto al modelo base, aunque el impacto en tareas abiertas no se detalla.
- La cuantizacion a 2,499997 bpw introduce perdida respecto al modelo base; las metricas reportadas son internas de eidonix (EidoCat v2.2.0 y Gate B), no benchmarks publicos estandar como MMLU o HumanEval.
- El modelo base es un "Preview": puede haber cambios de API o comportamiento entre versiones.
- La firma Ed25519 y el publisher.json son mecanismos de integridad del publicador, no garantizan la calidad del modelo.
- La ventana de contexto no se declara de forma explicita; la evidencia de 32K procede de una prueba de aguja, no de una especificacion oficial.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
