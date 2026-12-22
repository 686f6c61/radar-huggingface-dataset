# nativ-community/Muse-Glimmer-1.5-30B-MXFP8

## Resumen

Muse Glimmer 1.5 30B MXFP8 es una cuantización en formato MXFP8 del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por la comunidad nativ-community para su ejecución en Apple silicon mediante MLX-VLM. El modelo acepta texto, imágenes y vídeo como entrada y genera texto, lo que lo sitúa en la categoría image-text-to-text y video-text-to-text.

La versión MXFP8 reduce el peso de los 7 shards a 32,57 GB, manteniendo el codificador de visión, el adaptador, la proyección y las normalizaciones en BF16, mientras que las proyecciones del modelo de lenguaje, los embeddings de tokens y la cabeza de salida se cuantizan a MXFP8 en grupos de 32. Incluye soporte opcional de decodificación especulativa mediante un modelo asistente BF16 (DFlash-2) de 5,54 GB adicionales.

Es relevante porque permite ejecutar un modelo multimodal de 30B en hardware Apple con memoria unificada, con licencia Apache 2.0 y una política de uso específica, facilitando el despliegue local de tareas de visión-lenguaje sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con codificador de visión y modelo de lenguaje; detalles en la model card original) |
| Parametros totales | 30B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP8 (grupos de 32) para proyecciones del LM, embeddings y cabeza de salida; BF16 para codificador de visión, adaptador, proyección y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | safetensors (7 shards, 32,57 GB), librería mlx |

## Arquitectura y entrenamiento

La información disponible corresponde a la cuantización, no al entrenamiento del modelo base. El modelo original es Muse Glimmer 1.5 30B de Meta, un modelo multimodal que procesa texto, imágenes y vídeo y genera texto. La conversión a MXFP8 se realizó con MLX-VLM usando cuantización round-to-nearest, aplicada a las proyecciones del modelo de lenguaje, los embeddings de tokens y la cabeza de salida en grupos de 32, mientras que el codificador de visión, el adaptador, la proyección y las normalizaciones permanecen en BF16.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO; esos detalles deben consultarse en la model card original de Meta. La innovación destacable de esta versión es el soporte de decodificación especulativa mediante un modelo asistente BF16 (DFlash-2) que propone tokens y el modelo de 30B los verifica.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen y vídeo (image-text-to-text y video-text-to-text).
- Razonamiento con control de esfuerzo mediante el parámetro `--reasoning-effort` (por ejemplo, `low`).
- Generación de código, como se muestra en el ejemplo de la model card con una función Python.
- Decodificación especulativa opcional con el modelo asistente DFlash-2 BF16.
- Ejecución local en Apple silicon mediante MLX-VLM.
- Capacidades multilingües: no disponible.
- Tool calling y soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Preguntas visuales sobre imágenes: el modelo puede recibir una imagen con `--image` y responder preguntas descriptivas, adecuado para análisis de fotografías en local sin enviar datos a la nube.
- Análisis de vídeo: con `--video` puede procesar clips y responder preguntas sobre su contenido, útil para revisión de material audiovisual en entornos con requisitos de privacidad.
- Generación de código asistida: el ejemplo de la model card muestra la generación de una función Python para encontrar el primer duplicado en una lista, integrable en flujos de desarrollo local.
- Asistencia multimodal en escritorio: al ejecutarse en Apple silicon con MLX-VLM, permite construir asistentes locales que combinan texto e imagen.
- Prototipado de pipelines visión-lenguaje: la versión cuantizada MXFP8 facilita pruebas de concepto en equipos con memoria unificada limitada.
- Evaluación de decodificación especulativa: el modelo asistente permite comparar latencias y throughput frente a la ejecución del modelo objetivo solo, útil para optimizar despliegues interactivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Los 7 shards de pesos ocupan 32,57 GB; la memoria en tiempo de ejecución depende además de la longitud de contexto, el tamaño de lote y las entradas visuales.
- El modelo asistente opcional DFlash-2 BF16 añade 5,54 GB de pesos.
- Diseñado para Apple silicon con MLX-VLM (memoria unificada); no se especifican GPU concretas en la información disponible.
- Despliegue mediante MLX-VLM (versión >= 0.8.6) con `python -m mlx_vlm generate`.
- Latencia y throughput: no disponibles; la model card recomienda comparar el modelo objetivo solo frente a la ejecución con asistente para lotes grandes o prompts largos, ya que el objetivo solo puede ser más rápido.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card original de Meta.
- Riesgo de alucinación: no se documenta en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- La cuantización MXFP8 puede introducir degradación de precisión respecto al checkpoint BF16 original; la model card indica que la conversión se hizo con round-to-nearest.
- Restricciones de licencia: Apache 2.0, pero el repositorio incluye además la Muse Glimmer Usage Policy, que debe revisarse antes de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El soporte de decodificación especulativa no siempre mejora el rendimiento; en lotes grandes o prompts largos el modelo objetivo solo puede ser más rápido.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-MXFP8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/nativ-community/muse-glimmer-15-6b29afffafedf26f492ec2dc
- Sitio de Nativ: https://runnativ.ai/
