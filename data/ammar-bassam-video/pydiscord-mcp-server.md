# ammar-bassam-video/pydiscord-mcp-server

## Resumen

`pydiscord-mcp-server` no es un modelo de lenguaje, sino un servidor MCP (Model Context Protocol) escrito en Python que permite a varios asistentes de IA leer y gestionar Discord a traves de una unica conexion de bot compartida por proceso. Expone 89 herramientas sobre Streamable HTTP en `http://localhost:8085/mcp`, cubriendo mensajes, busqueda, hilos, foros, encuestas, miembros, roles, moderacion, canales, permisos, eventos, integraciones y mensajes directos opcionales.

Su relevancia practica radica en que desacopla el token del bot de Discord de los clientes MCP: el token permanece en el servidor y los clientes solo necesitan un bearer token (`MCP_AUTH_TOKEN`). Ademas, el propio bot puede responder en Discord cuando se le menciona, invocando las mismas herramientas a traves de un proveedor de IA intercambiable con fallback automatico.

La ficha se redacta a partir de la informacion disponible en la model card del repositorio; al tratarse de una herramienta y no de un modelo, muchos campos de especificaciones de modelo no aplican y se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Servidor MCP en Python sobre Streamable HTTP (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible; la documentacion incluye una guia rapida en arabe (`docs/ar-quickstart.md`) |
| Licencia | MIT |
| Formato de pesos | no disponible (no aplica; se distribuye como codigo fuente y contenedor Docker) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Herramientas expuestas | 89 |
| Endpoint MCP | `/mcp` (Streamable HTTP, requiere bearer token) |
| Endpoints de salud | `/health/live` (200), `/health/ready` (200 o 503) |
| Puerto por defecto | 8085 |
| Autenticacion | `MCP_AUTH_TOKEN` obligatorio, 32+ caracteres |
| Rate limit | `MCP_AUTH_RATE_LIMIT_PER_MINUTE`, 120 por direccion cliente por defecto |
| Bloqueo por fallos | `MCP_AUTH_MAX_FAILURES` = 10; ventana `MCP_AUTH_FAILURE_WINDOW_SECONDS` = 300 |
| Despliegue | Docker Compose, un unico proceso y un unico worker |

## Arquitectura y entrenamiento

El proyecto es un servidor MCP que mantiene una unica conexion de bot de Discord por proceso y la expone como herramientas estructuradas con resultados JSON. La comprobacion de autenticacion se ejecuta en un middleware que envuelve toda la aplicacion, de modo que cualquier ruta desconocida o variante de escritura tambien queda rechazada; solo los dos endpoints de salud son publicos. El servidor se niega a arrancar sin autenticacion si `MCP_HOST` no es loopback.

La configuracion se realiza mediante variables de entorno que sobrescriben `.env`: `DISCORD_TOKEN`, `DISCORD_GUILD_ID`, `DISCORD_ALLOWED_GUILD_IDS` (lista JSON de IDs; sin definir permite todos los guilds accesibles, `[]` deniega todos), intents de contenido de mensajes y de miembros (desactivados por defecto), `DISCORD_ENABLE_DMS` (desactivado por defecto), `MCP_HOST`, `MCP_PORT`, `MCP_AUTH_TOKEN`, limites de rate y `MCP_TRUSTED_PROXY_HOPS` (0 por defecto; 1 solo detras de un proxy de confianza para respetar `X-Forwarded-For`). El `DISCORD_GUILD_ID` por defecto es una comodidad, no una restriccion de acceso: la restriccion real es la allowlist. Las herramientas privadas exigen ademas un guild permitido seleccionado y una comprobacion fresca de que el destinatario es miembro de ese guild.

No hay datos de entrenamiento ni de ajuste, al no tratarse de un modelo entrenado.

## Capacidades

- Gestion de mensajes de Discord: lectura, envio y operaciones sobre mensajes.
- Busqueda dentro de Discord.
- Gestion de hilos y foros.
- Encuestas (polls).
- Gestion de miembros y roles.
- Herramientas de moderacion.
- Gestion de canales y permisos.
- Eventos e integraciones.
- Mensajes directos opcionales, previa activacion de `DISCORD_ENABLE_DMS`.
- Respuesta automatica en Discord cuando se menciona al bot, invocando las mismas herramientas mediante un proveedor de IA intercambiable con fallback automatico.
- Transporte Streamable HTTP con resultados JSON estructurados.
- Autenticacion por bearer token, rate limiting y bloqueo tras fallos repetidos.
- Endpoints de salud para orquestacion (`/health/live`, `/health/ready`).
- Documentacion de despliegue con HTTPS mediante Caddy o Cloudflare Tunnel.

## Casos de uso

- Asistentes de IA con acceso a Discord: varios clientes MCP pueden conectarse al mismo servidor y compartir una unica conexion de bot, evitando multiples sesiones y conflictos de token. Adecuado porque el token de Discord nunca sale del servidor.
- Moderacion automatizada de comunidades: un agente puede invocar las herramientas de moderacion, roles y permisos para aplicar acciones sobre miembros y canales, respetando la jerarquia de roles y los overrides de canal e hilo de Discord.
- Busqueda y recuperacion de informacion en servidores: las herramientas de busqueda y lectura de mensajes permiten construir flujos de consulta sobre el historial de un guild, con la allowlist de guilds como frontera de acceso.
- Gestion de foros e hilos: creacion y seguimiento de hilos y publicaciones de foro desde un asistente, util para equipos que coordinan soporte o incidencias dentro de Discord.
- Encuestas y recogida de opinion: publicacion y gestion de encuestas mediante las herramientas de polls, por ejemplo para decisiones de comunidad o retrospectivas.
- Bot conversacional con IA: al mencionar al bot en Discord, este responde invocando las mismas herramientas a traves de un proveedor de IA intercambiable con fallback, lo que permite cambiar de proveedor sin tocar la integracion con Discord.
- Despliegue detras de proxy con HTTPS: la documentacion cubre Caddy y Cloudflare Tunnel, con `MCP_TRUSTED_PROXY_HOPS=1` para honorar `X-Forwarded-For` cuando hay exactamente un proxy de confianza.
- Integracion en infraestructura contenerizada: el endpoint `/health/ready` devuelve 200 cuando el bot esta conectado y 503 cuando no, lo que permite usarlo como sonda de readiness en Docker Compose o Kubernetes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU: es un servidor Python, no un modelo de inferencia.
- Despliegue recomendado mediante Docker con Compose (`docker compose up -d --build`).
- Debe ejecutarse una unica instancia con un unico worker para mantener una sola conexion de bot.
- Compose publica el servicio solo en `127.0.0.1`; para exponerlo se documenta HTTPS con Caddy o Cloudflare Tunnel.
- El fichero `.env` queda excluido de Git y del contexto de build de Docker.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros servidores MCP de Discord con los que comparar parametros, alcance de herramientas o licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona por si mismo; la respuesta conversacional depende de un proveedor de IA externo configurado.
- El servidor se niega a arrancar sin autenticacion en interfaces de red no loopback; exponerlo requiere `MCP_AUTH_TOKEN` de 32 o mas caracteres.
- Los intents de contenido de mensajes y de miembros estan desactivados por defecto y deben habilitarse tambien en el Discord Developer Portal.
- Los mensajes directos estan desactivados por defecto (`DISCORD_ENABLE_DMS=false`); las herramientas privadas exigen ademas un guild permitido y verificacion de membresia del destinatario.
- El `DISCORD_GUILD_ID` por defecto no restringe el acceso; la restriccion efectiva es `DISCORD_ALLOWED_GUILD_IDS`.
- Debe usarse una cuenta de bot, nunca un token de usuario.
- Se recomienda no conceder el permiso Administrator por defecto; la jerarquia de roles y los overrides de canal e hilo siguen aplicandose.
- El limite de rate por defecto es de 120 peticiones por minuto y direccion cliente, con bloqueo de 300 segundos tras 10 fallos de autenticacion.
- `MCP_TRUSTED_PROXY_HOPS` debe fijarse a 1 solo cuando haya exactamente un proxy de confianza; en otro caso `X-Forwarded-For` no debe considerarse fiable.
- La licencia MIT permite uso, modificacion y redistribucion, incluido uso comercial, conservando los avisos de copyright y licencia.
- No hay datos publicados de rendimiento, latencia ni benchmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ammar-bassam-video/pydiscord-mcp-server
- Catalogo detallado de herramientas: `docs/tools.md` (referenciado en la model card)
- Documentacion del chat del bot: `docs/chat.md`
- Guia de seguridad: `SECURITY.md`
- Guia de despliegue: `DEPLOYMENT.md`
- Guia rapida en arabe: `docs/ar-quickstart.md`
- Ejemplo de configuracion: `.env.example`
- Portal de desarrolladores de Discord: https://discord.com/developers/applications
