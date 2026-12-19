# haiping/Qwen4-velox

## Resumen

Qwen4-velox es un paquete de pesos cuantizados del modelo Qwen4-35B-A3B preparado específicamente para el motor de inferencia velox (formato `.vi` v1). Lo publica el usuario haiping y deriva de varios repositorios base: los pesos de texto de neroued/Qwen4-35B-A3B-NInfer, la torre de visión del GGUF de ISTA-DASLab y un drafter de decodificación especulativa DFlash2 de dari-ai. No es un modelo nuevo, sino una conversión optimizada para despliegue en GPUs de consumo.

El paquete separa el modelo en cuatro artefactos: pesos de texto (expertos enrutados en NVFP4, resto en FP8), torre de visión en NVFP4, tabla de embeddings n-gram en NF4 y un drafter DFlash2 en dos variantes. La propuesta principal es ejecutar dos contextos de 64K tokens con imágenes en una RTX 5090 de 24 GB, manteniendo los expertos menos usados en RAM del sistema.

Su relevancia radica en que demuestra una vía práctica para servir un modelo MoE de 35B parámetros totales con visión y decodificación especulativa en hardware de consumo, algo históricamente reservado a GPUs de datacenter. La limitación clave es que solo velox puede leer los ficheros `.vi`; llama.cpp y NInfer no son compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con atención lineal, hiper-conexiones y torre de visión de 27 capas) |
| Parametros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | 64K tokens (dos contextos simultáneos en 24 GB según el autor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y torre de visión), FP8 (embeddings, head, proyecciones de atención y experto compartido), bf16 (router, normas), NF4 (tabla n-gram), q6 (patch embedding) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.vi` v1 (exclusivo de velox) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, e incluye atención lineal, hiper-conexiones y una torre de visión de 27 capas. Esta conversión no altera la arquitectura, sino que reorganiza y cuantiza los pesos para el formato `.vi` de velox.

La cuantización es mixta y selectiva: los expertos enrutados (18,1 GB, 86% del peso del fichero de texto) se codifican en NVFP4; el embedding de tokens, el head de salida, las proyecciones de atención lineal, atención e hiper-conexiones, y el experto compartido van en FP8 (2,8 GB); el router, las proyecciones n-gram y las normas permanecen en bf16 (0,1 GB). La torre de visión se requantiza a NVFP4 con anchos de capa múltiplos de 128 (el MLP de 4304 se rellena a 4352, sin efecto en la salida porque GELU(0) = 0). La tabla n-gram se codifica en NF4 con escalas E4M3 por cada 16 valores.

El drafter DFlash2 tiene 5 capas, lee las capas objetivo 19, 23, 27, 31 y 35 del modelo principal, y propone bloques de 8 tokens. Comparte el embedding de tokens y el head de salida con el modelo objetivo, por lo que el fichero solo contiene sus propias capas. La variante v2 codifica todas sus matrices en NVFP4 (0,22 GB), mientras que v1 solo cuantiza el MLP (0,52 GB). No se dispone de detalles sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B parámetros totales con 3B activos.
- Procesamiento de imágenes mediante torre de visión de 27 capas cuantizada en NVFP4.
- Decodificación especulativa con drafter DFlash2 (bloques de 8 tokens, aceptación de borrador del 45,8-46,2% en cargas de computer-use y 28,5-29,4% en prompts generales).
- Soporte de contexto largo: dos contextos de 64K tokens simultáneos en una RTX 5090 de 24 GB.
- Capacidad de agentes y computer-use, según el ajuste del drafter DFlash2 orientado a tráfico de agentes.
- Tabla de embeddings n-gram por capa (PLE) cuantizada en NF4, almacenada en memoria host fijada.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de agentes de computer-use en GPU de consumo: el drafter DFlash2 está ajustado para tráfico de agentes y alcanza 200 tok/s en una RTX 5090 Laptop (24 GB) en replays de computer-use, con aceptación del 46,2%. Es adecuado para prototipado local de agentes que controlan interfaces.
- Asistente multimodal con contexto largo: los dos contextos de 64K tokens con imágenes permiten mantener conversaciones largas con entradas visuales en una sola GPU de 24 GB, útil para análisis de documentos extensos con figuras.
- Generación de código y JSON en entornos con VRAM limitada: los pesos NVFP4/FP8 reducen el espacio en VRAM, y la aceptación del 28,5-29,4% del drafter en prompts generales (código, escritura, JSON, razonamiento) da unos 99 tok/s, suficiente para autocompletado interactivo.
- Servicio de chat con imágenes en una estación de trabajo: la combinación de torre de visión NVFP4 (0,26 GB) y pesos de texto cuantizados permite servir un modelo multimodal de 35B en GPUs de 24 GB o superiores.
- Evaluación comparativa de cuantizaciones: el paquete expone dos versiones del drafter (v1 y v2) con métricas medidas, útil para estudiar el impacto de cuantizar todas las matrices frente a solo el MLP.
- Investigación sobre decodificación especulativa: el drafter DFlash2 con bloques de 8 tokens y lectura de capas específicas (19, 23, 27, 31, 35) sirve como referencia reproducible para experimentos de speculative decoding en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de decodificación especulativa medidas el 2026-12-16 en una RTX 5090 Laptop (24 GB) con pesos NVFP4 y parte de los expertos en RAM del sistema, una petición a la vez:

| Carga | Versión | Aceptación del borrador | Tokens por ronda | Decode tok/s |
|---|---|---:|---:|---:|
| Replay de computer-use, 2 × 100 pasos | v1 | 45,8% | 4,40 | 194 |
| | v2 | 46,2% | 4,42 | 200 |
| 24 prompts generales (código, escritura, JSON, razonamiento) | v1 | 29,4% | 3,06 | 99 |
| | v2 | 28,5% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: el fichero de texto ocupa 21,79 GB, la torre de visión 0,26 GB, el drafter v2 0,15 GB en VRAM (0,26 GB en v1) y la tabla n-gram (11,70 GB en seis ficheros) se mantiene en memoria host fijada, no en VRAM. Los expertos no caben todos en 24 GB, por lo que velox los mantiene en RAM del sistema y cachea los más usados en VRAM.
- GPU recomendadas: RTX 5090 de 24 GB es el objetivo declarado por el autor; velox dispone de ramas específicas para `rtx-5090-24g`, `rtx-5090-32g`, `rtx-4090`, `rtx-5060-ti` y `rtx-pro-6000`.
- Cabe en GPU de consumo: sí, en RTX 5090 de 24 GB con dos contextos de 64K tokens con imágenes, a costa de tener parte de los expertos en RAM del sistema.
- Opciones de despliegue: únicamente velox (repositorio Oceania2018/velox-inferer). llama.cpp y NInfer no pueden leer los ficheros `.vi`.
- Latencia y throughput estimados: 200 tok/s en computer-use y 99 tok/s en prompts generales con el drafter v2 en RTX 5090 Laptop (24 GB), una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-velox (esta ficha) | 35B totales / 3B activos | 64K (dos contextos en 24 GB) | 200 tok/s computer-use, 99 tok/s generales (RTX 5090 Laptop) | apache-2.0 | Solo velox (`.vi`) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Pesos originales |
| neroued/Qwen4-35B-A3B-NInfer | 35B totales / 3B activos | no disponible | no disponible | apache-2.0 | Formato NInfer |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | GGUF (llama.cpp) |
| dari-ai/Qwen4-35B-A3B-DFlash2-Agent | drafter de 5 capas | no disponible | no disponible | apache-2.0 | Pesos del drafter |

Los tres repositorios base comparten arquitectura y tamaño (35B totales, 3B activos), pero difieren en formato y en el ecosistema de inferencia compatible. Qwen4-velox es el único que incluye torre de visión NVFP4, tabla n-gram NF4 y drafter DFlash2 en un único paquete para velox.

## Limitaciones y advertencias

- Dependencia total de velox: los ficheros `.vi` no son legibles por llama.cpp, NInfer ni otras herramientas estándar, lo que limita la portabilidad.
- Los expertos no caben íntegros en 24 GB de VRAM; parte reside en RAM del sistema, lo que introduce latencia dependiente del ancho de banda de memoria host.
- La tabla n-gram (11,70 GB) debe descargarse en seis ficheros (entrada más cinco partes) y colocarse en el mismo directorio; velox lee las partes junto a la entrada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia apache-2.0 en el paquete, pero conviene verificar la licencia de cada repositorio base antes de uso comercial en producción.
- El rendimiento reportado (200 y 99 tok/s) se midió con una sola petición simultánea en una RTX 5090 Laptop; el throughput con concurrencia no está documentado.
- La cuantización NVFP4/FP8/NF4 puede degradar la calidad frente a los pesos bf16 originales; no se han publicado evaluaciones de calidad comparativas.
- El drafter v2 reduce la aceptación del borrador en prompts generales (28,5% frente a 29,4% en v1), aunque mejora el throughput en computer-use.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haiping/Qwen4-velox
- Motor velox: https://github.com/Oceania2018/velox-inferer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos de texto de origen: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- GGUF de origen: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash2 de origen: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent
