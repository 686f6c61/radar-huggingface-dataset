# empiriolabsai/Qwen3.8-27B-NVFP4

## Resumen

Qwen3.8-27B-NVFP4 es una versión cuantizada en FP4 (formato NVFP4 de NVIDIA, empaquetado de 4 bits con escalas por bloque) del modelo multimodal Qwen3.8-27B, publicado originalmente por Inferact y replicado sin modificaciones en el repositorio de empiriolabsai que analizamos aquí. El repositorio es un espejo exacto (mismos nombres, tamaños y SHA-256) del artefacto de Inferact, por lo que todo el mérito del modelo corresponde a su creador original; el modelo base declarado es Qwen/Qwen3.8-27B.

El pipeline declarado es image-text-to-text, lo que indica que se trata de un modelo multimodal capaz de procesar imágenes y texto de entrada y generar texto. La cuantización NVFP4 reduce el peso en disco y la huella de memoria frente a los pesos originales en BF16, lo que facilita el despliegue en GPUs con soporte de FP4 nativo (arquitecturas Blackwell de NVIDIA) o mediante kernels compatibles.

El modelo resulta relevante para quienes necesitan ejecutar un modelo multimodal de gran tamaño con requisitos de VRAM reducidos, manteniendo la licencia Apache 2.0 del original. No obstante, la información pública disponible es muy escasa: no se detallan idiomas, composición del dataset de entrenamiento ni resultados de benchmarks, y el recuento de parámetros del nombre (27B) no está verificado en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de librería `qwen3_5`; transformer multimodal presumiblemente, sin confirmar) |
| Parámetros totales | no disponible (el nombre sugiere 27B, recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (FP4 con escalas, formato `modelopt`); tag `8-bit` en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. La etiqueta de librería `qwen3_5` y el pipeline `image-text-to-text` apuntan a un transformer multimodal de la familia Qwen 3.5, pero no se confirma el tipo exacto de atención, la presencia de mezcla de expertos ni la longitud de contexto.

El proceso de entrenamiento del modelo original tampoco está documentado en la información disponible: se desconoce el número de tokens, la composición del dataset, si hubo RLHF o DPO, y cualquier innovación técnica específica. Lo único verificable es el proceso de cuantización: el modelo se ha convertido a NVFP4 mediante la herramienta `modelopt`, un formato de 4 bits con escalas por bloque pensado para inferencia de baja precisión en hardware NVIDIA compatible.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline `image-text-to-text`.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Análisis de documentos escaneados: el modelo puede recibir una imagen de un documento y generar una descripción o extracción de texto, aprovechando su pipeline image-text-to-text.
- Descripción automática de imágenes en catálogos: integración en pipelines de generación de metadatos para inventarios visuales, con la ventaja de la cuantización NVFP4 para reducir coste de VRAM.
- Asistentes conversacionales con entrada visual: chat multi-turno donde el usuario adjunta capturas o fotos y el modelo responde en texto.
- Moderación de contenido visual asistida: clasificación y descripción de imágenes en flujos de revisión, siempre con supervisión humana dada la falta de benchmarks publicados.
- Prototipado rápido en GPUs Blackwell: despliegue de un modelo multimodal de ~27B en hardware con soporte FP4 nativo, reduciendo la huella de memoria frente a BF16.
- Investigación en cuantización: comparación del comportamiento de NVFP4 frente a los pesos originales en tareas de visión-lenguaje, usando el espejo como referencia reproducible (SHA-256 idénticos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el tamaño del repositorio es de 26,4 GB, lo que da una cota inferior aproximada para cargar los pesos, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: hardware NVIDIA con soporte de FP4 nativo (arquitecturas Blackwell) para aprovechar el formato NVFP4; en otras GPU se requerirían kernels de descuantización compatibles.
- ¿Cabe en GPU de consumo? No disponible; depende de la VRAM real necesaria, que no se puede determinar con los datos proporcionados.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones verificadas de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La cuantización NVFP4 puede introducir degradación de calidad frente a los pesos originales en BF16; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- No hay información sobre sesgos conocidos del modelo original ni del proceso de cuantización.
- Riesgo de alucinación inherente a los modelos generativos; sin benchmarks publicados no es posible acotarlo.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia y condiciones del modelo original de Inferact y del modelo base Qwen.
- Este repositorio es un espejo no modificado; cualquier actualización o soporte proviene del repositorio original de Inferact.
- El tag `8-bit` del repositorio entra en conflicto aparente con la denominación NVFP4 (4 bits); conviene verificar la configuración real de cuantización antes de desplegar en producción.

## Enlaces

- Repositorio espejo: https://huggingface.co/empiriolabsai/Qwen3.8-27B-NVFP4
- Repositorio original: https://huggingface.co/Inferact/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
