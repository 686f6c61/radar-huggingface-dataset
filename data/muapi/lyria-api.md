# Muapi/Lyria-API

## Resumen

Muapi/Lyria-API es un repositorio de integracion, no un modelo con pesos descargables. Documenta como acceder a los modelos de generacion de musica a partir de texto de Google (Lyria 2, Lyria 3 y Lyria 3 Pro) a traves de la API REST alojada y de pago de MuAPI, un servicio independiente que no es la API oficial de Google. El repositorio incluye ejemplos de codigo, configuracion de MCP y una especificacion OpenAPI bajo licencia MIT, pero no contiene checkpoints ni artefactos de inferencia local.

La propuesta resuelve un problema de integracion: exponer la generacion musical de Lyria mediante una unica clave de API, tres endpoints (`lyria-2`, `lyria-3` y `lyria-3-pro`) y un servidor MCP remoto compatible con clientes como Claude o Cursor. Los precios publicados por peticion son 0,075 USD para `lyria-2`, 0,05 USD para `lyria-3` y 0,1 USD para `lyria-3-pro`, con salidas en MP3 de hasta 30 segundos en los dos primeros casos y hasta tres minutos en la variante Pro.

Es relevante ahora porque permite incorporar generacion musical a agentes y aplicaciones sin gestionar infraestructura de GPU ni pesos, aunque la ficha debe leerse como documentacion de un servicio comercial y no como la de un modelo abierto. No se dispone de datos de arquitectura, parametros ni ventana de contexto de Lyria en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio alojado de generacion de audio a partir de texto; el repositorio no contiene pesos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se documenta que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (no hay inferencia local documentada) |
| Idiomas soportados | Ingles (etiqueta de idioma: `en`) |
| Licencia | MIT para el codigo de ejemplo del repositorio; los terminos del servicio y del modelo se rigen por MuAPI y sus proveedores |
| Formato de pesos | No disponible (el repositorio no aloja pesos; salida del servicio en MP3) |
| Proveedor del modelo | Google (Lyria 2, Lyria 3 y Lyria 3 Pro) |
| Proveedor del servicio | MuAPI (servicio independiente, no oficial de Google) |
| Pipeline | `text-to-audio` |
| Inferencia declarada | `inference: false` |
| Duracion de salida | Hasta 30 segundos en `lyria-2` y `lyria-3`; hasta 3 minutos en `lyria-3-pro` |
| Entrada | Campo `prompt` obligatorio, maximo 2000 caracteres |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras) de los modelos Lyria en la documentacion disponible. Los endpoints descritos corresponden a tres variantes de generacion de musica instrumental a partir de texto: `lyria-2`, `lyria-3` y `lyria-3-pro`, esta ultima presentada como la variante de referencia de Google para composiciones de hasta tres minutos con estilo, estado de animo, instrumentos y estructura especificados en el prompt.

El repositorio documenta unicamente la capa de integracion: una API REST con URL base `https://api.muapi.ai/api/v1`, un patron de envio asincrono con `request_id` y consulta posterior en `/predictions/REQUEST_ID/result`, un servidor MCP remoto en `https://api.muapi.ai/mcp` sobre HTTP con transmision y autenticacion por token bearer, y un fichero `openapi.json` que describe la interfaz. El script `generate.py` implementa el ciclo de envio y sondeo en Python.

## Capacidades

- Generacion de musica instrumental a partir de descripciones textuales de estilo y estado de animo.
- Composicion de piezas de aproximadamente 30 segundos con `lyria-2` y `lyria-3`.
- Composicion de canciones completas de hasta tres minutos con `lyria-3-pro`, incluyendo control de genero, estado de animo, instrumentos y estructura.
- Salida en formato MP3 mediante un flujo asincrono de peticion y recuperacion de resultado.
- Prompts de hasta 2000 caracteres.
- Integracion con agentes mediante un servidor MCP remoto compatible con clientes como Claude o Cursor.
- Consulta de coste previo por peticion mediante el endpoint `estimate-cost`.
- No se documentan capacidades de voz, canto con letra, edicion de audio, entrada de audio de referencia, vision ni tool calling mas alla del propio protocolo MCP.

## Casos de uso

- Jingles y cortinillas de marca: `lyria-3` genera clips de hasta 30 segundos con la musica de fondo y el caracter definidos en el prompt, adecuado para piezas de publicidad corta gestionadas por API desde un CMS.
- Sintonias e intros para podcasts: una unica peticion a `lyria-2` o `lyria-3` con la descripcion del estado de animo y los instrumentos produce el MP3 de intro sin requerir personal de produccion musical.
- Pistas de fondo para videojuegos o aplicaciones interactivas: la llamada por API permite generar variaciones por escena o nivel y almacenar los MP3 resultantes, con control del coste por peticion (0,05 a 0,1 USD).
- Composicion de canciones completas para demos musicales: `lyria-3-pro` admite descripciones de estructura y duracion de hasta tres minutos, util para maquetas y bocetos de arreglos.
- Generacion musical dentro de flujos de agentes: el servidor MCP en `https://api.muapi.ai/mcp` permite que un asistente integrado en Claude o Cursor solicite pistas musicales como una herramienta mas durante una conversacion.
- Automatizacion de bibliotecas de audio bajo demanda: un script en Python como `generate.py` puede enviar lotes de prompts y recuperar resultados de forma asincrona, con verificacion previa de coste mediante `estimate-cost` antes de ejecuciones grandes.
- Integracion en herramientas de creadores de contenido: dar acceso a generacion musical desde un panel propio usando una sola clave de API y la especificacion `openapi.json` para generar clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos publicados son de precio y duracion de salida:

| Endpoint | Precio por peticion por defecto | Duracion de salida |
|---|---|---|
| `lyria-2` | 0,075 USD | Aproximadamente 30 segundos |
| `lyria-3` | 0,05 USD | Hasta 30 segundos |
| `lyria-3-pro` | 0,1 USD | Hasta 3 minutos |

Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar.

## Requisitos de hardware

- VRAM para inferencia: no aplica en el cliente; la inferencia se ejecuta en la infraestructura de MuAPI. El cliente solo necesita conectividad HTTP a `api.muapi.ai`.
- GPU recomendadas: no disponibles, porque no se ofrece despliegue local ni se publican pesos.
- Ejecucion en GPU de consumo: no aplica; no hay artefactos para ejecutar en local.
- Opciones de despliegue del cliente: cualquier entorno con acceso HTTPS, el script Python `generate.py`, `curl` para los endpoints REST y clientes MCP compatibles con HTTP con transmision y token bearer (por ejemplo, Claude o Cursor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el flujo es asincrono con `request_id` y consulta posterior del resultado.
- Requisitos de red y seguridad: clave de API en la cabecera `x-api-key` para REST o en la cabecera `Authorization: Bearer` para MCP.

## Comparativa con modelos similares

No hay datos de arquitectura ni de rendimiento de Lyria en la informacion proporcionada, y no se han documentado modelos comparables. La tabla recoge unicamente lo que si esta disponible en el repositorio.

| Aspecto | Lyria via MuAPI (`lyria-2` / `lyria-3` / `lyria-3-pro`) | Modelos de generacion musical locales | API oficial de Google |
|---|---|---|---|
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No disponible (prompt de hasta 2000 caracteres) | No disponible | No disponible |
| Duracion de salida | 30 s / 30 s / hasta 3 min | No disponible | No disponible |
| Licencia | MIT para el codigo de ejemplo; servicio de pago | No disponible | No disponible |
| Disponibilidad | API REST y MCP a traves de MuAPI | No disponible | No disponible en el repositorio; MuAPI declara no ser la API oficial |
| Precio | 0,075 / 0,05 / 0,1 USD por peticion | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni admite inferencia local: `inference: false`. No es posible desplegar Lyria a partir de este repositorio.
- MuAPI es un servicio independiente y no la API oficial de Google; los terminos, la disponibilidad y la continuidad del servicio dependen de MuAPI y de sus proveedores.
- El servicio es de pago. Los precios pueden cambiar y determinadas entradas, como medios de referencia, pueden incrementar el coste; debe consultarse `estimate-cost` antes de ejecuciones grandes.
- La licencia MIT cubre solo el codigo de ejemplo; el uso de las salidas y del servicio se rige por los terminos de MuAPI y la legislacion aplicable, segun indica la propia documentacion.
- El idioma documentado es exclusivamente ingles, si bien los prompts se aceptan como texto libre de hasta 2000 caracteres.
- No se documentan mecanismos de control de calidad musical, deteccion de contenido ni filtros de derechos de autor; la responsabilidad sobre las salidas recae en el usuario.
- La generacion es asincrona: la respuesta inmediata es un `request_id` y el MP3 debe recuperarse mediante una consulta posterior, por lo que los flujos de produccion deben gestionar sondeo y reintentos.
- No hay informacion publicada sobre sesgos, tasas de alucinacion o fidelidad al prompt en la documentacion proporcionada.
- Riesgo operativo por dependencia de un tercero: sin SLA, cuotas de peticiones ni limites de concurrencia documentados en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Lyria-API
- Lyria en MuAPI: https://muapi.ai/lyria
- Playground de Lyria 2: https://muapi.ai/playground/lyria-2
- Obtencion de clave de API: https://muapi.ai/access-keys
- URL base de la API REST: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Ficheros del repositorio citados en la model card: `generate.py`, `mcp_config.json`, `openapi.json`
