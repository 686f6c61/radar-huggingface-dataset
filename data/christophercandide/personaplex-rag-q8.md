# ChristopherCandide/personaplex-rag-q8

## Resumen

PersonaPlex q8 (RAG build) es una exportación cuantizada a 8 bits del modelo de voz PersonaPlex, publicada por el usuario ChristopherCandide bajo el identificador `ChristopherCandide/personaplex-rag-q8`. Según la model card, se trata de un modelo de habla (speech) con una implementación de RAG añadida, empleado por el bot de voz HIVE Planner. El repositorio ocupa 8,7 GB y contiene un único fichero de pesos en formato safetensors (`q8-export-2026-11-23/model.q8.safetensors`).

La relevancia de esta ficha es limitada: no se publican detalles sobre arquitectura, número de parámetros, longitud de contexto, idiomas ni resultados de benchmarks. La información disponible se reduce a la etiqueta de cuantización Q8, la referencia a que el modelo base pertenece a NVIDIA y la existencia de un repositorio de código asociado en GitHub. Cualquier evaluación rigurosa debería remitirse al modelo base de NVIDIA y al código del repositorio del autor.

El modelo se distribuye con licencia `other`, y el autor declara que el titular original (NVIDIA) le ha confirmado que puede compartir esta versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (8 bits) |
| Idiomas soportados | No disponible |
| Licencia | other (modelo base de NVIDIA bajo sus propios terminos) |
| Formato de pesos | safetensors (`q8-export-2026-11-23/model.q8.safetensors`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la model card. La etiqueta `speech` indica que se trata de un modelo orientado a procesamiento o generación de habla, y la referencia a PersonaPlex sugiere que deriva del modelo homónimo de NVIDIA, pero no se especifica si es un transformer, un modelo híbrido o de otro tipo.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si hubo fases de RLHF o DPO. La única innovación técnica mencionada es la inclusión de una implementación de RAG (retrieval-augmented generation) sobre el modelo cuantizado, sin detallar cómo se integra el mecanismo de recuperación ni qué componente del pipeline de voz lo consume.

## Capacidades

- Procesamiento o generación de habla, según la etiqueta `speech` de la model card.
- Integración con un pipeline de RAG, según la descripción del autor.
- Uso previsto en un bot de voz (HIVE Planner), según la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Bot de voz con recuperación aumentada: el modelo se emplea en el HIVE Planner para responder consultas habladas apoyándose en un pipeline de RAG; es el caso de uso declarado por el autor.
- Asistentes telefónicos o de atención al cliente: al ser un modelo de habla cuantizado a Q8, podría integrarse en flujos de voz interactivos, aunque no se documentan métricas de latencia ni calidad.
- Transcripción o generación de voz en aplicaciones de accesibilidad: el formato safetensors y la cuantización Q8 facilitan el despliegue en entornos con memoria limitada, si bien falta información sobre el tokenizador y el pipeline exacto.
- Prototipado de agentes conversacionales con memoria externa: la implementación de RAG incluida permite conectar el modelo a una base de conocimiento, aunque el código debe consultarse en el repositorio del autor.
- Investigación sobre cuantización de modelos de habla: el repositorio sirve como referencia de una exportación Q8 de un modelo de voz, útil para comparar tamaño y fidelidad frente al modelo base.
- Integración en pipelines de CI/CD para pruebas de voz: el repositorio de código asociado incluye scripts de migración (`personaplex-migrate/` y `scripts/personaplex_q8_*`) que podrían reutilizarse en automatizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 8,7 GB, lo que da una cota inferior aproximada del espacio en disco necesario, pero no de la VRAM en tiempo de ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; con 8,7 GB de pesos, cabría en GPUs con al menos 12-16 GB de VRAM si el runtime lo permite, pero no hay confirmación.
- Opciones de despliegue: no disponible; el autor referencia scripts propios en GitHub, sin mencionar vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no identifica el modelo base exacto de NVIDIA ni ofrece métricas que permitan comparar con alternativas de la misma categoría (modelos de habla cuantizados).

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay arquitectura, parámetros, contexto ni idiomas declarados, lo que impide evaluar su idoneidad para producción.
- Licencia `other`: el modelo base pertenece a NVIDIA y se rige por sus propios términos; el autor afirma tener permiso para redistribuir la versión cuantizada, pero el usuario final debe verificar las condiciones de uso comercial directamente con la licencia de NVIDIA.
- Riesgo de alucinación: no evaluado; al tratarse de un modelo de habla con RAG, la calidad de las respuestas depende del pipeline de recuperación, que no está documentado en la model card.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Dependencia de código externo: la funcionalidad RAG y los scripts de despliegue residen en un repositorio de GitHub del autor, no en el repositorio de Hugging Face, lo que añade un punto de fallo y requiere revisión del código.

## Enlaces

- Hugging Face: https://huggingface.co/ChristopherCandide/personaplex-rag-q8
- Repositorio de código: https://github.com/TheChrisHatfield/HIVE_CODE_PLANNER
- Ruta de scripts de migración: `code-improvements/personaplex-migrate/` y `scripts/personaplex_q8_*` (dentro del repositorio anterior)
