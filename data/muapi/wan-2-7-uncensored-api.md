# Muapi/Wan-2.7-Uncensored-API

## Resumen

Muapi/Wan-2.7-Uncensored-API no es un modelo con pesos descargables, sino una guia de integracion para un servicio de API alojado y de pago gestionado por MuAPI. El endpoint `wan2.7-image-to-video-spicy` expone una ruta de generacion de video a partir de imagen (image-to-video) basada en la familia Wan 2.7 de Alibaba, con una capa de moderacion de contenido relajada que el proveedor denomina "Spicy" o "Uncensored". El repositorio de Hugging Face no contiene checkpoints: solo documenta endpoints, precios, campos de peticion, ejemplo de codigo y configuracion MCP.

El modelo resuelve la animacion de una imagen fija hacia un clip de video de alta movimiento, con duraciones de 5, 10 o 15 segundos, resoluciones de 720p o 1080p, generacion guiada por audio opcional, encuadre de plano unico o multiplano y expansion automatica de prompt. Es relevante ahora porque permite acceso a una variante de Wan 2.7 sin necesidad de infraestructura GPU propia, a traves de una API REST con autenticacion por clave y un servidor MCP remoto compatible con clientes como Claude o Cursor.

La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no los pesos ni el servicio. El acceso es de pago por peticion (desde 1 USD por un clip de 5 segundos en 720p) y esta restringido a mayores de 18 anos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no publica pesos ni detalles de arquitectura; el pipeline declarado es image-to-video) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (servicio alojado; no se ofrece descarga de pesos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el servicio se rige por los terminos de MuAPI) |
| Formato de pesos | No disponible (no hay pesos en el repositorio; acceso via API REST y MCP) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, el volumen de datos de entrenamiento ni el proceso de ajuste (RLHF, DPO u otros) en la documentacion disponible. El repositorio se limita a declarar el pipeline `image-to-video` y a describir la interfaz del servicio: un endpoint REST `POST /wan2.7-image-to-video-spicy` bajo la URL base `https://api.muapi.ai/api/v1`, con un endpoint auxiliar `estimate-cost` para consultar el coste antes de lanzar peticiones.

Las unicas innovaciones tecnicas documentadas son funcionalidades de la interfaz de generacion: generacion guiada por audio mediante el campo `audio_url`, seleccion entre encuadre de plano unico (`single`) o multiplano (`multi`), expansion de prompt activable con `enable_prompt_expansion`, prompt negativo y control de semilla (`seed`, por defecto -1). El servicio tambien expone un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y autenticacion por token bearer.

## Capacidades

- Generacion de video a partir de imagen (image-to-video): anima una imagen fija de entrada en clips de 5, 10 o 15 segundos.
- Resoluciones de salida de 720p y 1080p.
- Generacion guiada por audio opcional mediante el campo `audio_url`.
- Encuadre de plano unico o multiplano (`shot_type`: `single` o `multi`).
- Expansion automatica de prompt (`enable_prompt_expansion`, desactivada por defecto).
- Soporte de prompt positivo y prompt negativo para controlar el contenido generado.
- Control de reproducibilidad mediante semilla (`seed`, valor por defecto -1).
- Integracion mediante API REST con clave `x-api-key` y patron de envio y sondeo por `request_id`.
- Integracion mediante servidor MCP remoto (HTTP streamable, bearer token), con configuracion documentada para Claude y Cursor.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, vision, matematicas ni generacion de codigo; el modelo es exclusivamente de sintesis de video.

## Casos de uso

- Prototipado rapido de video publicitario: animar una imagen de producto con un prompt descriptivo y obtener un clip de 5 a 15 segundos en 720p o 1080p sin infraestructura GPU, pagando entre 1 y 4,5 USD por peticion segun resolucion y duracion.
- Generacion de clips musicales con audio guiado: pasar un `audio_url` junto con la imagen de partida para alinear el movimiento del video con la pista, usando el modo `single` o `multi` segun se necesite un plano continuo o varios.
- Creacion de contenido para redes sociales a partir de fotogramas fijos: convertir una ilustracion o fotografia en un clip corto de alto movimiento, con la opcion de expansion de prompt para enriquecer descripciones breves.
- Integracion en flujos de agentes mediante MCP: conectar el servidor `https://api.muapi.ai/mcp` a un cliente compatible (Claude, Cursor) para que un agente genere clips a partir de imagenes dentro de una conversacion, usando el mismo patron de envio y sondeo por `request_id`.
- Automatizacion de pipelines de contenido con estimacion de coste previa: consultar `POST /models/wan2.7-image-to-video-spicy/estimate-cost` antes de ejecutar lotes grandes para presupuestar segun resolucion y duracion.
- Exploracion creativa con contenido para adultos: el nivel "Spicy" relaja la moderacion respecto a las rutas estandar, orientado a creadores mayores de 18 anos que trabajan con material no apto para todo publico, siempre sujeto a terminos de servicio y legislacion aplicable.
- Demostraciones en playground: validar prompts, prompts negativos y ajustes de plano en el playground de MuAPI antes de integrar la llamada en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware local: el servicio es una API alojada gestionada por MuAPI y el repositorio no distribuye pesos.
- No aplica VRAM estimada para inferencia, ya que la generacion se ejecuta en la infraestructura del proveedor.
- No aplica seleccion de GPU (A100, H100, RTX 4090 u otras); el cliente solo necesita conectividad HTTPS hacia `api.muapi.ai`.
- Opciones de despliegue: llamadas REST directas con `curl` o el script `generate.py` incluido en el repositorio, o conexion a traves del servidor MCP remoto (`https://api.muapi.ai/mcp`, HTTP streamable con bearer token).
- Latencia y throughput: no disponibles. El patron documentado es asincrono (envio de peticion que devuelve `request_id` y sondeo del endpoint `/predictions/REQUEST_ID/result`).
- Coste por peticion: 1 USD (720p, 5 s), 2 USD (720p, 10 s), 3 USD (720p, 15 s), 1,5 USD (1080p, 5 s), 3 USD (1080p, 10 s) y 4,5 USD (1080p, 15 s), segun la lectura del endpoint `estimate-cost` del 31 de diciembre de 2026. Los precios pueden cambiar y las entradas de referencia pueden incrementar el coste.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| Muapi/Wan-2.7-Uncensored-API (Wan 2.7 Spicy via MuAPI) | API REST y MCP de pago, sin pesos | No disponible | No disponible | MIT solo para el codigo de ejemplo; servicio bajo terminos de MuAPI | Moderacion relajada; 720p/1080p; 5, 10 y 15 s; audio opcional; desde 1 USD por peticion |
| Rutas estandar de Wan 2.7 en MuAPI | API REST de pago | No disponible | No disponible | Terminos de MuAPI | Misma familia Wan 2.7 con moderacion no relajada; datos concretos de precio y limites no disponibles en esta informacion |
| Modelos image-to-video autoalojados comparables | Descarga de pesos | No disponible | No disponible | No disponible | No hay datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento |

No se dispone de datos de benchmarks ni de especificaciones tecnicas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo; cualquier evaluacion tecnica depende del servicio de MuAPI.
- "Uncensored" describe un nivel de moderacion relajada, no la ausencia de moderacion: las peticiones pueden seguir siendo rechazadas por el sistema de moderacion del proveedor.
- Uso restringido a mayores de 18 anos. Se prohibe estrictamente el contenido sexual con menores, asi como representar a personas reales en contenido sexual o usar la imagen de alguien sin consentimiento.
- Licencia MIT limitada al codigo de ejemplo; el uso del servicio se rige por los terminos de MuAPI y por la legislacion aplicable, no por la licencia MIT.
- Precios sujetos a cambio y a incrementos por entradas de referencia; conviene consultar `estimate-cost` antes de ejecutar lotes grandes.
- El servicio es de terceros y no es la API oficial de Alibaba; MuAPI es un proveedor independiente.
- Idioma declarado: unicamente ingles (`en`); el rendimiento en otros idiomas no esta documentado.
- No hay informacion sobre sesgos, tasas de alucinacion, limites de contexto ni latencias, por lo que no se pueden ofrecer garantias cuantitativas para produccion.
- La documentacion de la API no detalla politicas de retencion de datos, privacidad de las imagenes y audios enviados ni regimen de propiedad del contenido generado; deben revisarse los terminos de MuAPI antes de usarlo en produccion.
- Contenido generado en la categoria "not-for-all-audiences": puede no ser apto para distribucion en plataformas con politicas de contenido estrictas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Wan-2.7-Uncensored-API
- Pagina del servicio Wan 2.7 Uncensored en MuAPI: https://muapi.ai/wan-spicy
- Playground de image-to-video Spicy: https://muapi.ai/playground/wan2.7-image-to-video-spicy
- Claves de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- URL base de la API REST: https://api.muapi.ai/api/v1
- Archivos en el repositorio: `generate.py` (envio y sondeo), `mcp_config.json` (configuracion para Cursor), `openapi.json` (especificacion OpenAPI)
