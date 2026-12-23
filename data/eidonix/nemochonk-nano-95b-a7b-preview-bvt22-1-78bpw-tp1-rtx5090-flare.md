# eidonix/NemoChonk-Nano-95B-A7B-Preview-BVT22-1.78bpw-TP1-RTX5090-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-BVT22-1.78bpw-TP1-RTX5090-FLARE es una cuantizacion experimental (research preview) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer MoE de 95B parametros totales con 7B activos. La publica el usuario eidonix el 20 de diciembre de 2026 y utiliza una codificacion propietaria denominada BVT (Blackwell-Vernier-Trellis) a 1,78 bits por peso (bpw) en las capas MoE enrutadas, con el objetivo de comprimir el modelo hasta que quepa en una unica GPU Blackwell de 32 GB (RTX 5090, sm_120) en tensor-parallel 1 (TP1).

El modelo esta disenado para inferencia en un solo RTX 5090 con el runtime Flare y decodificacion especulativa MTP-5 (1,75 bpw sobre la capa MoE draft). La cuantizacion es PTQ pura (sin QAD ni fine-tuning posterior), con embeddings y lm_head en BF16 y capas densas, atencion y GDP mixers en MXFP8. En el repositorio se reportan 590K tokens de KV cache en VRAM (1,05M con extension en RAM del host), 150-165 tok/s en decode C=1 y hasta 563 tok/s agregados en C=4 con MTP-5.

Su relevancia actual radica en demostrar que un MoE de 95B puede servirse en hardware de consumo de gama alta (RTX 5090) con calidad cercana al profesor original (KL macro de 0,0789, Top-1 del 88,7%) y contexto efectivo de hasta 1M tokens. Es un artefacto de evaluacion comunitaria, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE enrutadas, GDP mixers, atencion MXFP8, capas densas/shared) |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 590K tokens en VRAM (3,75 GiB) / 1,05M tokens con extension en RAM del host (+2,8 GiB) |
| Tipos de cuantizacion | BVT 1,78 bpw mixto en MoE enrutadas; BVT 1,75 bpw en capa MTP-5 draft; MXFP8 en GDP mixers, atencion, dense/shared; BF16 en embeddings y lm_head |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" del upstream) |
| Formato de pesos | Runtime propietario Flare (repo de 28,4 GB; core en disco 26,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 95B parametros totales con 7B activos, con 28 capas MoE enrutadas y mezcladores GDP (probablemente gated dense paths o similar, la model card no lo detalla). Sobre ese base, eidonix aplica cuantizacion post-entrenamiento (PTQ pura, sin QAD ni fine-tuning) con la codificacion BVT a 1,78 bpw en las capas MoE enrutadas, lo que supone una reduccion del 58,1% respecto al MXFP4 nativo. Las capas densas, atencion, shared y GDP mixers se mantienen en MXFP8 y los embeddings y lm_head en BF16 sin perdida.

La innovacion tecnica principal es la decodificacion especulativa MTP-5 (multi-token prediction con 5 tokens draft), cuya capa MoE draft tambien se cuantiza a 1,75 bpw BVT. El export se realiza con `--language-model-only`, omitiendo el encoder de vision de 3,1 GiB del modelo base, de modo que el conjunto quepa en 32 GB de VRAM con MTP-5 y 590K tokens de KV. No hay informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni uso de RLHF/DPO en la informacion disponible; el modelo es un derivado cuantizado del base, no un entrenamiento nuevo.

## Capacidades

- Generacion de texto en modo solo texto (el encoder de vision del base se ha omitido en el export).
- Razonamiento y matematicas: la model card reporta 5/5 en comprobaciones funcionales de matematicas exactas y KL de 0,0151 en el dominio Math.
- Codigo: dominio Code con KL de 0,0732 frente al profesor.
- Tool calling / function calling: KL de 0,0117 y 100% Top-1 en el token `tool_call`.
- Razonamiento multi-paso y agentes: soporte de conversaciones multi-turno (evaluado en 32 conversaciones estratificadas en 8 dominios).
- Contexto largo: hasta 590K tokens en VRAM y 1,05M con extension en RAM del host.
- Decodificacion especulativa MTP-5 para acelerar decode en C=4.
- Capacidades multilingues: no disponible (no se enumeran idiomas).
- Modo thinking: no disponible (no se menciona en la model card).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 590K tokens en VRAM (1,05M con extension en RAM), lo que permite mantener historicos extensos de cliente sin truncar y con tool calling fiable (100% Top-1 en `tool_call`).
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision de PRs o generacion de tests, con 150-165 tok/s en C=1 y 563 tok/s agregados en C=4 en una sola RTX 5090.
- Agentes multi-paso: el soporte de tool calling con KL bajo (0,0117) y la decodificacion especulativa MTP-5 (59%+ de aceptacion depth-1 en texto natural y codigo) lo hacen adecuado para bucles de agente con varias llamadas encadenadas.
- Analisis de documentos legales largos: el dominio Legal tiene KL de 0,0943 y el contexto de 590K-1M tokens permite procesar contratos o expedientes completos en una sola pasada.
- Asistente de matematicas y razonamiento: con KL de 0,0151 en Math y 5/5 en comprobaciones exactas, es util para resolucion de problemas paso a paso en entornos de investigacion.
- Evaluacion de tecnicas de cuantizacion: el propio modelo es un artefacto de research preview para comparar BVT frente a MXFP4/MXFP8 y medir fidelidad frente al profesor en 8 dominios.
- Servicio local de bajo coste en una RTX 5090: para desarrolladores que quieran servir un MoE de 95B en hardware de consumo con hasta 4 peticiones concurrentes y KV de 1M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas de fidelidad frente al profesor y de rendimiento en vivo:

| Metrica | Valor |
|---|---|
| KL macro (8 dominios, 512 posiciones) | 0,0789 (IC 95% [0,0666, 0,0917], mediana 0,0661) |
| Top-1 global | 88,7% |
| KL Math | 0,0151 |
| KL Tools | 0,0360 |
| KL Structured | 0,0549 |
| KL Code | 0,0732 |
| KL Chat | 0,0746 |
| KL Legal | 0,0943 |
| KL Grounding | 0,1040 |
| KL Prose | 0,1792 |
| KL token `tool_call` | 0,0117 (100,0% Top-1) |
| KL token EOS | 0,0237 (93,6% Top-1) |
| Comprobaciones matematicas | 5/5 exactas |

| Carga de trabajo (RTX 5090, 32 GB) | MTP-5 | MTP-0 | Speedup MTP-5 |
|---|---:|---:|---:|
| Cold 2K prefill (C=1) | 15.820 tok/s (0,13 s TTFT) | 16.045 tok/s (0,13 s TTFT) | 0,99x |
| Cold 8K prefill (C=1) | 10.585 tok/s (0,77 s TTFT) | 17.064 tok/s (0,48 s TTFT) | 0,62x |
| Decode 2K -> 256 (C=1) | 150,9 tok/s (pico 164,1) | 165,4 tok/s | 0,91x |
| Decode 2K -> 256 (C=4 agregado) | 524,6 tok/s sum (563,4 committed, 131,2/req) | 358,2 tok/s sum (346,2 committed) | 1,46x / 1,63x |

## Requisitos de hardware

- VRAM: 27,04 GiB cargados en GPU (MTP-5) o 27,03 GiB (MTP-0); KV cache usable en VRAM de 3,75 GiB (589.824 tokens) o 3,81 GiB (603.712 tokens).
- RAM del host: ~2,8 GiB adicionales para la extension del KV pool hasta 1.048.832 tokens (MTP-5) o ~2,6 GiB para 1.048.576 tokens (MTP-0).
- GPU recomendadas: 1x NVIDIA GeForce RTX 5090 de 32 GB (sm_120, TP1) o cualquier GPU Blackwell gb202/sm_120 de 32 GB o mas.
- Driver: NVIDIA 595+ con CUDA 13.2.
- Disco: 26,4 GiB para el core (repo de 28,4 GB).
- Cabe en GPU de consumo: si, en una RTX 5090 de 32 GB; no cabe en GPUs de 24 GB o menos.
- Despliegue: runtime Flare (`flare run`), con `--gpus 0`, `--max-concurrency 4`, `--prefill-chunk-size 2048` y `--mtp-draft-tokens 5` (o 0 para maximo prefill). No se reporta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,13 s en 2K y 0,48-0,77 s en 8K; decode de 150-165 tok/s en C=1 y hasta 563 tok/s committed en C=4 con MTP-5; cold boot con verificacion de pesos en 15,3 s (MTP-5) o 16,7 s (MTP-0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible en la informacion | MXFP4/MXFP8 nativo (profesor) | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Este modelo (BVT 1,78 bpw) | 95B totales / 7B activos | 590K VRAM / 1,05M con RAM | KL 0,0789 vs profesor, Top-1 88,7% | mistral-5-ecosystem-open-weight-license | Hugging Face (eidonix), runtime Flare |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye otros modelos comparables de 95B MoE cuantizados a ~2 bpw para RTX 5090, por lo que la comparativa se limita al modelo base frente a esta version cuantizada.

## Limitaciones y advertencias

- Es un research preview para evaluacion comunitaria, no un modelo listo para produccion; la model card lo etiqueta explicitamente como tal.
- Solo texto: el encoder de vision de 3,1 GiB del modelo base se ha omitido en el export, por lo que no soporta entrada multimodal.
- Calidad degradada frente al profesor: KL macro de 0,0789 y Top-1 de 88,7%, con dominios mas afectados como Prose (KL 0,1792) y Grounding (KL 0,1040).
- Concurrencia limitada: compilado para `--max-concurrency 4` como maximo.
- Dependencia de hardware y runtime: requiere GPU Blackwell sm_120 de 32 GB o mas, driver 595+ (CUDA 13.2) y el runtime Flare; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Licencia: mistral-5-ecosystem-open-weight-license (categoria "other"); hay que revisar los terminos del upstream antes de uso comercial.
- Idiomas: no se enumeran idiomas soportados en la informacion disponible.
- Riesgo de alucinacion: no hay datos especificos en la model card; al ser una cuantizacion PTQ a 1,78 bpw, es esperable cierta perdida de fidelidad en dominios de prosa y grounding.
- Sesgos: no se reportan sesgos conocidos en la informacion disponible.
- El modelo base es un preview (NemoChonk-Nano-95B-A7B-Preview), por lo que hereda las limitaciones del preview upstream.
- El repositorio tiene 118 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Nano-95B-A7B-Preview-BVT22-1.78bpw-TP1-RTX5090-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
