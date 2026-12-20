# eidonix/NemoChonk-Nano-95B-A7B-Preview-BVT22-1.78bpw-TP1-RTX5090-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-Preview-BVT22-1.78bpw-TP1-RTX5090-FLARE es una version cuantizada de forma agresiva del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario eidonix como research preview. El modelo original es un hibrido MoE + Gated DeltaProduct de 95.000 millones de parametros totales con 7.000 millones activos, orientado a generacion de texto. Esta variante aplica cuantizacion post-entrenamiento pura (PTQ, sin QAD ni fine-tuning) con el esquema BVT v2.2 a 1,78 bits por peso en los expertos enrutados, lo que reduce el peso en disco a unos 26,4 GiB y permite ejecutarlo en una unica NVIDIA GeForce RTX 5090 de 32 GiB.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 95B puede caber y servirse en hardware de consumo Blackwell (SM120 / gb202) con decodificacion especulativa MTP-5 activa y hasta 1.048.832 tokens de contexto efectivos combinando VRAM y RAM del host. El runtime requerido es NVIDIA FLARE, no llama.cpp ni vLLM, y el modelo se distribuye como exportacion solo texto (sin codificador de vision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido MoE + Gated DeltaProduct (transformer con mezcladores GDP y 28 capas MoE enrutadas) |
| Parametros totales | 95B (modelo base) |
| Parametros activos | 7B (modelo base) |
| Longitud de contexto | Hasta 1.048.832 tokens con extension automatica a RAM del host; 589.824 tokens en VRAM pura con MTP-5 |
| Tipos de cuantizacion | BVT v2.2 mixta {1.50, 1.75, 2.00, 2.25, 2.50} bpw en expertos enrutados (media 1,7797 bpw); MTP draft a 1,75 bpw uniforme; GDP en MXFP8; embeddings y lm_head en BF16; atencion, expertos compartidos y FFN densas en MXFP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core nativo de NVIDIA FLARE (rama gb202); tamano del repo 28,4 GB, core almacenado 26,4 GiB |

## Arquitectura y entrenamiento

El modelo base combina capas MoE con 512 expertos por capa y top-10 enrutamiento en 28 capas del backbone, junto con mezcladores Gated DeltaProduct (GDP) que sustituyen a la atencion clasica en parte de la red. Incluye una capa MTP (multi-token prediction) usada como draft model para decodificacion especulativa MTP-5. El export es solo texto: se omitio el codificador de vision del modelo original para liberar 3,1 GiB que se destinan a cache KV.

Esta variante concreta no se ha entrenado ni ajustado: es PTQ puro. Los expertos enrutados se cuantizan con BVT v2.2 en una asignacion convexa de tasas mixtas que promedia 1,7797 bpw (18,69 GiB, un 58,1% menos que el MXFP4 nativo). La capa MTP draft se cuantiza a 1,75 bpw uniforme (0,66 GiB, -58,5% frente a MXFP4) y mantiene activa la decodificacion especulativa MTP-5 con una cabeza de vocabulario draft en NVFP4. Los mezcladores GDP se empaquetan en MXFP8 nativo (-1,77 GiB frente a BF16, con impacto KL inferior a +0,0015 nats). Embeddings y lm_head permanecen en BF16 sin perdida. El runtime compilado usa FLARE core con `--prefill-chunk-size 2048`, `--max-concurrency 4` y `--mtp-draft-tokens 5`.

## Capacidades

- Generacion de texto autoregresiva con contexto muy largo (hasta ~1M tokens con extension a RAM).
- Razonamiento y matematicas: las comprobaciones exactas de math pasan 5/5 en la verificacion del autor.
- Codigo y salidas estructuradas: KL por dominio de 0,0732 nats en code y 0,0549 nats en structured.
- Tool calling / function calling: posiciones de tool-call con KL de 0,0117 nats y 100,0% de acuerdo top-1 con el profesor.
- Razonamiento multi-paso y uso como agente: el modelo base y el draft MTP estan disenados para flujos de varios pasos.
- Decodificacion especulativa MTP-5 integrada en el runtime FLARE.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no soportada en este export (solo texto).
- Audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contextos de cientos de miles de tokens gracias a la cache KV de 589.824 tokens en VRAM y hasta 1.048.832 tokens con extension a RAM, adecuado para historiales largos y politicas extensas.
- Generacion de codigo en produccion: soporta tool calling con 100% de acuerdo top-1 en posiciones de tool-call y KL de 0,0732 nats en codigo, por lo que puede integrarse en pipelines de CI/CD que invocan herramientas externas.
- Asistentes de agentes multi-paso: la decodificacion especulativa MTP-5 y la concurrencia de hasta 4 streams permiten servir varios agentes simultaneos en una sola RTX 5090 con 524,6 tok/s agregados.
- Analisis de documentos legales largos: el dominio legal registra KL de 0,0943 nats y el contexto de ~1M tokens permite cargar contratos o expedientes completos sin trocear.
- Procesamiento de codigo y salidas estructuradas: el dominio structured (KL 0,0549) y code (0,0732) lo hacen apto para generacion de JSON, esquemas y transformaciones de datos.
- Investigacion en cuantizacion extrema: sirve como caso de estudio reproducible de PTQ a 1,78 bpw sobre un MoE de 95B en hardware de consumo, con metricas KL verificadas frente al profesor nativo.
- Despliegue en estaciones de trabajo con una sola GPU de consumo: permite ejecutar un modelo de 95B en una RTX 5090 sin cluster ni GPUs de centro de datos.

## Benchmarks y rendimiento

Calidad (KL FP64 frente al profesor nativo MXFP4/MXFP8/BF16, 32 conversaciones, 8 dominios, 512 posiciones):

| Metrica | Valor en RTX 5090 (MTP-5) |
|---|---|
| KL medio macro [IC 95%] | 0,0789 nats [0,0666; 0,0917] |
| KL mediano | 0,0661 nats |
| Acuerdo top-1 con el profesor | 88,67% |
| KL / top-1 en tool-call | 0,0117 nats / 100,0% |
| KL / top-1 en EOS | 0,0237 nats / 93,55% |
| Comprobaciones exactas de math | 5 / 5 |

KL por dominio: math 0,0151; tools 0,0360; structured 0,0549; code 0,0732; chat 0,0746; legal 0,0943; grounding 0,1040; prose 0,1792.

Rendimiento en RTX 5090 (32 GiB), prompts frios y 256 tokens generados:

| Carga | MTP-5 | MTP-0 |
|---|---|---|
| Prefill frio 2K (C=1) | 15.820 tok/s (TTFT 0,13 s) | 16.045 tok/s (TTFT 0,13 s) |
| Prefill frio 8K (C=1) | 10.585 tok/s (TTFT 0,77 s) | 17.064 tok/s (TTFT 0,48 s) |
| Decode 2K -> 256 (C=1) | 150,9 tok/s medio (164,1 pico) | 165,4 tok/s |
| Decode 2K -> 256 (C=4 agregado) | 524,6 tok/s suma (563,4 comprometido, 131,2/stream) | 358,2 tok/s suma (346,2 comprometido) |

Arranque en frio del servidor con `--verify-weights`: 15,3 s con MTP-5 y 16,7 s con MTP-0.

## Requisitos de hardware

- VRAM: 27,03 GiB de huella estatica en dispositivo; 3,75 GiB libres para cache KV en VRAM con MTP-5 (9.216 paginas = 589.824 tokens) y 3,81 GiB con MTP-0 (9.433 paginas = 603.712 tokens).
- GPU objetivo: una unica NVIDIA GeForce RTX 5090 de 32 GiB (SM120 / gb202, TP=1). El autor indica que funciona en cualquier GPU Blackwell SM120 / gb202 con 32 GiB o mas.
- No cabe en GPUs consumer de 24 GiB ni en generaciones anteriores (Ampere, Ada) segun los requisitos del runtime FLARE.
- Despliegue: exclusivamente mediante NVIDIA FLARE core en la rama gb202 (`flare run ... --gpus 0 --max-concurrency 4 --mtp-draft-tokens 5`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,13 s en prefill 2K y 0,77 s en prefill 8K con MTP-5; decode de 150,9 tok/s en C=1 y 524,6 tok/s agregados en C=4.
- Extension de contexto: anade 2,8 GiB de RAM del host (MTP-5) o 2,6 GiB (MTP-0) para alcanzar ~1M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NemoChonk-Nano-95B-A7B-Preview BVT22 1,78 bpw) | 95B totales / 7B activos | Hasta 1.048.832 tokens | BVT v2.2 a 1,78 bpw | Apache 2.0 | Hugging Face, runtime FLARE |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | No disponible en la info proporcionada | MXFP4/MXFP8/BF16 nativo | No disponible | Hugging Face |
| Alternativas de 95B-100B MoE en hardware de consumo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Research preview: cuantizacion PTQ pura sin QAD ni fine-tuning; la perdida de calidad es medible (KL medio 0,0789 nats, prose 0,1792 nats, grounding 0,1040 nats).
- Solo texto: el codificador de vision fue omitido; no admite entradas de imagen.
- Dependencia exclusiva de NVIDIA FLARE en la rama gb202; no hay soporte documentado para otros runtimes, lo que limita la portabilidad.
- Hardware muy restringido: requiere una GPU Blackwell SM120 / gb202 con 32 GiB o mas; no funciona en RTX 4090, A100 ni H100 segun la informacion del autor.
- Concurrencia limitada a `--max-concurrency 4`; no se documenta comportamiento con cargas mayores.
- En prompts de alta entropia, MTP-5 puede ser mas lento que MTP-0 en decode C=1 (150,9 frente a 165,4 tok/s) y en prefill 8K (10.585 frente a 17.064 tok/s); el beneficio especulativo aparece en C=4 y en texto natural.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente al modelo base; no se han publicado tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime FLARE pueden tener condiciones adicionales no detalladas en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/NemoChonk-Nano-95B-A7B-Preview-BVT22-1.78bpw-TP1-RTX5090-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio, paper o blog de NVIDIA FLARE: no disponible en la informacion proporcionada.
