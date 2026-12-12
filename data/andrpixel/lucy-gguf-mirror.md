# AndrPixel/Lucy-GGUF-mirror

## Resumen

Lucy-GGUF-mirror es un espejo no oficial del fichero `Lucy-Q4_K_M.gguf` publicado originalmente en el repositorio Menlo/Lucy-gguf. El autor del espejo, AndrPixel, declara que se trata de una copia byte a byte, sin modificaciones, del fichero original en la revisión `52a923a274b3d3698c0e18ce8b389fbb86bad439`, con un SHA-256 que coincide con el del original. No es una publicación del desarrollador del modelo ni una nueva versión: es una réplica de un artefacto ya existente.

El modelo subyacente, Lucy, está empaquetado en formato GGUF con cuantización Q4_K_M y cuenta con 1.720.574.976 parámetros totales según los datos de safetensors asociados al repositorio, lo que lo sitúa en el rango de los modelos pequeños (~1,7 mil millones de parámetros). El repositorio ocupa 1,1 GB, coherente con un GGUF cuantizado a 4 bits de ese tamaño.

La relevancia de esta ficha es limitada desde el punto de vista técnico: el espejo no aporta información nueva sobre arquitectura, entrenamiento o capacidades. Su utilidad práctica es la de servir como punto de descarga alternativo para pruebas de aplicaciones (según la model card, para testear la app «Мой сервер с ИИ») y para verificar la integridad del fichero mediante el hash declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo subyente en la documentación proporcionada. El repositorio es un espejo de un único fichero GGUF cuantizado a Q4_K_M, y la model card no describe la topología de la red (transformer, MoE, híbrida u otra), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Tampoco se documentan innovaciones técnicas asociadas al modelo original. El único dato técnico verificable es el tamaño en parámetros (1.720.574.976) y el formato de distribución (GGUF Q4_K_M con hash SHA-256 `c4fe451490355f89bcf970171f4f73d3de38772c3230e2ab29b23a4ad950d906`). Cualquier afirmación sobre el proceso de entrenamiento requeriría consultar el repositorio original Menlo/Lucy-gguf, que no forma parte de la información disponible.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica uso previsto para diálogo, aunque no se detallan capacidades específicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- No se documentan capacidades especiales como modo thinking, visión o audio.
- Al tratarse de una copia byte a byte del original, las capacidades reales son las del modelo Menlo/Lucy, no documentadas en esta ficha.

## Casos de uso

- Pruebas de integración de aplicaciones de servidor de IA: el espejo se publicó explícitamente para testear la app «Мой сервер с ИИ», por lo que su uso principal documentado es la validación de pipelines de despliegue con un GGUF de ~1,7B parámetros.
- Verificación de integridad de descargas: el hash SHA-256 declarado permite comprobar que el fichero descargado coincide con el original, útil en entornos con espejos internos o CDN.
- Despliegue en hardware de gama baja para prototipos: con 1,7B parámetros en Q4_K_M, el modelo cabe en equipos con poca VRAM o incluso en CPU, adecuado para demos y entornos de desarrollo sin GPU dedicada.
- Experimentación con llama.cpp u Ollama: al ser un GGUF, puede cargarse en runtimes de inferencia local para evaluar latencia y calidad antes de comprometerse con modelos mayores.
- Réplica de entornos de evaluación: útil para reproducir resultados de tests que dependan de un fichero concreto identificado por hash.
- Distribución en regiones con acceso restringido al repositorio original: el espejo actúa como alternativa de descarga, aunque sin garantías de mantenimiento por parte del autor del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1,7B parámetros en Q4_K_M ocupa aproximadamente 1,1 GB en disco y un consumo de memoria similar en tiempo de ejecución, más el overhead del contexto (no cuantificado en esta ficha).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre podría alojarlo, pero no se confirma.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), aunque no se aportan mediciones.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, sin más detalle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo original que permitan una comparación rigurosa con alternativas de la misma categoría. Cualquier comparación numérica requeriría consultar el repositorio Menlo/Lucy-gguf y sus benchmarks, que no forman parte de esta ficha.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del repositorio no es el desarrollador del modelo ni el titular de los derechos; la autoría y responsabilidad corresponden a Menlo/Lucy-gguf.
- No se garantiza la actualización del espejo: si el original cambia de revisión, esta copia quedará desactualizada.
- Ausencia total de documentación técnica: no hay información sobre arquitectura, contexto, idiomas ni alineación, lo que impide evaluar sesgos o riesgo de alucinación de forma fundamentada.
- Licencia apache-2.0 heredada del original según la model card, pero conviene verificar el fichero LICENSE en la revisión citada antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Riesgo de confusión: el nombre «mirror» puede llevar a pensar que es una versión oficial o una variante del modelo, cuando es una copia idéntica.
- Para producción, se recomienda acudir al repositorio original y verificar el hash SHA-256 antes de desplegar.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/Lucy-GGUF-mirror
- Repositorio original: https://huggingface.co/Menlo/Lucy-gguf
- Revisión citada del original: `52a923a274b3d3698c0e18ce8b389fbb86bad439`
- Fichero de procedencia: `provenance.json` (incluido en el repositorio del espejo)
