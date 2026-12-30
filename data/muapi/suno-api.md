# Muapi/Suno-API

## Resumen
Suno API es un repositorio de Hugging Face que no contiene pesos de modelo, sino una guia de integracion para acceder a la API REST alojada de MuAPI, que a su vez expone los modelos de generacion musical de Suno. MuAPI es un servicio independiente y no la API oficial de Suno; el repositorio actua como capa de acceso unificado con una unica clave de API.

El paquete cubre cuatro endpoints: creacion de musica a partir de texto (con voces, letra e instrumentacion), extension de pistas preservando el estilo original, remezcla de audio manteniendo la melodia y generacion de letras. Los precios publicados son de 0,1 USD por peticion en los tres endpoints de audio y 0,003 USD en el de letras.

Es relevante para desarrolladores que necesitan generar audio musical de forma programatica sin desplegar ni entrenar modelos propios: la API admite seleccion entre varios modelos de Suno (desde V3_5 hasta V6_1_WILD), control de duracion, peso de estilo, genero vocal y acceso mediante MCP para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (API alojada; no se publican detalles del modelo subyacente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (solo cubre el codigo de ejemplo; no los pesos ni el servicio) |
| Formato de pesos | No disponible: el repositorio no contiene pesos |

## Arquitectura y entrenamiento
El repositorio no documenta arquitectura, datos de entrenamiento ni proceso de ajuste del modelo subyacente de Suno. Lo que si detalla es la interfaz de servicio: una API REST con URL base `https://api.muapi.ai/api/v1`, autenticacion mediante cabecera `x-api-key`, patron asincrono de envio y consulta (`request_id` y endpoint `/predictions/REQUEST_ID/result`), y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP en streaming y token bearer.

Los endpoints aceptan parametros de control como `style`, `model` (V3_5, V4, V4_5, V4_5PLUS, V4_5ALL, V5, V5_5, V6, V6_MINI, V6_WILD, V6_1, V6_1_WILD; por defecto V6), `duration` entre 10 y 360 segundos, `vocal_gender`, `style_weight`, `weirdness_constraint` y `audio_weight` en rango 0 a 1, ademas de listas de hasta 10 audios y 1 video de referencia. Tambien existe una llamada `estimate-cost` para consultar el coste antes de ejecutar lotes grandes.

## Capacidades
- Generacion de musica completa a partir de texto: voces, letra e instrumentacion a partir de una descripcion de estilo o estado de animo.
- Generacion de letras de canciones mediante el endpoint `suno-generate-lyrics`.
- Extension de pistas de audio preservando el estilo original, con punto de continuacion configurable (`continue_at`).
- Remezcla de audio hacia un nuevo estilo manteniendo la melodia original.
- Control de parametros creativos: peso de estilo, restriccion de rareza, peso de audio, genero vocal y etiquetas negativas.
- Referencias multimodales: hasta 10 audios y 1 video como entrada.
- Personas de estilo o de voz (`style_persona`, `voice_persona`).
- Integracion con agentes mediante servidor MCP remoto y especificacion OpenAPI incluida.
- Modo instrumental o con voz, con duraciones de 10 a 360 segundos.
- Soporte de texto a texto para la generacion de letras.

## Casos de uso
- Generacion de bandas sonoras para contenido audiovisual: un pipeline puede llamar a `suno-create-music` con un estilo y duracion concretos para producir pistas de fondo de 10 a 360 segundos, y usar `suno-extend-music` cuando se necesite una pista mas larga sin cortes de estilo.
- Produccion musical asistida: compositores pueden generar borradores con letra e instrumentacion en segundos, ajustando `style_weight` y `weirdness_constraint` para explorar variantes creativas antes de grabar.
- Aplicaciones de karaoke o letras personalizadas: `suno-generate-lyrics` a 0,003 USD por peticion resulta adecuado para generar letras a gran escala y combinarlas despues con `suno-create-music`.
- Remezclas bajo demanda en plataformas de audio: `suno-remix-music` permite subir una pista existente y obtener una version en otro estilo manteniendo la melodia, util para catalogos musicales o funciones de usuario.
- Agentes conversacionales con capacidad musical: el servidor MCP en `https://api.muapi.ai/mcp` permite que un agente como Claude o Cursor invoque la generacion de musica dentro de un flujo de conversacion sin implementar el cliente HTTP manualmente.
- Prototipado rapido de ideas musicales para publicidad: con un coste de 0,1 USD por peticion, un equipo puede generar decenas de variantes de un jingle con distintos estilos, generos vocales y duraciones y seleccionar la mejor.
- Automatizacion de contenido para redes: combinando generacion de letras y creacion de pista con referencias de audio, se pueden producir piezas tematicas alineadas con un estilo de marca.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No aplica: el modelo se consume como API alojada; no requiere VRAM ni GPU propia.
- El cliente solo necesita conectividad HTTPS hacia `https://api.muapi.ai`.
- Opciones de despliegue del lado cliente: llamadas REST con `curl` o Python (script `generate.py` incluido), o conexion mediante MCP desde clientes compatibles como Claude o Cursor usando `mcp_config.json`.
- Latencia y throughput: no disponibles. El patron es asincrono (envio y posterior consulta de resultado mediante `request_id`).
- Coste por uso: 0,1 USD por peticion en `suno-create-music`, `suno-extend-music` y `suno-remix-music`; 0,003 USD en `suno-generate-lyrics`. Las entradas de referencia multimedia pueden incrementar el coste; se recomienda consultar `estimate-cost` antes de ejecuciones grandes.

## Comparativa con modelos similares

| Aspecto | Muapi/Suno-API | Modelos TTS/audio open source autoalojados | API oficial de Suno |
|---|---|---|---|
| Tipo de acceso | API REST alojada por tercero | Pesos descargables, ejecucion local | API oficial del proveedor |
| Pesos incluidos | No | Si | No |
| Coste | 0,1 USD/peticion (audio); 0,003 USD (letras) | Coste de GPU propia | No disponible en la informacion |
| Generacion de musica completa con voz | Si | No disponible en la informacion | Si |
| Licencia | MIT solo para el codigo de ejemplo | Variable segun modelo | No disponible |
| Soporte MCP | Si | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias
- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditar su arquitectura o datos de entrenamiento.
- MuAPI es un servicio independiente y no la API oficial de Suno; la disponibilidad, los precios y los modelos soportados pueden cambiar sin aviso.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del servicio esta sujeto a los terminos de MuAPI y a la legislacion aplicable.
- Los precios indicados se consultaron el 30 de diciembre de 2026 y pueden variar; las entradas de referencia multimedia pueden encarecer las peticiones.
- El idioma declarado es ingles; no hay informacion sobre calidad en otros idiomas.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de calidad del audio.
- El uso de audio y video de referencia requiere disponer de los derechos correspondientes.
- La generacion de letras y musica con voces puede implicar derechos de autor y derechos de imagen o voz; conviene revisar el cumplimiento legal antes de uso comercial.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/Suno-API
- Suno en MuAPI: https://muapi.ai/suno
- Playground: https://muapi.ai/playground/suno-create-music
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/suno-api
- Servidor MCP: https://api.muapi.ai/mcp
- Especificacion OpenAPI: openapi.json (incluido en el repositorio)
