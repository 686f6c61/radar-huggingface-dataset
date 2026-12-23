# arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-Blackwell-Rubin

## Resumen

`arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-Blackwell-Rubin` es una cuantización de 4 bits en formato NVFP4 del modelo `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, publicada por el usuario `arvedo`. El modelo base es un modelo multimodal (visión y audio, pipeline `image-text-to-text`) post-entrenado a partir de `google/gemma-4-E4B-it`, con una ventana de contexto de 128 000 tokens y soporte para seis idiomas (inglés, alemán, francés, español, italiano y japonés).

La ficha se centra en la versión cuantizada para GPUs NVIDIA Blackwell y Rubin, que reduce el peso del modelo desde 14,89 GiB (BF16) hasta 5,92 GiB (6,35 GB) según la model card, manteniendo según el autor el 99,01 % del rendimiento del modelo BF16 original en 16 suites compartidas. Se distribuye en formato safetensors para su uso con vLLM, con variantes adicionales (low-memory y GGUF) en ramas y repositorios hermanos.

Es relevante ahora porque permite desplegar un modelo multimodal de 128k de contexto en GPUs de consumo o de gama de servidor con requisitos de VRAM muy reducidos, siempre que se disponga de hardware Blackwell o Rubin para aprovechar los kernels NVFP4/MXFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión y audio) derivado de `google/gemma-4-E4B-it`; cuantización NVFP4 (W4A4) en capas transformer y MXFP8 en codificadores de visión y audio |
| Parametros totales | No disponible (la model card menciona tablas de embedding Token & PLE de 3,49B parámetros; el tamaño total del modelo no se indica de forma explícita) |
| Parametros activos | No disponible |
| Longitud de contexto | 128 000 tokens (128k) |
| Tipos de cuantizacion | NVFP4 (W4A4) en capas transformer, MXFP8 (E4M3 con escalas de bloque E8M0 de 32) en codificadores de visión y audio, FP8 en embeddings de token y PLE (edición estándar), NVFP4 en PLE (edición low-memory), GGUF Q8_0/IQ4_NL en el repositorio hermano |
| Idiomas soportados | Inglés (en), alemán (de), francés (fr), español (es), italiano (it), japonés (ja) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (librería vLLM); GGUF disponible en repositorio hermano |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, que a su vez es un post-entrenamiento de `google/gemma-4-E4B-it`. La arquitectura subyacente es un transformer multimodal con capacidad de procesamiento de imagen y audio, con una ventana de contexto de 128 000 tokens. La cuantización emplea NVFP4 (W4A4) calibrada para contexto de 128k en las capas transformer y MXFP8 (E4M3 con escalas de bloque E8M0 de 32) en los codificadores de visión y audio, además de un `lm_head` en `B12xBlockscaledLinear` de 4 bits.

La model card indica que el proceso de cuantización utiliza ModelOpt y kernels específicos para Blackwell y Rubin (`_nemo_fp8_embed_kernel`, `B12xBlockscaledLinear`). No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card menciona una mejora de +1,15 pp sobre la versión v1 en 18 suites compartidas, con incrementos de +5,90 pp en seguimiento de instrucciones en alemán, +5,62 pp en MathArena y +3,50 pp en contexto largo de 128k, y una generación 2x más rápida en contexto largo con vLLM.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Comprensión de visión (imágenes) y audio, según los tags y la model card.
- Conversación multi-turno con ventana de contexto de 128 000 tokens.
- Soporte multilingüe en inglés, alemán, francés, español, italiano y japonés.
- Capacidades de código y matemáticas (la model card cita MathArena y suites de coding).
- Seguimiento de instrucciones en contexto largo (128k).
- No se menciona explícitamente soporte de tool calling, function calling ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes o audio adjuntos gracias a su pipeline image-text-to-text y a la ventana de 128k tokens, lo que permite mantener historiales largos de conversación sin truncar.
- Análisis de documentos largos con imágenes: con 128k de contexto, se pueden procesar informes extensos acompañados de figuras o capturas, extrayendo resúmenes y respuestas sobre el contenido visual y textual.
- Transcripción y comprensión de audio: la capacidad de audio permite integrar el modelo en flujos de análisis de reuniones o grabaciones, generando resúmenes y respuestas sobre el contenido hablado.
- Generación y revisión de código en contextos multilingües: el modelo soporta seis idiomas y tareas de código, adecuado para asistentes de programación en equipos con documentación en alemán, francés, español o italiano.
- Despliegue en GPUs de consumo con vLLM: la cuantización NVFP4 reduce el peso a 5,92 GiB, lo que permite servir el modelo en GPUs Blackwell de gama consumer con VRAM limitada.
- Investigación en cuantización y evaluación de modelos multimodales: el repositorio incluye variantes (estándar, low-memory, GGUF) y datos de paridad frente a BF16, útil para estudiar el impacto de la cuantización en tareas multimodales y de contexto largo.
- Procesamiento de contexto largo en producción: la mejora de +3,50 pp en 128k y la generación 2x más rápida en contexto largo lo hacen adecuado para tareas de resumen de documentos extensos o análisis de logs con vLLM.

## Benchmarks y rendimiento

La model card proporciona datos agregados de paridad frente al modelo BF16 y frente a la versión v1, pero no una tabla completa de benchmarks individuales en la información disponible.

| Metrica | Resultado |
|---|---|
| Retención frente a BF16 original (16 suites compartidas) | 99,01 % |
| Mejora frente a v1 (18 suites compartidas) | +1,15 pp |
| Mejora en seguimiento de instrucciones en alemán (vs. v1) | +5,90 pp |
| Mejora en MathArena (vs. v1) | +5,62 pp |
| Mejora en contexto largo 128k (vs. v1) | +3,50 pp |
| Suite de texto (20 565 preguntas), edición estándar vs. low-memory | 79,09 % vs. 78,74 % |
| Suite de visión y audio (2 203 preguntas), edición estándar vs. low-memory | 73,81 % vs. 73,72 % (99,9 % de paridad) |
| Velocidad de generación en contexto largo (vLLM) | 2x más rápida que v1 |

No se han publicado resultados individuales de benchmarks como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,92 GiB (6,35 GB) de pesos en la edición estándar; 4,73 GiB (5,08 GB) en la edición low-memory; 6,06 GB (escritorio) o 4,65 GB (móvil) en la edición GGUF. La model card indica 7,12 GiB con DFlash n=7 en la edición estándar y 5,93 GiB en la low-memory.
- GPU recomendadas: NVIDIA Blackwell y Rubin, necesarias para aprovechar los kernels NVFP4 y MXFP8.
- Compatibilidad con GPU de consumo: sí, siempre que sean Blackwell; la reducción a 5,92 GiB permite su uso en GPUs consumer con VRAM suficiente, aunque no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: vLLM (librería principal, con flag `--revision low-memory` para la variante de bajo consumo); llama.cpp para la edición GGUF; no se mencionan Ollama ni TGI.
- Latencia y throughput: la model card indica generación 2x más rápida en contexto largo con vLLM frente a v1; no se proporcionan cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-Blackwell-Rubin` (este modelo) | No disponible (tablas PLE de 3,49B) | 128k | 99,01 % de paridad con BF16 en 16 suites | openmdw-1.1 | Hugging Face, vLLM |
| `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (modelo base) | No disponible | 128k | Referencia BF16 | No disponible en la información | Hugging Face |
| `google/gemma-4-E4B-it` (origen del post-entrenamiento) | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face |
| Edición low-memory del mismo modelo | No disponible | 128k | 78,74 % en suite de texto; 73,72 % en visión y audio | openmdw-1.1 | Rama `low-memory` en Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- La cuantización NVFP4 y MXFP8 requiere GPUs NVIDIA Blackwell o Rubin; en hardware anterior el modelo no es utilizable con estos kernels.
- La model card no detalla sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no se proporcionan datos específicos; al ser un modelo derivado de Gemma 4, se aplican las limitaciones habituales de los modelos de lenguaje, no documentadas aquí.
- Limitaciones de idioma: solo se declaran seis idiomas (en, de, fr, es, it, ja); no hay información sobre el rendimiento en otros idiomas.
- Restricciones de licencia: la licencia es openmdw-1.1; deben revisarse los términos en el enlace oficial antes de uso comercial.
- La model card advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo está etiquetado como cuantizado y su rendimiento puede degradarse en tareas no cubiertas por las suites de evaluación publicadas.
- La edición estándar y la low-memory difieren en el almacenamiento de las tablas PLE (FP8 vs. NVFP4); la low-memory ahorra 1,19 GiB de VRAM a costa de una ligera pérdida de precisión (79,09 % vs. 78,74 % en texto).

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/arvedo/NVIDIA-Nemotron-3.5-Bolt-E4B-NVFP4-Blackwell-Rubin
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo de origen del post-entrenamiento: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GGUF hermano: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio-GGUF
- Rama low-memory: https://huggingface.co/arvedo/Nemotron-3.5-Bolt-E4B-NVFP4-VisionAudio/tree/low-memory
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Patrocinador cDemy: https://cdemy.de/
