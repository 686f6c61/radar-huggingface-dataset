# eidonix/NemoChonk-Nano-95B-A7B-Preview-FLARE

## Resumen
NemoChonk-Nano-95B-A7B-Preview-FLARE es un paquete de runtime precompilado publicado por el usuario eidonix sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo multimodal de tipo Mixture-of-Experts con 95,2B de parametros totales y 6,7B activos, ventana de contexto de 1.048.576 tokens y vision nativa Pixtral. El repositorio no distribuye pesos en formatos convencionales (safetensors o GGUF), sino "Flare cores" firmados con kernels CUDA compilados, grafos de ejecucion capturados y firmas Ed25519 del publicador, empaquetados en dos revisiones unificadas (`gb202` y `gb10`) de unos 58-60 GiB cada una.

El objetivo del paquete es ejecutar el modelo con precision de destino estrictamente sin perdida sobre hardware Blackwell concreto: 1 o 2 RTX PRO 6000 (SM120, 96 GiB) y 1 o 2 NVIDIA DGX Spark (SM121, 121 GiB de memoria unificada). Incluye optimizaciones como empaquetado unificado TP1+TP2 con deduplicacion del 99,5% de pesos, Decode Context Parallelism (DCP2) para repartir la KV cache entre dos rangos, compresion BF12 bit-exacta en `gb10` y decodificacion especulativa con cabezales MTP ajustados por plataforma.

Es relevante ahora porque muestra una via alternativa a la cuantizacion con perdida para servir modelos MoE de gran contexto en estaciones de trabajo y nodos unicos: en lugar de reducir precision del tronco, precompila kernels y grafos especificos para el silicio, a costa de perder portabilidad (Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Mistral 5 / NemoChonk) con vision Pixtral y decodificacion especulativa MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M); chunks de prefill de 8.192 tokens |
| Tipos de cuantizacion | BF16, MXFP4, MXFP8 (tronco); BF12 bit-exacto en `gb10`; cabezal MTP en MXFP8 (`gb202`, MTP-7) o NVFP4 (`gb10`, MTP-5) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | Flare core propietario (pesos preparados + kernels CUDA + grafos capturados + firmas Ed25519); no compatible con safetensors, GGUF, vLLM, SGLang, llama.cpp ni Transformers |

## Arquitectura y entrenamiento
El modelo base es un MoE de 95,2B parametros totales con 6,7B activos por token, con vision nativa Pixtral activada y decodificacion especulativa mediante cabezales MTP (Multi-Token Prediction). El paquete FLARE no modifica el modelo: prepara pesos, compila kernels CUDA y captura grafos de ejecucion para dos revisiones de plataforma. En `gb202` (RTX PRO 6000 Blackwell, SM120) se mantiene la precision de serie BF16/MXFP4/MXFP8 con cabezal MTP-7 en MXFP8; en `gb10` (DGX Spark, SM121) se aplica compresion BF12 bit-exacta (`max_uint16_diff == 0`) que reduce los pesos 2D BF16 de 16 a 12,015 bits por parametro mediante una ventana de exponente de 4 bits con clamp sin ramas y un epilogo CSR delta fusionado, con cabezal MTP-5 en NVFP4 para no saturar el bus LPDDR5X de 273 GB/s.

Innovaciones tecnicas destacadas: empaquetado unificado TP1+TP2 en una sola descarga de 58-60 GiB con deduplicacion LCM del 99,5%; Decode Context Parallelism (DCP2) que reparte la KV cache Sparse MQA entre dos rangos (128 tokens por pagina) con all-gather de candidatos en float32 solo de scores, gating de merge para prefijos cortos menores de 2048 y solapamiento comunicacion/computo en dos streams; reduccion de huella VRAM en `gb10` (59,59 GiB en TP1, 33,63 GiB por nodo en TP2) mediante GDPMultiLayerRecords compartidos, prefill DSA con `supertile_k=8192`, eliminacion de snapshot muerto de convolucion y scratch aliasing en ByteArena alineado a 256B. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento con modo think (`low`/`high`) mediante etiquetas think.
- Vision nativa Pixtral activada (pipeline image-text-to-text).
- Llamada a herramientas en paralelo (parallel tool calling).
- Soporte de agentes y razonamiento multi-paso.
- Contexto de 1.048.576 tokens con prefill en chunks de 8.192.
- Decodificacion especulativa MTP (MTP-7 en `gb202`, MTP-5 en `gb10`).
- Capacidades multilingues: no disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historial largo de cliente y documentos de referencia sin truncar; en `gb202-tp2` la KV pool de 18,37M tokens admite hasta 64 peticiones concurrentes.
- Analisis de documentos extensos y RAG de gran escala: con 1M de contexto y vision Pixtral, puede ingerir contratos, informes o expedientes completos con imagenes escaneadas en una sola pasada; el prefill medido de 400k tokens en `gb202-tp2` es de 24,65 s a 16.263 tok/s.
- Generacion de codigo en produccion: el soporte de tool calling en paralelo y el modo think permiten integrarlo en pipelines de CI/CD y asistentes de IDE que invocan herramientas de compilacion, tests o busqueda en repositorio.
- Agentes autonomos multi-paso: la combinacion de contexto de 1M, tool calling paralelo y razonamiento `high` lo hace adecuado para agentes que planifican y ejecutan tareas largas con muchas llamadas a herramientas.
- Despliegue on-premise en estacion de trabajo: en una sola RTX PRO 6000 (96 GiB) con `gb202-tp1` se sirve el modelo completo a precision de serie con 32 peticiones concurrentes y 4,62M tokens de KV pool, sin cuantizacion con perdida del tronco.
- Despliegue en nodo DGX Spark: en un unico DGX Spark con `gb10-tp1` se ejecuta con compresion BF12 bit-exacta, 16 peticiones concurrentes y 7,88-8,3M tokens de KV pool; con dos Sparks en cluster (`gb10-tp2-cluster`, DCP2) se alcanzan 23,97M tokens de KV pool.
- Procesamiento multimodal por lotes: clasificacion y extraccion de informacion de imagenes y documentos combinada con texto largo, aprovechando la vision nativa y el prefill de 14.000-18.500 tok/s.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican metricas de rendimiento de inferencia medidas por el autor:

| Metrica | `gb202-tp1` (1x RTX PRO 6000) | `gb202-tp2` (2x RTX PRO 6000, DCP2) |
|---|---|---|
| Concurrencia maxima | 32 | 64 |
| Arranque en frio (con verificacion / rapido) | 58,1 s / 36,1 s | 54,1 s / 49,3 s |
| VRAM de modelo cargado | 65,53 GiB | 38,13 GiB/GPU (76,0 GiB total) |
| KV pool | 4.620.288 tok (28,83 GiB) | 18.366.464 tok (112,4 GiB) |
| Prefill 8k (TTFT / velocidad) | 0,56 s / 14.744 tok/s | 0,46 s / 17.679 tok/s |
| Prefill 32k | 2,24 s / 14.449 tok/s | 1,74 s / 18.518 tok/s |
| Prefill 64k | 4,56 s / 14.137 tok/s | 3,50 s / 18.412 tok/s |
| Prefill 128k | 9,56 s / 13.462 tok/s | 7,10 s / 18.136 tok/s |
| Prefill 401k (needle) | no disponible | 24,65 s / 16.263 tok/s |
| Decode C=1, 32k contexto (agregado, ms/rd) | 183,8 tok/s, 9,67 ms | 288,5 tok/s, 5,67 ms |
| Precision de MTP (C=1) | no disponible | 54,1% |

| Metrica | `gb10-tp1` (1x DGX Spark) | `gb10-tp2-cluster` (2x DGX Spark, DCP2) |
|---|---|---|
| Concurrencia maxima | 16 | 32 |
| KV pool | 7,88-8,3M tok (47,8-50 GiB) | 23,97M tok (144,8 GiB) |
| Huella GPU fija | 59,59 GiB | 33,63 GiB/nodo |
| Precision | BF12 bit-exacto, MTP-5 NVFP4 | BF12 bit-exacto, MTP-5 NVFP4 |

## Requisitos de hardware
- VRAM: 65,53 GiB por GPU en `gb202-tp1` (1x RTX PRO 6000 de 96 GiB); 38,13 GiB por GPU en `gb202-tp2` (2x RTX PRO 6000); 59,59 GiB en `gb10-tp1` (DGX Spark de 121 GiB unificados); 33,63 GiB por nodo en `gb10-tp2-cluster`.
- GPU soportadas: RTX PRO 6000 Blackwell Workstation Edition (SM120, 96 GiB) y NVIDIA DGX Spark (SM121, 121 GiB unificados). No hay soporte declarado para A100, H100 ni RTX 4090.
- Consumer GPU: no cabe en ninguna GPU de consumo; el modelo requiere al menos 96 GiB de VRAM o memoria unificada.
- Despliegue: exclusivamente mediante el runtime Flare (v0.7.6+ o `main` @ `f5df933f+`) sin parches; no es cargable por vLLM, SGLang, llama.cpp ni Transformers.
- Interconexion: en `gb202-tp2` se usa PCIe P2P; en `gb10-tp2-cluster`, 200GbE RoCE.
- Latencia y throughput: prefill de 13.462-18.518 tok/s segun plataforma y longitud; decode C=1 de 183,8 tok/s (`gb202-tp1`) y 288,5 tok/s (`gb202-tp2`) a 32k de contexto; 54,1% de aceptacion MTP en `gb202-tp2`.

## Comparativa con modelos similares

| Modelo | Parametros (total/activos) | Contexto | Licencia | Formatos de despliegue |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FLARE | 95,2B / 6,7B | 1.048.576 | mistral-5-ecosystem-open-weight-license | Solo Flare core (GB202, GB10) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1.048.576 | mistral-5-ecosystem-open-weight-license | Formatos estandar del modelo base (no detallados en la informacion disponible) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni especificaciones de otros modelos comparables, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias
- El formato Flare core es propietario: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo; requiere el runtime Flare v0.7.6+ y hardware exacto (SM120 o SM121).
- La licencia mistral-5-ecosystem-open-weight-license ("other") impone condiciones que deben revisarse antes de cualquier uso comercial; no se detallan en la informacion disponible.
- El paquete esta firmado por el publicador (eidonix), no por el autor del modelo base; conviene verificar las firmas Ed25519 antes de desplegar.
- Riesgo de alucinacion inherente a modelos de lenguaje: no se han publicado evaluaciones de calidad ni tasas de alucinacion.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- El contexto de 1M tokens exige una KV pool grande (28,83 GiB en `gb202-tp1`); con prompts muy largos la concurrencia efectiva se reduce.
- La compresion BF12 solo se aplica en `gb10`; en `gb202` el tronco se sirve a precision de serie, lo que eleva la huella de VRAM (65,53 GiB por GPU en TP1).
- No se dispone de informacion sobre sesgos conocidos del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Nano-95B-A7B-Preview-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (referenciada en la model card como LICENSE.md del repositorio): https://huggingface.co/eidonix/NemoChonk-Nano-95B-A7B-Preview-FLARE/blob/main/LICENSE.md
- Runtime Flare: no se proporciona URL en la informacion disponible (se menciona la version v0.7.6+ y el commit `f5df933f`)
