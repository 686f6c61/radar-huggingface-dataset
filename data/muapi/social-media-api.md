# Muapi/Social-Media-API

## Resumen

Muapi/Social-Media-API no es un modelo de inteligencia artificial, sino un repositorio de integracion que documenta el acceso a una API REST alojada y de pago operada por Muapi. El repositorio no contiene pesos, checkpoints ni codigo de inferencia: incluye guias de uso, ejemplos de peticiones curl y Python, y definiciones OpenAPI para publicar contenido en redes sociales como X (Twitter), TikTok, YouTube, Facebook, LinkedIn, Instagram, Pinterest y Threads.

El problema que resuelve es la gestion unificada de publicaciones multiplataforma: en lugar de integrar los SDK y flujos OAuth de cada red por separado, el desarrollador utiliza una unica clave (`MUAPI_API_KEY`) contra una URL base comun (`https://api.muapi.ai/api/v1`) con endpoints especificos por plataforma (`/x-publish`, `/tiktok-publish`, `/youtube-publish`, etc.). Tambien ofrece un servidor MCP remoto (streamable HTTP con bearer token) para que agentes y asistentes basados en modelos puedan invocar estas acciones.

Su relevancia actual radica en que ejemplifica un patron creciente en el ecosistema: repositorios publicados en Hugging Face que actuan como "tarjetas de integracion" de servicios de terceros (en este caso, un servicio independiente que no es la API oficial de los fabricantes de modelos). No hay arquitectura de red neuronal, parametros ni ventana de contexto que evaluar; lo relevante es la superficie de API, el modelo de precios por uso y las limitaciones propias de la automatizacion de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; no es un modelo de IA, es un repositorio de integracion de una API REST |
| Parametros totales | No disponible (no contiene pesos de modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos que cuantizar) |
| Idiomas soportados | Ingles (`en`) segun los metadatos del repositorio |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | No disponible; el repositorio no contiene pesos (`safetensors`, GGUF u otros) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento: el repositorio contiene documentacion, un script Python de ejemplo (`generate.py`), una configuracion MCP (`mcp_config.json`) y una especificacion OpenAPI (`openapi.json`). El "componente" tecnico es una API REST con URL base `https://api.muapi.ai/api/v1`, autenticada mediante la cabecera `x-api-key`, y un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token).

El flujo de uso documentado es asincrono: se envia una peticion `POST` a un endpoint (por ejemplo, `/x-publish`), se obtiene un `request_id` y se consulta el resultado en `/predictions/{request_id}/result`. Los endpoints cubren publicacion de video e imagen en X, TikTok, Threads, YouTube, Facebook, LinkedIn, Instagram Business y Pinterest, ademas de operaciones de gestion en YouTube (`/youtube-set-thumbnail` y `/youtube-update-metadata`). Cada endpoint define campos obligatorios y opcionales propios, como `account_id` (obligatorio en todos), `media_url`, `caption`, `placement` (`reels`, `stories`, `timeline`), `privacy_level` o `privacy`, `category_id` de YouTube, y banderas especificas como `allow_comment`, `allow_duet`, `allow_stitch`, `is_ai_generated`, `share_to_feed` o `made_for_kids`.

## Capacidades

- Publicacion de videos e imagenes en X (Twitter) mediante `POST /x-publish`, con control de `reply_settings` (`everyone`, `subscribers`, `mentioned`) y caption opcional.
- Subida y publicacion de video en TikTok con `privacy_level`, control de comentarios, duetos y stitches, y marca de contenido generado por IA (`is_ai_generated`).
- Publicacion en Threads con seleccion de `placement` (`reels` o `timeline`).
- Subida de video a YouTube con titulo, descripcion, tags, privacidad (`public`, `private`, `unlisted`), `category_id` y `made_for_kids`.
- Edicion posterior en YouTube: sustitucion de miniatura (`/youtube-set-thumbnail`) y actualizacion de metadatos (`/youtube-update-metadata`).
- Publicacion en Facebook Page con `placement` entre `reels`, `stories` y `timeline`.
- Publicacion en LinkedIn (perfil o pagina) con media y caption.
- Publicacion en Instagram Business (`placement` entre `reels`, `stories` y `timeline`, `share_to_feed`, `cover_url`, `thumb_offset`).
- Publicacion de Pines en Pinterest con `board_id` y `link` opcionales.
- Soporte de MCP remoto para invocacion desde agentes y clientes compatibles (por ejemplo, Claude o Cursor), con configuracion por transporte HTTP y bearer token.
- Consumo mediante peticiones HTTP estandar (`curl`) o scripting en Python con patron submit-and-poll.

## Casos de uso

- Gestion centralizada de calendario editorial: un unico programador envía cada pieza a varias plataformas llamando a los distintos endpoints con la misma `account_id`, evitando implementar integraciones OAuth multiplataforma.
- Pipeline de contenido generado por IA: un script produce video o imagen, lo sube a una URL publica y llama a `/tiktok-publish` con `is_ai_generated: true` o a `/youtube-publish` con metadatos completos, manteniendo consistencia en la publicacion.
- Automatizacion por agentes mediante MCP: un asistente configurado contra `https://api.muapi.ai/mcp` puede encadenar pasos (generar contenido, publicarlo y actualizar metadatos) en conversacion, sin logica HTTP ad-hoc.
- Post-produccion programatica en YouTube: tras subir un video, actualizar titulo, descripcion, tags y privacidad con `/youtube-update-metadata` y establecer la miniatura con `/youtube-set-thumbnail` desde el mismo flujo.
- Publicacion multi-formato por red: enviar el mismo asset como `reels`, `stories` o `timeline` segun la red usando el campo `placement` de cada endpoint, sin reescribir la logica de integracion.
- Campanas gestionadas por agencias: mantener varias cuentas conectadas e identificar cada una con `account_id` en un unico panel de control, con resultados consultables via `/predictions/{request_id}/result`.
- Distribucion de pines promocionales: publicar imagenes con `board_id` y `link` en Pinterest para enlazar a landings, reutilizando el mismo proceso submit-and-poll.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene modelos evaluables; cualquier metrica de rendimiento corresponderia a la latencia y disponibilidad de la API de Muapi, que no se documentan en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica; la inferencia y el procesamiento se ejecutan en servidores de Muapi, no en el cliente.
- GPU: no aplica para el consumidor; no se documentan requisitos de servidor de ningun tipo.
- Ejecucion en GPU de consumo: no aplica, ya que no hay pesos locales que cargar.
- Despliegue: cliente HTTP estandar (`curl`), script Python de ejemplo (`generate.py`) o cliente MCP compatible con streamable HTTP. No aplica `vLLM`, `llama.cpp`, `Ollama`, `TGI` ni formatos GGUF/safetensors.
- Latencia y throughput: no disponibles; el flujo documentado es asincrono (envio, `request_id` y consulta posterior), sin cifras de tiempos publicadas.
- Requisitos de red y credenciales: acceso a `https://api.muapi.ai`, clave de API (`MUAPI_API_KEY`) y cuentas de las redes conectadas.

## Comparativa con modelos similares

| Aspecto | Muapi Social-Media-API | APIs oficiales de cada plataforma (X, TikTok, YouTube, etc.) | Pasarelas unificadas de publicacion social |
|---|---|---|---|
| Tipo | API REST de terceros + repositorio de integracion | SDK/API REST propietarias por plataforma | API REST de terceros (categoria) |
| Parametros | No aplica | No aplica | No aplica |
| Contexto | No aplica | No aplica | No aplica |
| Cobertura | 8 redes con endpoints de publicacion y gestion en YouTube | Una sola plataforma por API | Variable segun proveedor; no disponible |
| Licencia del repositorio | MIT (solo codigo de ejemplo) | Terminos propios de cada plataforma | No disponible |
| Precio | Pago por uso, segun la pagina de precios | Politicas propias por plataforma | No disponible |
| Disponibilidad | Publicado el 30-12-2026 en Hugging Face, con 0 descargas y 0 likes | Amplia y documentada por cada fabricante | No disponible |

No se dispone de datos objetivo para comparar latencia, limites de tasa ni calidad de integracion con respecto a las alternativas, por lo que la comparativa se limita a cobertura funcional y modelo de licencia.

## Limitaciones y advertencias

- No es un modelo de IA: el repositorio no contiene pesos, no se puede ejecutar en local y no tiene capacidades de generacion, razonamiento ni vision.
- El servicio es de pago y externo: Muapi factura por uso, y las tarifas no estan detalladas en la informacion disponible.
- Muapi es un servicio independiente y no la API oficial de los fabricantes de modelos; la estabilidad, limites de tasa y politicas dependen del tercero.
- La licencia MIT solo cubre el codigo de ejemplo; no habilita el uso gratuito del servicio ni exime del cumplimiento de los terminos de cada red social.
- La automatizacion de publicaciones puede incumplir las politicas de la plataforma de destino (etiquetado de contenido IA, requisitos de cuenta Business o Page, permisos de marca); el autor indica que los resultados deben seguir los terminos de Muapi y la legislacion aplicable.
- Dependencia de cuentas conectadas: la mayoria de endpoints exige `account_id` previo y, en Instagram, una cuenta Business; la disponibilidad de las redes y sus campos puede cambiar sin aviso.
- Documentacion limitada en el propio repositorio: solo se cubre el idioma ingles y no se detallan cupos, limites de tamano de media ni manejo de errores.
- Repositorio recien publicado y sin traccion (0 descargas, 0 likes): escaso contraste de la comunidad sobre su fiabilidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Social-Media-API
- Social Media on MuAPI: https://muapi.ai/social-media-api
- Playground: https://muapi.ai/playground/x-publish
- Obtener clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- URL base de la API: https://api.muapi.ai/api/v1
- Script de ejemplo: `generate.py` (en el repositorio)
- Configuracion de Cursor: `mcp_config.json` (en el repositorio)
- Especificacion OpenAPI: `openapi.json` (en el repositorio)
