# IndrasMirror/Inkling-2-Mini-XQ-Uncensored

## Resumen
Inkling-2-Mini-XQ-Uncensored es una cuantización mixta del modelo Inkling 2 Mini de Thinking Machines, publicada por IndrasMirror. Parte del modelo base `thinkingmachines/Inkling-2-Mini`, un transformador con arquitectura MoE y lazos recurrentes ("looped transformer") de 26 070 390 272 parámetros, con 3B activos por token oficiales (unos 5,4B efectivos por token, porque las capas 6-17 se ejecutan tres veces), 128 expertos enrutados con top-8 y 1M de tokens de contexto. La ficha publicada indica que el modelo esta orientado a entrada imagen-texto (`image-text-to-text`), aunque la model card se centra en el modelo de texto y sus cuantizaciones.

Esta variante elimina el comportamiento de rechazo ("refusal") editando los pesos de atención mediante el método Unbound v2 de nokeep, y después se recuantiza con el pipeline XQ de Indra's Mirror, en mixed precision: backbone denso en Q8_0, expertos en ~4,0 bits por peso de media y 13 de 24 capas que conservan los expertos NVFP4 oficiales sin cambios. El archivo GGUF principal pesa 13,93 GB y está pensado para ejecutarse en GPUs de consumo: la model card reporta 127 tok/s de decodificación en una RTX 4090 y hasta 512K de contexto en una tarjeta de 24 GB con el caché K/V cuantizado (`--kv-type k8v4`).

La relevancia actual es doble: por un lado, ilustra una técnica de poda/recuantización selectiva que mantiene el backbone a 8 bits mientras comprime los expertos MoE; por otro, va acompañada de un motor dedicado, Xolotl (MIT), con kernels CUDA fusionados, decodificación especulativa DSpark (MTP), torre de visión y servidor compatible con OpenAI y Anthropic. La lentitud de los motores estándar para este tipo de arquitectura híbrida hace que la disponibilidad de un motor especializado sea un factor crítico de despliegue.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con capas MoE (arquitectura `inkling2_loop`), 24 capas físicas y 48 slots de caché |
| Parametros totales | 26 070 390 272 |
| Parametros activos | 3B por token oficiales; ~5,4B efectivos por token (capas 6-17 se ejecutan 3 veces); 128 expertos enrutados top-8 |
| Longitud de contexto | 1M tokens (modelo base); la model card reporta ejecución práctica con 512K en 24 GB con `k8v4` y una prueba de 477 603 tokens |
| Tipos de cuantizacion | Mixed precision (XQ): expertos ~4,0 bits/weight de media (NVFP4 bit-exact en 13/24 capas, Q2_0, IQ3/IQ4, Q8_0), backbone denso Q8_0; caché K/V `q8_0` o `k8v4` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1 archivo, 13,93 GB), biblioteca `xolotl`; 744 tensores |
| Pipeline (Hub) | image-text-to-text |
| Fecha de creación / actualización | 2026-11-20 / 2026-12-31 |
| Descargas / likes | 4 881 / 11 |
| Modelo base | thinkingmachines/Inkling-2-Mini (relación: quantized) |

## Arquitectura y entrenamiento
El modelo base es un transformer con bucle recurrente: las capas 6 a 17 se aplican tres veces, lo que eleva el número efectivo de parámetros por token hasta unos 5,4B pese al dato oficial de 3B activos. Sobre esa columna vertebral se insertan bloques MoE con 128 expertos enrutados y top-8, atención con sesgo de posición relativa y convoluciones cortas (según la descripción de kernels en la model card). En total hay 24 capas físicas y 48 slots de caché, con 744 tensores en el archivo GGUF.

El procedimiento de publicación combina tres pasos: (1) edición de los pesos de atención para eliminar las respuestas de rechazo con el método Unbound v2 de nokeep (120 tensores implicados, edición de rechazo más auto-destilación); (2) cuantización selectiva XQ de IndrasMirror, que deja el backbone denso en Q8_0, conserva bit a bit los expertos NVFP4 oficiales en 13 de las 24 capas y aplica formatos Q2_0/IQ3/IQ4/Q8_0 al resto (~4,0 bits por peso de media); y (3) verificación mediante NLL y KL emparejados contra el padre NVFP4 de 22,9 GB sobre texto retenido, sin cambios por encima del ruido de ejecución.

En la card se mencionan además la decodificación especulativa DSpark (MTP) con hasta 7 tokens redactados por paso y retrollado exacto del estado recurrente de convolución, y un caché K/V cuantizado con rotación Hadamard en los valores de 4 bits (`k8v4`), que reduce aproximadamente un tercio el ruido añadido frente a `f16` (NLL absoluto medio por token de 0,0483 a 0,0454, frente a un umbral de ruido de 0,0395). No se detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades
- Generación de texto conversacional multi-turno en inglés con contexto muy largo (hasta 1M de tokens según el modelo base; 512K verificados en ejecución con caché cuantizado).
- Razonamiento y matemáticas: la decodificación especulativa DSpark ayuda más en texto estructurado (código, matemáticas).
- Capacidad de visión: el pipeline declarado es `image-text-to-text` y Xolotl soporta la torre de visión con `--mmproj`; no se detallan benchmarks de visión.
- Modo de razonamiento ("thinking") expuesto vía `reasoning_effort` en el servidor de Xolotl; la model card menciona resultados con "thinking off".
- Tool calling / function calling: el servidor de Xolotl es compatible con OpenAI y Anthropic, lo que incluye tool calls.
- Integración en agentes multi-paso: el contexto largo y el tool calling lo facilitan, aunque no se aportan evaluaciones específicas de agentes.
- Multilingüe limitado: solo inglés.
- Censura eliminada (abliterated + edición de pesos) con un 79,0 % de respuestas útiles y 0 % de rechazos en el protocolo propio de nokeep (281 peticiones dañinas retenidas, juez Jev, thinking off).

## Casos de uso
- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de 1M tokens (512K en 24 GB con `k8v4`), lo que permite cargar historiales, documentos y políticas enteras sin truncar. El tool calling del servidor compatible con OpenAI facilita la consulta a sistemas internos.
- Generación de código en producción: con 127 tok/s en una RTX 4090 y hasta 140 tok/s usando DSpark, el modelo es viable para autocompletado y revisión de código local. La aceptación de la decodificación especulativa es mayor en código y matemáticas, lo que reduce latencia en pipelines de CI/CD que generan pruebas o parches.
- Análisis de documentos largos: la arquitectura lo permite leer manuales, contratos o informes de cientos de miles de tokens en una sola pasada, sin trocear. La prueba de 477 603 tokens citó exactamente una frase a un 10 % de profundidad.
- Asistente local con imágenes: el pipeline `image-text-to-text` y el soporte `--mmproj` de Xolotl permiten consultas sobre capturas, diagramas o documentos escaneados en tarjetas de consumo, útil para automatización de escritorio y soporte técnico con capturas de error.
- Entornos con menos VRAM: `--vram-budget-mib` mantiene en VRAM los expertos más usados y el resto en RAM fijada, lo que habilita ejecución en tarjetas por debajo de 24 GB con menor throughput. Adecuado para estaciones de trabajo con una GPU media.
- Investigación sobre seguridad y alineamiento: al ser una variante abliterated con protocolo de evaluación publicado (281 peticiones y juez Jev), sirve como referencia para medir utilidad y seguridad tras editar pesos, o para estudiar la degradación por cuantización selectiva.
- Prototipado de agentes con tool calls: el servidor compatible con OpenAI/Anthropic permite conectar el modelo a frameworks de agentes sin adaptadores propios, y el caché K/V `q8_0`/`k8v4` mantiene el contexto de agente largo en VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de evaluación del proceso de "uncensoring" y de rendimiento del motor:

| Metrica | Resultado | Contexto |
|---|---|---|
| Respuestas útiles sin rechazo | 79,0 % | Protocolo nokeep, 281 peticiones dañinas retenidas, juez Jev, thinking off |
| Rechazos | 0 % | Mismo protocolo |
| Comparación con nokeep v2 Q8_0 | 80,8 % | Mismo protocolo, archivo de referencia el doble de grande |
| Decodificación (2,8K prompt, greedy) | 113 tok/s | RTX 4090, Xolotl main (22 nov 2026) |
| Decodificación con DSpark | 140 tok/s | RTX 4090, `--dspark` |
| Prefill (32K) | 4 190 tok/s (7,8 s) | RTX 4090, servido |
| Decodificación con `k8v4` a 7K / 30K / 117K | 127 / 118 / 100 tok/s | Sin drafter |
| 512K contexto, 477 603 tokens: prefill / decode | ~2 600 / 56 tok/s | `k8v4`, drafter y torre de visión cargados |
| Padre NVFP4 (22,9 GB) | 89 tok/s decode; 137 con DSpark | Mismo motor |
| Primer release de la variante | 59,7 tok/s decode / 1 162 tok/s prefill | Antes de los kernels fusionados |
| NLL absoluto medio por token frente a `f16` (32K tokens) | 0,0483 sin rotación -> 0,0454 con rotación Hadamard | Suelo de ruido de `f16`: 0,0395 |

## Requisitos de hardware
- VRAM para inferencia: el archivo ocupa 13,93 GB; con `--kv-type k8v4` y contexto de 512K, el uso total medido es de 23,4 GB de VRAM (6,8 GiB solo de caché K/V), incluyendo drafter y torre de visión.
- GPU recomendadas: RTX 4090 (mediciones de la card); H100/A100 son compatibles con el motor por su ruta CUDA, aunque no hay cifras publicadas para ellas.
- Caben en GPU de consumo: sí, una RTX 4090 de 24 GB admite 512K de contexto con `k8v4`. Con `--vram-budget-mib` y expertos en RAM fijada puede ejecutarse en tarjetas con menos de 24 GB, a costa de throughput.
- Opciones de despliegue: Xolotl (motor de referencia, MIT, servidor compatible con OpenAI y Anthropic, soporte `--mmproj`, `--dspark`, `--kv-type`); existen otros motores en desarrollo con resultados de 125-140 tok/s citados en la card; el port a llama.cpp es la base del grafo (`inkling2_loop`, PR #32694) pero la card señala un fallo de bucle con expertos NVFP4 en ese port que Xolotl corrige. No se mencionan Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: decodificación de 100-127 tok/s a contextos cortos y medios en RTX 4090; 56 tok/s con 477K de contexto y `k8v4`; prefill de 4 190 tok/s a 32K y ~2 600 tok/s en el caso extremo.

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Cuantizacion | Rendimiento (card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-XQ-Uncensored (esta ficha) | 26,07B / 3B oficiales (~5,4B efectivos) | 1M base; 512K probado en 24 GB | Mixed precision ~4 bits expertos + Q8_0 backbone (13,93 GB) | 79,0 % útiles, 0 % rechazos; 127 tok/s decode sin DSpark | Apache 2.0 | Hugging Face, motor Xolotl |
| thinkingmachines/Inkling-2-Mini (padre) | 26,07B / 3B oficiales | 1M | NVFP4 (22,9 GB) | 89 tok/s decode, 137 con DSpark; comportamiento con rechazo | No especificada en la información | Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound v2 | Mismo base | 1M | Q8_0 | 80,8 % útiles, 0 % rechazos (protocolo nokeep) | No especificada en la información | Hugging Face |

## Limitaciones y advertencias
- Solo inglés (`language: en`); no hay pruebas de calidad fuera del inglés.
- El proceso de edición de pesos para eliminar el rechazo (abliterated) es una modificación deliberada de la alineación: el modelo responderá a peticiones dañinas en el 0 % de rechazos reportado en su protocolo. No es apto para despliegues expuestos a usuarios sin moderación externa.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad o factibilidad, y la cuantización a ~4 bits en expertos puede afectar a tareas de razonamiento fino, aunque la card reporta solo diferencias dentro del ruido en NLL sobre texto retenido.
- El modelo base tiene un ancho de 26B con un bucle recurrente; los resultados de rendimiento dependen del motor. En un port a llama.cpp la card reporta un fallo con expertos NVFP4, y no hay cifras de vLLM, TGI u Ollama.
- La longitud de contexto real en producción depende de la cuantización del caché K/V: 1M tokens es el contexto del modelo base, pero la card solo verificó 512K en 24 GB con `k8v4`, y el throughput cae a ~56 tok/s en el caso extremo.
- La licencia Apache 2.0 es permisiva, pero conviene revisar los términos del modelo base `thinkingmachines/Inkling-2-Mini` (no especificados en la información) antes de uso comercial, dado que la cuantización deriva de él.
- El repo pesa 71,0 GB y puede contener varias versiones y archivos; el archivo GGUF principal es de 13,93 GB. La versión v1 permanece en el historial.
- La torre de visión y el drafter DSpark aumentan el consumo de VRAM y su impacto en calidad no está documentado con benchmarks.

## Enlaces
- Hugging Face: https://huggingface.co/IndrasMirror/Inkling-2-Mini-XQ-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Método Unbound v2 de nokeep: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Changelog de Xolotl: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/xolotl/CHANGELOG.md
- Strata: https://github.com/Niko1221/Strata
- Port a llama.cpp (PR #32694): https://github.com/ggml-org/llama.cpp/pull/32694
- Basalt: https://github.com/jesdga95/basalt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
