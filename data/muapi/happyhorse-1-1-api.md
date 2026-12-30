# Muapi/HappyHorse-1.1-API

## Resumen

HappyHorse 1.1 API es un repositorio de integracion, no un modelo con pesos publicados. Sirve como guia para invocar el modelo de generacion de video HappyHorse 1.1 de Alibaba a traves de la API REST alojada de MuAPI, un servicio independiente y de pago que no constituye la API oficial de Alibaba. El repositorio incluye ejemplos de codigo, configuracion de MCP, especificacion OpenAPI y tarifas, pero no contiene pesos del modelo.

El modelo subyacente cubre cuatro tareas de generacion y edicion de video: texto a video, imagen a video, referencia a video (condicionado por entre 1 y 9 imagenes) y edicion de video mediante instrucciones en lenguaje natural. Admite resoluciones de 720p y 1080p, duraciones de 3 a 15 segundos y relaciones de aspecto 16:9, 9:16, 1:1, 4:3 y 3:4.

Su relevancia practica reside en la exposicion de un modelo de video cerrado mediante una API gestionada con precios por peticion desde 0,14 USD, con soporte de MCP para integrarlo en agentes y clientes como Claude o Cursor. La licencia MIT del repositorio cubre unicamente el codigo de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio alojado, sin pesos publicados) |
| Idiomas soportados | en |
| Licencia | MIT (solo el codigo de ejemplo del repositorio) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

Datos adicionales del servicio:

| Parametro | Valor |
|---|---|
| Pipeline | text-to-video |
| Proveedor del modelo | Alibaba (via API de terceros de MuAPI) |
| Resoluciones | 720p, 1080p |
| Duracion | 3 a 15 segundos (por defecto 5) |
| Relaciones de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4 (por defecto 16:9) |
| Endpoints | text-to-video, image-to-video, reference-to-video, video-edit |
| Precio | desde 0,14 USD por peticion (video-edit 720p) |
| URL base | https://api.muapi.ai/api/v1 |
| Servidor MCP | https://api.muapi.ai/mcp (streamable HTTP, bearer token) |

## Arquitectura y entrenamiento

No se ha publicado ningun dato sobre la arquitectura del modelo HappyHorse 1.1 en la informacion disponible: no consta el tipo de red, el numero de parametros, los datos de entrenamiento, el uso de RLHF o DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El repositorio describe unicamente la capa de acceso. MuAPI expone cuatro rutas REST bajo la URL base indicada: `POST /happy-horse-1.1-text-to-video`, `POST /happy-horse-1.1-image-to-video`, `POST /happy-horse-1.1-reference-to-video` y `POST /happy-horse-1.1-video-edit`. El consumo es asincrono: se envia la peticion, se obtiene un `request_id` y se consulta el resultado en `GET /predictions/REQUEST_ID/result`. El campo `estimate-cost` permite consultar el coste antes de una ejecucion masiva.

## Capacidades

- Generacion de video a partir de texto con control de relacion de aspecto, duracion (3 a 15 segundos) y resolucion (720p o 1080p).
- Generacion de video a partir de una imagen fija (imagen a video), con `prompt` opcional.
- Generacion de video condicionada por entre 1 y 9 imagenes de referencia mas un prompt de texto.
- Edicion de video mediante instrucciones en lenguaje natural, con hasta 5 imagenes de referencia opcionales.
- Control de semilla (`seed`, rango 0 a 2147483647) en los endpoints de referencia a video y edicion de video, para reproducibilidad.
- Ajuste de audio en edicion de video mediante `audio_setting` con valores `auto` u `origin`.
- Integracion con agentes mediante servidor MCP remoto (transporte streamable HTTP con token bearer), compatible con clientes como Claude y Cursor.
- Consumo desde CLI con `curl` o desde Python mediante un flujo de envio y sondeo (`generate.py`).
- Descripcion de la API en formato OpenAPI (`openapi.json`).

## Casos de uso

- Prototipado rapido de clips publicitarios: el endpoint de texto a video genera tomas de 5 a 15 segundos en 720p o 1080p con relacion de aspecto 16:9 o 9:16, adecuado para probar conceptos antes de una produccion final.
- Animacion de material fotografico: el endpoint de imagen a video convierte una imagen fija en un plano animado, util para redes sociales o presentaciones a partir de fotografia de producto.
- Consistencia de personaje con referencias: el endpoint de referencia a video acepta hasta 9 imagenes, lo que permite mantener un personaje o producto en varios planos condicionados por las mismas referencias.
- Edicion de video existente sin re-render completo: el endpoint de edicion de video aplica instrucciones en lenguaje natural sobre un video de entrada, con hasta 5 imagenes de referencia y control de audio, y es la opcion mas economica (0,14 USD en 720p).
- Automatizacion dentro de agentes: al exponerse como servidor MCP en https://api.muapi.ai/mcp, un agente puede invocar la generacion de video como una herramienta mas, encadenando prompt, referencia y edicion en un flujo multi-paso.
- Generacion de variantes con semilla fija: el campo `seed` permite reproducir o variar sistematicamente una misma generacion en los endpoints de referencia a video y edicion de video, util para comparativas de prompts.
- Integracion en pipelines internos: la API REST con clave `x-api-key` y el modelo asincrono de `request_id` permiten encolar generaciones desde un backend y recuperar resultados con sondeo.
- Control de costes previo a ejecuciones masivas: el endpoint `estimate-cost` devuelve el precio para una combinacion de resolucion y duracion, lo que permite presupuestar antes de lanzar lotes de peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica hardware local para el modelo: HappyHorse 1.1 se consume como servicio alojado y el repositorio no contiene pesos.
- No se requiere VRAM ni GPU para el cliente; basta con conectividad HTTP a https://api.muapi.ai.
- Despliegue: llamadas REST directas con `curl`, script Python de envio y sondeo (`generate.py`), o exposicion como herramienta MCP en clientes compatibles (Claude, Cursor) mediante `mcp_config.json`.
- Latencia y throughput: no disponible; el flujo es asincrono (envio, `request_id` y consulta posterior del resultado).
- Coste como sustituto del hardware: por peticion, 0,7 USD (720p, 5 s), 2,1 USD (720p, 15 s), 0,9 USD (1080p, 5 s), 2,7 USD (1080p, 15 s) en texto a video, imagen a video y referencia a video; 0,14 USD (720p) y 0,18 USD (1080p) en edicion de video. Precios leidos del endpoint `estimate-cost` el 30 de diciembre de 2026 y sujetos a cambios.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de otros modelos de generacion de video ni resultados comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; es una guia de integracion de una API de pago y alojada.
- MuAPI es un servicio independiente y no la API oficial de Alibaba; la disponibilidad, el comportamiento del modelo y los precios dependen de MuAPI.
- La licencia MIT del repositorio cubre solo el codigo de ejemplo, no el modelo subyacente ni su uso comercial, cuyas condiciones no constan.
- Los precios pueden cambiar y las entradas como medios de referencia pueden incrementar el coste; conviene consultar `estimate-cost` antes de lotes grandes.
- Las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable.
- Idioma declarado: solo ingles (`en`).
- No hay informacion sobre sesgos, riesgo de alucinacion ni calidad de generacion del modelo subyacente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion publica.
- No se dispone de informacion sobre limites de tasa, politicas de retencion de datos o disponibilidad del servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/HappyHorse-1.1-API
- Pagina del modelo en MuAPI: https://muapi.ai/happyhorse-1.1
- Playground de texto a video: https://muapi.ai/playground/happy-horse-1.1-text-to-video
- Obtencion de clave API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/happy-horse-1.1-text-to-video/estimate-cost
