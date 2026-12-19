# Khalidsattam/sawalif

## Resumen

Sawalif (سوالف) es un repositorio publicado en Hugging Face bajo el identificador `Khalidsattam/sawalif` que, segun su model card, no contiene un modelo de lenguaje sino una plataforma web de juegos sociales en arabe para grupos ("juegos de sobremesa y diwania"). El proyecto se distribuye como sitio estatico HTML, CSS y JavaScript sin paso de compilacion, alojado en Hugging Face Spaces con SDK `static`, e incluye juegos como "صولة" (farol), "أقرب رقم" (numero mas cercano), "مين فينا؟" (quien de nosotros), "الجاسوس" (el espia), cartas de preguntas, memoria 3D, dados 3D y ruleta 3D.

La relevancia tecnica del repositorio no reside en capacidades de IA, sino en su arquitectura de juego multijugador ligero: salas con codigo de cuatro caracteres, comunicacion mediante un broker MQTT publico sin servidor propio, autenticacion por nombre sin correo ni contrasena, imagenes de perfil procesadas en cliente (recorte cuadrado y compresion a 256 px y 72 px) y mecanismos de seguridad de sesion como token secreto por jugador, heartbeat cada 3,5 s, expulsion automatica por desconexion y limitacion de tasa de mensajes.

No se dispone de informacion sobre arquitectura de red neuronal, parametros, contexto, cuantizacion ni licencia, por lo que todos esos campos se marcan como no disponibles. Cualquier evaluacion como modelo de IA debe considerar que la model card describe una aplicacion web, no pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio describe una aplicacion web estatica, no un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la interfaz y el contenido del proyecto estan en arabe) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el contenido son ficheros HTML, CSS y JavaScript) |

## Arquitectura y entrenamiento

El repositorio no documenta ningun proceso de entrenamiento ni arquitectura de modelo. Segun la model card, el proyecto es un sitio estatico con la siguiente organizacion de ficheros: `index.html`, `assets/css/style.css`, `assets/css/ornaments.css`, `assets/vendor/mqtt.min.js`, `js/config.js`, `js/core.js`, `js/sound.js`, `js/data.js`, `js/data-plus.js`, `js/ornaments.js`, `js/online.js`, `js/local.js`, `js/local-engines.js`, `js/games3d.js`, `js/online-host.js`, `js/online-ui.js`, `js/account.js` y `js/app.js`.

La capa multijugador se apoya en MQTT sobre un broker publico, con el anfitrion como autoridad de estado y puntuaciones. La seguridad de sesion incluye un token secreto por jugador verificado en cada accion, heartbeat de 3,5 s con expulsion automatica, mensajes de ultima voluntad MQTT (Last Will), evento `pagehide` para salida inmediata, fijacion de la identidad del anfitrion desde el primer estado, saneamiento completo del estado recibido por red (nombres, colores, imagenes, puntos, fases, preguntas y opciones) para prevenir inyeccion, y limites de tasa y tamano de mensajes. El audio se genera en tiempo real con WebAudio, incluyendo efectos y musica de fondo. No se indica nada sobre decodificacion especulativa, atencion lineal ni tecnicas equivalentes.

## Capacidades

- Juegos multijugador en linea y en modo local ("diwania") para grupos: صولة, أقرب رقم, مين فينا؟, تحدي المعرفة, الجاسوس, بطاقات سوالف, memoria 3D, dados 3D y ruleta de la fortuna 3D.
- Salas en linea mediante codigo de cuatro caracteres o enlace de invitacion (`?room=CODE`).
- Gestion de cuentas por nombre sin correo ni contrasena, con persistencia local en el dispositivo.
- Subida y procesamiento de imagen de perfil en cliente (JPG, PNG y WebP, limite de 8 MB, recorte cuadrado y compresion a 256 px y 72 px).
- Estadisticas e insignias de jugador (partidas, victorias, puntos y siete logros).
- Seguridad de sesion: token secreto por jugador, heartbeat, expulsion automatica y expulsion manual por el anfitrion.
- Generacion de efectos de sonido y musica de fondo con WebAudio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Reuniones sociales presenciales: el modo "diwania" permite proyectar o compartir el sitio en una pantalla y jugar en grupo sin instalar nada, usando el navegador como unica dependencia.
- Fiestas remotas con amigos: el anfitrion crea una sala con codigo de cuatro caracteres y los demas se unen desde sus dispositivos a traves del enlace `?room=CODE`, sin registro previo obligatorio.
- Comunidades y grupos de chat en arabe: el banco de preguntas ampliado (`js/data-plus.js`, con mas de 1000 preguntas adicionales segun la model card) permite sesiones de trivia y juegos de farol con contenido en arabe.
- Educacion y dinamicas de aula: el juego "تحدي المعرفة" y las cartas de preguntas pueden usarse como actividad de repaso o rompehielos en grupos reducidos.
- Demostracion tecnica de arquitectura sin backend: el proyecto sirve como ejemplo de aplicacion multijugador sobre MQTT publico con autoridad en el anfitrion y saneamiento de estado, util para estudiar patrones de seguridad en clientes web.
- Integracion en portales de ocio: al ser un sitio estatico sin paso de compilacion, puede desplegarse en cualquier hosting de ficheros estaticos o en Hugging Face Spaces con SDK `static`.
- Prototipado de juegos 3D ligeros: los modulos `js/games3d.js` (memoria, dados y ruleta) sirven como base para experimentar con animaciones y mecanicas 3D en navegador sin frameworks pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el proyecto no contiene pesos de modelo.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: sitio estatico servido por cualquier servidor HTTP; la model card indica alojamiento en Hugging Face Spaces con SDK `static`.
- Dependencias en cliente: navegador con JavaScript, WebAudio y conexion a un broker MQTT publico para el modo en linea (`assets/vendor/mqtt.min.js`).
- Latencia y throughput: no disponibles; dependen del broker MQTT publico y de la red de los jugadores. El heartbeat se emite cada 3,5 s.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos o proyectos comparables con los que contrastar parametros, contexto, rendimiento, licencia o disponibilidad.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA; la model card describe una aplicacion web de juegos. No debe evaluarse como modelo de lenguaje.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El modo en linea depende de un broker MQTT publico sin servidor propio, lo que introduce dependencia de terceros y posibles limites de disponibilidad o de trafico.
- El anfitrion es la autoridad de estado; si se desconecta, la partida en linea puede verse afectada.
- La autenticacion por nombre sin contrasena no ofrece garantias de identidad fuertes; la propia model card indica que el codigo antiguo de cuentas con correo, contrasena PBKDF2, WebAuthn y Google existe en `js/account.js` solo por compatibilidad.
- El contenido y la interfaz estan en arabe; no se documenta soporte multilingue.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad, al no tratarse de un modelo generativo.
- No se especifica el proceso de publicacion de imagenes de perfil mas alla del procesamiento en cliente; conviene revisar el tratamiento de datos antes de un uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Khalidsattam/sawalif
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
