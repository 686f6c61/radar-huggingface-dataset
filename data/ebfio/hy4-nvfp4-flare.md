# ebfio/Hy4-NVFP4-FLARE

## Resumen

Hy4-NVFP4-FLARE es un núcleo de inferencia empaquetado para el modelo de lenguaje Tencent Hy4 en su variante cuantizada a NVFP4 (RedHatAI/Hy4-NVFP4), publicado por el usuario ebfio bajo el runtime Flare de NVIDIA (repositorio NVIDIA/hyperflare-inference). No es un checkpoint en formato estándar: el repositorio incluye pesos preparados, kernels CUDA compilados para SM103 y grafos de ejecución capturados, pensados para ejecutarse en una única NVIDIA DGX Station GB300 (GPU Blackwell SM103 con 250,7 GiB de HBM3e y 496 GiB de Grace LPDDR5X conectada por NVLink-C2C).

El modelo subyacente es un transformer MoE de 78 capas (1 densa + 77 MoE con 256 expertos enrutados top-8 y 1 experto compartido), en modalidad solo texto. La aportación de esta release ("v4") es un conjunto de optimizaciones de inferencia: cuantización dinámica 4-over-6 NVFP4 para los expertos MoE con compresión inline `csf_tma_v2`, clamp exacto de SwiGLU en ±10.0, GEMM agrupado multicast 2-CTA, un stager de prefill selectivo de 8 SM sobre TMA, decodificación especulativa DFly2 de 5 capas con `k = 6`, y un pool de KV de 1.048.576 tokens repartido entre VRAM HBM3e (642.560) y RAM de host Grace (406.016). Todo el paquete ocupa 402,54 GiB.

Es relevante ahora porque demuestra un despliegue de un MoE de gran escala en un único nodo GB300 sin GPU RTX auxiliar, con throughput de prefill sostenido de 7.563 tok/s a 8K y 6.702 tok/s a 128K, y decodificación de hasta 101,4 tok/s con `C = 1`. No obstante, su público es muy restringido: solo se puede cargar con el binario `flare` para `aarch64` incluido en el repo; Transformers, vLLM, SGLang y llama.cpp no pueden leer estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone de 78 capas: 1 densa + 77 MoE x 256 expertos enrutados top-8 + 1 experto compartido) mas drafter especulativo DFly2 de 5 capas con atencion privada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 de 256 expertos por capa MoE; numero exacto de parametros activos no publicado) |
| Longitud de contexto | Pool KV de 1.048.576 tokens (642.560 en HBM3e + 406.016 en RAM Grace); throughput medido hasta 128K tokens de entrada |
| Tipos de cuantizacion | NVFP4 dinamico 4-over-6 para MoE con compresion inline 4-bit `csf_tma_v2`; MXFP8 online en proyecciones lineales no-expertas y en el drafter DFly2; `lm_head` en BF16/FP32; clamp SwiGLU exacto +-10.0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | `tencent-hy-license-v1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Núcleo de runtime Flare (pesos preparados + kernels CUDA SM103 + grafos CUDA capturados); no compatible con safetensors/GGUF estandar ni con Transformers, vLLM, SGLang o llama.cpp |

## Arquitectura y entrenamiento

El modelo base es Tencent Hy4 (`tencent/Hy4`), una arquitectura de mezcla de expertos con 78 capas en total: una capa densa y 77 capas MoE, cada una con 256 expertos enrutados (top-8 activos) mas un experto compartido. Sobre ese backbone solo-texto se aplica la cuantizacion NVFP4 de `RedHatAI/Hy4-NVFP4` (revision `88e74418d42f061b06c2b99e23e5a0a8df9c1fa3`), de la que se conservan 238.451 claves de texto y se excluyen 649 claves de ViT, confirmando que la release es exclusivamente texto a texto.

El entrenamiento original de Hy4 no se documenta en la informacion disponible: no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se detalla es el stack de inferencia Flare v4: cuantizacion dinamica por token 4-over-6 NVFP4 con clamp exacto de SwiGLU en ±10.0 (coseno 0,998154 frente a referencia FP32 con clamp bajo estres de outliers, frente a 0,747081 sin clamp); GEMM agrupado 2-CTA multicast `512x16_2x1` (+1,84 ms, +7,2% en 77 capas MoE a M = 8, coseno 0,999995); `Slab-3 overlap_shadow=True` con lookahead de sombra iHC de 2 capas (calibracion top-8 de 43,5% a 69,9%); un stager de prefill selectivo de 8 SM sobre TMA (9,02 ms/capa a M = 8.192, 2,21x mas rapido que el Direct C2C del v3 y 1,59x que DMA de 2 flujos); pools HBM elasticos de 9.216 slots (calibracion knapsack multdominio de 8.192 tokens que sube la residencia estatica en HBM de 46,4% a 76,4%, con 84,61% de hit rate en servicio real); decodificacion especulativa DFly2 de 5 capas con `k = 6` y aceptacion media del 68,72% (78,12% a profundidad 1); y grafos `4x SCORED_PREFILL` para prompt logprobs.

## Capacidades

- Generacion de texto solo-texto (sin vision; las 649 claves ViT estan excluidas del paquete).
- Razonamiento multi-turno con ventanas de hasta 1.048.576 tokens de pool KV, con throughput de prefill medido hasta 128K tokens de entrada.
- Codigo: el autor reporta 101,4 tok/s de pico en decodificacion `C = 1` en dominio `code`.
- Llamada a herramientas nativa via `HY_ARGUMENT_TAGS` con soporte de JSON y streaming SSE (4/4 comprobaciones superadas, 0 etiquetas filtradas) y soporte estricto de gramaticas, gracias al parche `recipe/hy4-tools-inference.patch`.
- Prompt logprobs nativos via grafos `SCORED_PREFILL` (3/3 comprobaciones, 511/511 posiciones, top-20 logprobs, 0 valores no finitos).
- Decodificacion especulativa adaptativa con el drafter DFly2 incluido (`--speculative-method dflash2 --mtp-draft-tokens 6`).
- Capacidades multilingues limitadas a ingles y chino.
- Alta concurrencia: `C = 4` alcanza 99,6 tok/s de mediana en 4 dominios, con pico de 118,5 tok/s en dominio `tool`.

## Casos de uso

- Servicio de generacion de texto de gran contexto en un unico nodo GB300: el pool KV de 1.048.576 tokens permite manejar documentos de cientos de miles de tokens, y el stager de prefill mantiene 6.702 tok/s a 128K tokens de entrada, adecuado para cargas de analisis de documentos extensos sin dividir manualmente el contexto.
- Agentes con llamada a funciones: el soporte nativo `HY_ARGUMENT_TAGS` con parsing JSON y SSE permite integrar Hy4 en orquestadores de agentes que requieren tool calling estructurado, con la ventaja de no necesitar capas intermedias de reparacion.
- Generacion de codigo asistida en IDE o servicio interno: el pico de 101,4 tok/s a `C = 1` en dominio `code`, con decodificacion especulativa adaptativa, lo hace apto para completado de codigo interactivo.
- Evaluacion y comparacion de modelos con logprobs por posicion: los grafos `SCORED_PREFILL` devuelven top-20 logprobs para 511 posiciones verificadas, util para scoring de respuestas, deteccion de alucinacion por entropia y evaluacion automatizada de calidad.
- Chat de atencion al cliente en ingles y chino: la ventana de contexto amplia combinada con concurrencia `C = 4` a 99,6 tok/s permite conversaciones multi-turno con historial extenso y salida en streaming SSE.
- Inferencia de baja latencia en despliegues `aarch64`: el binario `flare` autocontenido para `aarch64` y el runtime en un solo nodo GB300 simplifican el empaquetado en pipelines on-premise sin dependencias de GPU auxiliar RTX.
- Ajuste fino de parametros de cuantizacion 4-over-6 para investigacion: la calibracion knapsack de 8.192 tokens y el desglose de hit rate HBM (84,61%) sirven como referencia reproducible para quien evalue residencia de expertos en MoE cuantizados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Prefill a 8K | 7.563 +- 2 tok/s (n = 3, cache fria, 0 evictions) |
| Prefill a 16K | 7.458 +- 2 tok/s |
| Prefill a 32K | 7.346 +- 6 tok/s |
| Prefill a 64K | 7.142 +- 32 tok/s |
| Prefill a 128K | 6.702 +- 40 tok/s |
| MoE a M = 8.192 (8 SM / 144 SM) | 9,02 ms/capa (11.799,2 tok/s), 2,21x frente a Hy4-v3 Direct C2C (19,95 ms/capa) |
| Decodificacion pico `C = 1` | 101,4 tok/s (dominio code) |
| Decodificacion mediana `C = 4` | 99,6 tok/s (media de medianas en 4 dominios); pico 118,5 tok/s (dominio tool) |
| Aceptacion DFly2 | 68,72% global; 78,12% a profundidad 1 |
| Cos de cuantizacion NVFP4 + clamp +-10.0 | 0,998154 frente a referencia FP32 con clamp (0,747081 sin clamp) |
| Cos de GEMM multicast 2-CTA | 0,999995 |
| Hit rate de residencia HBM | 84,61% (11,74M hits / 2,14M misses, 0 evictions) |
| Checks de herramientas `HY_ARGUMENT_TAGS` | 4/4 superados, 0 etiquetas filtradas |
| Checks `SCORED_PREFILL` | 3/3 superados (511/511 posiciones, top-20 logprobs, 0 no finitos) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 402,54 GiB, con 642.560 tokens de KV pool en los 250,7 GiB de HBM3e de la GB300 y 406.016 tokens en los 496 GiB de RAM Grace LPDDR5X.
- GPU recomenda: NVIDIA DGX Station GB300 (SM103) con un solo chip, sin GPU RTX auxiliar (`0` companion RTX GPU).
- No cabe en GPUs de consumo: el requisito es un nodo GB300 con HBM3e y CPU Grace; no se documenta soporte para A100, H100 ni RTX 4090.
- Opciones de despliegue: exclusivamente el binario `flare` standalone para `aarch64` en `main/bin/linux-aarch64/flare` (sha256: 5a63208cf213e759eb8da1753ba5c623d700d04c42aca6828e6e17cab2e68d81), compilado desde NVIDIA/hyperflare-inference@ec667095. No compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Latencia y throughput: prefill de 7.563 tok/s a 8K y 6.702 tok/s a 128K; decodificacion de 101,4 tok/s a `C = 1` y 99,6 tok/s a `C = 4`; GEMM MoE a 9,02 ms/capa con `M = 8.192` sobre 8 SM de 144 SM de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-NVFP4-FLARE (ebfio) | no disponible (MoE 256 expertos, top-8) | 1.048.576 tokens (pool KV) | 7.563 tok/s prefill 8K; 101,4 tok/s decodificacion `C = 1` | tencent-hy-license-v1.0 | Solo binario `flare` aarch64 en GB300 |
| RedHatAI/Hy4-NVFP4 | no disponible | no disponible | no disponible | licencia derivada de tencent hy | Pesos compressed-tensors NVFP4 en safetensors, cargables en vLLM |
| tencent/Hy4 | no disponible | no disponible | no disponible | tencent-hy-license-v1.0 | Pesos originales del backbone Hy4 |
| Hy4-v3 (version anterior del runtime Flare) | no disponible | no disponible | Prefill Direct C2C a 19,95 ms/capa frente a 9,02 ms/capa del v4 | tencent-hy-license-v1.0 | No disponible en la informacion |

No se dispone de datos de modelos comparables de terceros (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: el repo contiene pesos preparados, kernels CUDA compilados para SM103 y grafos CUDA capturados; Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos ficheros. Quien necesite pesos NVFP4 estandar debe usar `RedHatAI/Hy4-NVFP4`.
- Dependencia de hardware: disenado exclusivamente para una DGX Station GB300 (SM103) bajo `aarch64`; no hay alternativa documentada para otros aceleradores ni para GPUs de consumo.
- Contexto: aunque el pool KV alcanza 1.048.576 tokens, solo se documenta prefill medido hasta 128K tokens de entrada; el comportamiento mas alla de ese punto no esta verificado.
- Idiomas: solo ingles y chino; no se documenta soporte de otros idiomas, incluido el castellano.
- Licencia: `tencent-hy-license-v1.0`, con restricciones de uso comercial que deben revisarse antes de despliegues en produccion; las condiciones no se detallan en la informacion disponible.
- Alucinacion y sesgos: no se documentan evaluaciones especificas de sesgo ni tasas de alucinacion; la cuantizacion NVFP4 con clamp +-10.0 tiene un coseno de 0,998154 frente a la referencia con clamp, lo que implica una deriva numerica pequena pero no nula.
- Riesgo de fragilidad operativa: la release depende de una unica revision de repositorio (`gb300`) y de un binario `flare` firmado por el autor (`gb300-tp1-202612281611`, core_id 446fd8316e0971830f0447c8ed312122f3ec8dcd5fe5c66c4a1ce7f3eeec890e); cambios en el runtime o en el parche `recipe/hy4-tools-inference.patch` pueden romper la compatibilidad.
- Excluye capacidades de vision: las 649 claves ViT se descartan explicitamente, por lo que el modelo es solo-texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebfio/Hy4-NVFP4-FLARE
- Revision `gb300`: https://huggingface.co/ebfio/Hy4-NVFP4-FLARE/tree/gb300
- Binario `flare` aarch64: https://huggingface.co/ebfio/Hy4-NVFP4-FLARE/tree/main/bin/linux-aarch64
- Parche de herramientas: https://huggingface.co/ebfio/Hy4-NVFP4-FLARE/blob/main/recipe/hy4-tools-inference.patch
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Commit del runtime usado: NVIDIA/hyperflare-inference@ec667095
- Backbone original: https://huggingface.co/tencent/Hy4
- Vertex cuantizado de referencia: https://huggingface.co/RedHatAI/Hy4-NVFP4 (revision `88e74418d42f061b06c2b99e23e5a0a8df9c1fa3`)
