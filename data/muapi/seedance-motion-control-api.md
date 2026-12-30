# Muapi/Seedance-Motion-Control-API

## Resumen

Muapi/Seedance-Motion-Control-API no es un modelo con pesos publicados, sino una guia de integracion para acceder a la API REST alojada de MuAPI que expone la funcionalidad Seedance Motion Control de ByteDance. El caso de uso principal es el video-to-video: recastear un video de actuacion existente con nuevos interpretes manteniendo la coreografia, el movimiento, el encuadre y la localizacion original, sustituyendo las identidades mediante imagenes de referencia.

El repositorio de Hugging Face no contiene pesos ni artefactos de inferencia (la model card indica explicitamente `inference: false` y que no aloja pesos). Su interes radica en documentar dos endpoints hosted (`seedance-2-motion-control` y `seedance-2.5-motion-control`), precios por peticion, campos de entrada aceptados y un servidor MCP remoto para integracion con agentes. MuAPI es un servicio independiente y no la API oficial de ByteDance; la licencia MIT cubre unicamente el codigo de ejemplo.

La relevancia actual es practica para equipos que necesitan sustituir identidades en video de forma programatica sin desplegar infraestructura de generacion de video, pagando por peticion desde 1,174 USD (calidad basic, 5 s) hasta 10,324 USD (duracion 30 s en la variante 2.5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio de video-to-video accedido por API; no se publica la arquitectura del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada en video: duracion configurable de 4 a 15 s en 2.0 y de 4 a 30 s en 2.5) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; el uso de la API se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible (repositorio sin pesos; integracion por REST y MCP) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura, el numero de parametros, los datos de entrenamiento, el numero de tokens ni el proceso de alineacion del modelo subyacente de Seedance Motion Control. La model card no publica ningun detalle tecnico de la red generativa; unicamente describe la interfaz de servicio.

Lo que si se documenta es la interfaz de inferencia: dos endpoints REST bajo `https://api.muapi.ai/api/v1` (`POST /seedance-2-motion-control` y `POST /seedance-2.5-motion-control`), con un flujo asincrono de envio y consulta (`request_id` y `GET /predictions/REQUEST_ID/result`). El endpoint devuelve el video recasteado preservando automaticamente entorno, movimiento y trabajo de camara, intercambiando las identidades segun las imagenes aportadas. Se ofrece tambien un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token) y una especificacion OpenAPI.

## Capacidades

- Video-to-video con sustitucion de identidad: recasteo de un video de actuacion con nuevos interpretes manteniendo coreografia, blocking y movimiento de camara.
- Preservacion automatica del entorno y la localizacion original del video de referencia.
- Entrada multimodal: un video de referencia (`video_url`, obligatorio) mas una lista de imagenes de personajes (`images_list`), con hasta 9 imagenes en 2.0 y hasta 30 en 2.5.
- Instruccion opcional en texto (`prompt`) para guiar el resultado.
- Control de formato: `aspect_ratio` con valores `21:9`, `16:9`, `4:3`, `1:1`, `3:4` y `9:16` en 2.0; anade `adaptive` y `9:21` en 2.5.
- Control de duracion: 4-15 s en 2.0 y 4-30 s en 2.5.
- Generacion de audio opcional (`generate_audio`, por defecto `false`).
- En 2.5: control de semilla (`seed` de -1 a 4294967295) y opcion `high_bitrate`.
- Integracion con agentes mediante servidor MCP remoto y configuracion para Cursor.
- No se documentan capacidades de razonamiento, codigo, matematicas ni tool calling mas alla del propio acceso via MCP.

## Casos de uso

- Produccion audiovisual con cambio de interprete: sustituir al actor de un video de baile o actuacion por otra persona subiendo el video original y las imagenes de referencia del nuevo interprete, conservando la coreografia y el encuadre sin rodar de nuevo.
- Dobles y cobertura en rodaje: generar versiones alternativas de una escena con un doble o una variante de vestuario a partir de la toma original, reduciendo costes de grabacion.
- Prototipado de anuncios: crear variantes de un anuncio con distintos modelos o personajes manteniendo el movimiento y la localizacion, para test A/B de creatividades.
- Localizacion de contenido audiovisual: adaptar videos de actuacion a distintos perfiles de presentador manteniendo la puesta en escena, con control del `aspect_ratio` para formatos horizontales y verticales.
- Edicion asistida en produccion social: generar clips verticales (`9:16`) a partir de material horizontal conservando el movimiento del sujeto, con duraciones de hasta 30 s en la variante 2.5.
- Automatizacion de pipelines con agentes: invocar el endpoint desde un servidor MCP en flujos de un asistente que gestione la peticion, consulte el `request_id` y descargue el resultado.
- Generacion de storyboards animados: usar un video de referencia de movimiento con imagenes de personajes preliminares para validar secuencias antes de la produccion definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica despliegue local: el repositorio no contiene pesos y la inferencia se realiza en los servidores de MuAPI (`inference: false`).
- No se requiere VRAM local; el cliente solo necesita acceso HTTPS a `https://api.muapi.ai`.
- No hay opciones de despliegue en vLLM, llama.cpp, Ollama o TGI porque no existe un artefacto de modelo descargable.
- Integracion cliente: cualquier entorno con cliente HTTP (se incluye un ejemplo Python `generate.py` con patron submit-and-poll) o un cliente MCP compatible con streamable HTTP.
- Latencia y throughput: no disponibles; el flujo es asincrono mediante `request_id` y consulta posterior de resultado.
- Coste por peticion (lectura del endpoint `estimate-cost` el 30 de diciembre de 2026): `seedance-2-motion-control` desde 1,174 USD (basic, 5 s) hasta 4,624 USD (high, 15 s); `seedance-2.5-motion-control` desde 1,824 USD (5 s) hasta 10,324 USD (30 s). Los precios pueden cambiar y los medios de entrada pueden incrementar el coste.

## Comparativa con modelos similares

| Criterio | Seedance Motion Control (via MuAPI) | Modelos de video-to-video autoalojados (p. ej. familias open source de image/video-to-video) | API oficial de ByteDance |
|---|---|---|---|
| Parametros | no disponible | variable segun modelo | no disponible |
| Contexto / duracion de entrada | 4-15 s (2.0) y 4-30 s (2.5) | variable | no disponible en la informacion |
| Pesos descargables | No | Si, en los modelos open source | No |
| Licencia | MIT solo para el codigo de ejemplo | Segun cada modelo | Terminos del proveedor |
| Coste | Pago por peticion desde 1,174 USD | Coste de GPU propia | No disponible en la informacion |
| Despliegue | API REST y MCP alojados | Local o cloud propia | API del proveedor |

No se dispone de datos de rendimiento comparado que permitan establecer una comparativa cuantitativa; la informacion proporcionada no incluye benchmarks ni modelos comparables concretos con resultados medidos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditarlo; cualquier uso depende de un servicio de terceros.
- MuAPI es un servicio independiente y no la API oficial de ByteDance, por lo que la disponibilidad, los precios y el comportamiento pueden cambiar sin aviso del autor original.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del servicio se rige por los terminos de MuAPI, que no se detallan en la model card.
- No hay informacion publicada sobre sesgos, tasas de alucinacion o fidelidad de la sustitucion de identidad.
- El idioma declarado es unicamente ingles (`en`), lo que limita instrucciones en otros idiomas.
- El coste escala con la duracion y la calidad; una ejecucion de 30 s en la variante 2.5 cuesta 10,324 USD, y los medios de entrada pueden incrementar el importe.
- Riesgo legal y etico en la sustitucion de identidades: la model card exige que las salidas cumplan los terminos de MuAPI y la legislacion aplicable, lo que incluye consentimiento de las personas representadas.
- La informacion de precios esta fechada el 30 de diciembre de 2026 y debe verificarse contra el endpoint `estimate-cost` antes de ejecuciones a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Seedance-Motion-Control-API
- Producto en MuAPI: https://muapi.ai/seedance-motion-control
- Playground: https://muapi.ai/playground/seedance-2-motion-control
- Obtencion de clave API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint base de la API: https://api.muapi.ai/api/v1
- Ejemplo Python: `generate.py` (en el repositorio)
- Configuracion MCP para Cursor: `mcp_config.json` (en el repositorio)
- Especificacion OpenAPI: `openapi.json` (en el repositorio)
