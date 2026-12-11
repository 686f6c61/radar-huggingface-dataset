# keptn/qwen4-35b-a3b-exl3

## Resumen

keptn/qwen4-35b-a3b-exl3 es una cuantizacion mixta de precision del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario keptn bajo licencia Apache 2.0. Se trata de un contenedor híbrido en formato KTQ-v1 (Knapsack Trellis Quant, variante EXL3-V3 con codebook `mad`), disenado especificamente para el motor de inferencia Radiance v2.6.0 y su suite de plugins radiance-ktq. El modelo base es un transformer MoE multimodal con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de compresion (desde 3.250 bpw hasta 7.000 bpw) manteniendo un equilibrio controlado entre calidad y tamano, con dos ediciones de decodificacion especulativa: una con la cabeza MTP nativa de Alibaba (revision 1207) y otra con el drafter DFlash2 basado en difusion de bloques. Ademas, preserva intactas las torres multimodales (vision y video) en BF16, lo que permite mantener capacidades de imagen y video incluso en las variantes mas comprimidas.

La cuantizacion combina cuantizacion trellis-coded (pasos fraccionarios de 1/8 bpw sobre el codebook `mad`) con un solver exacto de programacion dinamica tipo knapsack que asigna bitrates asimetricos por capa y por proyeccion (`gate_up` frente a `down_proj`) a lo largo de la frontera de Pareto calidad-tamano. El repositorio ocupa 1.295,1 GB en total e incluye recetas reproducibles para cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen4-35B-A3B) con Hyper-Connections, Per-Layer Embeddings y cabeza MTP nativa |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | aproximadamente 3.000 millones (MoE, 40 capas x 256 expertos enrutados) |
| Longitud de contexto | hasta 1M tokens (medido en TP2 con KV cache i8); 256k en TP1 |
| Tipos de cuantizacion | KTQ-v1 (EXL3-V3 `mad`), GPTQ int8 rotado (`fwht128`, `i8a8h`), FP8 E4M3, BF16; niveles de 3.250 a 7.000 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor Radiance), con pesos en KTQ-v1, GPTQ int8, FP8 E4M3 y BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con 40 capas y 256 expertos enrutados por capa, del que se activan aproximadamente 3.000 millones de parametros por token. Incorpora innovaciones estructurales como Hyper-Connections (modulos `mix_down`, `mix_up`, `inject_w`), Per-Layer Embeddings (PLE, una tabla n-gram) y una cabeza MTP (Multi-Token Prediction) nativa de Alibaba en su revision 1207. La torre multimodal incluye vision y video con pesos temporales de parches, `video_token_id` y `mrope_section`.

Esta publicacion no entrena el modelo: es una cuantizacion. El proceso aplica cuantizacion trellis-coded sobre los expertos enrutados con pasos de 1/8 bpw y un solver de knapsack que optimiza la asignacion de bits por capa y por proyeccion. El tronco denso y los expertos compartidos usan GPTQ int8 rotado con `fwht128` y `i8a8h` en los niveles inferiores, mientras que los niveles superiores (m700) mantienen BF16 sin perdida. Las Hyper-Connections y las torres multimodales se preservan en BF16 en todas las variantes. La cabeza LM usa GPTQ int8 sin rotar con grupo 128 y escala BF16. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de imagen y video: las torres de vision y video se mantienen en BF16 (852 MiB) en todas las variantes.
- Decodificacion especulativa mediante dos opciones: cabeza MTP nativa (revision 1207, bloque `blk.40` rotado `i8a8h`, `mtp.fc_*` en `fp8_e4m3`, `mtp.draft_head.weight` en `u2`) o drafter DFlash2 de difusion de bloques (RadixArk/Qwen4-35B-A3B-Dflash2, int8 rotado).
- Soporte de contexto largo: hasta 1M tokens con KV cache i8 en configuracion TP2.
- Capacidades de agente y tool calling: no confirmadas explicitamente en la informacion disponible, aunque el autor recomienda la edicion `-mtp` para cargas agenticas.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en produccion con GPUs de 32 GiB: la variante m594-mtp (46,85 GiB) o m523-mtp (44,17 GiB) cabe en configuraciones TP2 de dos tarjetas de 32 GiB, permitiendo servir imagen, video y texto desde un unico modelo.
- Atencion al cliente con contexto largo: la edicion `-mtp` ofrece una mejora del 10% al 25% en TTFT sobre DFlash2 en contextos frios de 2K a 200K+ tokens, lo que la hace adecuada para conversaciones multi-turno con historial extenso.
- Procesamiento de documentos y video de larga duracion: con hasta 1M tokens de contexto y la torre de video en BF16, el modelo puede analizar transcripciones, fotogramas y texto combinados en una sola pasada.
- Pipelines de agentes con prefijos cacheados: la mejora de casi 3x en TTFT con prefix-cache caliente (32K/64K) de la edicion MTP reduce la latencia en flujos agenticos que reutilizan system prompts extensos.
- Investigacion en cuantizacion: las recetas publicadas y los multiples niveles bpw permiten estudiar la frontera calidad-tamano de KTQ-v1 sobre un MoE multimodal.
- Despliegue en hardware AMD ROCm/RDNA4: los tags del repositorio indican soporte para ROCm y RDNA4, lo que permite ejecutar el modelo en GPUs AMD ademas de NVIDIA.
- Prototipado con maxima fidelidad: la variante m700-bf16ple-mtp (71,19 GiB) preserva tronco denso y PLE en BF16, adecuada para evaluacion de calidad sin perdida de cuantizacion en esas partes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas relativas de decodificacion especulativa: la edicion `-mtp` iguala a DFlash2 en prompts cortos y la supera en un 10% a un 25% en contextos frios de 2K a 200K+ tokens, con una mejora de casi 3x en TTFT con prefix-cache caliente a 32K/64K. No se proporcionan cifras absolutas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM de pesos en inferencia (edicion DFlash2, medida en servidores Radiance con Vision y DFlash2 activos, 32 GiB por tarjeta, `max-num-seqs: 8`):
  - m700-bf16ple: solo TP2, 17,02 GiB por tarjeta; KV i8 de 8,99 GiB por tarjeta (hasta 1,56M tokens).
  - m700: solo TP2, 17,02 GiB por tarjeta; KV i8 de 8,99 GiB por tarjeta (hasta 1,56M tokens).
  - m594 y m594-bf16ple: TP1 a 64k de contexto.
- Tamano exacto de los contenedores (edicion MTP): desde 36,77 GiB (m325) hasta 71,19 GiB (m700-bf16ple).
- RAM de host: 20,02 GiB con PLE en FP8; 39,10 GiB con PLE en BF16.
- GPU recomendadas: no se especifican modelos concretos; las mediciones se realizaron con tarjetas de 32 GiB en TP2 y TP1. Los tags indican soporte para ROCm y RDNA4 (GPUs AMD).
- Cabe en GPU de consumo: no confirmado; las variantes mas pequenas (m325, 36,77 GiB) superan la VRAM de una RTX 4090 (24 GiB), por lo que requeririan multiples tarjetas o configuraciones no documentadas.
- Opciones de despliegue: exclusivamente el motor Radiance v2.6.0 con la suite radiance-ktq (`ktq-2.6.0-r0.6.2` para DFlash2; `r0.6.3` o PR #211 para MTP). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras absolutas; solo mejoras relativas de la edicion MTP frente a DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/qwen4-35b-a3b-exl3 (esta ficha) | 35B totales / ~3B activos | hasta 1M (TP2) | `.rad` (KTQ-v1, GPTQ int8, FP8, BF16) | Apache 2.0 | Hugging Face, motor Radiance |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | safetensors (presumiblemente) | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal entre las tres radica en el formato de pesos y el motor de inferencia compatible, no en la arquitectura del modelo base.

## Limitaciones y advertencias

- Dependencia exclusiva del motor Radiance v2.6.0 y la suite radiance-ktq; no es compatible con ecosistemas estandar como vLLM, llama.cpp u Ollama.
- La edicion MTP requiere la version `r0.6.3` de radiance-ktq o el PR #211, lo que puede implicar inestabilidad si se usa una version anterior.
- El repositorio ocupa 1.295,1 GB, con contenedores individuales de hasta 71,19 GiB, lo que exige almacenamiento considerable.
- Las variantes con PLE en BF16 requieren 39,10 GiB de RAM de host adicional, lo que puede limitar el despliegue en servidores con memoria ajustada.
- TP2 no equivale a TP1 en VRAM: la replicacion de la arena de activaciones, el contexto del driver, la torre de vision, las normas y los pesos del drafter incrementan el consumo por tarjeta.
- No se han publicado evaluaciones de calidad (perplejidad, benchmarks) para los distintos niveles bpw, por lo que el impacto de la compresion en tareas concretas es desconocido.
- Riesgo de alucinacion y sesgos: inherentes al modelo base; no se documentan evaluaciones especificas en esta publicacion.
- Idiomas soportados no documentados; se desconoce el comportamiento en castellano y otras lenguas.
- Licencia Apache 2.0 permite uso comercial, pero las dependencias del motor Radiance y los plugins podrian tener sus propias condiciones, no detalladas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
