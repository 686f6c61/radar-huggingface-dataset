# afsozer/Veciz-12B-GGUF

## Resumen

Veciz-12B-GGUF es la distribución en formato GGUF del modelo afsozer/Veciz-12B, un modelo de lenguaje especializado en la reescritura y edición de prosa en turco, afinado a partir de google/gemma-4-12B-it. Lo desarrolla el usuario afsozer y su propósito es corregir, pulir y reformular textos en turco natural, una tarea para la que los modelos generalistas suelen producir resultados poco idiomáticos. Esta versión GGUF empaqueta los pesos en cuantizaciones listas para llama.cpp, Ollama y LM Studio, lo que permite ejecutarlo en hardware de consumo.

El modelo cuenta con 11.907.350.576 parámetros (aproximadamente 12 mil millones) y una licencia Apache 2.0, lo que facilita su uso comercial. Está etiquetado con el idioma turco (tr) como único idioma soportado y se distribuye en tres cuantizaciones: Q8_0 (~12 GB), Q6_K (~9,2 GB) y Q4_K_M (~7,2 GB). El repositorio ocupa 30,1 GB en total.

La relevancia de esta ficha radica en que se trata de un modelo de nicho, orientado a una tarea concreta (edición de prosa turca) y derivado de una familia (Gemma) ampliamente utilizada, pero con escasa documentación pública sobre su rendimiento. El autor remite a la model card del modelo base para ejemplos, evaluaciones y limitaciones, que no se incluyen en esta distribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-12B-it; detalles no disponibles) |
| Parámetros totales | 11.907.350.576 (~12B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M (con embeddings y output en Q8_0) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existe repo BF16 y MLX 8-bit del modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que Veciz-12B se afina a partir de google/gemma-4-12B-it, por lo que hereda la arquitectura transformer de la familia Gemma. No se detallan en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card del repositorio GGUF remite explícitamente a la del modelo base (afsozer/Veciz-12B) para los detalles de entrenamiento, que no están incluidos aquí.

La innovación principal del proyecto no es arquitectónica sino de especialización: el modelo está orientado a la reescritura y edición de prosa turca, con un ajuste fino que busca preservar la morfología del turco (de ahí que la cuantización Q4_K_M mantenga embeddings y capa de salida en Q8_0 para "morfología turca limpia"). Las cuantizaciones GGUF están optimizadas para inferencia en llama.cpp, Ollama y LM Studio.

## Capacidades

- Generación de texto y reescritura de prosa en turco: la tarea central del modelo es reformular, corregir y pulir textos.
- Edición de texto: corrección de estilo y mejora de la naturalidad en turco.
- Conversación multi-turno: el tag "conversational" indica soporte de diálogo.
- Compatibilidad con herramientas de inferencia local: llama.cpp, Ollama y LM Studio.
- Capacidades multilingües: limitadas al turco según la etiqueta de idioma; no se documenta soporte de otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Edición y corrección de prosa turca: el modelo reescribe textos para mejorar su naturalidad y estilo, su función principal según la model card.
- Revisión de artículos y blogs en turco: se puede usar para pulir borradores antes de publicar, aprovechando su ajuste específico en edición.
- Localización de contenido al turco: útil para adaptar textos traducidos y que suenen naturales en turco.
- Asistencia editorial en redacciones: integrable vía Ollama o llama.cpp para revisar y reformular párrafos.
- Procesamiento por lotes de textos: con llama-server se puede desplegar un endpoint HTTP para reescribir grandes volúmenes de documentos.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M y Q6_K permiten ejecución local sin infraestructura de datacenter.
- Integración en LM Studio para pruebas y prototipado: permite evaluar el modelo de forma interactiva antes de llevarlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la del modelo base (afsozer/Veciz-12B) para tablas de evaluación, que no se incluyen en esta distribución.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q8_0: ~12 GB de pesos, más overhead de contexto; se recomienda 16 GB o más.
  - Q6_K: ~9,2 GB de pesos; se recomienda 12 GB o más.
  - Q4_K_M: ~7,2 GB de pesos; se recomienda 10 GB o más.
- GPU recomendadas: A100 o H100 para producción de alta concurrencia; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q6_K; RTX 4070/4060 Ti (12-16 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, especialmente Q4_K_M y Q6_K en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio; también existe una versión MLX 8-bit para Apple Silicon.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Veciz-12B-GGUF | ~12B | no disponible | Turco | Apache 2.0 | GGUF |
| google/gemma-4-12B-it (base) | ~12B | no disponible | Multilingüe | no disponible en esta ficha | safetensors, GGUF, etc. |
| Modelos de edición de prosa turca comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de alternativas específicas de edición de prosa turca en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para reescritura y edición en turco; su rendimiento en otras tareas o idiomas no está documentado.
- Idioma único: la etiqueta de idioma solo incluye turco; no se garantiza calidad en otros idiomas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la documentación; como todo modelo generativo, puede introducir contenido no fiel al texto original al reescribir.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (google/gemma-4-12B-it) por si imponen términos adicionales.
- Documentación escasa: la model card del GGUF remite al modelo base para evaluación, límites y ejemplos; no hay benchmarks publicados en esta distribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.
- Longitud de contexto no documentada: limita la planificación de despliegues con documentos largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/afsozer/Veciz-12B-GGUF
- Modelo base BF16: https://huggingface.co/afsozer/Veciz-12B
- Versión Apple Silicon (MLX 8-bit): https://huggingface.co/afsozer/Veciz-12B-MLX-8bit
- Modelo base original: google/gemma-4-12B-it (referenciado en la model card; enlace no incluido en la información proporcionada)
