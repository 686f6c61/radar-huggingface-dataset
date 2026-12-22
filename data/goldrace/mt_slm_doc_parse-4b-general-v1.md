# Goldrace/mt_slm_doc_parse-4b-general-v1

## Resumen

`Goldrace/mt_slm_doc_parse-4b-general-v1` es un modelo de vision-lenguaje especializado en el análisis y conversión de documentos a Markdown, desarrollado por el usuario Goldrace como un ajuste fino (fine-tuning) del modelo base `microtensor-archive/mt_slm_doc_parse-4b-general`. Su tarea principal es recibir una imagen de página y producir Markdown estructurado: comentarios de bloque delimitados, tablas HTML, ecuaciones en LaTeX, valores de gráficos convertidos a tablas HTML y encabezados, pies de página y números de página envueltos en comentarios HTML.

El modelo parte de una arquitectura `qwen3_5` con aproximadamente 4.659.865.088 parámetros (unos 4,66 mil millones) y se distribuye en formato bf16 safetensors con un tamaño de repositorio de 18,7 GB. El ajuste se realizó mediante adaptadores LoRA fusionados en los pesos bf16, manteniendo sin cambios la arquitectura, los nombres de tensores y las formas del modelo base. Su relevancia radica en que aborda de forma especializada la digitalización estructurada de documentos complejos (tablas, fórmulas, gráficos), un problema habitual en pipelines de extracción documental donde los modelos generalistas suelen perder estructura o fidelidad.

No obstante, se trata de un modelo con un historial muy limitado en el Hub (0 descargas, 0 likes, creado en diciembre de 2026) y con una licencia personalizada (`microtensor-submission`) cuyos términos no están detallados en la información disponible, lo que exige cautela antes de su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del Hub); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other / microtensor-submission (enlace: https://www.microtensor.cloud/terms) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `qwen3_5` del modelo base `microtensor-archive/mt_slm_doc_parse-4b-general` (revisión `4e73bc94c00a3e783a235b307e83b1b633b6faa6`), con arquitectura, nombres de tensores y formas sin modificar. El método de ajuste consistió en adaptadores LoRA fusionados en los pesos bf16; los detalles del recetario de entrenamiento están referenciados en `training/recipe.json` y las fuentes de datos en `training/data/sources.json`, aunque su contenido no está incluido en la información disponible.

El modelo se invoca con el prompt especialista de la arena `doc_parse-4b-general-v1` y con el modo de razonamiento desactivado ("thinking off", es decir, sin etiquetas think). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Conversión de imágenes de página a Markdown estructurado ("una imagen de página de entrada, Markdown de salida").
- Generación de comentarios de bloque (box comments) antes de cada bloque de contenido.
- Extracción de tablas en formato HTML.
- Reconocimiento y transcripción de ecuaciones en LaTeX.
- Conversión de valores de gráficos en tablas HTML colocadas bajo el título del gráfico.
- Detección y marcado de encabezados, pies de página y números de página mediante comentarios HTML.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Soporte conversacional (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modo de razonamiento está desactivado en el prompt de uso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Digitalización de informes financieros: el modelo convierte páginas con tablas contables en tablas HTML fieles a la estructura original, lo que permite su posterior procesamiento programático sin pérdida de filas ni columnas.
- Extracción de documentación científica: al transcribir ecuaciones a LaTeX y tablas a HTML, resulta adecuado para pipelines que ingestan artículos con fórmulas matemáticas en bases de conocimiento o sistemas de búsqueda.
- Automatización de archivo documental: el marcado de encabezados, pies y números de página en comentarios HTML facilita la segmentación y el etiquetado posterior de documentos escaneados en flujos de gestión documental.
- Reconstrucción de gráficos en texto estructurado: la conversión de valores de gráficos a tablas HTML bajo su título permite alimentar sistemas de análisis que no pueden interpretar imágenes directamente.
- Pipelines de RAG sobre PDFs complejos: la salida Markdown estructurada con bloques delimitados mejora la fragmentación (chunking) semántica antes de indexar documentos en un sistema de recuperación aumentada.
- Procesamiento por lotes de formularios y facturas: el modelo puede aplicarse en un servicio de inferencia multimodal para convertir lotes de páginas escaneadas a Markdown normalizado, siempre que se valide la licencia para uso comercial.
- Integración en editores de documentos: la salida Markdown con tablas HTML y LaTeX puede mostrarse directamente en visores web o editores colaborativos que soporten estos formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~4,66 B parámetros en bf16 (2 bytes por parámetro) se requieren aproximadamente 9,3 GB solo para los pesos; sumando caché KV y overhead de ejecución, se estima un rango orientativo de 11-14 GB en bf16. No hay datos oficiales de consumo.
- GPU recomendadas: no disponible en la documentación; por tamaño, GPUs con 16 GB o más (por ejemplo, RTX 4080/4090, A10, L4) serían el mínimo razonable en bf16.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 16-24 GB en bf16; en cuantizaciones de 8 o 4 bits podría caber en GPUs de 8-12 GB, aunque no se distribuyen pesos cuantizados oficiales.
- Opciones de despliegue: no disponible; al ser un modelo multimodal con safetensors, los servidores habituales (vLLM, TGI) podrían requerir soporte específico para la arquitectura `qwen3_5`, no confirmado en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (análisis de documentos multimodal de ~4-5 B parámetros) incluye alternativas conocidas del ecosistema, pero no hay datos de este modelo que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Goldrace/mt_slm_doc_parse-4b-general-v1 | ~4,66 B | no disponible | microtensor-submission | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia personalizada `microtensor-submission` con términos en https://www.microtensor.cloud/terms: las restricciones para uso comercial no están detalladas en la información disponible y deben revisarse antes de cualquier despliegue.
- Modelo con 0 descargas y 0 likes en el Hub, creado y actualizado el mismo día (22 de diciembre de 2026): no existe evidencia pública de validación por parte de la comunidad.
- No se especifican los idiomas soportados; el rendimiento en documentos en castellano u otros idiomas distintos del inglés no está verificado.
- No se dispone de benchmarks que cuantifiquen la fidelidad de la conversión a Markdown (tablas, LaTeX, gráficos), por lo que el riesgo de errores de transcripción o alucinación en contenido visual no está medido.
- La longitud de contexto no está documentada, lo que impide garantizar el procesamiento de páginas muy densas o de documentos de varias páginas en una sola pasada.
- El modo de razonamiento está desactivado en el prompt recomendado; no hay información sobre el comportamiento con razonamiento activado.
- Al ser un fine-tuning LoRA fusionado sobre un modelo base de archivo (`microtensor-archive`), la trazabilidad de los datos de entrenamiento depende de `training/data/sources.json`, cuyo contenido no está disponible.
- No se distribuyen versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goldrace/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/microtensor-archive/mt_slm_doc_parse-4b-general
- Términos de licencia: https://www.microtensor.cloud/terms
