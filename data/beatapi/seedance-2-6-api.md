# beatapi/Seedance-2.6-API

## Resumen
Seedance 2.6 y Seedance 2.6 Flash son dos modelos de generación de vídeo de ByteDance, ambos de pesos cerrados, que se distribuyen y consumen exclusivamente mediante la API de vídeo de BeatAPI. El modelo admite generación de vídeo a partir de texto, imagen y vídeo, con resolución nativa de 4K y duraciones de 4 a 30 segundos. La variante Flash ofrece una opción más rápida para casos de uso con menor exigencia de calidad. 

La integración práctica se realiza a través de un endpoint REST (`POST /v1/videos/tasks`) o de un servidor Remote MCP alojado en `https://beatapi.io/mcp`, pensado para frameworks de agentes y herramientas de desarrollo. La API acepta hasta 50 referencias multimodales, con soporte para `task_type: "edit"` y `"extend"`, validación previa a facturación y reembolso automático en tareas fallidas. El repositorio de Hugging Face no contiene pesos del modelo. 

La relevancia de esta ficha radica en que documenta un servicio comercial de pago por uso, con licencia MIT para las guías de integración y los archivos de configuración, no un checkpoint abierto para inferencia local. Cualquier evaluación debe centrarse en la API, la integración con agentes y las restricciones de acceso a un modelo propietario.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generación de vídeo de pesos cerrados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (solo si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Inglés, chino, japonés y coreano (`en`, `zh`, `ja`, `ko`) |
| Licencia | MIT para la documentación, configuración y guías del repositorio; el modelo subyacente es de pesos cerrados y sujeto a los términos comerciales de ByteDance y BeatAPI |
| Formato de pesos | No se distribuyen pesos (`safetensors`, GGUF, etc. no disponibles) |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni las técnicas de optimización de Seedance 2.6. El modelo es de pesos cerrados y el repositorio de Hugging Face no contiene artefactos de entrenamiento. 

La documentación disponible describe exclusivamente la interfaz de acceso al modelo: un endpoint REST para la creación de tareas de vídeo, el soporte de espacios de referencia multimodales con hasta 30 imágenes, 10 vídeos y 10 clips de audio, y operaciones de edición y extensión sobre vídeos existentes. La validación de cargas útiles devuelve HTTP 400 antes de facturar y las tareas fallidas cuentan con reembolso automático. No se documentan técnicas concretas de atención, difusión o bucle de entrenamiento.

## Capacidades
- Generación de vídeo a partir de texto (`text-to-video`) con duraciones de 4 a 30 segundos.
- Generación de vídeo a partir de imagen (`image-to-video`).
- Generación de vídeo a partir de vídeo (`video-to-video`), con referencias multimodales.
- Resolución nativa de 4K para Seedance 2.6.
- Edición de vídeo existente mediante `task_type: "edit"`.
- Extensión de vídeo existente mediante `task_type: "extend"`.
- Uso de hasta 50 referencias multimodales: 30 imágenes, 10 vídeos y 10 clips de audio.
- Generación de audio sincronizado opcional con `generate_audio`.
- Control de relación de aspecto (`aspect_ratio`) y de resolución.
- Integración mediante REST con verificación de idempotencia por `Idempotency-Key`.
- Integración con agentes de programación mediante Remote MCP alojado.
- Validación previa a facturación que devuelve HTTP 400 sin coste.
- Reembolso automático del 100 % en tareas fallidas.

## Casos de uso
- Generación automática de anuncios de producto a partir de una descripción textual: el modelo produce clips de 4 a 30 segundos en 16:9 u otras relaciones de aspecto, con resolución 4K en Seedance 2.6, lo que permite insertar el material en flujos de preproducción publicitaria sin rodaje.
- Vídeo de producto a partir de una imagen de catálogo: la modalidad image-to-video convierte una fotografía fija en un plano animado para fichas de comercio electrónico, con la opción de añadir audio ambiental mediante `generate_audio`.
- Extensión de material de archivo: usando `task_type: "extend"` sobre un vídeo de referencia se alargan planos o se continúan secuencias existentes, lo que resulta adecuado para reutilizar material grabado y reducir nuevas grabaciones.
- Edición de tomas existentes: `task_type: "edit"` permite modificar planos ya generados o grabados, útil en postproducción para corregir continuidad o introducir variantes sin regenerar desde cero.
- Vídeos multirreferencia con coherencia de personaje o escenario: con hasta 30 imágenes, 10 vídeos y 10 clips de audio como referencias, el modelo permite mantener consistencia entre planos de una misma pieza, algo necesario en anuncios y cortometrajes con varios personajes.
- Promoción de contenidos para redes sociales en varios idiomas: la API acepta indicaciones en inglés, chino, japonés y coreano, de forma que un mismo equipo puede generar versiones localizadas sin cadenas de traducción adicionales.
- Integración en herramientas de agentes: a través del Remote MCP alojado y de la skill de agente (`SKILL.md`), un agente de programación puede invocar la creación de tareas de vídeo desde un flujo de trabajo multi-paso, por ejemplo tras aprobar un guion o un conjunto de referencias.
- Prototipado rápido con la variante Flash: Seedance 2.6 Flash se ofrece como opción de menor coste y menor latencia para iterar indicaciones antes de lanzar una versión final con Seedance 2.6 en 4K.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks cuantitativos independientes en la información proporcionada. La documentación del repositorio menciona una radar chart de Elo ciego interno de seis ejes y comparativas de los modelos Seedance 2.6 frente a Seedance 2.5, HappyWan y Muse Video 2, pero no incluye tablas numéricas verificables en la información disponible. El conjunto de datos `beatapi/seedance-2-6-api-benchmarks` se anuncia como fuente de las reglas de validación y de los precios, no de resultados de calidad del modelo.

## Requisitos de hardware
- No aplica inferencia local: el modelo es de pesos cerrados y no se publican checkpoints, por lo que no existe requisito de VRAM para ejecutarlo.
- La inferencia se realiza en los servidores de BeatAPI; el cliente solo necesita conectividad HTTPS para llamar a `https://api.beatapi.io/v1/videos/tasks`.
- Opciones de despliegue: cliente REST con cURL, SDK o cualquier lenguaje; integración con agentes mediante Remote MCP en `https://beatapi.io/mcp`; configuración de cliente en `mcp_config.json`; subconjunto OpenAPI 3.1 en `openapi_seedance_2_6.json`.
- No se proporcionan estimaciones de latencia ni de rendimiento (fotogramas por segundo o tareas por minuto) en la información disponible.
- La duración de cada tarea se configura entre 4 y 30 segundos y la resolución se elige por petición, lo que determina el consumo y el coste, aunque no se detallan en los datos disponibles.

## Comparativa con modelos similares
| Modelo | Acceso | Pesos | Resolución | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Seedance 2.6 (ByteDance vía BeatAPI) | API REST y Remote MCP | Cerrados | Hasta 4K nativo | `en`, `zh`, `ja`, `ko` | MIT para documentación; modelo comercial | Pago por uso, 20 % de descuento de lanzamiento según la documentación |
| Seedance 2.5 | API de vídeo | Cerrados | No disponible en la información | No disponible | Comercial | Referido en la página comparativa de BeatAPI |
| HappyWan | No disponible en la información | No disponible | No disponible | No disponible | No disponible | Comparativa publicada en el blog de BeatAPI |
| Muse Video 2 | No disponible en la información | No disponible | No disponible | No disponible | No disponible | Comparativa publicada en el blog de BeatAPI |

Los tres modelos alternativos se mencionan en el material del autor, pero la información proporcionada no incluye tablas de especificaciones ni resultados de calidad que permitan una comparación cuantitativa. No se dispone de datos sobre la modalidad image-to-video ni video-to-video de los modelos alternativos.

## Limitaciones y advertencias
- Modelo de pesos cerrados: no es posible descargar pesos, ejecutar inferencia local, auditar el entrenamiento ni hacer fine-tuning con los artefactos del repositorio.
- El repositorio de Hugging Face solo contiene guías de integración, un subconjunto OpenAPI 3.1 y configuraciones de cliente MCP; no contiene checkpoints ni material de entrenamiento.
- Dependencia de un proveedor único: el uso está atado a la disponibilidad, los límites y los precios de BeatAPI y de la API de ByteDance. No se ofrecen garantías de nivel de servicio en la información disponible.
- La licencia MIT declarada cubre la documentación y los archivos de configuración del repositorio, no el modelo. El uso comercial del modelo subyacente está sujeto a los términos de ByteDance y de BeatAPI.
- Sesgos: no se documenta información sobre sesgos demográficos, culturales o de representación en el material disponible.
- Riesgo de alucinación visual y de incoherencias entre planos: aunque el modelo admite hasta 50 referencias, no se publican métricas de consistencia temporal ni de fidelidad a la indicación.
- Cobertura lingüística limitada a inglés, chino, japonés y coreano en las indicaciones; no se declara soporte para castellano ni para otras lenguas.
- No se documentan las modalidades de audio más allá de la generación opcional de audio sincronizado; no se especifica si el audio se genera de forma conjunta o mediante un módulo separado.
- La información sobre precios, descuentos y reembolsos procede del autor del repositorio y puede variar sin aviso.

## Enlaces
- [Hugging Face: beatapi/Seedance-2.6-API](https://huggingface.co/beatapi/Seedance-2.6-API)
- [Landing y playground de Seedance 2.6 (EN)](https://beatapi.io/seedance-2.6-api)
- [Landing en chino](https://beatapi.io/zh/seedance-2.6-api)
- [Landing en japonés](https://beatapi.io/ja/seedance-2.6-api)
- [Landing en coreano](https://beatapi.io/ko/seedance-2.6-api)
- [Interactive Developer Studio Space](https://huggingface.co/spaces/beatapi/Seedance-2.6-API-Studio)
- [Dataset de contratos de ingeniería, validación y precios](https://huggingface.co/datasets/beatapi/seedance-2-6-api-benchmarks)
- [Dataset de prompts de Seedance 2.6](https://huggingface.co/datasets/karmen-beatapi/seedance-2-6-prompts)
- [Space MCP en vivo de Seedance 2.6](https://huggingface.co/spaces/karmen-beatapi/seedance-2-6-mcp)
- [Referencia REST de Seedance 2.6](https://beatapi.io/docs/api-reference/video-api/seedance-2-6)
- [Referencia REST de Seedance 2.6 Flash](https://beatapi.io/docs/api-reference/video-api/seedance-2-6-flash)
- [Guía de integración MCP](https://beatapi.io/docs/integrations/mcp)
- [Skill de agente (`SKILL.md`)](https://beatapi.io/SKILL.md)
- [Artículo: qué es Seedance 2.6](https://beatapi.io/blog/what-is-seedance-2-6)
- [Artículo: precios de la API de Seedance 2.6](https://beatapi.io/blog/seedance-2-6-api-pricing)
- [Artículo: Seedance 2.6 frente a 2.5](https://beatapi.io/blog/seedance-2-6-vs-seedance-2-5)
- [Artículo: Seedance 2.6 frente a HappyWan](https://beatapi.io/blog/seedance-2-6-vs-happywan)
- [Artículo: Muse Video 2 frente a Seedance 2.6](https://beatapi.io/blog/muse-video-2-vs-seedance-2-6)
- [Panel de claves de API](https://beatapi.io/dashboard/apikeys)
- [Endpoint de creación de tareas](https://api.beatapi.io/v1/videos/tasks)
- [Servidor Remote MCP](https://beatapi.io/mcp)
- [Vídeo de ejemplo: coreografía de acción multirreferencia (WebM)](https://cdn.beatapi.io/blog/what-is-seedance-2-6/searching-for-jet-li.webm)
- [Vídeo de ejemplo: convoy en el desierto (WebM)](https://cdn.beatapi.io/blog/what-is-seedance-2-6/cike-now.webm)
