# nativ-community/Muse-Glimmer-1.5-30B-MXFP4

## Resumen

Muse Glimmer 1.5 30B MXFP4 es una cuantización de 4 bits del checkpoint multimodal Muse Glimmer 1.5 30B de Meta, publicada por la comunidad nativ-community para su ejecución en Apple silicon mediante MLX-VLM. El modelo acepta entradas de texto, imagen y vídeo, y genera texto, lo que lo sitúa en la categoría image-text-to-text y video-text-to-text con soporte para razonamiento configurable (`--reasoning-effort`).

La cuantización MXFP4 reduce el peso total a 18,64 GB repartidos en cuatro shards: las proyecciones del modelo de lenguaje, los embeddings de tokens y la cabeza de salida se almacenan en MXFP4 con grupos de 32, mientras que el codificador visual, el adaptador, la proyección y las normalizaciones permanecen en BF16. El repositorio incluye además la opción de decodificación especulativa con un modelo asistente DFlash-2 en BF16 de 5,54 GB.

Su relevancia práctica radica en que permite ejecutar un modelo multimodal de 30B en equipos Apple con memoria unificada, algo inviable con el checkpoint BF16 original, y con licencia Apache 2.0 más una política de uso específica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con codificador visual y modelo de lenguaje; familia muse_glimmer) |
| Parametros totales | 30B (según el nombre del modelo base; no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (4 bits, grupos de 32) en proyecciones del LM, embeddings y cabeza de salida; BF16 en codificador visual, adaptador, proyección y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (incluye además Muse Glimmer Usage Policy) |
| Formato de pesos | safetensors (MLX), 4 shards, 18,64 GB en total |
| Pipeline | image-text-to-text (también video-text-to-text) |
| Librería | mlx (mlx-vlm >= 0.8.6) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base: no se especifica si el modelo de lenguaje emplea atención completa, atención lineal o una combinación híbrida, ni el número de capas, cabezas o dimensión oculta. Sí se confirma que se trata de un modelo multimodal con un codificador visual separado, un adaptador y una proyección que conectan la representación visual con el modelo de lenguaje; estos componentes se mantienen en BF16 tras la cuantización para preservar la calidad de la parte visual.

Tampoco se publican en esta ficha datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card remite al repositorio original de Meta para los detalles de entrenamiento y evaluación. La innovación técnica destacable de esta publicación es la cuantización MXFP4 con grupos de 32 aplicada con redondeo al más cercano mediante MLX-VLM, junto con el soporte de decodificación especulativa mediante un modelo asistente DFlash-2 en BF16 que propone tokens y deja que el modelo de 30B los verifique.

## Capacidades

- Generación de texto a partir de prompts de texto.
- Comprensión de imágenes: respuesta a preguntas visuales (VQA) y descripción de contenido visual.
- Comprensión de vídeo: el pipeline admite video-text-to-text y la CLI acepta `--video`.
- Razonamiento con esfuerzo configurable mediante el parámetro `--reasoning-effort` (por ejemplo, `low`), lo que sugiere modos de razonamiento extendido.
- Generación de código: el ejemplo oficial de la model card pide una función Python para encontrar el primer duplicado en una lista de enteros.
- Decodificación especulativa opcional con el asistente DFlash-2 BF16 para acelerar la inferencia interactiva.
- Conversacional: etiquetado como `conversational` en los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar funciones y fragmentos de código desde la CLI de MLX-VLM, como el ejemplo oficial de búsqueda del primer duplicado, sin enviar código a servicios externos.
- Análisis de capturas y documentos en flujos de trabajo personales: al aceptar imágenes, puede responder preguntas sobre capturas de pantalla, diagramas o fotos mediante `--image`, útil para extraer información de material visual en un portátil Apple.
- Revisión de clips de vídeo: con `--video` puede describir o responder preguntas sobre el contenido de un vídeo corto, aplicable a la revisión rápida de grabaciones de demo o material de formación.
- Prototipado de asistentes multimodales en investigación: investigadores que necesitan evaluar un modelo de 30B con visión y vídeo en hardware Apple pueden usar esta cuantización MXFP4 sin infraestructura de GPU dedicada.
- Generación aumentada por recuperación con contexto visual: el modelo puede integrarse en pipelines donde se adjuntan imágenes o fotogramas junto con texto recuperado, aunque la longitud de contexto no está documentada y debe validarse en la carga de trabajo real.
- Aceleración de inferencia interactiva con decodificación especulativa: en aplicaciones de un solo usuario donde la latencia importa, el asistente DFlash-2 BF16 (5,54 GB adicionales) propone tokens que el modelo de 30B verifica, con la advertencia del autor de comparar ambos comandos en cargas de lotes grandes o prompts largos.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de MXFP4 frente al checkpoint BF16 original de Meta en tareas de texto e imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso en disco: 18,64 GB en cuatro shards safetensors (formato MLX). La memoria en tiempo de ejecución depende además de la longitud de contexto, el tamaño de lote y las entradas visuales.
- Decodificación especulativa: el asistente DFlash-2 BF16 añade 5,54 GB de pesos si se usa.
- Plataforma: Apple silicon con MLX; requiere `mlx-vlm>=0.8.6`. No se documenta soporte para GPU NVIDIA ni para otros runtimes.
- GPU recomendadas: no disponibles; el autor no publica requisitos mínimos de memoria unificada. Dado el tamaño de pesos, se necesita un Mac con memoria unificada suficiente para 18,64 GB de pesos más el contexto y las entradas visuales.
- Cabe en GPU de consumo: no disponible; el formato MLX está orientado a Apple silicon, no a GPUs de consumo x86.
- Opciones de despliegue: MLX-VLM mediante `python -m mlx_vlm generate`, con soporte opcional de `--draft-model` para decodificación especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda comparar el modelo solo frente al modelo con asistente en cargas de lotes grandes o prompts largos, ya que el modelo objetivo solo puede ser más rápido en esos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B MXFP4 (esta ficha) | 30B (no verificado) | No disponible | Texto, imagen, vídeo | Apache 2.0 + política de uso | safetensors MLX, 18,64 GB |
| Muse Glimmer 1.5 30B BF16 (meta-models) | 30B (no verificado) | No disponible | Texto, imagen, vídeo | No disponible en esta ficha | BF16, checkpoint original |
| Muse Glimmer 1.5 30B assistant BF16 (DFlash-2) | No disponible | No disponible | Asistente de decodificación especulativa | No disponible en esta ficha | BF16, 5,54 GB |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que no es posible comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card remite a la documentación del modelo original de Meta.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo de lenguaje, debe asumirse riesgo y validarse en producción.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en este repositorio.
- Restricciones de licencia: Apache 2.0, pero el repositorio incluye además la Muse Glimmer Usage Policy, que debe revisarse antes de un uso comercial.
- La cuantización MXFP4 introduce pérdida de precisión frente al checkpoint BF16 original; no se publican evaluaciones del impacto de la cuantización.
- El formato MLX limita el despliegue a Apple silicon; no hay pesos GGUF ni safetensors estándar para otros runtimes.
- El recuento de parámetros de 30B procede del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- La decodificación especulativa con el asistente añade 5,54 GB de pesos y puede ser más lenta que el modelo solo en lotes grandes o prompts largos.
- El repositorio tiene muy poca tracción (50 descargas, 0 likes) y fue creado en diciembre de 2026; conviene verificar su mantenimiento antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Modelo asistente DFlash-2 BF16: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/nativ-community/muse-glimmer-15-6b29afffafedf26f492ec2dc
- Sitio del autor: https://runnativ.ai/
