# eidonix/Muse-Glimmer-1.5-30B-BVT-4.50bpw

## Resumen

Muse-Glimmer-1.5-30B-BVT-4.50bpw es un checkpoint cuantizado de forma estática (PTQ, sin pasos de QAD) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario eidonix en Hugging Face. La cuantización emplea la técnica Blackwell Vector Trellis (BVT) en configuración dual-plane `PAIR8K` (`R400` + `R500_DUAL2`, `H128` y activaciones `E4M3`), alcanzando una tasa efectiva de 4,5012 bits por peso (4,50 bpw) y reduciendo los pesos lineales de texto cuantizados a 14,16 GB.

El interés del checkpoint reside en que, con el mismo presupuesto de 4,50 bpw que el `NVFP4` entrenado con QAD de Meta, el autor reporta una KLD un 50,1 % menor en `OOD-15`, un 44,8 % menor en `EidoCal dev_384` y un 43,7 % menor en `EidoCal confirm_1152`, además de una decodificación un 14 % más rápida en GB10 (`sm_121a`). Todos los tensores no cuantizados (embeddings, `lm_head`, normas, `vision_tower` y `multi_modal_projector`) se conservan en BF16 bit a bit.

El modelo mantiene el pipeline `image-text-to-text` y la licencia Apache-2.0 del modelo base. No se han publicado datos sobre idiomas soportados, longitud de contexto ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (inherida del modelo base; detalles de capas no disponibles) |
| Parámetros totales | 18.768.166.304 (metadatos del Hub; el nombre comercial indica 30B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BVT dual-plane `PAIR8K` estática a 4,50 bpw (4,5012 bpw efectivos), `H128`, activaciones `E4M3`, `R400` + `R500_DUAL2`, gain folding `beta_e` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`, 23,4 GB de repositorio) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento estática (0 pasos de QAD) del modelo base `meta-models/Muse-Glimmer-1.5-30B` (revisión `4bc2b4050e6e`). La cuantización aplica BVT en modo dual-plane con asignación de puntos decimales `R400` + `R500_DUAL2`, bloques `H128` y activaciones `E4M3`, con gain folding de un escalar `beta_e`. Solo se cuantizan las capas lineales de texto; embeddings, `lm_head`, normas y los 806 tensores de `vision_tower` y `multi_modal_projector` permanecen en BF16 sin alteración.

La calibración se realizó sobre el dataset `eidonix/eidocal-ptq` v1.1.0 (`mix_E`, 1.043.476 tokens, sin BOS duplicado en posición 0 ni en mitad de secuencia, y sin fugas de padding) empleando trazas on-policy públicas de `eidonix/eidocal-ptq-traces-muse-glimmer-1.5-30b`. La evaluación frente al profesor BF16 se hizo con KLD en FP64 exacto sobre un vocabulario de 202.048 tokens, con cuantización de activaciones hardware `H128 + per-32 UE8M0/E4M3` y `allow_bf16_reduced_precision_reduction = False`. El codec y los kernels están disponibles en `eidonix-ai/bvt`; el SHA-256 de `codebook_lut_u16` es `4577dd925de45084fc0885bfc42762ebdeeb4ca0e9489630bc1db2ea4ee1cede` y se verificó un round-trip bit-exacto (diferencia máxima absoluta 0,0) en las capas `L00`, `L25` y `L51`. Las sumas de verificación completas están en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Comprensión multimodal de imagen y texto (`image-text-to-text`), con torre de visión y proyector multimodal preservados en BF16.
- Razonamiento multimodal de un solo turno o multiturno, heredado del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito (`thinking`): no disponible.
- Entrada de audio: no disponible.

## Casos de uso

- Descripción y etiquetado automático de imágenes en catálogos de producto: el modelo procesa pares imagen-texto y puede generar descripciones estructuradas; el checkpoint reduce el coste de almacenamiento a 14,16 GB de pesos lineales frente a los 25,95 GB de MXFP8.
- Asistentes conversacionales con entrada de imagen: atención al cliente que adjunta capturas o fotos, aprovechando la naturaleza conversacional del modelo base y la fidelidad de la torre de visión, que no se cuantiza.
- Extracción de información de documentos escaneados (facturas, formularios): pipeline `image-text-to-text` con salida en texto estructurado, ejecutable en hardware Blackwell con soporte de `E4M3`.
- Servicio de inferencia en producción con presupuesto de VRAM ajustado: el checkpoint de 4,50 bpw permite desplegar el modelo en GPUs donde las variantes BF16 o MXFP8 (25,95 GB) no caben, con una pérdida de fidelidad medida frente al profesor BF16 de KLD 0,0234 en el conjunto sellado `confirm_1152`.
- Evaluación comparativa de métodos de cuantización: el checkpoint publica KLD frente a NVFP4 con QAD y MXFP8 W8A8 bajo el mismo protocolo, lo que permite reproducir la comparativa con los kernels de `eidonix-ai/bvt`.
- Integración con la API de Hugging Face Inference Endpoints: el repositorio está marcado como `endpoints_compatible`, por lo que puede servirse mediante la infraestructura gestionada del Hub.
- Prototipado en estaciones con GPU Blackwell (por ejemplo GB10 / `sm_121a`): el autor reporta 66,4 ms y 15,1 tok/s en decodificación, frente a 75,9 ms y 13,2 tok/s del NVFP4 de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica métricas de fidelidad de cuantización (KLD frente al profesor BF16) y velocidad de decodificación en GB10:

| Modelo | bpw efectivos | Peso lineal cuantizado | Decode 52L GB10 (`sm_121a`) | KLD `OOD-15` (Top-1) | KLD `EidoCal dev_384` (Top-1) | KLD `EidoCal confirm_1152` (Top-1) |
|---|---:|---:|---:|---:|---:|---:|
| Meta QAD NVFP4 (entrenado con QAD) | 4,50 | 14,15 GB | 75,9 ms (13,2 tok/s) | 0,065270 (91,96 %) | 0,040756 (94,00 %) | 0,041548 (93,84 %) |
| Este modelo (BVT 4,50 bpw, 0 QAD) | 4,501 | 14,16 GB | 66,4 ms (15,1 tok/s) | 0,032599 (94,20 %) | 0,022509 (95,51 %) | 0,023398 (95,45 %) |
| MXFP8 W8A8 (referencia FP8) | 8,25 | 25,95 GB | 124,5 ms (8,0 tok/s) | 0,011474 (96,57 %) | 0,007842 (97,31 %) | 0,008233 (97,23 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos lineales cuantizados ocupan 14,16 GB; los tensores no cuantizados (embeddings, `lm_head`, normas, torre de visión y proyector) se conservan en BF16 y el repositorio completo suma 23,4 GB. La VRAM real de ejecución depende de la longitud de contexto y del tipo de KV cache, que no se documentan.
- GPU recomendadas: hardware Blackwell con `sm_121a` (el autor reporta GB10) para activaciones `E4M3` y `H128`; no consta soporte documentado en GPUs Anteriores (Ampere, Hopper) ni en RTX 4090.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada), inferencia mediante los kernels de `eidonix-ai/bvt`; el repositorio está marcado como compatible con Hugging Face Inference Endpoints. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput documentados: 66,4 ms por token (15,1 tok/s) en decodificación de 52 capas sobre GB10 (`sm_121a`), frente a 75,9 ms (13,2 tok/s) del NVFP4 de Meta y 124,5 ms (8,0 tok/s) de MXFP8 W8A8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | bpw | KLD `confirm_1152` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `eidonix/Muse-Glimmer-1.5-30B-BVT-4.50bpw` | 18.768.166.304 (según metadatos) | No disponible | 4,501 | 0,023398 (95,45 %) | Apache-2.0 | Hugging Face, repo de 23,4 GB |
| Meta QAD `NVFP4` de Muse-Glimmer-1.5-30B | No disponible | No disponible | 4,50 | 0,041548 (93,84 %) | No disponible | No disponible en la información proporcionada |
| `MXFP8 W8A8` de Muse-Glimmer-1.5-30B | No disponible | No disponible | 8,25 | 0,008233 (97,23 %) | No disponible | No disponible en la información proporcionada |

Las tres entradas comparan el mismo modelo base bajo distintos formatos de cuantización: el checkpoint BVT obtiene la menor KLD a 4,50 bpw con un tamaño de peso (14,16 GB) prácticamente idéntico al NVFP4 (14,15 GB), mientras que la variante FP8 a 8,25 bpw requiere 25,95 GB y es la más fiel de las tres.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos, idiomas soportados ni longitud de contexto del modelo base en la información disponible.
- Riesgo de alucinación: heredado del modelo base; el checkpoint introduce una KLD de 0,0234 frente al profesor BF16 en el conjunto sellado, lo que implica una degradación acumulativa respecto al modelo sin cuantizar que no es cuantificable sin más datos.
- La calibración se realizó sobre un conjunto propio del autor (`eidocal-ptq`, 1.043.476 tokens); el comportamiento fuera de ese dominio solo está caracterizado por la métrica `OOD-15`, con una KLD de 0,0326 frente al profesor BF16.
- La cuantización depende de kernels propios (`eidonix-ai/bvt`) y de hardware Blackwell con `sm_121a`; el soporte en otras arquitecturas de GPU no está documentado y no puede asumirse.
- Restricciones de licencia: Apache-2.0, compatible con uso comercial, al coincidir con la licencia del modelo base y de las trazas de calibración.
- Los metadatos del Hub declaran 18.768.166.304 parámetros mientras que la nomenclatura indica "30B"; conviene verificar el tamaño real del modelo base antes de planificar despliegues.
- El repositorio ocupa 23,4 GB, muy por encima de los 14,16 GB de pesos lineales cuantizados, por lo que la descarga y el almacenamiento deben dimensionarse sobre el tamaño completo.
- El modelo es un checkpoint PTQ de un modelo de terceros; no consta validación independiente de las métricas publicadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/Muse-Glimmer-1.5-30B-BVT-4.50bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de calibración: https://huggingface.co/datasets/eidonix/eidocal-ptq
- Trazas on-policy de calibración: https://huggingface.co/datasets/eidonix/eidocal-ptq-traces-muse-glimmer-1.5-30b
- Repositorio de codec y kernels (BVT): https://github.com/eidonix-ai/bvt
