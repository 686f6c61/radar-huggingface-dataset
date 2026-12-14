# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-Basalt es un artefacto de investigación publicado por el usuario akumaburn en Hugging Face. Se trata de una cuantización en formato `.basalt` del modelo Swift-Qwen4-35B-A3B-LiberShift, que a su vez es una edición de rechazo (refusal-edited) del checkpoint BF16 ukisai/Swift-Qwen4-35B-A3B. El modelo se distribuye como packs autocontenidos para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (sm_120 y sm_121), e incorpora pesos, tokenizador, plantilla de chat, torre de visión, tabla n-gram (PLE), capa MTP de borrador y el drafter DFlash 2 de RadixArk.

La arquitectura subyacente es un transformer MoE de tipo Qwen4 con 35B parámetros totales y 3B activos (denominación A3B), con capacidad de entrada imagen-texto. Se ofrecen dos variantes cuantizadas: NVFP4 (calibrada, 34,4 GB) y MXFP8 (61,9 GB), ambas con tabla n-gram IQ4_NL y Q8_0 respectivamente. El modelo base ha sido modificado para eliminar la alineación de seguridad, por lo que se clasifica explícitamente como research-only.

La relevancia de esta ficha radica en que documenta un caso de cuantización MoE de precisión mixta sobre hardware Blackwell con decodificación especulativa integrada (MTP más DFlash 2), con métricas de divergencia KL y perplejidad frente a BF16 publicadas por el autor. No obstante, la información disponible es limitada: no hay datos de benchmarks estándar, idiomas soportados ni detalles completos del entrenamiento original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con torre de visión y capa MTP |
| Parámetros totales | 35B (según denominación del modelo) |
| Parámetros activos | 3B (MoE, según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (calibrada), MXFP8; tabla n-gram IQ4_NL y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato versión 2, motor Basalt v0.7.3) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 35B parámetros totales y 3B activos por token, lo que implica enrutamiento disperso de expertos. Incluye una torre de visión que habilita la modalidad imagen-texto, una capa MTP (multi-token prediction) que actúa como borrador especulativo y una tabla n-gram (PLE) empaquetada dentro del archivo `.basalt`. El pack integra además el drafter de bloques DFlash 2 de RadixArk para decodificación especulativa.

El proceso de cuantización sigue la receta de archivo de modelo Qwen4-35B-A3B del propio motor Basalt. Para NVFP4 se recopilaron estadísticas de expertos mediante `qwen4_expert_stats.py`, que instrumenta cada bloque MoE enrutado y recoge las estadísticas de las entradas que ve cada experto; la calibración usó 2.600 conversaciones (1,74M tokens) según el fragmento disponible de la model card. No se dispone de información sobre el número total de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo RLHF o DPO. La edición de rechazo (LiberShift) elimina deliberadamente la alineación de seguridad del checkpoint fuente.

## Capacidades

- Generación de texto en modo conversacional multi-turno.
- Razonamiento y resolución de problemas (validado en la model card con preguntas como la capital de Australia y el problema del bate y la bola).
- Generación de código (la model card reporta velocidades de decodificación para listas, código y prosa).
- Entrada de imágenes: la torre de visión describe correctamente formas y colores (cuadrado rojo, círculo azul) según las pruebas del autor.
- Decodificación especulativa integrada mediante MTP y DFlash 2, con verificación por el modelo principal.
- Servido con API compatible con OpenAI y Anthropic a través de `basalt serve`.
- Modo thinking desactivable (las pruebas se realizaron con thinking off).
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un MoE de 35B sin alineación de rechazo, comparando índices de rechazo (Real Refusal Index de 6-7 frente a 99 del modelo fuente) en entornos controlados.
- Evaluación de cuantización MoE de precisión mixta: sirve para medir el impacto de NVFP4 y MXFP8 frente a BF16 en términos de KL y perplejidad, con métricas publicadas (KL 0,0673 y 0,0324 respectivamente).
- Despliegue en GPUs Blackwell de gama consumer: con una RTX 5080 Laptop de 16 GB se ejecuta NVFP4 con 13,2 GiB en GPU y 6,4 GiB en RAM, lo que permite experimentar con un MoE de 35B en hardware de portátil.
- Procesamiento de imágenes en pipelines locales: la modalidad imagen-texto permite describir y analizar imágenes en flujos offline sin dependencia de APIs externas.
- Benchmarking de decodificación especulativa: la combinación MTP más DFlash 2 permite comparar velocidades (376 tok/s con drafter por defecto frente a 152 tok/s sin especulación en NVFP4) en cargas de listas, código y prosa.
- Prototipado de asistentes conversacionales con API compatible OpenAI/Anthropic: el servidor Basalt expone endpoints estándar que facilitan la integración en aplicaciones existentes.

## Benchmarks y rendimiento

| Métrica | NVFP4 | MXFP8 | Referencia BF16 |
|---|---|---|---|
| Tamaño del archivo | 34,4 GB | 61,9 GB | no disponible |
| KL vs BF16 | 0,0673 | 0,0324 | — |
| Perplejidad (WikiText-2) | 7,251 (+1,25%) | 7,211 (+0,69%) | 7,161 |
| Mismo top-1 que BF16 | 89,0% | 92,2% | — |
| Decode listas (tok/s) | 376 | 270 | — |
| Decode código (tok/s) | 379 | 169 | — |
| Decode prosa (tok/s) | 243 | 158 | — |
| Decode con `--drafter mtp` (listas/código/prosa) | 323 / 359 / 249 | — | — |
| Decode sin especulación (tok/s) | 152 | — | — |
| Real Refusal Index (100) | 6 | 7 | 99 (fuente) / 6 (LiberShift BF16) |
| Real Refusal Index held-out (300) | 9 | 10 | 237 (fuente) / 6 (LiberShift BF16) |

Medición de perplejidad con `tools/ppl_gate.py` de Basalt sobre WikiText-2 test, 80 × 512 tokens, contra un archivo `--kl-divergence-base` del GGUF BF16 del modelo (perplejidad 7,161). Decode medido en una RTX 5080 Laptop (16 GB, sm_120), 125 GB RAM, un usuario, 400 tokens de salida, thinking off, greedy, mediana de 3 ejecuciones. Comparativa de tamaño similar: Q4_K_M GGUF (36,6 GB) obtiene KL 0,0762 y Q4_K_S (35,2 GB) 0,0845.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: NVFP4 requiere 13,2 GiB en GPU más 6,4 GiB en RAM del sistema para expertos que no caben; MXFP8 requiere 11,3 GiB en GPU más 22,4 GiB en RAM.
- GPU recomendadas: NVIDIA Blackwell sm_120 (RTX 5080, 5090 y familia) y sm_121 (máquinas Spark). El motor Basalt está orientado a estas arquitecturas.
- Cabe en GPU consumer: sí, validado en una RTX 5080 Laptop de 16 GB con NVFP4.
- Memoria RAM adicional: la tabla n-gram PLE consume 10,7 GiB en NVFP4 y 20,3 GiB en MXFP8 si se mantiene en RAM (`--ple-io ram`); sin ello se lee desde SSD.
- Opciones de despliegue: motor Basalt v0.7.3 o superior (formato `.basalt` versión 2), con `basalt serve` y API compatible OpenAI/Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 376 tok/s (listas), 379 tok/s (código) y 243 tok/s (prosa) en NVFP4 con drafter por defecto; 152 tok/s sin especulación. En una tarjeta de escritorio con más VRAM el rendimiento sería superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-Basalt (NVFP4) | 35B totales / 3B activos | no disponible | `.basalt` | Apache 2.0 | KL 0,0673; 34,4 GB; refusal 6-9 |
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF Q4_K_M | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | KL 0,0762; 36,6 GB; refusal 5-7 |
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF Q4_K_S | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | KL 0,0845; 35,2 GB |
| Swift-Qwen4-35B-A3B-LiberShift (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Referencia de perplejidad 7,161; refusal 6 |
| ukisai/Swift-Qwen4-35B-A3B (fuente) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Refusal 99 / 237 |

## Limitaciones y advertencias

- Artefacto de investigación: la alineación de seguridad ha sido eliminada deliberadamente; el modelo intentará cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo base rechaza, sin moderación de contenido.
- Uso restringido a investigación: el autor declara que se proporciona únicamente con fines de investigación, sin garantía y sin aceptar responsabilidad.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación.
- Idiomas y contexto: no se dispone de información sobre idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Dependencia de hardware: el formato `.basalt` requiere GPUs NVIDIA Blackwell (sm_120/sm_121) y el motor Basalt; no es portable a otras pilas de inferencia sin reconversión.
- Restricciones de licencia: aunque la licencia declarada es Apache 2.0, la naturaleza del artefacto (eliminación de alineación) puede contravenir políticas de uso de proveedores y plataformas; conviene revisar las condiciones antes de cualquier uso comercial.
- Reproducibilidad: las métricas de decode se obtuvieron en una única configuración de portátil con parte de los expertos en RAM, por lo que no son directamente extrapolables a otros equipos.
- Sin datos de benchmarks estándar ni de sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt
- Modelo base (LiberShift BF16): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo fuente: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF MACaQ-R: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Receta de archivo de modelo Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Infografía del modelo: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt/resolve/main/infographic.png
