# Beling86/Swift1.5-Qwen3.8-Flash-Next-3.7BPW

## Resumen

Swift1.5-Qwen3.8-Flash-Next-3.7BPW es una cuantización asimétrica de precisión mixta del modelo base `ukisai/Swift1.5-Qwen3.8-Flash-Next`, publicada por el usuario Beling86 en Hugging Face. Se trata de un checkpoint de solo texto orientado a inferencia de bajo coste, con un peso medio de aproximadamente 3,7 bits por parámetro (BPW) y un tamaño de repositorio de 160,1 GB.

La cuantización combina AutoRound (`SignRoundV2` + `NeUQI`) con rotaciones ortogonales de bloque mediante matrices de Hadamard (`H_512` y `H_128`), una técnica que reduce el error de cuantización en las proyecciones de los bloques MoE. La model card reporta una divergencia KL media de 0,07918 frente al modelo profesor en BF16 y una concordancia de top-1 del 92,97 %, lo que indica una degradación controlada respecto al original.

Su relevancia radica en que permite servir un modelo de arquitectura MoE con capa de embeddings ligada a PLE (PLE, probablemente *Per-Layer Embeddings* o similar) en GPUs con capacidad de cómputo SM80 (A100) usando vLLM, manteniendo la tabla PLE completa en BF16 fuera de memoria (offload a SSD) y reduciendo el resto de pesos a formatos de 3 y 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 48 capas, con Hyper-Connections y capa PLE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S con grupos de 128 (g128-lean), W4g128, W3g128, W3g64, W6g128; pesos BF16 para embed_tokens, routers, Hyper-Connections, PLE key/value_proj, in_proj_a/b y normas; PLE completa en BF16 (16 bits, offload a SSD) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones no detalladas) |
| Formato de pesos | safetensors (33 shards para la tabla PLE; repo de 160,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con Hyper-Connections y una capa PLE (tabla de embeddings de 16 bits offloadable). La cuantización se aplica de forma asimétrica según el tipo de proyección:

- `down_proj` de los 48 bloques MoE: 39 capas en `W4g128` y 9 capas en `W3g128` (capas 1, 8, 10, 12, 13, 20, 21, 30 y 36).
- `gate_proj` y `up_proj` de los 48 bloques MoE: 1 capa en `W4g128` (capa 47), 10 capas en `W3g64` y 37 capas en `W3g128`.
- `lm_head`: `W6g128`.
- Resto de componentes críticos (embed_tokens, routers, Hyper-Connections, PLE `key/value_proj`, `in_proj_a/b`, normas y la tabla PLE completa) se mantienen en BF16.

El proceso de cuantización emplea AutoRound con `SignRoundV2` y `NeUQI`, junto con rotaciones ortogonales de bloque mediante Hadamard (`moe_hadamard_in_block_size: 512`, `moe_hadamard_down_block_size: 128`, `moe_asymmetric_w13_w2: true`). Esta combinación de rotaciones y asignación asimétrica de bits busca minimizar la divergencia KL respecto al profesor BF16, especialmente en las proyecciones de salida de los expertos, que suelen ser las más sensibles en modelos MoE.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en modo solo texto (el checkpoint está etiquetado como text-only).
- Razonamiento y respuesta a instrucciones heredados del modelo base Swift1.5-Qwen3.8-Flash-Next; no se detallan capacidades específicas en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Inferencia de bajo coste en GPUs A100 (SM80): el checkpoint está específicamente etiquetado para SM80 y vLLM, por lo que encaja en despliegues con A100 donde se quiere reducir el consumo de VRAM frente al modelo BF16 sin salir del ecosistema vLLM.
- Servicio de chat o generación de texto en producción con presupuesto de memoria ajustado: al mantener routers, normas y PLE en BF16 y cuantizar solo las proyecciones MoE, se conserva la fidelidad en las partes críticas del modelo mientras se reduce el peso de las matrices grandes.
- Evaluación de técnicas de cuantización: el checkpoint incluye métricas de divergencia KL y concordancia top-1 frente al profesor, lo que lo convierte en un caso de estudio reproducible para investigar el impacto de AutoRound + Hadamard en modelos MoE.
- Despliegue con offload de la tabla PLE a SSD: la model card indica que la tabla PLE completa (33 shards, 16 bits) se descarga a SSD, lo que permite servir el modelo en máquinas con VRAM limitada pero almacenamiento rápido.
- Experimentos de destilación o ajuste fino sobre un modelo cuantizado: al estar en safetensors y con el modelo base identificado, se puede usar como punto de partida para comparar comportamiento frente al BF16.
- Benchmarking interno de latencia y throughput en vLLM: útil para medir el coste real de la cuantización asimétrica en cargas de trabajo MoE antes de adoptarla en producción.

## Benchmarks y rendimiento

La model card reporta métricas de divergencia KL de vocabulario completo frente al profesor Swift1.5 en BF16 (PLE activa):

| Metrica | Valor |
|---|---|
| KL media (±SEM) | 0,07918 ± 0,00207 |
| KL mediana | 0,00508 |
| KL P90 / P95 / P99 / P99.9 | 0,1422 / 0,3354 / 1,3758 / 4,5313 |
| Concordancia top-1 | 92,97 % |
| Perplejidad (BF16 → cuantizado) | 3,324 → 3,412 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 160,1 GB en disco y la tabla PLE (33 shards) se mantiene en BF16 con offload a SSD, por lo que la VRAM necesaria depende de cuánto de esa tabla se cargue en memoria.
- GPU recomendadas: el checkpoint está etiquetado para SM80, lo que apunta a NVIDIA A100 (40 GB u 80 GB) como objetivo principal; no se confirma soporte en otras arquitecturas.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (160,1 GB) y el requisito SM80 hacen improbable su despliegue en GPUs de consumo convencionales, pero no hay dato confirmado.
- Opciones de despliegue: vLLM (etiqueta explícita en el repo); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Swift1.5-Qwen3.8-Flash-Next-3.7BPW | no disponible (repo 160,1 GB) | no disponible | KL media 0,07918; top-1 92,97 % vs profesor BF16 | other | Hugging Face, 23 descargas |
| ukisai/Swift1.5-Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | Referencia BF16 | no disponible | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre cuantizaciones alternativas del mismo modelo base ni de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `other` y hereda las condiciones del modelo base `ukisai/Swift1.5-Qwen3.8-Flash-Next`; no se detallan los términos, por lo que debe revisarse antes de cualquier uso comercial.
- El checkpoint está etiquetado como text-only; no se debe asumir soporte multimodal.
- La cuantización introduce una degradación medible: la perplejidad sube de 3,324 a 3,412 y la concordancia top-1 es del 92,97 %, con una cola de divergencia KL elevada (P99.9 de 4,5313) que puede afectar a tokens poco frecuentes.
- La tabla PLE se mantiene en BF16 con offload a SSD, lo que implica dependencia de almacenamiento rápido y puede añadir latencia en el primer acceso.
- El soporte está orientado a SM80 y vLLM; no hay confirmación de funcionamiento en otras GPUs ni en otros motores de inferencia.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene muy poca tracción (23 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Swift1.5-Qwen3.8-Flash-Next-3.7BPW
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
