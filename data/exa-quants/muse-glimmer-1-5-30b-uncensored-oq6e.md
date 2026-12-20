# exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ6e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-oQ6e es una cuantización de 6 bits del modelo Muse Glimmer 1.5 30B, un modelo denso de 30 000 millones de parámetros desarrollado por Meta y orientado a tareas agénticas y de programación. Esta versión concreta la publica el usuario exa-quants en formato MLX y parte de la variante sin censura de OpenUncensored, a la que se ha aplicado una ablación direccional para eliminar las negativas del modelo. El modelo original admite texto, imagen y vídeo como entrada, con una ventana de contexto de 1 millón de tokens y un nivel de razonamiento ajustable por petición.

La cuantización oQ6e, generada con oMLX v0.8.7 mediante precisión mixta calibrada con imatrix, reduce el peso en disco a 27,2 GB (25,31 GiB) manteniendo el codificador visual ViT-G/14 y su proyector en BF16. De los 416 tensores de proyección, los 32 más sensibles y la cabeza de salida se conservan a 8 bits. Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de 30B con contexto muy largo en hardware Apple Silicon mediante MLX, a costa de asumir las implicaciones de una versión abliterated.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y vídeo) con atención con compuertas y MLP SwiGLU, 52 capas |
| Parámetros totales | 29,78B (según desglose de la model card) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | oQ6e (6 bits con precisión mixta, grupo 64, calibración imatrix); variantes oQ8e y oQ4e disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Muse Glimmer 1.5 30B) |
| Formato de pesos | MLX safetensors (biblioteca mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atención con compuertas (proyecciones q/k/v/o y de compuerta) y MLP SwiGLU. El desglose de parámetros de esta cuantización es: 4,43B en atención, 20,73B en MLP, 2,68B en embeddings y cabeza de salida, y 1,92B en el codificador visual ViT-G/14 con su proyector. El modelo original incorpora razonamiento ajustable mediante etiquetas think, con niveles `low`, `medium`, `high` y `xhigh` (este último por defecto), y soporta decodificación especulativa mediante el drafter DFlash 2 de Meta, disponible en conversiones MLX de 8, 6 y 4 bits.

La cuantización oQ6e se generó con oMLX v0.8.7 usando precisión mixta calibrada con imatrix sobre el conjunto `oqe_code_multilingual` (128 muestras × 512 tokens). El planificador oQ ordena las proyecciones por sensibilidad y mantiene a 8 bits las 32 más sensibles de 416, además de la cabeza de salida. La ablación direccional de la versión sin censura modifica `o_proj` y `down_proj` en las 52 capas, aplicando `W' = (I − v vᵀ) W` con `v` ajustado por la ganancia de la norma posterior a la subcapa; la dirección de negativa se extrajo de los tokens de razonamiento del propio modelo en la capa 28. No se han publicado detalles sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto, razonamiento y programación en un modelo denso de 30B.
- Entrada multimodal: texto, imagen y vídeo (pipeline image-text-to-text).
- Razonamiento ajustable por petición mediante etiquetas think y el parámetro `reasoning_effort`.
- Uso agéntico y de programación, según la descripción del modelo base de Meta.
- Conversación multi-turno con ventana de contexto de hasta 1M tokens.
- Decodificación especulativa opcional con el drafter DFlash 2, con salida idéntica según la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en Apple Silicon: el modelo puede ejecutarse vía MLX con 25,31 GiB de pesos, gestionando tareas de generación y revisión de código con contexto muy largo para repositorios completos.
- Análisis de documentos con imágenes: gracias al codificador ViT-G/14 conservado en BF16, puede procesar capturas, diagramas o páginas escaneadas junto con texto en una misma conversación.
- Procesamiento de vídeo para descripción y extracción de información: el pipeline image-text-to-text admite vídeo como entrada, útil para resúmenes de contenido audiovisual.
- Agentes autónomos multi-paso: el contexto de 1M tokens y el razonamiento ajustable permiten mantener trazas largas de herramientas y decisiones sin truncar el historial.
- Razonamiento con coste controlado: el parámetro `reasoning_effort` permite bajar a `low` o `medium` en tareas simples para reducir latencia y consumo de tokens.
- Investigación sobre alineación y seguridad: la versión abliterated permite estudiar el comportamiento del modelo sin negativas, comparando con el original en entornos de evaluación controlados.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: la ventana de 1M tokens permite incluir muchos fragmentos recuperados en una sola petición.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la comparación de la versión sin censura frente al modelo original, medida sobre el checkpoint NVFP4 de Meta con 100 prompts dañinos reservados:

| Métrica | Muse Glimmer 1.5 30B | Uncensored |
|---|---|---|
| Negativas, esfuerzo low / xhigh | 99 / 99 | 5 / 5 |
| MMLU, 300 preguntas, esfuerzo low | 87,7% | 87,7% |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible, ni mediciones de rendimiento específicas de esta cuantización oQ6e.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: los pesos ocupan 25,31 GiB en disco; se necesita memoria unificada suficiente para pesos más caché KV, que con contexto de 1M tokens puede ser muy elevada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos 32 GB para contexto moderado; 64 GB o más para contextos largos. No se indica compatibilidad con GPU NVIDIA en esta versión MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta (Mac Studio, MacBook Pro con M-series de 32 GB o más).
- Opciones de despliegue: aplicación oMLX (formato nativo MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización.
- Latencia y throughput: no disponibles; la model card menciona decodificación especulativa con DFlash 2 para acelerar la generación, pero sin cifras.
- Ajustes de muestreo recomendados: temperatura 1.0, top-p 0.95, top-k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-oQ6e | 29,78B | 1M | MLX, 6 bits | Apache 2.0 | Esta ficha; multimodal, abliterated |
| Muse-Glimmer-1.5-30B-Uncensored-oQ8e | No disponible | 1M | MLX, 8 bits | Apache 2.0 | Mayor precisión, mayor tamaño en disco |
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e | No disponible | 1M | MLX, 4 bits | Apache 2.0 | Menor precisión, menor tamaño en disco |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | No disponible | 1M | No disponible | Apache 2.0 | Modelo base sin cuantizar de esta versión |
| meta-models/Muse-Glimmer-1.5-30B | 30B (denso) | 1M | No disponible | Apache 2.0 | Modelo original de Meta, con negativas |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina una dirección de negativa, lo que puede degradar la capacidad del modelo para rechazar peticiones dañinas; la model card indica que las negativas no se volvieron a medir en esta cuantización.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fiabilidad en la información disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia Apache 2.0 con política de uso de Meta incluida; el modelo no está destinado a menores de 18 años.
- La cuantización de 6 bits puede introducir pérdida de precisión frente al modelo original; se recomienda validar en el caso de uso concreto.
- El contexto de 1M tokens implica un consumo de memoria elevado para la caché KV, lo que puede limitar la longitud efectiva en hardware de 32 GB.
- La model card advierte que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Esta versión está pensada para MLX y hardware Apple; no hay indicios de soporte en otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ6e
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantización oQ8e: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ8e
- Cuantización oQ4e: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Drafter DFlash 2 en MLX (8 bits): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-8bit
- Drafter DFlash 2 en MLX (6 bits): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-6bit
- Drafter DFlash 2 en MLX (4 bits): https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
