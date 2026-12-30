# Muapi/ElevenLabs-API

## Resumen

Muapi/ElevenLabs-API no es un modelo de pesos abiertos, sino una guia de integracion para acceder a los modelos de sintesis de voz de ElevenLabs a traves de la API REST alojada de MuAPI. El repositorio de Hugging Face no contiene pesos: incluye ejemplos de codigo, configuracion de MCP y una especificacion OpenAPI para consumir cuatro endpoints de texto a voz (Eleven v4, v4 Turbo, TTS Turbo 2.5 y Text To Dialogue V3).

El problema que resuelve es el acceso unificado a varios modelos de ElevenLabs con una sola clave y un esquema de facturacion por uso. Es relevante ahora porque la generacion de audio con calidad de estudio se ha convertido en una pieza habitual de pipelines de contenido (audiolibros, voces en off, publicidad, audio de aplicaciones) y porque la exposicion via MCP (Model Context Protocol) permite que agentes LLM invoquen la sintesis de voz como una herramienta mas.

Conviene subrayar que MuAPI es un servicio independiente y no la API oficial de ElevenLabs. La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio de API alojada; no se publica la arquitectura interna de los modelos) |
| Parametros totales | no disponible (no se distribuyen pesos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; limites de entrada por endpoint: 2.000 caracteres en `elevenlabs-v4`, 5.000 en `elevenlabs-v4-turbo`, sin limite documentado en `elevenlabs-tts-turbo-2-5` y `elevenlabs-text-to-dialogue-v3` |
| Tipos de cuantizacion | no disponible (inferencia remota) |
| Idiomas soportados | Ingles en la metadata del repositorio; `elevenlabs-text-to-dialogue-v3` acepta 70+ codigos de idioma; `elevenlabs-tts-turbo-2-5` acepta `en`, `fr`, `de`, `ja`, `vi`, `hu`, `no` |
| Licencia | MIT (solo el codigo de ejemplo; el servicio es de pago y se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible; salida en MP3 con calidad de estudio |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura, datos de entrenamiento, tecnicas de alineacion ni innovaciones tecnicas de los modelos subyacentes. Se trata de una capa de integracion: la API base es `https://api.muapi.ai/api/v1` y el flujo de invocacion es asincrono de tipo submit-and-poll, con un `POST` al endpoint correspondiente que devuelve un `request_id` y una consulta posterior a `/predictions/REQUEST_ID/result`.

Los cuatro endpoints disponibles son: `POST /elevenlabs-v4` (voz unica expresiva, hasta 2.000 caracteres, voces `voice_daniel` y `voice_liam`), `POST /elevenlabs-v4-turbo` (menor latencia y coste, hasta 5.000 caracteres), `POST /elevenlabs-tts-turbo-2-5` (con parametros ajustables `stability`, `similarity_boost`, `speed` y `language_code`, y `voice_id` por defecto `21m00Tcm4TlvDq8ikWAM`) y `POST /elevenlabs-text-to-dialogue-v3` (generacion de dialogos multilingues). El servicio se expone tambien via MCP remoto en `https://api.muapi.ai/mcp` (HTTP con streaming y token bearer).

## Capacidades

- Generacion de texto a voz en un solo hablante con salida MP3 de calidad de estudio.
- Generacion de dialogos multilingues con la variante Text To Dialogue V3.
- Control de expresividad mediante parametros de `stability` y `similarity_boost`, y control de velocidad (`speed`).
- Seleccion de voz mediante `voice_id` (dos voces en v4 y v4 Turbo; identificador por defecto y parametrizable en TTS Turbo 2.5).
- Acceso programatico por REST con clave de API y sondeo asincrono de resultados.
- Integracion con agentes y entornos de desarrollo mediante servidor MCP remoto (compatible con Claude y Cursor), lo que permite uso como herramienta de llamada a funcion.
- Disponibilidad de especificacion OpenAPI (`openapi.json`) para generacion de clientes.
- No dispone de capacidades de vision, reconocimiento de audio ni generacion de musica segun la documentacion proporcionada.

## Casos de uso

- Locuciones para audiolibros y contenido editorial: `elevenlabs-v4` admite hasta 2.000 caracteres por peticion, una longitud adecuada para capitulos cortos o fragmentos por parrafo, con una sola voz narrativa consistente.
- Narracion masiva y voces en off para publicidad: `elevenlabs-v4-turbo` amplia el limite a 5.000 caracteres y reduce latencia y coste, lo que encaja en lotes de anuncios o guiones completos.
- Audio in-app y avisos dinamicos: la API REST permite generar clips bajo demanda desde el backend de la aplicacion y cachear los MP3 resultantes.
- Generacion de dialogos para doblaje, ficcion sonora o formacion: `elevenlabs-text-to-dialogue-v3` produce conversaciones con varios turnos en mas de 70 idiomas, util para escenas con interlocutores distintos.
- Agentes de voz y asistentes conversacionales: la integracion MCP (`https://api.muapi.ai/mcp`) permite que un agente LLM genere locuciones como accion intermedia en un flujo multi-paso, por ejemplo para responder al usuario con audio.
- Prototipado rapido de herramientas de audio: el playground y el script `generate.py` de submit-and-poll permiten validar voces, idiomas y parametros de expresividad antes de integrar en produccion.
- Pruebas de accesibilidad y lectura de contenidos: conversion de articulos o documentacion a voz para consumir en movilidad, usando los parametros de velocidad de TTS Turbo 2.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere VRAM ni GPU local: la inferencia se ejecuta en la infraestructura de MuAPI y el cliente solo necesita conectividad HTTPS.
- No hay despliegue de pesos disponible; por tanto, no aplica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Despliegue del cliente: cualquier entorno con acceso a `https://api.muapi.ai/api/v1` y una variable `MUAPI_API_KEY`; se proporciona ejemplo en `curl` y en Python (`generate.py`).
- La integracion como herramienta se puede configurar en clientes MCP con `claude mcp add --transport http muapi https://api.muapi.ai/mcp --header "Authorization: Bearer $MUAPI_API_KEY"` o mediante `mcp_config.json` para Cursor.
- Latencia y throughput no disponibles de forma numerica; la arquitectura es asincrona (envio y sondeo de `request_id`), y el endpoint `elevenlabs-v4-turbo` se describe como de menor latencia y coste que v4.
- El coste no es de hardware sino de consumo: la facturacion es por uso segun la tarifa vigente de MuAPI.

## Comparativa con modelos similares

| Criterio | Muapi/ElevenLabs-API | API oficial de ElevenLabs | Modelos TTS abiertos autoalojados |
|---|---|---|---|
| Pesos publicados | No | No | Si (tipicamente) |
| Parametros | no disponible | no disponible | no disponible en esta ficha |
| Contexto por peticion | 2.000 caracteres (v4), 5.000 (v4 Turbo) | no disponible | no disponible |
| Idiomas | Ingles en metadata; hasta 70+ en Text To Dialogue V3 | no disponible | no disponible |
| Licencia | MIT solo para el codigo de ejemplo | Terminos propietarios | Variables, habitualmente permisivas |
| Disponibilidad | REST alojado, MCP, playground | REST alojado | Requiere hardware propio |
| Coste | Por uso | Por uso | Coste de infraestructura |

No se dispone de datos de benchmarks ni de especificaciones de parametros de los modelos competidores en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de calidad de sintesis.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible autoalojamiento ni ajuste fino local.
- MuAPI es un servicio independiente, no la API oficial de ElevenLabs; la disponibilidad, los nombres de modelo y los parametros pueden divergir de la oferta oficial.
- La licencia MIT cubre solo el codigo de ejemplo; el uso del servicio esta sujeto a los terminos de MuAPI y a la legislacion aplicable sobre el contenido generado.
- Es un servicio de pago por uso: no existe una via gratuita documentada ni una estimacion de coste por caracter en la informacion disponible.
- La metadata declara solo ingles, aunque el endpoint de dialogo lista mas de 70 idiomas; conviene verificar la cobertura real por endpoint antes de disenar productos multilingues.
- Los limites de longitud son por peticion (2.000 y 5.000 caracteres), de modo que textos largos exigen troceado y concatenacion por parte del cliente.
- La generacion de voz sintetica conlleva riesgos de suplantacion y de derechos de imagen o voz; la documentacion exige que las salidas cumplan los terminos de MuAPI y la ley aplicable.
- No hay informacion sobre sesgos, tasas de error de pronunciacion ni evaluacion de calidad (MOS) en la documentacion proporcionada.
- El flujo es asincrono con sondeo de `request_id`: el cliente debe gestionar reintentos, tiempos de espera y almacenamiento de los MP3 generados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/ElevenLabs-API
- ElevenLabs en MuAPI: https://muapi.ai/elevenlabs-api
- Playground (ElevenLabs v4): https://muapi.ai/playground/elevenlabs-v4
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Script de ejemplo submit-and-poll: `generate.py` (en el repositorio)
- Configuracion de Cursor: `mcp_config.json` (en el repositorio)
- Especificacion OpenAPI: `openapi.json` (en el repositorio)
