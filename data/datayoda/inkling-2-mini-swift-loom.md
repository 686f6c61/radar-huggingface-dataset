# datayoda/Inkling-2-Mini-Swift-loom

## Resumen

Inkling-2-Mini Swift — Loom es un port nativo del runtime Loom del fine-tune ukisai/Swift-Inkling-2-Mini, que a su vez deriva de thinkingmachines/Inkling-2-Mini. Lo publica el usuario datayoda como paquete GGUF específico para hrx-loom 0.3.0 sobre GPUs AMD gfx1151 (RDNA3.5, Strix Halo). No es un modelo nuevo: es una conversión de pesos que preserva la cuantización nativa NVFP4 de los expertos enrutados (capas 0-19) y mantiene las capas 20-23 en Q8_0, junto con el drafter DSpark MTP y el codificador de visión oficiales, sin reentrenar ni alterar.

El modelo base es un MoE de 26.400 millones de parámetros con 24 capas físicas, 48 pasadas lógicas (arquitectura looped), 128 expertos con top-8 y una ventana nativa de 1M de tokens. El fine-tune Swift se centra en eficiencia de razonamiento: según la model card, reduce un 64% los tokens de completion en tareas de código verificables frente al checkpoint oficial, con una mejora de 2,8x en tiempo de pared.

La relevancia de este paquete es de nicho pero clara: permite ejecutar el fine-tune con la cuantización oficial en hardware AMD Strix Halo con memoria unificada de 128 GB, manteniendo el rendimiento de decodificación del checkpoint original (89,9 tok/s en contexto corto) y sirviendo una superficie de chat completa con tool calls, visión y control de esfuerzo de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE looped (24 capas físicas, 48 pasadas lógicas), 128 expertos top-8, con drafter MTP DSpark y codificador de visión |
| Parámetros totales | 26.070.390.272 (26,4B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens nativos; pool KV Loom de 262k tokens en el preset de la card |
| Tipos de cuantización | Expertos NVFP4 nativos (capas 0-19, repack bit-exact), Q8_0 (capas 20-23, atención, embeddings, head), F32 en normas, BF16 en routers; drafter Q8_0 + BF16; visión F16 + F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para hrx-loom 0.3.0 (no cargable por llama.cpp mainline) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con capas recurrentes lógicas: 24 capas físicas que se ejecutan en 48 pasadas, con 128 expertos por capa y enrutamiento top-8. Incorpora un cabezal MTP (multi-token prediction) DSpark que actúa como drafter para decodificación especulativa adaptativa con profundidades d1 a d3, y un codificador de visión para entrada multimodal. La ventana nativa es de 1M de tokens.

Este paquete concreto no entrena nada: convierte el safetensors de Swift-Inkling-2-Mini al formato Loom, verificando que el repack NVFP4 de los expertos es bit-exacto (error máximo de reconstrucción 0.0) y que el layout de tensores coincide tensor a tensor con la card oficial de Loom (734 tensores con nombres, formas, tipos de cuantización, offsets y metadatos idénticos). El drafter MTP y los pesos de visión son byte-idénticos a thinkingmachines/Inkling-2-Mini. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo mediante `reasoning_effort` (desde none hasta max).
- Generación de código y resolución de tareas de programación verificables (caché LRU, parsers, corrección de bugs).
- Razonamiento matemático en modo thinking.
- Entrada de imágenes mediante el codificador de visión incluido.
- Tool calling estilo OpenAI.
- Servidor compatible con la API de OpenAI a través de `loom-serve`.
- Decodificación especulativa adaptativa con el drafter DSpark (aceptación de drafts del 37,6% al 51,8% de los tokens generados).
- Eficiencia de tokens orientada a razonamiento: según la card, reduce un 64% los tokens de completion y un 71% el texto de razonamiento en tres tareas verificables frente al checkpoint oficial.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de código en producción con presupuesto de tokens ajustado: el fine-tune Swift reduce drásticamente los tokens de completion en tareas de programación verificables, lo que abarata y acelera pipelines de generación de código donde el coste por token importa.
- Agentes de programación multi-paso: el soporte de tool calls estilo OpenAI y el modo de razonamiento configurable permiten integrar el modelo en bucles de agente que alternan llamadas a herramientas y razonamiento.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens nativa y el codificador de visión permiten procesar informes extensos con figuras en una sola pasada, con un pool KV de 262k tokens en el preset servido.
- Asistentes de razonamiento con coste controlado: el control de `reasoning_effort` permite degradar a modos sin razonamiento para consultas simples y subir a max solo cuando la tarea lo requiere, reduciendo latencia y consumo.
- Despliegue local en estaciones de trabajo AMD Strix Halo: el paquete está medido y optimizado para gfx1151 con 128 GB de memoria unificada, lo que permite servir un modelo de 26,4B con contexto largo en hardware de escritorio sin GPU discreta.
- Corrección y refactorización de código en CI: las tareas verificables de la card (parser de duraciones, corrección de mediana, caché LRU) demuestran que el modelo completa tareas dentro de un presupuesto de 4096 tokens de salida donde el checkpoint oficial trunca.
- Servicio de chat compatible con OpenAI: al exponer una API compatible, puede sustituir a backends OpenAI en aplicaciones existentes sin cambios de cliente, con tool calls e imágenes incluidas.

## Benchmarks y rendimiento

Rendimiento medido en un Strix Halo de 128 GB (gfx1151), misma caja, mismos prompts y misma versión de Loom, con un solo servidor residente:

| Carga de trabajo | Inkling-2-Mini oficial | Este paquete (Swift) |
|---|---:|---:|
| Decode texto en caliente, 192 tok | 89,3 tok/s | 89,9 tok/s |
| Decode prosa, 256 tok | 54,6 tok/s | 54,7 tok/s |
| Decode código, 320 tok | 58,4 tok/s | 62,9 tok/s |
| Decode matemáticas/thinking, 384 tok | 64,9 tok/s | 60,1 tok/s |
| Decode a contexto 2,9k | 57,3 tok/s | 57,9 tok/s |
| Prefill a 2,9k / 11,5k | 2.140 / 2.173 tok/s | 2.059 / 2.114 tok/s |
| Agregado 4 streams | 107,2 tok/s | 104,9 tok/s |
| Prompt de 127k | 1.439 tok/s prefill, 30,6 tok/s decode | 1.434 tok/s prefill, 31,3 tok/s decode |

Tareas de código verificables con `reasoning_effort: max`, temperatura 0, tests ocultos y `max_tokens` 4096:

| Tarea | Oficial | Swift |
|---|---|---|
| Caché LRU | pasa, 15,55 s, 1.167 tok | pasa, 4,37 s, 331 tok |
| Parser de duraciones | falla, 59,87 s, 4.096 tok, `finish=length` | pasa, 15,34 s, 1.092 tok |
| Corrección de bug de mediana | pasa, 4,33 s, 363 tok | pasa, 9,14 s (dato truncado en la card) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos de texto: 16,41 GiB; drafter DSpark: 0,36 GiB; codificador de visión: 0,61 GiB.
- Pool KV fijo de 262k tokens: 30,89 GiB de almacenamiento comprometido según la card.
- Hardware probado: AMD Strix Halo de 128 GB de memoria unificada, Radeon 8060S (gfx1151, RDNA3.5).
- No cabe en GPUs de consumo convencionales con VRAM discreta de 24 GB o menos una vez sumados pesos y pool KV; el caso objetivo es memoria unificada de 128 GB.
- Runtime obligatorio: hrx-loom 0.3.0 con `loom-serve`; no es cargable por llama.cpp mainline.
- No se dispone de datos de latencia o throughput para otras GPU (A100, H100, RTX 4090); los únicos datos medidos son los de la tabla anterior en gfx1151.
- Throughput medido: 89,9 tok/s en decode corto en caliente, 2.059 tok/s de prefill a 2,9k, 31,3 tok/s de decode a 127k tokens de contexto y 104,9 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Swift — Loom (este) | 26,4B MoE | 1M nativo, 262k en pool Loom | Apache 2.0 | GGUF para hrx-loom en gfx1151 | Fine-tune con eficiencia de tokens; drafter y visión incluidos |
| thinkingmachines/Inkling-2-Mini | 26,4B MoE | 1M nativo | no disponible en la información | Checkpoint oficial en safetensors | Base del fine-tune; mismo rendimiento de decode en la comparativa de la card |
| ukisai/Swift-Inkling-2-Mini | 26,4B MoE | 1M nativo | no disponible en la información | Safetensors | Fine-tune de origen; este paquete es su conversión a Loom |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El paquete solo funciona con hrx-loom 0.3.0 sobre gfx1151 (RDNA3.5); no es cargable por llama.cpp mainline ni por otros runtimes GGUF convencionales.
- Requiere un entorno con memoria unificada amplia: pesos más pool KV de 262k suman más de 47 GiB comprometidos, y la card indica 128 GB de memoria unificada como plataforma probada.
- Los datos de rendimiento provienen de una única máquina y una única versión de runtime; no hay validación independiente.
- El modelo base es un fine-tune de terceros (ukisai) sobre otro modelo de terceros (thinkingmachines); la licencia Apache 2.0 se hereda, pero no se detallan en la información disponible las condiciones de los checkpoints intermedios.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- El resultado de la tarea de corrección de mediana en la comparativa aparece truncado en la card ("9,14" sin unidad), por lo que no se puede citar con precisión.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/datayoda/Inkling-2-Mini-Swift-loom
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime AMD Loom / hrx-loom: https://github.com/ROCm/hrx-system
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
