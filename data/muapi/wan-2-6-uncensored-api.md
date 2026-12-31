# Muapi/Wan-2.6-Uncensored-API

## Resumen

Muapi/Wan-2.6-Uncensored-API no es un modelo con pesos publicados, sino una guia de integracion para un endpoint alojado y de pago de MuAPI. El servicio expone la llamada "Spicy tier" de Wan 2.6, una ruta de generacion de video a partir de imagen (image-to-video) con moderacion de contenido relajada por parte del operador. El repositorio de Hugging Face no contiene checkpoints: solo documentacion, ejemplos de cliente y definiciones de la API.

La relevancia es operativa: permite acceder a un modelo de generacion de video de la familia Wan (desarrollada por Alibaba) sin desplegar infraestructura propia, mediante una clave REST. Se ofrece generacion de clips de 5, 10 o 15 segundos en 720p o 1080p, con audio de guia opcional, encuadre single o multi-shot y expansion de prompt. El precio va de 1 a 4,5 USD por peticion segun resolucion y duracion.

Conviene subrayar la distincion: "uncensored" describe el nivel de filtrado del tier comercial de MuAPI y no un producto oficial de Alibaba; ademas, las solicitudes siguen pasando por moderacion y pueden ser rechazadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio hosted; la model card no describe la arquitectura de Wan 2.6) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un endpoint de generacion de video) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (segun metadatos del repositorio) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el servicio se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible (no se publican pesos; acceso via REST API y servidor MCP) |

## Arquitectura y entrenamiento

La informacion disponible no detalla arquitectura, numero de parametros, datos de entrenamiento ni tecnicas de entrenamiento del modelo Wan 2.6 subyacente. Lo unico documentado es la interfaz: un endpoint `POST /wan2.6-image-to-video-spicy` sobre la base `https://api.muapi.ai/api/v1`, con campos `image_url` (obligatorio), `audio_url`, `prompt`, `negative_prompt`, `resolution` (720p/1080p), `duration` (5/10/15 s), `shot_type` (single/multi), `enable_prompt_expansion` y `seed` (por defecto -1).

Flujo de uso: envio sincrono de la peticion que devuelve un `request_id`, y consulta posterior mediante `GET /predictions/REQUEST_ID/result`. MuAPI expone tambien un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token) y un `openapi.json` para generacion de clientes. La tarifa se consulta en un endpoint `estimate-cost` que puede variar y que suma coste adicional cuando se aportan medios de referencia.

## Capacidades

- Generacion de video a partir de una imagen (image-to-video) con duracion configurable de 5, 10 o 15 segundos.
- Resolucion configurable de 720p o 1080p.
- Generacion guiada por audio opcional (`audio_url`).
- Encuadre single-shot o multi-shot (`shot_type`).
- Expansion automatica del prompt (`enable_prompt_expansion`, por defecto desactivada).
- Control de prompt negativo y semilla (`seed`, por defecto `-1` para aleatorio).
- Integracion con agentes mediante servidor MCP remoto y cliente REST desde Python o curl.
- Capacidades de razonamiento, tool calling generico, codigo o matematicas no aplicables: el endpoint solo produce video.

## Casos de uso

- Prototipado de publicidad con storyboard estatico: se envia una ilustracion clave y se obtienen clips de 5 a 15 segundos en 720p o 1080p para test A/B de conceptos creativos antes de una produccion real.
- Animacion de ilustraciones editoriales: convertir portadas, infografias o arte de blog en breves piezas animadas con control de encuadre multi-shot para distribucion en redes.
- Generacion de contenido con audio sincronizado: el campo `audio_url` permite producir clips donde la accion se guia por una pista musical o voz en off, util para jingles cortos y demos musicales.
- Integracion en pipelines de agentes: el servidor MCP en `https://api.muapi.ai/mcp` permite que un asistente llame al endpoint desde Claude o Cursor sin escribir codigo de red propio.
- Preservacion creativa de imagen de marca: el tier "Spicy" relaja la moderacion estandar de otros servicios, lo que resulta util para proyectos artisticos con desnudo o violencia estilizada no aptos para filtros comerciales por defecto.
- Animacion de personajes para videojuego indie: generar loops breves de 5 segundos con semilla fija (`seed`) para mantener consistencia entre renders y revisar resultados antes de decidir si conviene entrenar un modelo propio.
- Pruebas de concepto de flujos image-to-video antes de dedicar GPUs: al ser un servicio hosteado, permite estimar costes y calidad (`estimate-cost`) sin adquirir hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de FVD, CLIP score, ni metricas comparativas con otros modelos image-to-video en la model card ni en los metadatos del repositorio. Tampoco se documentan latencias objetivo ni throughput.

## Requisitos de hardware

- No requiere GPU propia: el modelo se ejecuta en los servidores de MuAPI y se consume como servicio.
- Cliente: cualquier maquina con acceso HTTPS puede invocar la API via curl o Python (script `generate.py` del repositorio).
- Integracion como agente: requiere un cliente compatible con MCP (Claude Code, Cursor) o cualquier cliente HTTP con soporte de bearer token.
- Coste: entre 1 y 4,5 USD por peticion segun resolucion y duracion; el precio final puede variar y se consulta en `POST /models/wan2.6-image-to-video-spicy/estimate-cost`.
- Latencia: no disponible en la documentacion.

## Comparativa con modelos similares

No disponible. La model card no aporta comparaciones con otros servicios image-to-video (Veo, Kling, Runway, Sora u otros Wan). Lo unico saliente es la propia marca: MuAPI declara que su "Spicy tier" relaja la moderacion respecto a las rutas estandar de Wan 2.6, pero no cuantifica la diferencia.

## Limitaciones y advertencias

- Contenido solo para adultos (18+); el propio autor prohibe contenido sexual con menores y el uso de la imagen de personas reales sin consentimiento.
- Pese al calificativo "uncensored", todas las solicitudes pasan por moderacion y pueden ser rechazadas; "uncensored" describe el tier comercial, no una garantia de contenido irrestricto.
- El repositorio no contiene pesos; la licencia MIT cubre exclusivamente el codigo de ejemplo y no los resultados generados ni el servicio.
- MuAPI es un proveedor independiente: no es una API oficial de Alibaba y no hay vinculo ni respaldo de la casa matriz de Wan.
- Solo se documenta idioma ingles en los metadatos del repositorio; el comportamiento multilingue no esta verificado.
- Dependencia total de un servicio de pago: precios cambian sin aviso (la propia tarifa mostrada esta fechada el 31 de diciembre de 2026), y los medios de referencia pueden encarecer la peticion.
- Sin datos de evaluacion tecnica publicados: no hay forma de verificar fidelidad temporal, coherencia de movimiento o calidad audio-video sin pruebas propias.
- Riesgo de rechazo o perdida de la peticion si se manejan prompts en el limite de las politicas de contenido: los flujos de produccion deben contemplar reintentos y memoria de costes.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Wan-2.6-Uncensored-API
- Pagina del servicio Wan Spicy en MuAPI: https://muapi.ai/wan-spicy
- Playground: https://muapi.ai/playground/wan2.6-image-to-video-spicy
- Obtener clave API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Script de ejemplo Python del repositorio: `generate.py`
- Configuracion MCP para Cursor: `mcp_config.json`
- Especificacion OpenAPI: `openapi.json`
