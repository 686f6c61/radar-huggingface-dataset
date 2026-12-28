# Aceventure/Seedance-2.6-API

## Resumen

Seedance 2.6 y Seedance 2.6 Flash son modelos de generacion de video de ByteDance (familia Seedance) accesibles exclusivamente como API comercial de pesos cerrados, sin checkpoints publicos en formato safetensors. El repositorio `Aceventure/Seedance-2.6-API` no contiene pesos ni artefactos de entrenamiento: es un paquete de documentacion e integracion mantenido por terceros (BeatAPI) que incluye guias de integracion REST, un subconjunto de especificacion OpenAPI 3.1 y configuraciones de cliente MCP remoto.

La propuesta tecnica se centra en generacion de video a partir de texto, imagen y video con salida nativa hasta 4K en el modelo principal, duraciones de 4 a 30 segundos y hasta 50 referencias multimodales simultaneas (30 imagenes, 10 videos y 10 clips de audio), ademas de operaciones de edicion y extension de video existente mediante `task_type` con valores `edit` y `extend`.

Su relevancia practica reside en la exposicion de estas capacidades mediante un endpoint REST unificado (`POST /v1/videos/tasks`) y un servidor MCP remoto alojado, lo que permite invocar la generacion de video directamente desde agentes de programacion. La licencia declarada en el repositorio es MIT, pero esa licencia cubre el material de documentacion e integracion, no los pesos del modelo, que son propiedad de ByteDance y solo se consumen bajo los terminos del proveedor de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de pesos cerrados; no se publica tipo de red ni detalles de difusion o transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (sin pesos publicados; la cuantizacion no aplica a un servicio API) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT para el repositorio de documentacion e integracion; pesos cerrados bajo terminos del proveedor API |
| Formato de pesos | no disponible (explicitamente sin checkpoints `.safetensors` publicos; solo OpenAPI 3.1 y JSON de configuracion MCP) |
| Pipeline | text-to-video (tambien image-to-video y video-to-video segun etiquetas del repositorio) |
| Duracion de salida | 4 a 30 segundos |
| Resolucion maxima | 4K en `seedance-2.6`; 1080p en el ejemplo de quickstart |
| Entradas multimodales | hasta 50 referencias: 30 imagenes, 10 videos y 10 audios |
| Formatos de salida citados | no disponible de forma completa (el ejemplo usa WebM en CDN) |
| Generacion de audio | si, mediante parametro `generate_audio` |
| Tipos de tarea | generacion texto-a-video, `edit`, `extend` |
| Interfaz de acceso | REST (`https://api.beatapi.io/v1/videos/tasks`) y MCP remoto (`https://beatapi.io/mcp`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de Seedance 2.6: no se especifica si emplea un transformer de difusion, un modelo espacio-temporal o una combinacion hibrida, ni se indican dimensiones de capas, atencion, resolucion latente o mecanismos de consistencia temporal. Tampoco hay datos sobre numero de tokens multimodales, composicion del dataset de entrenamiento ni fases de ajuste por refuerzo con retroalimentacion humana (RLHF/DPO).

Los elementos tecnicos verificables del producto se refieren al contrato de servicio, no al modelo en si: control de duracion entre 4 y 30 segundos, resolucion nativa hasta 4K, capacidad de mezclar hasta 50 referencias multimodales para consistencia entre tomas, generacion opcional de audio sincronizado, operaciones de edicion y extension (`task_type: "edit"` y `"extend"`) y validacion previa al cobro con respuesta HTTP 400 sin coste (`$0`) ante peticiones invalidas. El proveedor declara reembolsos automaticos del 100 por ciento en tareas fallidas.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante prompts descriptivos con control de duracion, relacion de aspecto (`aspect_ratio`) y resolucion (`resolution`).
- Generacion de video a partir de imagen (image-to-video) y a partir de video (video-to-video), segun las etiquetas del repositorio y el uso de `reference_videos`.
- Condicionamiento multimodal con hasta 50 referencias simultaneas: 30 imagenes, 10 videos y 10 clips de audio, orientado a consistencia multi-toma y control de estilo.
- Generacion opcional de audio con el parametro booleano `generate_audio`, incluida sincronizacion de audio ambiente y de vestuario en las demos publicadas.
- Edicion de video existente (`task_type: "edit"`) y extension de clips (`task_type: "extend"`) pasando URL de video de referencia.
- Salida nativa hasta 4K en `seedance-2.6` y variante ligera `seedance-2.6-flash` para casos con menor exigencia de fidelidad.
- Invocacion directa desde agentes mediante MCP remoto alojado en `https://beatapi.io/mcp` y soporte de skill de agente (`SKILL.md`).
- API REST con cabecera `Idempotency-Key` para evitar tareas duplicadas en reintentos.
- Validacion de payload previa a la facturacion: los errores HTTP 400 no generan cargo.
- Soporte de prompts y documentacion en cuatro idiomas: ingles, chino, japones y coreano.

## Casos de uso

- Spot publicitario de producto con consistencia de marca: usar hasta 30 imagenes de referencia del producto y de la identidad de marca para generar un clip de 8 a 30 segundos que mantenga el diseno entre tomas, con audio ambiente generado por el propio modelo. La elevada capacidad de referencias reduce la deriva visual entre planos.
- Estudio de postproduccion sobre material rodado: aplicar `task_type: "extend"` a un plano real mediante `reference_videos` para alargar la duracion de un clip sin volver a rodar, y usar `edit` para modificaciones puntuales del contenido.
- Prototipado rapido de guiones y storyboards: convertir un guion de escenas en clips de 4 segundos con relacion de aspecto 16:9 y revision iterativa antes de invertir en rodaje. La validacion previa con errores 400 sin coste permite depurar prompts y payloads sin gasto.
- Generacion de video desde un agente de programacion: exponer el endpoint REST como herramienta MCP en un asistente de codigo orientado a agentes, de modo que el agente cree la tarea, consulte el estado y recupere el resultado dentro de un flujo automatizado de produccion de contenido.
- Creacion de material para campanas multilingues: el soporte de ingles, chino, japones y coreano facilita la generacion de piezas locales partiendo de una misma biblioteca de referencias visuales, cambiando el contenido textual de cada version.
- Localizacion de contenido educativo o cientifico: usar `image-to-video` con diagramas y fotos de referencia para animar conceptos estaticos, y `generate_audio` para incorporar narracion o sonido ambiente, con salida hasta 4K para proyeccion en presentaciones.
- Enriquecimiento de catalogos de comercio electronico: generar clips cortos de producto a partir de imagenes existentes del catalogo, reutilizando las fotos como referencia y estandarizando duracion y relacion de aspecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de video (FVD, VBench, evaluaciones humanas cuantitativas) en la informacion disponible. La model card menciona un grafico radar de Elo ciego interno de seis ejes, adaptado de una keynote de Volcengine del 16 de diciembre de 2026, y comparativas editoriales con Seedance 2.5, HappyWan y Muse Video 2, pero no se aportan cifras concretas de Elo ni tablas numericas comparativas en el material proporcionado.

Tampoco se publican datos de latencia, tiempo por segundo de video generado ni throughput de la API.

## Requisitos de hardware

- Al tratarse de una API comercial de pesos cerrados, no es necesario hardware local: toda la inferencia ocurre en la infraestructura del proveedor y el cliente solo requiere acceso HTTPS a `api.beatapi.io`.
- No aplican estimaciones de VRAM para inferencia, ya que no se distribuyen pesos ni cuantizaciones.
- No se puede desplegar en GPU de consumo (RTX 4090, etc.), ni en vLLM, llama.cpp, Ollama o TGI, dado que no existen checkpoints descargables.
- Para servidores MCP locales o clientes de agente, el requisito es simplemente un entorno con acceso de red a `https://beatapi.io/mcp` y capacidad de gestionar el flujo asincrono de tareas.
- La alternativa autohospedada implicaria construir o licenciar un modelo de video generativo propio; no hay relacion tecnica entre esa via y este servicio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Duracion / resolucion | Referencias multimodales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seedance 2.6 (`seedance-2.6`) | API REST y MCP remoto, pesos cerrados | 4-30 s, hasta 4K | hasta 50 (30 img + 10 video + 10 audio) | MIT en repo de docs; terminos del proveedor para el modelo | Via BeatAPI (pay-as-you-go) |
| Seedance 2.6 Flash (`seedance-2.6-flash`) | API REST y MCP remoto, pesos cerrados | no disponible en detalle (variante ligera) | no disponible en detalle | igual que Seedance 2.6 | Via BeatAPI |
| Seedance 2.5 | API, pesos cerrados (misma familia) | no disponible | no disponible | terminos del proveedor | comparativa editorial en BeatAPI |
| HappyWan | no disponible | no disponible | no disponible | no disponible | comparativa editorial en BeatAPI |
| Muse Video 2 | no disponible | no disponible | no disponible | no disponible | comparativa editorial en BeatAPI |

Los datos de los tres ultimos competidores solo aparecen mencionados como comparativas de blog sin especificaciones numericas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es utilizable como checkpoint de inferencia local pese al pipeline `text-to-video` declarado en Hugging Face.
- La licencia MIT del repositorio aplica al material de documentacion, OpenAPI y configuraciones MCP; no otorga derechos sobre los pesos de ByteDance ni sobre el servicio de API, cuyo uso queda sujeto a los terminos del proveedor.
- El proveedor del servicio descrito (BeatAPI) es un intermediario de terceros, no ByteDance; la continuidad, las condiciones de precio (20 por ciento de descuento de lanzamiento) y los reembolsos son declaraciones del intermediario.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (28 de diciembre de 2026), por lo que se trata de un paquete recien publicado sin validacion independiente.
- No hay datos publicados sobre sesgos demograficos, sesgos culturales o sesgos de representacion del modelo.
- Riesgo de alucinacion visual: no hay evaluaciones independientes de fidelidad, deformaciones anatomicas, coherencia temporal ni artefactos en 4K.
- La ventana de duracion maxima de 30 segundos limita la generacion de piezas largas sin usar `extend` en varias iteraciones, lo que puede introducir inconsistencias acumuladas.
- La cobertura linguistica declarada se limita a ingles, chino, japones y coreano; el rendimiento con prompts en castellano no esta documentado.
- Los ejemplos y demos de la model card estan alojados en el CDN del propio intermediario y la model card aclara que no representan material generado por BeatAPI, sino material de lanzamiento de terceros.
- No se documentan garantias de nivel de servicio, limites de tasa ni politica de retencion de datos de las peticiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aceventure/Seedance-2.6-API
- Pagina de lanzamiento y playground de Seedance 2.6 (BeatAPI): https://beatapi.io/seedance-2.6-api
- Pagina en chino: https://beatapi.io/zh/seedance-2.6-api
- Pagina en japones: https://beatapi.io/ja/seedance-2.6-api
- Pagina en coreano: https://beatapi.io/ko/seedance-2.6-api
- Espacio de desarrollo interactivo en Hugging Face: https://huggingface.co/spaces/beatapi/Seedance-2.6-API-Studio
- Dataset de contratos y benchmarks de la API: https://huggingface.co/datasets/beatapi/seedance-2-6-api-benchmarks
- Biblioteca de prompts (dataset): https://huggingface.co/datasets/karmen-beatapi/seedance-2-6-prompts
- Espacio MCP en vivo: https://huggingface.co/spaces/karmen-beatapi/seedance-2-6-mcp
- Referencia REST oficial de Seedance 2.6: https://beatapi.io/docs/api-reference/video-api/seedance-2-6
- Referencia REST oficial de Seedance 2.6 Flash: https://beatapi.io/docs/api-reference/video-api/seedance-2-6-flash
- Guia de integracion MCP: https://beatapi.io/docs/integrations/mcp
- Agent skill: https://beatapi.io/SKILL.md
- Dashboard de claves API: https://beatapi.io/dashboard/apikeys
- Blog tecnico "What Is Seedance 2.6?": https://beatapi.io/blog/what-is-seedance-2-6
- Comparativa de precios en cinco plataformas: https://beatapi.io/blog/seedance-2-6-api-pricing
- Comparativa Seedance 2.6 vs 2.5: https://beatapi.io/blog/seedance-2-6-vs-seedance-2-5
- Comparativa Seedance 2.6 vs HappyWan: https://beatapi.io/blog/seedance-2-6-vs-happywan
- Comparativa Muse Video 2 vs Seedance 2.6: https://beatapi.io/blog/muse-video-2-vs-seedance-2-6
- Endpoint REST: https://api.beatapi.io/v1/videos/tasks
- Endpoint MCP remoto: https://beatapi.io/mcp
