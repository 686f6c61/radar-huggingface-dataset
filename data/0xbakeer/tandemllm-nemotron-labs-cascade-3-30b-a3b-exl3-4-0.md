# 0xBakeer/TandemLLM-Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.0

## Resumen

TandemLLM Nemotron-Labs-Cascade-3-30B-A3B EXL3-SC 4.04 es una cuantización de precisión mixta (EXL3-SC, 4.0413 bits efectivos por peso) del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario 0xBakeer para su uso con el motor de inferencia TandemEngine v0.25.0 o superior. El modelo base es un transformer híbrido con mezcla de expertos (MoE) y capas Mamba-2 orientado a razonamiento, programación agéntica y uso de herramientas.

El pack ocupa 17,151 GB en disco repartidos en 5 shards de safetensors y mantiene sin cuantizar los 238 tensores críticos (embeddings, gates y biases del router MoE en FP32, convoluciones y normalizaciones Mamba-2 y pesos RMSNorm de atención), de modo que no requiere descargar el checkpoint base. Está optimizado para una NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), donde alcanza 7.152 tok/s de prefill en frío a 8k, 99,0 tok/s de decodificación en un solo carril a 2k y 343,5 tok/s con 8 carriles concurrentes.

Su relevancia radica en que demuestra que un MoE híbrido de 30B (A3B) puede servirse en hardware de escritorio con memoria unificada manteniendo una fidelidad del 93,08 % de Top-1 global frente a BF16, con contexto configurable de hasta 1.048.576 tokens y una huella de memoria de 22,72 GiB a 1M de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas Mamba-2 (tag `nemotron_h`), mezcla de expertos (MoE) |
| Parametros totales | 30B (denominación del modelo base); 8.574.128.192 parámetros en los pesos del repositorio cuantizado |
| Parametros activos | 3B (A3B, según la denominación del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con `kv_pool`; benchmarks publicados de 2k a 524k |
| Tipos de cuantizacion | EXL3-SC (trellis EXL3 con self-calibration), 4,0413 bits efectivos por peso, 6.005 bloques `mul1`; cabeza de salida LM en 6 bits; 238 tensores sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (5 shards, 17,151 GB), librería `tandemengine` |

## Arquitectura y entrenamiento

El modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` emplea una arquitectura híbrida `nemotron_h` que combina capas de atención con capas Mamba-2 (state space model) dentro de un diseño de mezcla de expertos con 30B parámetros totales y 3B activos por token. La cuantización EXL3-SC aplica trellis quantization con self-calibration sobre 6.005 bloques `mul1`, dejando intactos en precisión original los embeddings (`embed_tokens`), los gates y biases del router MoE (FP32), las convoluciones y normalizaciones de Mamba-2 y los pesos RMSNorm de atención. La cabeza de salida LM se cuantiza a 6 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card del pack cuantizado no detalla el proceso de entrenamiento del modelo original; únicamente documenta el procedimiento de cuantización y calibración. Como innovación técnica destacable, el pack emplea decodificación especulativa con `--drafter lookup` y una ventana de prefill configurable (`QWEN38_PREFILL_WINDOW=16384`), además de prefill FP8 directo para las capas MoE y Mamba-2 SSD en BF16 Tensor Core.

## Capacidades

- Generación de texto conversacional en modo chat.
- Razonamiento matemático y de múltiples pasos, con rendimiento validado en dominios de math reasoning (PPL 3,6114 frente a 3,6096 en BF16).
- Programación agéntica y generación de código, con evaluación específica en diffs de código (Top-1 del 95,75 % frente a BF16).
- Uso de herramientas (tool calling / function calling), con evaluación en XML agéntico sintético de alta entropía.
- Razonamiento multi-paso y flujos de agente, indicado por los tags `reasoning`, `agentic-coding` y `tool-use`.
- Recuperación en contexto largo: needle-in-a-haystack supera 6 de 6 casos exactos (8k en inicio/medio/final/código y 16k en medio/final).
- Capacidades multilingües: no disponible (el campo de idiomas no está informado en el repositorio).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar diffs de código con una fidelidad del 95,75 % de Top-1 frente a BF16, ejecutándose en una DGX Spark con 99 tok/s de decodificación, lo que permite integrarlo en flujos de edición interactiva sin depender de la nube.
- Agente autónomo con tool calling: los tags `agentic-coding` y `tool-use`, junto con el rendimiento en XML agéntico, lo hacen adecuado para agentes que encadenan llamadas a herramientas en varios pasos dentro de pipelines de automatización.
- Análisis de repositorios y documentos extensos: con contexto de hasta 1M de tokens y needle-in-a-haystack exacto a 8k y 16k, puede procesar codebases completas o contratos largos en una sola pasada sin truncar.
- Atención al cliente multi-turno: la ventana de contexto de 1M tokens y la decodificación multi-carril (343,5 tok/s con 8 carriles) permiten atender conversaciones concurrentes con historial largo en un único servidor.
- Razonamiento matemático asistido: el dominio de math reasoning mantiene PPL 3,6114 frente a 3,6096 en BF16, por lo que es viable para resolución de problemas paso a paso en entornos educativos o de análisis financiero.
- Servicio de inferencia de alta concurrencia en hardware de escritorio: con 8 carriles a 318,5 tok/s verify+commit y 22,72 GiB de memoria asignada a 1M de contexto, puede desplegarse como backend de una aplicación interna con decenas de usuarios simultáneos.
- Procesamiento de documentos con recuperación: la combinación de contexto largo y recall exacto en needle-in-a-haystack lo hace apto para extracción de información en corpus extensos (informes, expedientes, documentación técnica).

## Benchmarks y rendimiento

Calidad frente a BF16 en cuatro dominios (evaluación con `quality/quality_report.json`):

| Dominio | BF16 PPL | K4mix-H6 PPL | K4mix-H6 KL | K4mix-H6 Top-1 | K4mix-H6 Top-5 | K6mix-H8 KL | K6mix-H8 Top-1 |
|---|---|---|---|---|---|---|---|
| Math reasoning | 3,6096 | 3,6114 | 0,0194 | 96,04 % | 99,90 % | 0,0055 | 98,00 % |
| WikiText-2 prose | 9,0280 | 9,1263 | 0,0374 | 91,26 % | 99,90 % | 0,0112 | 95,26 % |
| Code diffs | 3,6630 | 3,6963 | 0,0378 | 95,75 % | 99,71 % | 0,0184 | 97,61 % |
| Agentic XML (sintético, alta entropía) | 22,4697 | 21,9628 | 0,1335 | 89,26 % | 99,51 % | 0,0893 | 89,84 % |
| Global (4 dominios) | 7,1965 | 7,1921 | 0,0570 | 93,08 % | 99,76 % | 0,0311 | 95,18 % |

Prefill en frío y decodificación en un carril (DGX Spark GB10, TandemEngine v0.25.0):

| Contexto | Prefill en frío (s) | Prefill en frío (tok/s) | Decodificación C1 (ms/tok) | Decodificación C1 (tok/s) |
|---|---|---|---|---|
| 2.048 | 0,308 | 6.654,1 | 10,10 | 99,02 |
| 8.192 | 1,146 | 7.151,8 | 10,30 | 97,14 |
| 16.384 | 2,341 | 6.999,4 | 10,54 | 94,89 |
| 32.768 | 4,936 | 6.638,3 | 11,05 | 90,46 |
| 65.536 | 11,185 | 5.859,1 | 12,24 | 81,67 |
| 131.072 | 27,413 | 4.781,4 | 14,53 | 68,84 |
| 524.288 | 240,053 | 2.184,1 | 25,06 | 39,91 |

Decodificación multi-carril a 8k de contexto:

| Carriles | Verify + commit (tok/s) | Direct-write (tok/s) | Por carril estable (tok/s) |
|---|---|---|---|
| C=1 | 97,14 | 97,14 | 97,14 |
| C=2 | 156,98 | - | 78,49 |
| C=4 | 231,69 | - | 57,92 |
| C=8 | 318,52 | 343,47 | 42,93 |

Verificación adicional: `self_check` en carga supera 67 de 67 casos bit-exactos (`rows=64`, `first_diff=None`), los tails con padding miden 0,000e+00 de error absoluto máximo y needle-in-a-haystack supera 6 de 6 casos exactos.

## Requisitos de hardware

- VRAM estimada: 17,151 GB de pesos en disco; memoria GPU asignada de 22,72 GiB con contexto de 1M y `kv_pool` activado, y 18,26 GiB a 262k de contexto.
- GPU recomendada: NVIDIA DGX Spark (GB10, `sm_121a`, 128 GB de memoria unificada LPDDR5x, 121,6 GiB utilizables), plataforma para la que está optimizado el pack.
- Compatibilidad con GPU de consumo: no disponible. El pack está diseñado para TandemEngine y la arquitectura GB10; no se documenta soporte en RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: TandemEngine v0.25.0 o superior (librería `tandemengine`), con `--drafter lookup` y `QWEN38_PREFILL_WINDOW=16384`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7.151,8 tok/s de prefill a 8k; 99,02 tok/s de decodificación C1 a 2k; 68,84 tok/s C1 a 128k; 343,47 tok/s con 8 carriles a 8k (direct-write).
- Margen de memoria: más de 95 GiB libres en una DGX Spark de 128 GB con contexto de 1M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM Nemotron-Labs-Cascade-3-30B-A3B EXL3-SC 4.0 (este) | 30B totales, 3B activos | Hasta 1M | 93,08 % Top-1 global vs BF16; 99,0 tok/s C1 / 343,5 tok/s C8 en GB10 | OpenMDW-1.1 | Hugging Face, 17 descargas |
| TandemLLM Nemotron-Labs-Cascade-3-30B-A3B EXL3-SC 6.0 | 30B totales, 3B activos | Hasta 1M | 95,18 % Top-1 global vs BF16; 68,4 tok/s C1 / 247,0 tok/s C8 en GB10 | OpenMDW-1.1 | Hugging Face, 25,313 GB |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 30B totales, 3B activos | No disponible | Referencia de calidad (PPL global 7,1965) | OpenMDW-1.1 | Hugging Face, modelo base |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4,0413 bits efectivos introduce pérdida de calidad medible: Top-1 global del 93,08 % frente a BF16, con el mayor deterioro en el dominio de XML agéntico (89,26 % de Top-1 y KL de 0,1335). Para tareas sensibles a la precisión se recomienda el pack de 6,06 bpw.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de tasas de alucinación; el modelo base es de tipo conversacional y de razonamiento, por lo que debe validarse en producción.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe más allá de lo que indique el modelo base.
- Restricciones de licencia: OpenMDW-1.1 (`license: other`), con enlace a https://openmdw.ai/license/1-1/. Debe revisarse el texto completo antes de uso comercial.
- Dependencia de TandemEngine: el pack usa la librería `tandemengine` y código personalizado (`custom_code`), por lo que no es directamente portable a otros motores de inferencia sin conversión.
- Hardware: optimizado exclusivamente para NVIDIA DGX Spark (GB10); no se documenta funcionamiento en otras GPU.
- Madurez: el repositorio tiene 17 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- El contexto de 1M requiere `kv_pool` y consume 22,72 GiB de memoria GPU; contextos menores reducen el consumo (18,26 GiB a 262k).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-Nemotron-Labs-Cascade-3-30B-A3B-EXL3-4.0
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Pack flagship 6.06 bpw: https://huggingface.co/0xBakeer/TandemLLM-Nemotron-Labs-Cascade-3-30B-A3B-EXL3-6.0
- Colección EXL3-SC para TandemLLM: https://huggingface.co/collections/0xBakeer/nemotron-labs-cascade-3-30b-a3b-exl3-sc-for-tandemllm-6b2830f1814d3f2c25b68f64
- TandemEngine: https://github.com/TandemLLM/TandemEngine
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
