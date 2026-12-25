# eslamalsabah/sound-sticker-bot

## Resumen
`eslamalsabah/sound-sticker-bot` es un repositorio publicado en Hugging Face que no contiene un modelo de aprendizaje automatico, sino el codigo y la imagen Docker de un bot no oficial de WhatsApp para generar stickers animados con audio. El bot recibe un video, GIF, imagen o enlace (YouTube, TikTok, Instagram, Twitter, Facebook), descarga y procesa el contenido y devuelve un sticker WebP animado de 512x512, inferior a 500 KB y con una duracion de 10 segundos, junto con una pista de audio Ogg Opus de los primeros 10 segundos.

El desarrollo corre a cargo del usuario `eslamalsabah`, se apoya en la libreria Baileys para la conexion con WhatsApp Web como dispositivo vinculado y se despliega con Node.js (`npm install` y `npm start`) o mediante Docker. La publicacion data del 25 de diciembre de 2026 y, en el momento de redactar esta ficha, acumula 0 descargas y 0 likes.

Su interes practico es limitado desde el punto de vista de la investigacion en IA: no hay pesos, arquitectura, tokenizador ni proceso de entrenamiento que evaluar. Resulta relevante unicamente como herramienta de automatizacion conversacional y como ejemplo de integracion entre servicios de mensajeria y procesamiento multimedia en un contenedor reproducible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; es un bot de WhatsApp en Node.js con Baileys) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la documentacion del proyecto esta en arabe) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no hay pesos; distribucion como codigo fuente e imagen Docker) |

## Arquitectura y entrenamiento
No hay arquitectura de red neuronal ni proceso de entrenamiento. El proyecto es una aplicacion Node.js que utiliza Baileys para gestionar la sesion de WhatsApp Web como dispositivo vinculado, recibe medios y enlaces, descarga el contenido, extrae un fragmento de audio de los primeros 10 segundos en formato Ogg Opus y renderiza un sticker WebP animado de 512x512 con un limite de 500 KB y 10 segundos de duracion. La cabecera de la model card indica explicitamente que se trata de la fuente de la imagen Docker del bot.

La configuracion se expone mediante variables de entorno: `QR_TOKEN` protege la pagina de codigo QR, `/status` y `/auth.txt`; `PORT` fija el puerto (8080 por defecto); `AUTH_DIR` define la ruta de la sesion (`./auth` por defecto); `AUTH_STATE_B64` permite restaurar la sesion tras reinicios; y `SELF_URL` indica la URL publica de la aplicacion, que el bot consulta en `/healthz` cada cuatro minutos para evitar paradas en alojamientos gratuitos.

## Capacidades
- Generacion de stickers animados WebP a partir de videos, GIF e imagenes.
- Descarga de contenido desde enlaces de YouTube, TikTok, Instagram, Twitter y Facebook y conversion a sticker.
- Extraccion de audio de los primeros 10 segundos en Ogg Opus, formato compatible con los stickers sonoros de WhatsApp.
- Vinculacion mediante codigo QR en `http://localhost:8080/?k=<token>` o `/qr.png?k=<token>`, siguiendo el flujo de WhatsApp en Ajustes, Dispositivos vinculados, Vincular un dispositivo.
- Atencion en chats privados sin comando (basta enviar el medio o el enlace) y en grupos mediante la palabra clave «ستيكر» (sticker), enviada junto al video o como respuesta al video.
- Comando de ayuda («مساعدة») que devuelve la lista de comandos.
- Persistencia de sesion mediante volumen Docker o `AUTH_STATE_B64`, y endpoint `/healthz` para monitorizacion y keep-alive.
- Compatibilidad del audio del sticker con WhatsApp Android 2.26.48.10 o superior.

## Casos de uso
- Creacion rapida de stickers sonoros en chats personales: el usuario envia un video o GIF y recibe en segundos un WebP animado de 512x512 con los primeros 10 segundos de audio, sin necesidad de instalar software de edicion.
- Gestion comunitaria en grupos: con la palabra clave «ستيكر» en la configuracion del grupo, varios miembros pueden convertir videos virales en stickers de forma coordinada y sin salir de WhatsApp.
- Automatizacion de contenido para redes: un Community Manager puede reenviar enlaces de TikTok, Instagram o YouTube al bot y obtener stickers para publicar o reutilizar en historias, reduciendo el tiempo de edicion manual.
- Elaboracion de packs tematicos: partiendo de una coleccion de clips se procesan uno a uno con el bot para generar un conjunto homogeneo de stickers de 500 KB maximo, adecuado para distribuir por mensajeria.
- Pruebas de integracion en entornos de desarrollo: el contenedor Docker permite levantar el bot y validar flujos de descarga, conversion y envio antes de desplegarlo, usando un numero de telefono secundario.
- Despliegue en alojamiento gratuito con keep-alive: la variable `SELF_URL` y las llamadas periodicas a `/healthz` cada cuatro minutos estan pensadas para mantener activa la instancia en plataformas gratuitas de contenedores.
- Uso como base para otros bots multimedia: el esquema de vinculacion por QR con `QR_TOKEN` y la restauracion de sesion mediante `AUTH_STATE_B64` sirven de plantilla para proyectos similares que necesiten un conector de WhatsApp persistente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad, latencia ni tasa de exito de conversiones; la unica referencia de rendimiento son los parametros tecnicos del sticker (512x512, 10 segundos, menos de 500 KB, Ogg Opus para el audio).

## Requisitos de hardware
- No requiere GPU: toda la carga es de descarga, decodificacion de video, extraccion de audio y renderizado de WebP.
- CPU y memoria: los datos concretos de consumo no estan disponibles; el despliegue se plantea como contenedor Docker ligero en alojamientos gratuitos.
- Almacenamiento persistente para la sesion de WhatsApp: volumen Docker `sticker-auth:/app/auth` o ruta configurada en `AUTH_DIR`.
- Red saliente para descargar contenido de YouTube, TikTok, Instagram, Twitter y Facebook.
- Opciones de despliegue: Node.js con `npm install` y `QR_TOKEN=... PORT=8080 npm start`, o Docker con `docker build -t sound-sticker-bot .` y `docker run -d --name stickers -p 8080:8080 -e QR_TOKEN=mysecret -v sticker-auth:/app/auth sound-sticker-bot`.
- Latencia y throughput: no disponibles. La latencia dependera del tiempo de descarga del media y del tiempo de transcodificacion a WebP.
- Cliente compatible: WhatsApp Android 2.26.48.10 o superior para reproducir el audio del sticker.

## Comparativa con modelos similares
| Criterio | sound-sticker-bot | Sticker.ly | Convertidores WebP/FFmpeg autoalojados |
|---|---|---|---|
| Tipo | Bot de WhatsApp con Baileys (Node.js) | Aplicacion movil de terceros | Utilidades de linea de comandos o scripts |
| Funcion principal | Video, GIF o enlace a sticker con audio | Biblioteca y creacion de stickers | Conversion de imagen y video a WebP animado |
| Extraccion de audio (Ogg Opus) | Si, primeros 10 segundos | No documentado | Requiere comando adicional de audio |
| Descarga desde enlace | Si (YouTube, TikTok, Instagram, Twitter, Facebook) | No documentado | No |
| Autenticacion o control de acceso | `QR_TOKEN` y vinculacion por QR | Cuenta en la app | No aplica |
| Licencia | No disponible | Propietaria | Variable segun herramienta |
| Despliegue | Node.js o Docker | App movil | Local |

La comparacion con modelos de IA no procede, porque el repositorio no contiene pesos ni capacidad de inferencia.

## Limitaciones y advertencias
- No es un modelo de IA: no existe arquitectura, tokenizador ni proceso de entrenamiento; la ficha se publica para reflejar fielmente el contenido del repositorio.
- Licencia ausente en la model card: sin licencia explicita no se concede permiso de uso comercial ni de redistribucion; hay que contactar con el autor antes de integrarlo en produccion.
- Bot no oficial basado en Baileys: la model card advierte de que WhatsApp puede banear el numero vinculado, por lo que recomienda emplear un numero secundario.
- La sesion depende de `AUTH_DIR` o `AUTH_STATE_B64`: sin volumen persistente se pierde la vinculacion en cada reinicio.
- Dependencia de servicios externos: las descargas de YouTube, TikTok, Instagram, Twitter y Facebook pueden romperse si cambian sus mecanismos de acceso o de proteccion.
- Proteccion limitada: `QR_TOKEN` es un secreto compartido en la URL; sin HTTPS en produccion el token y la sesion son vulnerables.
- Limitaciones tecnicas del sticker: maximo 10 segundos, 500 KB y 512x512, con Ogg Opus para el audio; contenido de mas duracion o resolucion se recorta o pierde calidad.
- Compatibilidad cliente: el audio del sticker solo funciona en WhatsApp Android 2.26.48.10 o posterior; en versiones anteriores puede no reproducirse.
- Sin datos de rendimiento ni de calidad: no hay metricas de tasa de exito de conversiones, latencia o consumo de memoria.
- Documentacion en arabe: no hay traducciones oficiales a otros idiomas, lo que complica el soporte y el mantenimiento por parte de equipos hispanohablantes.
- Riesgo de abuso: un bot que convierte enlaces en contenido multimedia puede reenviar material sujeto a derechos de autor; el operador debe asumir la responsabilidad legal del uso.

## Enlaces
- Hugging Face: https://huggingface.co/eslamalsabah/sound-sticker-bot
- Repositorio de codigo o commit: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
