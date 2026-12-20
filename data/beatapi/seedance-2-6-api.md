# beatapi/Seedance-2.6-API

## Resumen

Seedance 2.6 y Seedance 2.6 Flash son modelos de generación de vídeo de ByteDance (texto a vídeo, imagen a vídeo y vídeo a vídeo) accesibles únicamente a través de API REST gestionada por BeatAPI. Este repositorio de Hugging Face **no contiene pesos**: es un paquete de documentación de integración que incluye guías de la API REST, un subconjunto de OpenAPI 3.1 (`openapi_seedance_2_6.json`) y configuraciones de cliente MCP remoto (`mcp_config.json`).

La propuesta técnica destaca por salida nativa en 4K (solo en `seedance-2.6`), duraciones de 4 a 30 segundos, hasta 50 referencias multimodales (30 imágenes, 10 vídeos y 10 clips de audio), tipos de tarea `edit` y `extend` para modificar o prolongar vídeos existentes, generación de audio integrada y validación previa a la facturación con HTTP 400 (coste 0 en peticiones inválidas).

Es relevante para equipos que necesitan generación de vídeo de alta resolución en producción sin desplegar infraestructura GPU propia, y para flujos de agentes de IA mediante MCP remoto alojado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo cerrado; no se publica arquitectura) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no se distribuyen pesos) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (repositorio de documentación; los modelos son de pesos cerrados) |
| Formato de pesos | No disponible (no hay checkpoints `.safetensors`; solo JSON OpenAPI y configuración MCP) |
| Resolución de salida | Hasta 4K en `seedance-2.6` (1080p en los ejemplos de la API) |
| Duración | 4 a 30 segundos |
| Referencias multimodales | Hasta 50 (30 imágenes + 10 vídeos + 10 audio) |
| Entrada/salida de audio | `generate_audio: true` (audio nativo) |
| Endpoint | `POST https://api.beatapi.io/v1/videos/tasks` |
| MCP remoto | `https://beatapi.io/mcp` |
| Inferencia local | No (`inference: false`) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, tamaño de parámetros, número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información disponible. El repositorio describe únicamente la capa de servicio: API REST unificada con soporte de `Idempotency-Key`, validación de payload con HTTP 400 antes de facturar, reembolsos automáticos en tareas fallidas y un servidor MCP remoto para integración con agentes de programación.

Los elementos técnicos documentados se refieren al plano de servicio y no al modelo: tipo de tarea `edit`/`extend`, referencias multimodales múltiples (imágenes, vídeos y audio), salida 4K y generación de audio sincronizado. Las comparativas publicadas en el blog del proveedor (Seedance 2.6 frente a 2.5, HappyWan y Muse Video 2) y el radar Elo de seis ejes procedente de la keynote FORCE de Volcengine (16 de diciembre de 2026) son material de marketing del integrador, no resultados verificables de entrenamiento.

## Capacidades

- Texto a vídeo, imagen a vídeo y vídeo a vídeo mediante una única API REST.
- Salida nativa en 4K en `seedance-2.6`; `seedance-2.6-flash` como variante de menor coste/latencia (tarifas no detalladas).
- Duraciones configurables de 4 a 30 segundos y relación de aspecto configurable (`aspect_ratio`).
- Generación de audio integrada (`generate_audio`) con sincronización con el vídeo.
- Multi-referencia: hasta 30 imágenes, 10 vídeos y 10 clips de audio en una misma petición.
- Edición y extensión de vídeo existente mediante `task_type: "edit"` y `task_type: "extend"`.
- Integración con agentes mediante MCP remoto alojado y un `SKILL.md` para agentes de programación.
- Soporte de idempotencia en la creación de tareas.
- Idiomas de prompt documentados: inglés, chino, japonés y coreano.
- No se documenta soporte de tool calling genérico ni modo de razonamiento (etiquetas think).

## Casos de uso

- Publicidad y contenido de marca: generación de clips de 4 a 30 segundos en 4K a partir de un prompt y referencias de producto (imágenes de packaging), útil para variantes creativas rápidas sin equipo de rodaje.
- Edición de vídeo existente en postproducción: `task_type: "edit"` permite modificar tomas ya grabadas (cambio de entorno, estilo o elementos) manteniendo coherencia de referencia.
- Extensión de planos: `task_type: "extend"` prolonga un clip corto hasta 30 segundos, adecuado para trailers, intros o transiciones que requieren continuidad de escena.
- Vídeo musical y doblaje con audio nativo: `generate_audio: true` con referencias de audio permite sincronizar voz o ambiente con la imagen en una sola petición.
- Prototipado de previsualizaciones en pipelines de cine o videojuegos: generación de animáticas multirreferencia (hasta 50 referencias) para validar guion antes de producción.
- Automatización dentro de agentes de IA: el endpoint MCP remoto (`https://beatapi.io/mcp`) permite que un agente de programación solicite clips de vídeo como parte de un flujo multi-paso (por ejemplo, generar assets para una landing o un vídeo explicativo).
- Localización multilingüe de creatividades: prompts en en, zh, ja y ko para generar variantes regionales de un mismo anuncio.
- Validación de costes en CI: la validación HTTP 400 previa a la facturación permite comprobar payloads en pipelines sin incurrir en gasto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks verificables en la información disponible. El repositorio enlaza un radar Elo de seis ejes atribuido a la keynote FORCE de Volcengine (16 de diciembre de 2026) y comparativas en blog (Seedance 2.6 frente a 2.5, HappyWan y Muse Video 2), pero son material del integrador sin metodología pública detallada.

| Benchmark | Seedance 2.6 | Seedance 2.6 Flash | Notas |
|---|---|---|---|
| Elo interno (6 ejes) | No disponible (solo gráfico enlazado) | No disponible | Fuente: keynote Volcengine, no verificable |
| Comparativas de blog | Enlazadas | No disponible | Sin cifras en la información proporcionada |

## Requisitos de hardware

- No aplica inferencia local: el modelo es de pesos cerrados y se consume como servicio gestionado (`inference: false`).
- No se requiere VRAM ni GPU en el cliente; el cómputo se ejecuta en la infraestructura de BeatAPI.
- Cliente mínimo: cualquier entorno con acceso HTTPS y capacidad de enviar JSON (cURL, Python, Node, etc.).
- Opciones de despliegue: llamada directa al endpoint REST (`POST https://api.beatapi.io/v1/videos/tasks`) o integración mediante MCP remoto (`https://beatapi.io/mcp`).
- Latencia y throughput: no disponibles. La API usa un patrón de creación de tarea asíncrona, por lo que la latencia depende de la duración solicitada y la resolución (no se publican cifras).
- No es posible ejecutar el modelo con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resolución | Duración | Referencias multimodales | Audio nativo | Licencia de pesos | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Seedance 2.6 (ByteDance / BeatAPI) | API REST + MCP | Hasta 4K | 4–30 s | Hasta 50 (30 img + 10 vídeo + 10 audio) | Sí | Cerrada (repo MIT solo para docs) | API gestionada |
| Seedance 2.6 Flash | API REST | No disponible | No disponible | No disponible | No disponible | Cerrada | API gestionada |
| Seedance 2.5 | API REST | No disponible | No disponible | No disponible | No disponible | Cerrada | API gestionada (comparativa enlazada) |
| HappyWan | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | Comparativa enlazada en blog |
| Muse Video 2 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | Comparativa enlazada en blog |

Los datos de los modelos comparados no están en la información proporcionada; las comparativas enlazadas son artículos del proveedor y no se han podido verificar cifras.

## Limitaciones y advertencias

- Este repositorio no contiene pesos ni artefactos de entrenamiento: no permite ejecución local ni auditoría del modelo.
- Los modelos son de pesos cerrados y comerciales; la licencia MIT del repositorio cubre únicamente la documentación y los ficheros de integración, no el uso del modelo.
- Dependencia total del proveedor: latencia, disponibilidad, precios y política de reembolsos los fija BeatAPI (se anuncia un 20 % de descuento de lanzamiento, sin tarifas detalladas en la información disponible).
- Riesgo de alucinación visual y de incoherencia entre planos en secuencias largas (hasta 30 s) no cuantificado; no hay métricas públicas de consistencia temporal.
- Los prompts solo están documentados en en, zh, ja y ko; el comportamiento en otros idiomas no está garantizado.
- Las referencias multimodales tienen límites fijos (30 imágenes, 10 vídeos, 10 audio) que pueden resultar insuficientes en proyectos con muchos assets.
- La generación de audio puede introducir artefactos o desincronización; no se documentan controles finos de edición de audio.
- Las cifras de benchmarks y comparativas proceden de material de marketing del integrador; deben validarse con pruebas propias antes de decisiones de producción.
- El contenido generado puede estar sujeto a restricciones de derechos de imagen y a las políticas de uso del proveedor, no detalladas aquí.
- No se documenta un SLA, límites de tasa ni política de retención de datos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beatapi/Seedance-2.6-API
- Página del producto (inglés): https://beatapi.io/seedance-2.6-api
- Página del producto (chino): https://beatapi.io/zh/seedance-2.6-api
- Página del producto (japonés): https://beatapi.io/ja/seedance-2.6-api
- Página del producto (coreano): https://beatapi.io/ko/seedance-2.6-api
- Space interactivo (constructor de payloads, validador HTTP 400 y calculadora de costes): https://huggingface.co/spaces/beatapi/Seedance-2.6-API-Studio
- Dataset de contratos de ingeniería, reglas de validación y benchmarks de precios: https://huggingface.co/datasets/beatapi/seedance-2-6-api-benchmarks
- Dataset de prompts: https://huggingface.co/datasets/karmen-beatapi/seedance-2-6-prompts
- Space MCP en vivo: https://huggingface.co/spaces/karmen-beatapi/seedance-2-6-mcp
- Documentación API REST Seedance 2.6: https://docs.beatapi.io/api-reference/video-api/seedance-2-6
- Documentación API REST Seedance 2.6 Flash: https://docs.beatapi.io/api-reference/video-api/seedance-2-6-flash
- Guía de integración MCP: https://docs.beatapi.io/integrations/mcp
- Agent Skill: https://beatapi.io/SKILL.md
- Blog: qué es Seedance 2.6: https://beatapi.io/blog/what-is-seedance-2-6
- Blog: precios de la API (comparativa de 5 plataformas): https://beatapi.io/blog/seedance-2-6-api-pricing
- Blog: Seedance 2.6 frente a 2.5: https://beatapi.io/blog/seedance-2-6-vs-seedance-2-5
- Blog: Seedance 2.6 frente a HappyWan: https://beatapi.io/blog/seedance-2-6-vs-happywan
- Blog: Muse Video 2 frente a Seedance 2.6: https://beatapi.io/blog/muse-video-2-vs-seedance-2-6
- Panel de claves API: https://beatapi.io/dashboard/apikeys
