# nativ-community/Muse-Glimmer-1.5-30B-6bit

## Resumen

Muse-Glimmer-1.5-30B-6bit es una cuantización de 6 bits en formato MLX del modelo multimodal Muse Glimmer 1.5 30B, publicado por el usuario nativ-community a partir del checkpoint BF16 original de meta-models. El modelo acepta texto, imágenes y vídeo como entrada y genera texto, por lo que se encuadra en la categoría image-text-to-text y video-text-to-text. El repositorio está pensado para ejecutarse en Apple silicon mediante la librería MLX-VLM (versión 0.8.6 o superior).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30.000 millones de parámetros en hardware Apple con un peso total de 26,48 GB repartido en cinco shards, gracias a la cuantización affine de 6 bits con grupos de 64 aplicada a las proyecciones del modelo de lenguaje, los embeddings de tokens y la cabeza de salida. El codificador de visión, el adaptador, la proyección y las capas de normalización se mantienen en BF16.

El modelo base es propiedad de meta-models y su licencia declarada es Apache 2.0, acompañada de una política de uso específica (Muse Glimmer Usage Policy). El repositorio se creó el 21 de diciembre de 2026 y se actualizó el 22 de diciembre de 2026, con 34 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con codificador de visión y modelo de lenguaje; detalles de arquitectura interna no disponibles) |
| Parametros totales | 30B (según el nombre del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine con grupos de 64 (proyecciones del LM, token embeddings y output head); BF16 para visión, adaptador, proyección y normalización |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | MLX safetensors (5 shards, 26,48 GB en total) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. Los tags indican que se trata de un modelo multimodal con capacidades de image-text-to-text y video-text-to-text, con un codificador de visión y un adaptador/proyección que conectan la entrada visual con el modelo de lenguaje. El modelo base es meta-models/Muse-Glimmer-1.5-30B, del que no se detallan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en esta ficha.

La innovación técnica destacable de esta versión es la cuantización: se aplicó cuantización round-to-nearest con MLX-VLM sobre el checkpoint BF16 original, dejando en 6 bits affine (grupos de 64) las proyecciones del modelo de lenguaje, los embeddings de tokens y la cabeza de salida, mientras que el codificador de visión, el adaptador, la proyección y las normalizaciones permanecen en BF16. Además, el modelo admite decodificación especulativa opcional mediante un modelo asistente BF16 (Muse-Glimmer-1.5-30B-assistant-BF16) que propone tokens y es verificado por el modelo de 30B; el asistente añade 5,54 GB de pesos.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen o vídeo (pipeline image-text-to-text y video-text-to-text).
- Razonamiento con control de esfuerzo mediante el parámetro `--reasoning-effort` (por ejemplo, valor `low`), lo que sugiere un modo de razonamiento configurable.
- Generación de código: el ejemplo de la model card solicita una función Python que encuentre el primer duplicado en una lista de enteros.
- Comprensión visual: respuesta a preguntas sobre imágenes mediante `--image`.
- Comprensión de vídeo: respuesta a preguntas sobre clips mediante `--video`.
- Decodificación especulativa opcional con modelo asistente para acelerar la generación.
- Conversación multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no disponibles).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar funciones y fragmentos de código (el ejemplo oficial pide una función Python para detectar el primer duplicado) ejecutándose íntegramente en Apple silicon con MLX-VLM, sin depender de la nube.
- Análisis de imágenes en flujo local: con `--image` se pueden plantear preguntas sobre fotografías, útil para clasificación o descripción de contenido visual en entornos con requisitos de privacidad.
- Comprensión de vídeo: con `--video` se pueden hacer preguntas sobre clips, aplicable a resúmenes de contenido audiovisual o revisión de material grabado.
- Atención al cliente multimodal: al aceptar texto, imagen y vídeo en un mismo pipeline conversacional, puede gestionar consultas de usuarios que adjunten capturas o vídeos; la ventana de contexto no está disponible, por lo que la gestión de conversaciones largas debe validarse empíricamente.
- Aceleración de inferencia interactiva: combinando el modelo con el asistente BF16 de decodificación especulativa se puede reducir la latencia en peticiones interactivas individuales, comparando ambas configuraciones sobre la carga de trabajo real.
- Procesamiento por lotes en estaciones de trabajo Apple: el modelo puede ejecutarse en MLX-VLM para tareas de generación de texto y análisis visual; la model card advierte de que, para lotes grandes o prompts largos, el modelo objetivo sin asistente puede ser más rápido.
- Evaluación e integración en pipelines de investigación: al estar cuantizado a 6 bits y mantener la visión en BF16, sirve para prototipar aplicaciones multimodales en Mac antes de desplegar la versión BF16 en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 26,48 GB en 5 shards; la memoria en tiempo de ejecución depende además de la longitud de contexto, el tamaño de lote y las entradas visuales (según la model card).
- Decodificación especulativa: el modelo asistente BF16 añade 5,54 GB de pesos adicionales.
- GPU recomendadas: no disponible. El repositorio está orientado a Apple silicon mediante MLX-VLM (requiere `mlx-vlm>=0.8.6`); no se indican GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no disponible para GPU NVIDIA/AMD; en Apple silicon, el requisito de memoria unificada debe cubrir al menos los 26,48 GB de pesos más el contexto y las entradas visuales.
- Opciones de despliegue: MLX-VLM (`python -m mlx_vlm generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card sugiere comparar el modelo solo frente al modelo con asistente para lotes grandes o prompts largos, ya que el objetivo solo puede ser más rápido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única alternativa referenciada en la model card es el propio modelo base en BF16 (meta-models/Muse-Glimmer-1.5-30B), del que esta versión es una cuantización.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nativ-community/Muse-Glimmer-1.5-30B-6bit | 30B (no verificado) | no disponible | Apache 2.0 | MLX safetensors, 26,48 GB |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B (no verificado) | no disponible | no disponible en esta ficha | Checkpoint BF16 original |
| Muse-Glimmer-1.5-30B-assistant-BF16 | no disponible | no disponible | no disponible en esta ficha | Asistente BF16 para decodificación especulativa, 5,54 GB |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; se remite a la model card original de meta-models para detalles de entrenamiento y limitaciones.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas visuales o de vídeo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles, por lo que no se puede garantizar el comportamiento en conversaciones largas ni en idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0, pero el repositorio incluye además una Muse Glimmer Usage Policy que debe revisarse antes de uso comercial o en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización a 6 bits puede introducir degradación de calidad frente al checkpoint BF16 original; no se han publicado evaluaciones comparativas.
- La decodificación especulativa con el asistente no siempre acelera la inferencia: en lotes grandes o prompts largos el modelo objetivo solo puede ser más rápido.
- El modelo está empaquetado para MLX y Apple silicon; no hay soporte documentado para otros runtimes o aceleradores en esta ficha.
- El consumo de memoria en ejecución depende del contexto, el lote y las entradas visuales, y puede superar ampliamente los 26,48 GB de pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Modelo asistente BF16: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/nativ-community/muse-glimmer-15-6b29afffafedf26f492ec2dc
- Sitio del autor: https://runnativ.ai/
