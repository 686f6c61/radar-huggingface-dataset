# Eureka-COM/MistralMosaic-24B-v3

## Resumen

MistralMosaic-24B-v3 es un modelo de investigación publicado por Eureka-COM que añade a un transformer de 24B (MistralMosaic-24B-v2, pesos congelados) un mecanismo de memoria persistente entre conversaciones inspirado en el estilo de MemT. El modelo es capaz de leer un texto una sola vez, comprimirlo en un estado de tamaño fijo (aproximadamente 5 MiB) y responder posteriormente sobre ese contenido sin que el texto original esté presente en el prompt. El estado puede guardarse en disco y cargarse en otro proceso distinto.

El repositorio de v3 contiene únicamente los bloques de memoria (346M parámetros en float32, 1,4 GB) y el código necesario; los pesos de 24B se descargan automáticamente desde MistralMosaic-24B-v2 mediante `from_pretrained`. La arquitectura base es un transformer Mistral de 24B con diez bloques de memoria insertados en las entradas de las capas 3, 7, …, 39, cada uno con 8 cabezas y un estado de 128 × 128. La escritura sigue el mecanismo Gated DeltaNet-2.

Es relevante porque propone una alternativa a la ventana de contexto larga: en lugar de escalar el contexto, externaliza la información a un estado recurrente de tamaño fijo que persiste entre sesiones. No está instruction-tuned: es una base de investigación para estudiar memorización y recuperación de hechos fuera del prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mistral de 24B con diez bloques de memoria (Gated DeltaNet-2) insertados en las capas 3, 7, …, 39 |
| Parámetros totales | 24B (base) + 346M (bloques de memoria) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, 8-bit (bitsandbytes), 4-bit (bitsandbytes), GGUF (Q4_K_M en el repo v2-GGUF) |
| Idiomas soportados | inglés, japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bloques de memoria en float32); GGUF disponible en el repo v2-GGUF |

## Arquitectura y entrenamiento

El modelo parte de MistralMosaic-24B-v2, un transformer Mistral de 24B con pesos congelados. Sobre él se añaden diez bloques de memoria en las entradas de las capas 3, 7, …, 39. Cada bloque tiene 8 cabezas con un estado de 128 × 128. La escritura sigue Gated DeltaNet-2: por cada token, puertas separadas deciden qué borrar, qué escribir y con qué velocidad olvidar. La lectura añade una readout con puerta y normalizada a la entrada de la capa. Las proyecciones de salida se inicializan a cero, de modo que antes del entrenamiento el modelo es idéntico al base.

El entrenamiento se realizó con el modelo de 24B congelado y solo los bloques de memoria entrenables, en una única RTX PRO 6000 (96 GB), durante aproximadamente 2,6 horas (2.500 pasos). Los datos combinan hechos sintéticos (nombres, números e identificadores, en inglés y japonés) mezclados en documentos ordinarios como "conversación anterior", junto con una conversación posterior que pregunta sobre ellos. Los bloques se implementaron a partir de las descripciones del informe MemT-1.0 (arXiv 2610.26825) y Gated DeltaNet-2 (arXiv 2605.22791), sin usar código de MemTensor. La escritura usa `chunk_gdn2` de flash-linear-attention (MIT) en CUDA cuando está instalado; en caso contrario, un bucle PyTorch convencional.

## Capacidades

- Generación de texto autoregresiva sobre una base Mistral de 24B.
- Memorización de textos en un estado de tamaño fijo (aproximadamente 5 MiB) mediante `memorize(ids, append=True/False)`.
- Recuperación de hechos memorizados sin que el texto esté en el prompt: el modelo responde preguntas sobre contenido escrito previamente en la memoria.
- Persistencia del estado: `save_memory` y `load_memory` permiten guardar la memoria en un fichero safetensors y cargarla en otro proceso.
- Control granular de la memoria: `reset_memory()` vacía el estado; `set_memory_read(False)` desactiva la lectura sin perder el estado.
- Con memoria vacía, el modelo se comporta exactamente como MistralMosaic-24B-v2.
- Capacidades multilingües limitadas a inglés y japonés.
- No dispone de tool calling, function calling ni modo de razonamiento multi-paso documentados.
- No es un modelo instruction-tuned: no está optimizado para seguir instrucciones.

## Casos de uso

- Asistentes con memoria entre sesiones: el modelo puede leer una conversación previa, comprimirla en 5 MiB y responder consultas posteriores en otro proceso sin arrastrar el historial completo en el prompt. Adecuado para agentes que necesitan recordar datos de usuario entre sesiones.
- Sistemas de atención al cliente con contexto persistente: memorizar el historial de un cliente (identificadores, incidencias, preferencias) y recuperarlo en interacciones futuras sin coste de contexto creciente.
- Investigación en memorización externa: base para experimentos sobre estados recurrentes de tamaño fijo frente a ventanas de contexto largas, con API explícita de escritura y lectura.
- Recuperación de hechos en documentos largos: leer un documento una vez con `memorize` y responder preguntas puntuales sobre él sin incluirlo en el prompt, útil en pipelines de extracción de datos.
- Evaluación de cuantización sobre memoria: comparar recall en bf16, 8-bit y 4-bit con el mismo estado de memoria float32, ya que los bloques de memoria se mantienen en float32 independientemente de la cuantización del base.
- Prototipos de agentes con estado serializable: guardar el estado en disco y reutilizarlo entre instancias o réplicas, lo que facilita el despliegue de agentes con memoria sin almacenar conversaciones completas.
- Estudio de olvido y actualización de memoria: las puertas de borrado y escritura de Gated DeltaNet-2 permiten investigar cómo el modelo decide qué recordar y qué descartar a lo largo del tiempo.

## Benchmarks y rendimiento

Resultados publicados por el autor en una RTX PRO 6000. Recall: conversación previa de 1.000 tokens con cuatro hechos escrita en la memoria; se pregunta por un hecho en contexto vacío tras dos ejemplos de pregunta-respuesta (200 ítems; acierto si la respuesta contiene el valor). Ratio de perplejidad: texto no relacionado en la memoria frente a sin memoria, sobre 32 documentos por idioma (1,0 = sin cambio). Save/load: guardar, borrar y cargar el estado, y la respuesta debe coincidir (10/10). Generación: tokens/s tras un prompt de 512 tokens con la memoria activa.

| Versión | VRAM tras carga | Pico | Recall (inglés / japonés) | Ratio de perplejidad (inglés / japonés) | Save/load | Generación (tokens/s) |
|---|---|---|---|---|---|---|
| v3 (bf16) | 59,9 GB | 61,1 GB | 0,545 (0,53 / 0,56) | 0,9916 / 0,9937 | 10/10 | 14,5 |
| v3-8bit | 32,2 GB | 34,4 GB | 0,550 (0,54 / 0,56) | 0,9919 / 0,9942 | 10/10 | 7,2 |
| v3-4bit | 18,7 GB | 20,2 GB | 0,550 (0,55 / 0,55) | 0,9935 / 0,9958 | 10/10 | 17,7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: 59,9 GB tras carga, 61,1 GB de pico (base de 24B + 1,4 GB de bloques de memoria en float32).
- VRAM en 8-bit: 32,2 GB tras carga, 34,4 GB de pico.
- VRAM en 4-bit: 18,7 GB tras carga, 20,2 GB de pico.
- GPU recomendadas: RTX PRO 6000 (96 GB) para bf16 y para el entrenamiento de los bloques; A100 80 GB y H100 para bf16; para 8-bit cabe en GPUs de 40 GB o más; para 4-bit cabe en GPUs de 24 GB (RTX 4090, RTX 3090).
- Cabe en GPU de consumo en 4-bit (RTX 4090 de 24 GB) y en 8-bit en GPUs profesionales de 40 GB o más.
- Despliegue: transformers con `trust_remote_code=True`; requiere `bitsandbytes` y GPU CUDA para las variantes cuantizadas. Existe versión GGUF (Q4_K_M, fichero de aproximadamente 19 GB) para llama.cpp en Windows y Linux, GPU o CPU.
- Para la escritura rápida de memoria se recomienda instalar flash-linear-attention (`pip install flash-linear-attention`); sin él, la escritura usa un bucle PyTorch lento en textos largos.
- Throughput medido: 14,5 tokens/s en bf16, 7,2 tokens/s en 8-bit y 17,7 tokens/s en 4-bit, tras un prompt de 512 tokens con memoria activa en una RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MistralMosaic-24B-v3 | 24B + 346M (memoria) | no disponible | Sí, estado de ~5 MiB guardable en disco | Apache 2.0 | Hugging Face |
| MistralMosaic-24B-v2 | 24B | no disponible | No | Apache 2.0 | Hugging Face (bf16, 8-bit, 4-bit, GGUF) |
| MistralMosaic-24B (original) | 24B | no disponible | No | Apache 2.0 | Hugging Face (mismos pesos que v2) |

No se dispone de datos de benchmarks estándar para comparar el rendimiento con otros modelos de la misma categoría. La comparación con alternativas externas a la familia MistralMosaic no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo instruction-tuned: no está diseñado para seguir instrucciones ni para uso conversacional directo.
- El recall medido es moderado (aproximadamente 0,55 en la evaluación del autor), lo que implica que falla en casi la mitad de los ítems de recuperación de hechos.
- Idiomas limitados a inglés y japonés; no hay soporte documentado de castellano.
- La memoria tiene capacidad fija (aproximadamente 5 MiB); textos muy largos o muchos hechos pueden saturar el estado y provocar pérdida de información.
- La escritura de memoria sin flash-linear-attention es lenta en textos largos (bucle PyTorch).
- Las versiones cuantizadas requieren `bitsandbytes` y GPU CUDA; los bloques de memoria permanecen en float32 (1,4 GB adicionales).
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una base de investigación sin garantías de robustez en producción.
- Riesgo de alucinación inherente a un modelo base no alineado; no se han publicado evaluaciones de sesgos.
- El estado de memoria guardado puede contener información sensible del texto memorizado; debe tratarse como dato confidencial.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v3
- Modelo base v2: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2
- Versión v2 8-bit: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-8bit
- Versión v2 4-bit: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-4bit
- Versión v2 GGUF: https://huggingface.co/Eureka-COM/MistralMosaic-24B-v2-GGUF
- Modelo original: https://huggingface.co/Eureka-COM/MistralMosaic-24B
- Colección MistralMosaic-24B: https://huggingface.co/collections/Eureka-COM/mistralmosaic-24b
- README en japonés: README_ja.md (en el repositorio)
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Informe MemT-1.0: arXiv 2610.26825
- Gated DeltaNet-2: arXiv 2605.22791
