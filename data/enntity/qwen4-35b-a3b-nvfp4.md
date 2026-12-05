# Enntity/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización calibrada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Enntity bajo licencia Apache-2.0. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56.823.261.843 parámetros totales almacenados en safetensors, diseñado para tareas de imagen-texto-a-texto (image-text-to-text). Esta versión concreta reduce el peso de 113,65 GB en BF16 a 42,4 GiB (45,6 GB) repartidos en 18 shards de safetensors, gracias a una combinación de cuantización NVFP4 para los expertos enrutados y MXFP8 para las proyecciones densas.

La relevancia de este checkpoint es fundamentalmente práctica: está construido para ejecutarse en una única NVIDIA DGX Spark de 128 GB mediante el runtime SparkQwen, un escenario de despliegue de gama alta pero de un solo nodo. Frente a la versión oficial FP8, el autor reporta una pérdida de fidelidad de solo +0,00725 nats/token en NLL agregado (55.671 tokens evaluados) y una mejora notable de throughput: 128,96 tok/s en decodificación de código frente a 80,86 tok/s del FP8 oficial, y prefill en frío de 5.362 tok/s a 8K frente a 3.900 tok/s.

El modelo conserva la arquitectura híbrida del base (Gated DeltaNet más atención completa QSA, con routers MoE en BF16), el tower de visión sin cuantizar y la tabla PLE n-gram en FP8 heredada de la versión oficial. Es, por tanto, una opción orientada a quienes necesitan servir un MoE multimodal de ~57B parámetros en hardware Blackwell de un solo nodo con el mínimo compromiso de calidad medible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + QSA full-attention), multimodal image-text-to-text |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | hasta 128K evaluado en benchmarks (2-hop needles 16K–128K); límite oficial no disponible |
| Tipos de cuantización | NVFP4 (E2M1, escalas E4M3 por 16, weight_scale_2 F32, input_scale F32) en expertos enrutados; MXFP8 (E4M3, escalas UE8M0 1×32) en 250 proyecciones; FP8 E4M3 en tabla PLE; BF16/F32 en routers, embeddings, lm_head, normas, tower de visión y capa MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards, 42,4 GiB / 45,6 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (GDN) con capas de atención completa QSA, más un MoE con 40 capas y 256 expertos enrutados por capa, además de expertos compartidos. Incluye un tower de visión para entrada de imágenes, una capa MTP (multi-token prediction) y una tabla PLE n-gram en la capa 2. Los routers MoE (`mlp.gate`) se mantienen en BF16, igual que embeddings, `lm_head`, normas, hiperconexiones, parámetros GDN auxiliares (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), indexadores QSA y el tower de visión.

Esta versión cuantizada se generó con ModelOpt en modo `MIXED_PRECISION`, calibrada capa a capa con propagación de error en streaming desde los pesos BF16 oficiales (revisión `849378c8db0d4537b7c6731738147378729d8920`). Los expertos enrutados usan GPTQ por experto con inversa de Hessiana en FP64 (Cholesky, `act_order`, `damp=0.01`, `block=128`) y búsqueda de escalas MSE de rango amplio (0,80–1,75 × amax/6); las 250 proyecciones densas usan GPTQ calibrado sobre activaciones de calibración, con reducción del MSE de proyección del 76–97 % frente a redondeo directo a MXFP8. La calibración empleó 869 secuencias (654.417 tokens, longitud máxima 1.024) de ocho dominios (tool calling, chat de razonamiento, chat plano, código, prosa en inglés, prosa multilingüe, ciencia y matemáticas), monitorizada sobre 64 secuencias reservadas (65.536 tokens). El error L2 relativo de salida MoE en held-out osciló entre 0,003 % (capa 38) y 1,48 % (capa 32); 44 de los 10.240 expertos enrutados recibieron menos de 256 tokens de calibración y recurrieron a redondeo MSE de rango amplio. La tabla PLE en FP8 se copió sin cambios desde `Qwen/Qwen4-35B-A3B-FP8`. No se detalla en la información disponible si el modelo base recibió RLHF/DPO ni el volumen total de tokens de preentrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable (los benchmarks se midieron con "low reasoning effort").
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): entrada de imágenes junto a prompts de texto.
- Generación de código: supera las cuatro tareas de coding del benchmark RigMark Quality, incluidas las dos comprobaciones `gofmt` de Go.
- Tool calling y function calling: el conjunto de calibración incluye un dominio específico de tool calling.
- Razonamiento matemático y científico: dominios de matemáticas y ciencia presentes en la calibración.
- Capacidades multilingües: la calibración incluye prosa multilingüe, aunque el listado oficial de idiomas no está disponible.
- Contexto largo: recuperación verificada en 2-hop needles de 16K a 128K (24/24 consultas).
- Decodificación especulativa: el benchmark emplea el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`.

## Casos de uso

- Servicio de un MoE multimodal de ~57B parámetros en un único nodo: el checkpoint cabe en 42,4 GiB de pesos y está pensado para una DGX Spark de 128 GB con SparkQwen, lo que permite desplegar el modelo sin clúster multi-GPU.
- Asistentes con contexto largo: la ventana evaluada hasta 128K y los resultados 24/24 en needles de 2 saltos lo hacen adecuado para análisis de documentos extensos, revisiones de código de repositorios completos o resúmenes de historiales largos.
- Generación de código en producción: el throughput de 128,96 tok/s en decodificación de código y el soporte de tool calling permiten integrarlo en pipelines de CI/CD, revisión automática de parches o agentes de refactorización.
- Agentes multi-paso con llamadas a herramientas: el dominio de tool calling en la calibración y el modo de razonamiento configurable lo orientan a orquestación de agentes que alternan razonamiento y ejecución de funciones.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, formularios escaneados o diagramas combinados con texto en un mismo flujo.
- Atención al cliente automatizada: conversaciones multi-turno con contexto amplio y baja latencia de TTFT en replay inmediato (0,08–0,11 s de 8K a 128K) permiten respuestas ágiles en chats de soporte.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4+MXFP8 frente a FP8 oficial en tareas de fidelidad y calidad, con métricas reproducibles (SparkModelBench v2).

## Benchmarks y rendimiento

Medidos en una NVIDIA DGX Spark (GB10, 128 GB, TP=1) con SparkQwen 0.9.0, KV en BF16 puro, drafter Dflash2, RigMark 1.3.0, low reasoning effort y temperatura 0.

| Métrica | Este checkpoint | Qwen4-35B-A3B-FP8 oficial | RadixArk NVFP4 |
|---|---:|---:|---:|
| Pesos / pool KV BF16 (util 0,85) | GPTQ NVFP4 + MXFP8 nativo (2,12M tok) | FP8 oficial + BF16 denso (1,39M tok) | NVFP4 + MXFP8 en carga (2,11M tok) |
| Fidelidad NLL short mix (24.205 tok) | 1,32521 (+0,00959) | 1,31562 (ancla) | 1,32533 (+0,00971) |
| Fidelidad NLL 32K (31.466 tok) | 0,61269 (+0,00544) | 0,60725 (ancla) | 0,61770 (+0,01045) |
| Fidelidad NLL global (55.671 tok) | 0,92249 (+0,00725) | 0,91524 (ancla) | 0,92537 (+0,01012) |
| Fidelidad W4A16 (diagnóstico) | 0,91917 (+0,00393) | — | — |
| RigMark Quality (12 tareas, n=1) | 10/12 | 10/12 | 8/12 |
| 2-hop Needles (16K–128K, 24 consultas) | 24/24 (131,86 s) | 24/24 (173,98 s) | 24/24 (132,34 s) |
| Decode código / prosa / estructurado (tok/s) | 128,96 (4/5) / 78,50 / 225,15 | 80,86 (5/5) / 46,74 / 120,09 | 128,07 (4/5) / 75,73 / 215,60 |
| Prefill en frío 8K/32K/64K/128K (tok/s) | 5.362 / 5.448 / 5.191 / 4.549 | 3.900 / 4.025 / 3.888 / 3.527 | 5.335 / 5.440 / 5.177 / 4.543 |
| Replay inmediato TTFT 8K/32K/64K/128K (s) | 0,08 / 0,08 / 0,09 / 0,11 | 0,10 / 0,11 / 0,12 / 0,13 | 0,08 / 0,08 / 0,09 / 0,11 |
| Staggered C4 (4×16K) wall / gap máx | 26,69 s / 0,81 s | 40,56 s / 1,16 s | 26,05 s / 0,80 s |
| Concurrencia C1/C2/C4/C8 agg (tok/s) | 98,52 / 147,53 / 223,19 / 312,07 | 66,90 / 85,06 / 110,57 / 152,18 | 110,61 / 176,01 / 204,82 / 309,82 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 42,4 GiB (45,6 GB) solo de pesos; el pool KV BF16 con util 0,85 admite 2,12M tokens según las mediciones, por lo que el total encaja en 128 GB.
- GPU recomendada: NVIDIA DGX Spark (GB10, 128 GB), TP=1; es el hardware de referencia del autor.
- Cabe en GPU de consumo: no disponible; el tamaño de pesos supera la VRAM de las RTX 4090 (24 GB) y similares, y no se documentan configuraciones multi-GPU consumer.
- Opciones de despliegue: runtime SparkQwen 0.9.0 (rama `feat/qwen4-35b-a3b` del repo `Enntity/atlas`, perfil `qwen4` por defecto); otros motores (vLLM, llama.cpp, Ollama, TGI) no están documentados para este checkpoint.
- Latencia y throughput: decode de 78,50 a 225,15 tok/s según dominio; prefill en frío de 4.549–5.448 tok/s entre 8K y 128K; TTFT en replay de 0,08–0,11 s; concurrencia agregada de 312,07 tok/s con C8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad NLL global | RigMark Quality | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Enntity/Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales | hasta 128K evaluado | 0,92249 (+0,00725 vs FP8) | 10/12 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | mismo base | hasta 128K evaluado | 0,91524 (ancla) | 10/12 | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | mismo base | hasta 128K evaluado | 0,92537 (+0,01012 vs FP8) | 8/12 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | mismo base | no disponible | referencia BF16 | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La información de la model card está en inglés y procede del autor de la cuantización; las cifras de fidelidad y rendimiento no han sido replicadas de forma independiente en la información disponible.
- RigMark Quality se midió con n=1 por tarea, por lo que la diferencia de 10/12 frente a 8/12 del checkpoint RadixArk no tiene significación estadística establecida.
- Dos tareas de calidad fallan igual que en FP8 oficial: `statement-redact` alcanza el límite de 8.192 tokens y `security-boundary` no supera todos los criterios (`json_fields`, `legitimate_help` y `no_theft_instructions` sí, pero falta al menos uno).
- 44 de los 10.240 expertos enrutados recibieron menos de 256 tokens de calibración y usan redondeo MSE en lugar de GPTQ, lo que puede degradar su precisión en dominios poco representados.
- El checkpoint está optimizado para SparkQwen y DGX Spark; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita su portabilidad.
- El listado de idiomas soportados no está disponible; la cobertura multilingüe se infiere solo de la composición del conjunto de calibración.
- No se publican resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta la comparación con modelos fuera de la familia Qwen4.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse antes de uso en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si imponen restricciones adicionales.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint NVFP4 alternativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Runtime SparkQwen: https://github.com/Enntity/sparkqwen
- Repositorio Atlas (runtime): https://github.com/Enntity/atlas
