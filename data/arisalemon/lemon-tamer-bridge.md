# ArisaLemon/lemon-tamer-bridge

## Resumen

Lemon Tamer Discord Bridge es un Space de Hugging Face publicado por el usuario ArisaLemon el 26 de diciembre de 2026. No es un modelo de lenguajes: es una aplicación Docker (SDK `docker`, puerto 7860) que actúa como puente de presencia de Discord para el servicio Lemon Tamer. Mantiene abierta una conexión WebSocket con el Discord Gateway (intents Guilds, GuildMembers y GuildPresences) y envía instantáneas de presencia a `https://lemon-tamer.bond/api/integrations/discord/presence`.

El repositorio se presenta como una integración de servidor: requiere tres secretos (`DISCORD_BOT_TOKEN`, `DISCORD_GUILD_ID` y `DISCORD_PRESENCE_SECRET`) para autenticarse contra Discord y contra la API de Lemon Tamer. No aporta pesos, tokenizador, arquitectura de red neuronal ni datos de entrenamiento.

Su relevancia es limitada fuera del ecosistema Lemon Tamer: el identificador del repositorio sugiere un modelo, pero la model card describe exclusivamente infraestructura de integración. Toda la información técnica disponible procede de la model card; no hay metadatos de pipeline, idiomas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de ML; es una aplicación Docker que mantiene un WebSocket con Discord Gateway) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de Space con SDK `docker`, sin ficheros de pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado. El Space se despliega con el SDK `docker` de Hugging Face Spaces y expone el puerto 7860. Su función es mantener la conexión persistente con el Discord Gateway WebSocket suscribiéndose a los intents Guilds, GuildMembers y GuildPresences, y reenviar las instantáneas de presencia al endpoint `https://lemon-tamer.bond/api/integrations/discord/presence`.

No hay información sobre datasets, número de tokens, técnicas de alineación (RLHF, DPO) ni innovaciones de inferencia, porque el repositorio no contiene un modelo de lenguajes. Los únicos parámetros de configuración documentados son los tres secretos del Space: `DISCORD_BOT_TOKEN`, `DISCORD_GUILD_ID` y `DISCORD_PRESENCE_SECRET`.

## Capacidades

- Conexión persistente al Discord Gateway WebSocket con los intents Guilds, GuildMembers y GuildPresences.
- Envío periódico o por eventos de instantáneas de presencia de los miembros del guild configurado a la API de Lemon Tamer.
- Autenticación mediante token de bot de Discord y secreto compartido con el backend de Lemon Tamer.
- Despliegue gestionado como Hugging Face Space con SDK Docker en el puerto 7860.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Sincronización de presencia de una comunidad de Discord con Lemon Tamer: el bridge mantiene el WebSocket del Gateway y empuja los cambios de estado (online, idle, dnd, offline) al endpoint del backend, de modo que Lemon Tamer puede mostrar qué miembros están conectados sin que cada cliente haga su propia conexión.
- Panel de actividad de comunidad: el backend puede consumir las instantáneas de presencia para construir dashboards de disponibilidad de miembros por franja horaria.
- Automatizaciones basadas en presencia: disparar notificaciones o tareas cuando un miembro concreto del guild cambia de estado, usando las instantáneas reenviadas a Lemon Tamer.
- Integración de una única fuente de verdad de presencias: al centralizar la conexión en un único Space, se evita abrir múltiples sesiones de bot contra el Gateway y se simplifica la gestión del token.
- Despliegue reproducible en Hugging Face Spaces: el repositorio Docker permite clonar el Space y configurar los tres secretos para levantar una instancia propia del bridge.
- Base para ampliar intents: el código del bridge sirve como punto de partida para añadir otros eventos del Gateway (mensajes, reacciones) y reenviarlos a la misma API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni inferencia de modelo. El Space corre como contenedor Docker con SDK `docker` en el puerto 7860.
- GPU recomendadas: no aplica. La carga de trabajo es una conexión WebSocket persistente y reenvío HTTP, que puede ejecutarse en CPU.
- Cabe en hardware consumer: sí, siempre que se ejecute en un entorno con salida a internet hacia el Gateway de Discord y hacia `lemon-tamer.bond`.
- Opciones de despliegue: Hugging Face Spaces con SDK `docker` (configuración documentada); el contenedor puede replicarse en cualquier entorno que admita Docker y los tres secretos requeridos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguajes ni un modelo de ML, por lo que no existen alternativas comparables en la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- El identificador del repositorio (`lemon-tamer-bridge`) y el nombre público pueden llevar a confundirlo con un modelo de ML; la model card describe únicamente un bridge de Discord.
- No se declara licencia, por lo que no hay autorización explícita para uso comercial ni para redistribución.
- No se declaran idiomas soportados ni otra información de metadatos (pipeline no disponible).
- Sin los secretos `DISCORD_BOT_TOKEN`, `DISCORD_GUILD_ID` y `DISCORD_PRESENCE_SECRET`, el Space no puede autenticarse ni reenviar presencias.
- El bridge depende de la disponibilidad y de los cambios de política de la API de Discord Gateway y del endpoint `https://lemon-tamer.bond/api/integrations/discord/presence`; una modificación de cualquiera de los dos rompe la integración.
- Los intents GuildMembers y GuildPresences requieren permisos privilegiados aprobados por Discord para el bot, lo que es un requisito previo en producción.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-26, sin historial de mantenimiento que permita evaluar su estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ArisaLemon/lemon-tamer-bridge
- Endpoint de presencia de Lemon Tamer: https://lemon-tamer.bond/api/integrations/discord/presence
- Documentación de Discord Gateway: no disponible en la información proporcionada.
