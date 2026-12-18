# ammar-bassam-video/pydiscord-mcp-server

## Resumen

`pydiscord-mcp-server` no es un modelo de lenguaje, sino un servidor MCP (Model Context Protocol) escrito en Python que expone 88 herramientas para leer y gestionar Discord a traves de una unica conexion de bot compartida por proceso. Lo publica el usuario `ammar-bassam-video` en Hugging Face, aunque el proyecto se distribuye como repositorio de codigo con despliegue via Docker Compose, no como pesos de red neuronal.

El servidor escucha en `http://localhost:8085/mcp` mediante transporte Streamable HTTP y cubre mensajes, busqueda, hilos, foros, encuestas, miembros, roles, moderacion, canales, permisos, eventos, integraciones y mensajes directos opcionales. Su relevancia actual radica en que permite que varios asistentes de IA compartan un mismo bot de Discord sin multiplicar conexiones ni exponer el token del bot a los clientes, algo util en arquitecturas de agentes con multiples herramientas.

La seguridad es un pilar del diseno: exige un bearer token (`MCP_AUTH_TOKEN`) de 32 o mas caracteres para cualquier interfaz no loopback, aplica rate limiting (120 peticiones por minuto por direccion de cliente) y bloquea con `429` tras 10 fallos en una ventana de 300 segundos. El proyecto se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; es un servidor MCP en Python) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la documentacion incluye una guia rapida en arabe) |
| Licencia | MIT |
| Formato de pesos | no disponible (se distribuye como codigo fuente y contenedor Docker) |

## Arquitectura y entrenamiento

No aplica: `pydiscord-mcp-server` es un componente de infraestructura, no un modelo entrenado. Su arquitectura es la de un servidor HTTP que implementa el protocolo MCP sobre transporte Streamable HTTP, con un unico proceso y un unico worker para mantener una sola conexion de bot con Discord. Expone 88 herramientas agrupadas por dominio (mensajes, busqueda, hilos, foros, encuestas, miembros, roles, moderacion, canales, permisos, eventos, integraciones y mensajes directos opcionales).

El servidor incorpora middleware de autenticacion que envuelve toda la aplicacion, de modo que cualquier peticion a `/mcp` con cualquier metodo HTTP requiere `Authorization: Bearer <MCP_AUTH_TOKEN>`, incluidas rutas desconocidas o variantes de escritura. Solo los endpoints de salud (`/health/live` y `/health/ready`) son publicos. La configuracion se gestiona mediante variables de entorno que sobrescriben `.env`, con opciones para lista blanca de guilds (`DISCORD_ALLOWED_GUILD_IDS`), intents de contenido de mensajes y miembros, habilitacion de mensajes directos, hosts permitidos y saltos de proxy confiable (`MCP_TRUSTED_PROXY_HOPS`). El despliegue recomendado es Docker Compose, publicando el servicio solo en `127.0.0.1`, con guias para HTTPS mediante Caddy o Cloudflare Tunnel.

## Capacidades

- Gestion de mensajes de Discord: lectura, envio y operaciones sobre mensajes existentes.
- Busqueda dentro de guilds y canales.
- Gestion de hilos y foros.
- Creacion y gestion de encuestas.
- Consulta y administracion de miembros, roles y permisos.
- Herramientas de moderacion.
- Gestion de canales y sus permisos asociados.
- Consulta de eventos e integraciones del servidor.
- Mensajes directos opcionales, desactivados por defecto (`DISCORD_ENABLE_DMS=false`).
- Comparticion de una unica conexion de bot entre multiples asistentes MCP dentro del mismo proceso.
- Autenticacion por bearer token, rate limiting y bloqueo tras fallos repetidos.
- Endpoints de salud para orquestacion (`/health/live`, `/health/ready`).
- Resultados de herramientas en JSON estructurado.

## Casos de uso

- Asistentes de IA con acceso a Discord: varios clientes MCP pueden conectarse al mismo servidor y operar sobre el mismo bot sin duplicar conexiones ni compartir el token del bot, lo que simplifica el despliegue en entornos con varios agentes.
- Moderacion automatizada de comunidades: un agente puede usar las herramientas de moderacion, roles y permisos para aplicar acciones sobre miembros y canales, con la lista blanca de guilds como restriccion de alcance.
- Busqueda y recuperacion de informacion en servidores: las herramientas de busqueda y lectura de mensajes permiten construir flujos de preguntas y respuestas sobre el historial de un guild, respetando el intent de contenido de mensajes.
- Gestion de foros y hilos: automatizacion de creacion, seguimiento y organizacion de hilos y foros mediante los 88 tools expuestos.
- Encuestas y recogida de opinion: creacion y gestion de encuestas desde un asistente, util para procesos de decision en comunidades grandes.
- Integracion en pipelines de agentes con MCP: al usar Streamable HTTP y resultados JSON estructurados, el servidor encaja en arquitecturas donde un orquestador invoca herramientas remotas con autenticacion bearer.
- Despliegue seguro detras de proxy: con las guias de Caddy o Cloudflare Tunnel y `MCP_TRUSTED_PROXY_HOPS=1`, se puede exponer el servidor fuera de localhost manteniendo autenticacion obligatoria y rate limiting.
- Monitorizacion y health checks: los endpoints `/health/live` y `/health/ready` permiten integrar el servidor en sistemas de orquestacion que comprueban el estado del proceso y de la conexion del bot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No es un modelo de lenguaje, por lo que no requiere VRAM ni GPU.
- Se ejecuta como proceso Python o contenedor Docker; los requisitos de CPU y memoria no se detallan en la informacion disponible.
- Despliegue recomendado mediante Docker Compose, con el servicio publicado en `127.0.0.1` por defecto.
- Debe ejecutarse una sola instancia con un solo worker para mantener una unica conexion de bot.
- Opciones de despliegue: Docker Compose (documentado), con guias para HTTPS mediante Caddy o Cloudflare Tunnel.
- Latencia y throughput: no disponibles; el rate limit por defecto es de 120 peticiones por minuto por direccion de cliente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros servidores MCP de Discord con los que comparar parametros, contexto, rendimiento o disponibilidad.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni razonamiento; su funcion es exponer herramientas de Discord via MCP.
- La lista blanca de guilds (`DISCORD_ALLOWED_GUILD_IDS`) es la restriccion de acceso real; el guild por defecto (`DISCORD_GUILD_ID`) es solo una conveniencia y no restringe el acceso.
- Las herramientas de mensajes directos estan desactivadas por defecto y, cuando se activan, requieren un guild permitido y una comprobacion de que el destinatario es miembro de ese guild.
- Los intents de contenido de mensajes y de miembros estan desactivados por defecto y deben habilitarse tambien en el Discord Developer Portal.
- Se debe usar una cuenta de bot, nunca un token de usuario.
- El servidor se niega a arrancar sin autenticacion en interfaces de red no loopback.
- El token del bot permanece en el servidor; los clientes solo necesitan el token MCP.
- La jerarquia de roles y las sobrescrituras de permisos de canales e hilos de Discord siguen aplicandose; se recomienda no conceder Administrator por defecto.
- Abrir `/mcp` en un navegador no constituye una inicializacion MCP; se requiere un cliente MCP con transporte Streamable HTTP.
- La documentacion advierte de leer `SECURITY.md` antes de exponer el servidor y de seguir `DEPLOYMENT.md` para HTTPS.
- No se dispone de datos sobre sesgos, alucinacion o limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/ammar-bassam-video/pydiscord-mcp-server
- Discord Developer Portal (mencionado en la documentacion): https://discord.com/developers/applications
- Documentacion de herramientas: `docs/tools.md` (referenciada en la model card)
- Guia rapida en arabe: `docs/ar-quickstart.md` (referenciada en la model card)
- Seguridad: `SECURITY.md` (referenciado en la model card)
- Despliegue: `DEPLOYMENT.md` (referenciado en la model card)
- Licencia: `LICENSE` (MIT, referenciada en la model card)
