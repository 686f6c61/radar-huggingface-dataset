# FujitsuPolycom/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-TP4

## Resumen

WARMIND-1214 v4.0 BVT33 PAIR8K DUO v4.0 Flare TP4 es una distribucion cuantizada y preempaquetada del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por FujitsuPolycom bajo el runtime FLARE (v0.7.10+). El modelo base se ha convertido a un formato de "cores" HyperFlare preparados para ejecutarse en 4 GPU Blackwell con paralelismo tensor de grado 4 (TP=4) y paralelismo de expertos de grado 2 (EP=2) sobre los 384 expertos enrutados, lo que permite servir un modelo de gran tamano en hardware de escritorio o de centro de datos con NVMe local.

La relevancia del artefacto radica en su enfoque: en lugar de reentrenar, reutiliza la cuantizacion BVT v3.3 de Eidonix con codificacion PAIR8K de 2.600 bits por peso y el "spine" QAD v2.2 de 543.6B parametros, anadiendo un mecanismo de steering en vivo (DUO) con escala conmutable entre 0.0 y 1.0 sin recargar pesos. Esto lo convierte en una pieza de infraestructura para despliegues Blackwell de 4 nodos o 4 GPU PCIe, con decodificacion especulativa MTP-7 y vision de 4 vias.

El repositorio ocupa 445 GB y esta firmado por la clave oficial de FujitsuPolycom; incluye dos ramas verificadas, `@gb10` (4x DGX Spark) y `@gb202` (4x RTX PRO 6000 Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (herencia DeepSeek-V4.1-Flash-1214), con MTP-7 para decodificacion especulativa, vision de 4 vias y tablas Engram en disco |
| Parametros totales | 543.6B (spine QAD v2.2 completo, segun model card); 384 expertos enrutados |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K–285K tokens de contexto efectivo (NIAH 100%); 16384 tokens por chunk de prefill |
| Tipos de cuantizacion | BVT v3.3 + PAIR8K a 2.600 bpw (MoE bank); mxfp8 en `@gb10`, nvfp4 en `@gb202`; QAD v2.2 en el spine |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | cores HyperFlare (runtime `flare`, libreria declarada `flare`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura deriva del modelo base DeepSeek-V4.1-Flash-1214, un transformer MoE multimodal. La distribucion BVT33 PAIR8K mantiene intacto el dimensionado de los expertos: cada experto tiene dimension intermedia I=1152 (9 bloques de 128 elementos) y se aplican bloques Walsh-Hadamard H128 sobre la dimension intermedia. El diseno opta por TP=4 simetrico en atencion, expertos compartidos, embeddings, LM head, muestreo paralelo de vocabulario, MTP-7, vision y Engram, pero usa TP=2 x EP=2 sin perdida sobre los 384 expertos enrutados: los rangos 0 y 2 sirven expertos 0..191 y los rangos 1 y 3 sirven 192..383, repartiendo el footprint de MoE en ~41.74 GiB y ~40.53 GiB por rango.

La cuantizacion proviene de Local Inference Lab con el codec BVT v3.3 de D-Rock/Eidonix y la codificacion PAIR8K de Festr (2.600 bpw, KL 0.0258 medida frente al modelo sin cuantizar). La innovacion anadida por FujitsuPolycom es el control DUO: un parametro `steering_scale` que, en 0.0, reproduce el comportamiento stock bit a bit, y en 1.0 activa el steering de WARMIND-1214 sin recargar pesos; la identidad del modelo (`8cd2becc57b4...`) es compartida entre ambas ramas para permitir pooling de KV Selene sin flags adicionales. No se documenta el dataset de entrenamiento ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modalidad multimodal image-text-to-text.
- Vision de 4 vias integrada en el pipeline de inferencia.
- Decodificacion especulativa MTP-7 on-card, con verificacion adaptativa en la rama `@gb202`.
- Steering en vivo conmutable (`steering_scale` 0.0 ↔ 1.0) en batches mixtos con aislamiento por prefijo.
- Concurrencia de hasta 32 peticiones simultaneas (`--max-concurrency 32`).
- Contexto largo efectivo con 100% de recall NIAH hasta 256K–285K tokens.
- Soporte de tablas Engram respaldadas en disco con cache configurable (4 GiB en `@gb10`, 16 GiB en `@gb202`).
- Sin evidencia documentada de tool calling, function calling ni capacidades de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente con contexto largo: el modelo mantiene conversaciones multi-turno de hasta 285K tokens con recall verificado al 100% en NIAH, adecuado para historiales extensos por usuario y politicas corporativas largas.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text con vision de 4 vias permitiria extraer y razonar sobre capturas, formularios o diagramas junto a texto largo en un mismo prompt.
- Generacion de codigo asistida en produccion: los benchmarks medidos en `@gb202` muestran 497 tok/s en Python y 402 tok/s en Rust por peticion individual, utiles para asistentes de codigo de baja latencia.
- Despliegue de inferencia de gran modelo en hardware de escritorio: 4x DGX Spark con 128 GB cada uno ejecutan el modelo completo con 51–52 GiB cargados por GPU, habilitando despliegues on-premise sin centros de datos.
- Servicio de alto throughput en un solo host: 4x RTX PRO 6000 Blackwell alcanzan 3,049.8 tok/s agregados con C=32, apto para APIs internas con carga sostenida.
- Experimentacion con steering controlado: la escala DUO permite alternar entre comportamiento stock y comportamiento WARMIND sin recargar pesos, util para evaluaciones A/B de comportamiento en produccion.
- Pooling de KV entre arquitecturas: la identidad de modelo compartida (`8cd2becc57b4...`) y la compatibilidad DCP=1 permiten compartir caches de KV entre las ramas `@gb10` y `@gb202` en flujos Selene.

## Benchmarks y rendimiento

| Rama | Prefill en frio (128K / 256K) | Decode solo C=1 (MTP-7) | Agregado C=32 | Tiempo de arranque |
|---|---:|---:|---:|---:|
| `@gb10` (4x DGX Spark) | 12.24K / 12.20K tok/s | 147–155 Rust, 144 JSON, 86 a 128K | 548.2 (pico 560.7) | 20.5–34.5 s |
| `@gb202` (4x RTX PRO 6000) | 63.1K / 64.0K tok/s | 518 JSON, 497 Python, 402 Rust, 310 a 128K | 3,049.8 tok/s | 41.8 s |

Notas de la medicion: 16,384 tokens por chunk de prefill, 0 kB de swap, 0 preemptions, 0 loops CJK, 100% recall NIAH hasta 256K–285K tokens. La KL reportada de la cuantizacion de referencia PAIR8K es 0.0258. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 51.3–52.6 GiB cargados por GPU en `@gb10`; 49.3–50.6 GiB por GPU en `@gb202`; KV cache en VRAM puro de 55.1M–57.1M tokens (`@gb10`, DCP=1) y 52.24M tokens (`@gb202`, DCP=1).
- GPU recomendadas: 4x NVIDIA DGX Spark 128 GB (SM121 / gb10) con anillo ConnectX-7 RoCEv2; o 4x NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120 / gb202) en un solo host PCIe.
- No cabe en GPU consumer: no se documenta ejecucion en RTX 4090 ni similares; el requisito minimo es 4 GPU Blackwell de centro de datos o DGX Spark.
- Almacenamiento: NVMe local con ~390 GiB por rama (incluye 188.8 GiB de tablas Engram en disco deduplicadas via HF Xet); evitar shares de red e imagenes loopback.
- Opciones de despliegue: CLI stock de `flare` v0.7.10+ con firma `--publisher-keys publisher.json`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 12.2K–64.0K tok/s segun rama; decode individual 144–518 tok/s (JSON/Python/Rust) y caida a 86–310 tok/s a 128K de contexto; agregado 548.2 tok/s en `@gb10` y 3,049.8 tok/s en `@gb202`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 v4.0 BVT33 PAIR8K DUO Flare TP4 | 543.6B (spine), 384 expertos | hasta 285K | 548.2–3,049.8 tok/s agregado (C=32) | MIT | Hugging Face, 4 GPU Blackwell |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE (Local Inference Lab) | 543.6B (misma base) | no disponible | no disponible | no disponible | Hugging Face |
| WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202 (JCartu) | 543.6B (misma base) | no disponible | no disponible | no disponible | Hugging Face, TP=2 |

## Limitaciones y advertencias

- Requiere hardware muy especifico (4x DGX Spark o 4x RTX PRO 6000 Blackwell); no hay soporte documentado en GPU consumer ni en configuraciones con menos de 4 GPU.
- El modelo depende del runtime `flare` v0.7.10+, una libreria no estandar; la portabilidad a otros runtimes (vLLM, llama.cpp, Ollama) no esta documentada.
- La cuantizacion a 2.600 bpw introduce una divergencia medida de KL 0.0258 respecto al modelo sin cuantizar; puede degradar tareas sensibles a precision en dominios largos.
- No se documentan sesgos conocidos, idiomas soportados ni datos de entrenamiento; no es posible evaluar riesgo de alucinacion sin datos.
- El steering DUO introduce un modo de comportamiento no documentado en detalle: la opcion `steering_scale=1.0` cambia el comportamiento del modelo respecto al stock y debe validarse antes de produccion.
- Licencia MIT declarada, pero los modelos base y de referencia tienen licencias no especificadas en la informacion proporcionada, lo que exige verificacion antes de uso comercial.
- Almacenamiento de ~390 GiB por rama y 188.8 GiB de tablas Engram en disco implican dependencia de NVMe local; no se soportan shares de red ni imagenes loopback.
- No hay evidencia de soporte de tool calling ni agentes, lo que limita su uso en flujos que requieran function calling estandar.

## Enlaces

- Hugging Face (repositorio del modelo): https://huggingface.co/FujitsuPolycom/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-TP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion de referencia: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE
- Steering DUO (JCartu): https://huggingface.co/jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202
- Codec BVT v3.3: https://github.com/eidonix-ai/bvt
