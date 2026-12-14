# keptn/qwen4-35b-a3b-ktq

## Resumen

Qwen4-35B-A3B (KTQ-v1 for Radiance) es una cuantización mixta de precisión del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) multimodal desarrollado por Alibaba. El autor de esta ficha de cuantización es el usuario keptn, que publica contenedores híbridos optimizados para el motor de inferencia Radiance mediante el plugin fuera de árbol radiance-ktq. El modelo resuelve el problema de desplegar un MoE multimodal de gran tamaño en hardware de consumo y estaciones ROCm/RDNA4, reduciendo el peso de 7 bpw a 3,25 bpw según el tier.

La técnica central es KTQ (Knapsack Trellis Quant), que combina cuantización de pesos con codificación trellis sobre el codebook `mad` de EXL3-V3 y un solver exacto de mochila (knapsack) por programación dinámica que asigna bitrates asimétricos por capa a lo largo de la frontera de Pareto calidad-tamaño. Cada tier se distribuye en dos ediciones de decodificación especulativa (MTP nativo y DFlash2) con pesos objetivo idénticos bit a bit.

La relevancia actual radica en que ofrece contenedores autocontenidos con torres de visión y vídeo en BF16, cabecera MTP nativa de Alibaba y soporte de contexto largo (hasta 1M en TP2), todo empaquetado para Radiance sobre ROCm y RDNA4, una combinación poco habitual en el ecosistema de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen4-35B-A3B) con Hyper-Connections, Per-Layer Embeddings (PLE) y cabecera MTP; cuantización KTQ-v1 (EXL3-V3, codebook `mad`) |
| Parametros totales | 35B (designación del modelo base; no se detalla el desglose exacto) |
| Parametros activos | A3B (aproximadamente 3B activos, según la nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1M en TP2 y 256K en TP1 (medido en servidores Radiance con Vision + DFlash2); contexto frío probado hasta 200K+ |
| Tipos de cuantizacion | KTQ-v1 mixta: tiers de 7.000, 5.938, 5.225, 4.644, 4.006 y 3.250 bpw enrutados; tronco denso en BF16 o GPTQ i8a8h rotado; PLE en FP8 E4M3, BF16 o 4-bit w4nl; cabecera LM en GPTQ i8; torres multimodales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` para el motor Radiance (plugin radiance-ktq); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, e incorpora componentes propios de la familia Qwen4: Hyper-Connections (`mix_down`, `mix_up`, `inject_w`), Per-Layer Embeddings (tabla n-gram PLE) y una cabecera MTP (Multi-Token Prediction) nativa de Alibaba en la revisión `1207`. La cuantización KTQ actúa sobre los expertos enrutados con precisión mixta asimétrica por capa (+0,75 bpw en `down_proj` sobre `gate_up` en los tiers `m594..m325`), mientras que el tronco denso, los expertos compartidos, la cabecera LM y las torres de visión y vídeo reciben tratamientos diferenciados (BF16 sin pérdida en los tiers `m700`, GPTQ i8a8h rotado con `fwht128` en los tiers inferiores).

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO). La innovación destacable de esta publicación es el propio esquema de cuantización KTQ y la doble edición de decodificación especulativa: la edición `-mtp.rad` incorpora la cabecera MTP nativa (bloque `blk.40` rotado i8a8h, `mtp.fc_*` en fp8_e4m3, `mtp.draft_head.weight` en u2) y la edición `-dflash2.rad` incorpora el drafter de difusión de bloques DFlash2 en int8 rotado. Según la model card, la edición MTP iguala a DFlash2 en prompts cortos y la supera entre un 10% y un 25% en contexto frío de 2K a 200K+, con un TTFT en caché de prefijo caliente casi 3 veces más rápido a 32K y 64K.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto extensa (hasta 1M en TP2).
- Procesamiento multimodal: torres de visión y vídeo completas en BF16, incluidos pesos temporales de parches de vídeo, `video_token_id`, `mrope_section` y metadatos de procesador y plantilla de chat.
- Decodificación especulativa mediante cabecera MTP nativa o drafter DFlash2, con reutilización de caché de prefijo.
- Soporte de contexto largo con caché KV `i8` (presupuestos medidos por tarjeta en la tabla de la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la model card recomienda la edición MTP para cargas agénticas, pero no detalla mecanismos específicos.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal en estaciones ROCm/RDNA4: los contenedores están construidos específicamente para Radiance sobre ROCm y RDNA4, de modo que un equipo con GPUs de consumo de 32 GiB puede servir el modelo con el tier `m325` (36,77 GiB de pesos exactos) o `m464-ple4` (33,65 GiB) usando TP1 o TP2.
- Asistentes con contexto largo: la edición `-mtp.rad` ofrece TTFT en caché de prefijo caliente casi 3 veces más rápido a 32K y 64K, lo que la hace adecuada para chat con documentos extensos y recuperación aumentada donde el prefijo se reutiliza entre turnos.
- Procesamiento de vídeo e imagen: las torres de visión y vídeo en BF16 permiten tareas de descripción, etiquetado y análisis temporal de vídeo sin pérdida de fidelidad en la parte multimodal.
- Servicio en producción con memoria ajustada: el tier `m464-ple4-mtp` reduce el PLE a 4 bits y baja el peso a 33,65 GiB con 11,68 GiB de RAM de host, lo que permite desplegar en una sola GPU de 32 GiB con margen para caché KV.
- Investigación en cuantización: los ficheros de receta (`recipes/*.recipe`) documentan la asignación de bitrates por capa, lo que permite reproducir y auditar el solver knapsack de KTQ en otros modelos.
- Evaluación comparativa de decodificación especulativa: al distribuir dos ediciones con pesos objetivo idénticos bit a bit, se puede medir el impacto de MTP frente a DFlash2 en la misma máquina sin variaciones de calidad del modelo.
- Agentes de contexto largo: la recomendación explícita de la edición MTP para cargas agénticas y de contexto largo la orienta a pipelines con muchas llamadas encadenadas y prefijos compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas relativas de decodificación especulativa (MTP iguala a DFlash2 en prompts cortos y lo supera entre un 10% y un 25% en contexto frío de 2K a 200K+; TTFT en caché de prefijo caliente casi 3 veces más rápido a 32K y 64K), sin cifras absolutas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM de inferencia: depende del tier. Pesos exactos desde 33,65 GiB (`m464-ple4-mtp`) hasta 71,19 GiB (`m700-bf16ple-mtp`). En la edición DFlash2 se reportan pesos en VRAM en vivo de 17,02 GiB por tarjeta en TP2 para el tier `m700-bf16ple`, con 8,99 GiB por tarjeta de caché KV `i8` a 1,56M.
- RAM de host: entre 11,68 GiB (`m464-ple4-mtp`) y 39,10 GiB (tiers con PLE en BF16), según el tier.
- GPUs recomendadas: el proyecto está orientado a ROCm y RDNA4; los datos de VRAM en vivo se midieron con tarjetas de 32 GiB en TP2 y TP1. No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, al menos los tiers de 3,25 a 4,644 bpw caben en una tarjeta de 32 GiB; la model card advierte que 2x16 GiB en TP2 no equivale a 1x32 GiB en TP1 porque TP2 replica arena de activaciones, contexto del driver, torre de visión, normas y pesos del drafter.
- Opciones de despliegue: exclusivamente el motor Radiance con el plugin radiance-ktq (versiones `ktq-2.6.0-r0.6.2+` para `-dflash2`, `ktq-2.6.0-r0.6.3+` para `-mtp` y `ktq-2.8.0-r0.6.5+` para `-ple4-mtp`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se aportan cifras absolutas; solo las comparaciones relativas entre MTP y DFlash2 indicadas en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| keptn/qwen4-35b-a3b-ktq (esta ficha) | 35B totales, ~3B activos | Hasta 1M (TP2) / 256K (TP1) | Apache 2.0 | `.rad` (Radiance) | Cuantización KTQ con MTP y DFlash2; solo Radiance |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors (previsiblemente) | Pesos originales sin cuantizar; requiere mucha más VRAM |
| Otras cuantizaciones del mismo base | 35B totales, ~3B activos | no disponible | Apache 2.0 | no disponible | No se dispone de datos de alternativas GGUF/GPTQ/AWQ en la información proporcionada |

No se dispone de información sobre modelos comparables de otros autores con la misma técnica o el mismo formato de despliegue.

## Limitaciones y advertencias

- Dependencia total del motor Radiance y del plugin radiance-ktq: los contenedores `.rad` no son compatibles con vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- La model card advierte que TP2 con 2x16 GiB no equivale a TP1 con 1x32 GiB por la replicación de arena de activaciones, contexto del driver, torre de visión, normas y pesos del drafter.
- El PLE se fija en RAM de host (entre 11,68 y 39,10 GiB), por lo que el requisito real de memoria del sistema es mayor que la VRAM indicada.
- El repositorio ocupa 889,3 GB, un tamaño considerable que exige planificación de almacenamiento y ancho de banda de descarga.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros (drafter DFlash2 de RadixArk) antes de un despliegue en producción.
- Las métricas de rendimiento son relativas y medidas en configuraciones concretas (32 GiB por tarjeta, `max-num-seqs: 8`); no deben extrapolarse a otros entornos sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
