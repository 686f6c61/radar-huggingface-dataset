# kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw

## Resumen

Qwen3.6-35B-A3B-EXL3-INT8-4bpw es una cuantización de 4.0 bits por peso del modelo multimodal Qwen3.6-35B-A3B, publicada por kusuriya-labs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer MoE con 40 capas, 256 expertos y 8 expertos activos por token, diseñado para generación de texto e imagen-a-texto. Esta versión emplea el formato EXL3-INT8 con un codebook modificado (mul24, marcador `0x00DCD12D`) que la distingue del EXL3 estándar.

La cuantización reduce el peso total a unos 18,1 GiB distribuidos en tres shards safetensors, lo que permite ejecutar el modelo en una única GPU de 32 GiB como la Radeon AI PRO R9700. El cuerpo principal se cuantiza a 4.0 bpw, mientras que el LM head y la torre de visión se mantienen a 6 bits y el bloque MTP a 4 bits; embeddings, normas, routers MoE y parámetros de control GDN permanecen sin cuantizar.

Su relevancia radica en que ofrece una vía práctica para desplegar un MoE multimodal de gran tamaño en hardware de gama profesional con ROCm, aunque con una advertencia importante: los pesos no son compatibles con Transformers, vLLM ni ExLlamaV3 upstream, y requieren el runtime propietario `kusuriya-labs/shelf`. La licencia Apache 2.0 facilita su uso comercial, pero el ecosistema de despliegue es muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen3_5MoeForConditionalGeneration), 40 capas, 256 expertos, 8 activos por token, con torre de visión y bloque MTP |
| Parametros totales | 9.703.161.856 (según safetensors del repo cuantizado) |
| Parametros activos | 8 expertos por token sobre 256 (A3B en el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 a 4.0 bpw (cuerpo), 6 bits (LM head y torre de visión), 4 bits (MTP); embeddings, normas, routers MoE y GDN sin cuantizar |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 18,1 GiB), `quant_method: exl3` versión 1.5.0, `codebook: mul1` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas, 256 expertos enrutados y 8 expertos activos por token. Incorpora además una torre de visión (pipeline image-text-to-text) y un bloque MTP (multi-token prediction) para decodificación especulativa. La arquitectura incluye capas de atención lineal GDN (gated delta network) con parámetros de control (`linear_attn.norm.weight`, `linear_attn.A_log`) que en esta cuantización se conservan en BF16.

La cuantización EXL3-INT8 se aplicó con la herramienta EXL3-INT8_Quantizer (commit `3f3c341`), backend Triton, sobre PyTorch 2.14.1+cu130 y Triton 3.8.0, en una Google Colab L4 durante aproximadamente 9,8 horas. La calibración usó 128 filas de 1.024 tokens con datos incluidos y semilla 0. Los 31.911 tensores EXL3 se validaron con `validate_exl3.py`: todos los marcadores `.mul1` contienen `0x00DCD12D`, no hay `.s0` y los SHA-256 de todos los ficheros coinciden tras la transferencia. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y japonés, con parada correcta en EOS (`<|im_end|>`) verificada en cuatro prompts de prueba.
- Entrada multimodal imagen-a-texto mediante torre de visión cuantizada a 6 bits (no evaluada su precisión).
- Razonamiento y matemáticas heredados del modelo base (no verificados en esta cuantización).
- Generación de código (capacidad del modelo base, no evaluada específicamente aquí).
- Plantilla de chat con modo thinking desactivable; las pruebas de generación se hicieron con thinking deshabilitado.
- Bloque MTP incluido a 4 bits para decodificación especulativa, aunque el build `shelf-swarm` probado presenta limitaciones al activarlo con `--mtp`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional bilingüe inglés-japonés en local: el modelo responde con parada EOS correcta en ambos idiomas y cabe en una GPU de 32 GiB, lo que permite desplegar un chatbot privado sin depender de APIs externas.
- Descripción de imágenes en pipelines de catalogación: la torre de visión a 6 bits permite procesar entradas image-text-to-text, aunque la precisión no está evaluada y conviene validarla antes de producción.
- Prototipado de aplicaciones MoE en hardware ROCm: sirve para experimentar con un MoE de 256 expertos y 8 activos en una Radeon AI PRO R9700 sin necesidad de un clúster multi-GPU.
- Investigación sobre cuantización extrema: el formato EXL3-INT8 con codebook mul24 y la comparación KLD frente a BF16 (KLD medio 0,0572, acuerdo top-1 del 90,63%) lo convierten en un caso de estudio para medir degradación a 4 bpw.
- Generación de texto creativo en japonés e inglés: las pruebas incluyen haikus y explicaciones técnicas en ambos idiomas, adecuado para tareas de redacción breve.
- Evaluación de runtimes alternativos: útil para comparar el rendimiento de `shelf` frente a Transformers o vLLM en CPU/GPU, dado que los pesos solo funcionan con el runtime propietario.
- Despliegue en entornos con memoria limitada: los 18,1 GiB de pesos permiten ejecutar el modelo en GPUs de 24-32 GiB, algo inviable con el BF16 original (~67 GB).

## Benchmarks y rendimiento

Evaluación realizada el 2026-12-02 en una Radeon AI PRO R9700 (32 GiB, gfx1201) con ROCm 10.2 y `shelf-swarm main@6a732098`, greedy, petición única, sin decodificación especulativa, KV en BF16.

| Métrica | Resultado |
|---|---|
| Decode `tg 128` | 136,44 tok/s (p50 por token 137,59 tok/s) |
| Prefill `pp 512` | 5.298,94 tok/s (rango 5.296,83–5.321,42) |
| KLD medio (vs BF16) | 0,0572 |
| KLD mediano | 0,0160 |
| KLD p99 | 0,518 |
| Acuerdo top-1 | 90,63% |
| Solapamiento top-5 medio | 89,18% |
| Perplejidad referencia BF16 | 5,29 |
| Perplejidad este modelo | 4,68 |

Advertencias del autor: la referencia BF16 se obtuvo con Transformers 5.14.1 en CPU (el BF16 no cabe en una R9700), por lo que las cifras incluyen diferencias de runtime además de la cuantización; la perplejidad inferior en 1.024 posiciones no demuestra superioridad sobre BF16; el KLD varía mucho por posición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~18,1 GiB de pesos más KV cache en BF16; viable en GPUs de 24-32 GiB.
- GPU recomendadas: Radeon AI PRO R9700 (32 GiB, gfx1201, probada); otras GPUs AMD con ROCm 10.2 compatibles (no verificadas).
- GPU consumer: no hay datos de funcionamiento en RTX 4090 u otras consumer; el formato está orientado a ROCm y al runtime `shelf`, no a CUDA estándar.
- Despliegue: exclusivamente mediante `kusuriya-labs/shelf` (y `shelf-swarm`); no compatible con vLLM, Transformers ni ExLlamaV3 upstream.
- Latencia y throughput: decode 136,44 tok/s y prefill 5.298,94 tok/s en una R9700 con petición única; son observaciones puntuales, no garantías.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (BF16) | ~35B totales (A3B activos) | no disponible | Apache 2.0 | Transformers, vLLM | Referencia de calidad; ~67 GB, no cabe en una R9700 |
| Qwen3.6-35B-A3B-EXL3-INT8-4bpw | 9,7B en safetensors cuantizados | no disponible | Apache 2.0 | solo `shelf` (ROCm) | 18,1 GiB, KLD medio 0,0572 vs BF16 |
| EXL3 estándar del mismo base | no disponible | no disponible | Apache 2.0 | ExLlamaV3 | Codebook distinto; no decodifica este checkpoint |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad total con Transformers, vLLM y ExLlamaV3 upstream: los pesos solo funcionan con `kusuriya-labs/shelf`; editar metadatos de un EXL3 estándar no reproduce este formato.
- La torre de visión está cuantizada a 6 bits pero su precisión y comportamiento con imágenes no se han evaluado.
- El bloque MTP a 4 bits presenta problemas al activarse con `--mtp` en el build `shelf-swarm` probado.
- Solo se declaran idiomas en y ja; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta ficha.
- La perplejidad inferior a BF16 en la muestra de 1.024 posiciones no implica mejor calidad; el KLD varía mucho por posición (mediana 0,016 frente a media 0,057).
- Las cifras de velocidad son observaciones en un sistema compartido, no garantías de rendimiento.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime `shelf` limita la portabilidad a producción.
- El modelo tiene solo 20 descargas y 0 likes en el momento de la ficha; madurez y soporte de la comunidad muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Herramienta de cuantización: https://github.com/jyohukuchan/EXL3-INT8_Quantizer
- Runtime requerido: `kusuriya-labs/shelf` (referenciado en la model card, sin URL directa en la información disponible)
