# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw

## Resumen

DeepSeek-V4.1-Flash-1214 en versión cuantizada EXL3 a 2,25 bpw, publicada por el usuario joaosump. Se trata de una cuantización calibrada del modelo base DeepSeek-V4.1-Flash-1214 de DeepSeek, orientada a ejecutar un modelo MoE de gran tamaño en hardware de consumo y estaciones con VRAM limitada sin recurrir a lectura desde NVMe.

La cuantización emplea el codebook `mul1` y el motor ExLlamaV3 v1.7.4 y mantiene en 6,0 bpw la atención densa, los expertos compartidos y el LM head, mientras comprime los expertos enrutados a 2,5 bpw en las capas externas y 2,0 bpw en las intermedias. La torre de visión queda en BF16 sin modificar, por lo que conserva capacidad multimodal image-text-to-text.

Es relevante porque demuestra que un MoE de unos 79.000 millones de parámetros totales puede caber íntegramente en 56 GB de VRAM más 110 GB de RAM del sistema, con throughput medido de 90,9 tok/s en decodificación agéntica y 1.610 tok/s de prefill a contexto de 1M, y un acuerdo top-1 del 89,36 % frente al profesor sin pérdida en evaluación de código y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de visión y tablas Engram externas (deepseek_v41) |
| Parametros totales | 79.372.521.840 (metadatos del Hub; en formato cuantizado EXL3) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según pruebas del autor a 1M de contexto) |
| Tipos de cuantizacion | EXL3 con codebook `mul1` (0x83DCD12D); expertos enrutados a 2,5 y 2,0 bpw, atención, expertos compartidos y LM head a 6,0 bpw, torre de visión en BF16 |
| Idiomas soportados | no disponible (el dataset de calibración incluye texto multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con arquitectura `deepseek_v41`, con expertos enrutados, expertos compartidos, atención densa y una torre de visión para entrada imagen-texto. En esta versión cuantizada no se produce entrenamiento nuevo: se calibra la cuantización sobre 262.144 tokens de calibración de diversa índole (prosa, código, multilingüe y técnico, con mezcla agéntica), usando Hessians por experto ponderadas por afinidad (`--moe_affinity_eps 0.01`) y manteniendo activo el Engram oficial de la versión 1214 durante todo el proceso.

La partición de precisión es asimétrica: las capas externas 0-7 y 32-39 de expertos enrutados se cuantizan a 2,5 bpw (SQNR entre 32,6 y 57,3 dB), las intermedias 8-31 a 2,0 bpw (SQNR entre 31,2 y 51,1 dB) y no se usa 1,5 bpw en ningún experto. Las tablas Engram (unos 189 GiB en FP8) no se duplican en el repo: el autor indica descargarlas de los shards 00047 y 00048 del modelo original. El resultado busca residente total en 56 GB de VRAM más 110 GB de RAM (150,16 GB de expertos enrutados), sin lecturas NVMe a contexto de 1M.

## Capacidades

- Generación de texto y razonamiento en modo conversacional.
- Soporte multimodal image-text-to-text con torre de visión en BF16.
- Llamada a herramientas y modo thinking (los tests E2E del autor informan 15/15 PASS en visión, tool calls, thinking y caché de prompt).
- Razonamiento agéntico multi-paso con hasta 1M de contexto.
- Generación de código y tareas de tipo agéntico, evaluadas en el suite Agentic/Coding.
- Capacidad multilingüe heredada del modelo base, aunque no se documentan los idiomas exactos.

## Casos de uso

- Desarrollo asistido de código en local: sustituir APIs externas para autocompletado y refactorización con contexto largo, aprovechando el acuerdo top-1 del 89,36 % frente al profesor en evaluaciones de código y el throughput de 90,9 tok/s.
- Agentes de repositorio sobre contexto de 1M: analizar proyectos completos sin trocear en árboles de dependencias, gracias a los 1M de contexto y al prefill de 1.610 tok/s.
- Automatización de tareas con tool calling: encadenar llamadas a herramientas en flujos de CI/CD o gestión de tickets, habilitado por los tests E2E de tool calls.
- Análisis documental con imagen y texto: procesar capturas, diagramas o documentos escaneados junto con texto mediante la torre de visión en BF16.
- Asistente técnico multilingüe en estaciones de desarrollo que no permiten enviar datos a la nube, ya que el modelo se ejecuta sin salida a servicios externos.
- Evaluación e investigación de cuantización MoE: usar esta versión frente al modelo base MXFP4 para medir pérdidas de calidad con KL y acuerdo top-1.

## Benchmarks y rendimiento

| Suite de evaluación | Mitad densa | PPL teacher | PPL quant | KL (top-256) | Acuerdo top-1 |
|---|---|---:|---:|---:|---:|
| Agentic / Coding (16 × 1024, 16.368 tok) | Q8_0 | 5,1705 | 5,2758 | 0,1140 | 89,36 % |
| Agentic / Coding (16 × 1024, 16.368 tok) | 6,0 bpw EXL3 | 5,1705 | 5,2691 | 0,1154 | 88,94 % |
| Lucebox Prose (8 × 1024, 8.184 tok) | Q8_0 | 8,7570 | 9,3157 | 0,1305 | 84,13 % |
| Lucebox Prose (8 × 1024, 8.184 tok) | 6,0 bpw EXL3 | 8,7570 | 9,3969 | 0,1316 | 83,99 % |

Mediciones de velocidad realizadas en RTX 5090 32 GB + RTX 3090 24 GB + 128 GB DDR5 con contexto de 1M usando Luma:

- Decodificación agéntica en caliente (8 × 1024, eval-agentic64): 90,9 tok/s (8.184 tokens en 90 s, con LUMA_DENSE_EXL3 + LUMA_LANE=1).
- Prompt en frío a 1M de contexto (2.785 prefill + 64 decode): 1.610 tok/s de prefill (1,73 s) y 60,8 tok/s de decode.
- Colocación: 4.376 expertos en GPU (más 547 prestados en la 5090 = 4.923) y 10.984 expertos en arena de RAM (107,2 GB), con 0 expertos en NVMe.

No se han publicado benchmarks independientes tipo MMLU o HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada: diseño objetivo de 56 GB de VRAM más 110 GB de RAM del sistema para 150,16 GB de expertos enrutados (según la model card); sin datos de VRAM para cuantizaciones más agresivas.
- GPU recomendadas: la configuración probada usa RTX 5090 32 GB + RTX 3090 24 GB, con soporte de memoria unificada con DDR5 (128 GB en la prueba).
- ¿Cabe en consumer GPU? No en una sola tarjeta consumer: la cuantización está pensada para multi-GPU con respaldo en RAM del sistema; la RTX 5090 y la RTX 3090 forman parte del hardware probado.
- Motores de despliegue: ExLlamaV3, TabbyAPI y Luma (repositorio del autor); no se mencionan vLLM, llama.cpp ni Ollama para este formato EXL3.
- Latencia y throughput: 60,8 tok/s a 1M de contexto en frío, 90,9 tok/s en decodificación agéntica en caliente, 1.610 tok/s de prefill a 1M.
- Nota: el repo tiene 158,9 GB y hay que añadir aparte dos shards del modelo original (00047 y 00048) para las tablas Engram.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw | 79.372.521.840 | 1M (según pruebas del autor) | EXL3 mul1, expertos 2,0-2,5 bpw | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible en la ficha | no disponible | MXFP4 + Q8_0 denso | no disponible en la ficha | Hugging Face |
| joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3 (nueva versión del propio autor) | no disponible | no disponible | EXL3 | MIT (heredada) | Hugging Face |

Alternativas de otros autores no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Cuantización agresiva (2,0 bpw en capas intermedias): el autor mide pérdidas apreciables frente al profesor sin pérdida (acuerdo top-1 de 84 % en prosa frente a 89 % en código), por lo que en tareas generativas largas la degradación puede notarse más.
- Requiere descargar aparte los shards 00047 y 00048 del modelo base para las tablas Engram; sin ellos el modelo no es funcional.
- Está diseñado para ExLlamaV3, TabbyAPI o Luma; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- El modelo base es una versión 1214 sobre la que la información proporcionada no documenta idiomas oficiales, sesgos ni datos de entrenamiento.
- Licencia MIT en la cuantización; deben revisarse las condiciones del modelo base DeepSeek antes de uso comercial del derivado.
- El hardware de referencia exige 56 GB de VRAM más 110 GB de RAM, lo que excluye equipos de consumo estándar sin memoria unificada.
- El autor advierte de una nueva versión (-v3) de esta misma cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Repositorio Luma: https://github.com/joaosump/luma
- Apoyo al autor: https://ko-fi.com/joaosump
- Nueva versión v3: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3
