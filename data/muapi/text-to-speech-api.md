# Muapi/Text-to-Speech-API

## Resumen

Muapi/Text-to-Speech-API es un repositorio de integracion, no un modelo con pesos publicados. Lo mantiene MuAPI, un proveedor independiente que revende el acceso mediante una API REST alojada a varios motores de sintesis de voz de terceros: ElevenLabs v4, ElevenLabs v4 Turbo, ElevenLabs TTS Turbo 2.5, ElevenLabs Text To Dialogue V3 y Fish Audio S2.1 Pro. El repositorio documenta endpoints, campos de peticion, precios por uso y ejemplos de llamada.

El valor practico del proyecto esta en la capa de abstraccion: una unica clave (`MUAPI_API_KEY`) y una unica URL base (`https://api.muapi.ai/api/v1`) dan acceso a cinco rutas de text-to-speech con limites de entrada distintos (de 2.000 a 10.000 caracteres) y devuelven MP3. Ademas, expone un servidor MCP remoto en `https://api.muapi.ai/mcp` para integrar la sintesis dentro de agentes y clientes compatibles con MCP.

Es relevante ahora porque permite a un desarrollador comparar varios motores TTS sin gestionar cinco contratos distintos, pero conviene ser explicito: no hay arquitectura, parametros ni pesos que evaluar en este repositorio. La licencia MIT cubre unicamente el codigo de ejemplo, no los modelos subyacentes ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio de API sobre modelos TTS de terceros; el repositorio no contiene pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de entrada por peticion: 2.000 caracteres en elevenlabs-v4, 5.000 en elevenlabs-v4-turbo, 10.000 en fish-s2-1-pro) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) declarado en la model card; la ruta elevenlabs-text-to-dialogue-v3 acepta codigos de 70+ idiomas, entre ellos `es`, y elevenlabs-tts-turbo-2-5 acepta `en`, `fr`, `de`, `ja`, `vi`, `hu`, `no` |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago y propiedad de MuAPI) |
| Formato de pesos | no disponible (salida en MP3; el repositorio no incluye pesos) |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura, datos de entrenamiento ni tecnicas de alineacion de los modelos subyacentes. La model card indica explicitamente que el repositorio no contiene pesos y que MuAPI es un servicio independiente, no la API oficial del creador de los modelos. Los motores expuestos pertenecen a ElevenLabs (v4, v4 Turbo, Turbo 2.5 y Text To Dialogue V3) y a Fish Audio (S2.1 Pro), pero sus caracteristicas internas (transformer acustico, codificador neuronal de voz, difusion o decodificadores vocacionales) no se detallan en la informacion disponible.

Lo unico documentado a nivel tecnico es la interfaz: endpoints REST con `x-api-key`, patron asincrono de envio y sondeo (`POST` a la ruta del modelo y consulta a `/predictions/REQUEST_ID/result`), servidor MCP remoto con transporte streamable HTTP y autenticacion por bearer token, y especificacion OpenAPI en `openapi.json`. En `elevenlabs-tts-turbo-2-5` se exponen parametros de control de sintesis: `stability` (por defecto 0,5), `similarity_boost` (0,75) y `speed` (1,0). En `elevenlabs-text-to-dialogue-v3` se envia un campo `dialogue` y un `language_code` de una lista amplia de idiomas.

## Capacidades

- Sintesis de voz a partir de texto (text-to-speech) con salida en MP3: conversion de `prompt` a audio.
- Narracion de una sola voz: rutas elevenlabs-v4, elevenlabs-v4-turbo, elevenlabs-tts-turbo-2-5 y fish-s2-1-pro.
- Generacion de dialogos expresivos: ruta elevenlabs-text-to-dialogue-v3 con campo `dialogue` y soporte de decenas de idiomas.
- Seleccion de voz por identificador: `voice_daniel` y `voice_liam` en elevenlabs-v4 y elevenlabs-v4-turbo; `voice_fish_narrator` en fish-s2-1-pro; `21m00Tcm4TlvDq8ikWAM` por defecto en elevenlabs-tts-turbo-2-5.
- Control fino en la ruta Turbo 2.5 mediante estabilidad, similitud y velocidad.
- Nivel de entrada variable: hasta 2.000 caracteres en elevenlabs-v4, 5.000 en v4 Turbo y 10.000 en fish-s2-1-pro.
- Integracion con agentes mediante servidor MCP remoto (streamable HTTP con token bearer).
- No hay soporte declarado de tool calling, vision, audio de entrada ni razonamiento multi-paso: es una API de conversion texto-a-audio, no un modelo generalista.

## Casos de uso

- Narracion de audiolibros: la ruta fish-s2-1-pro acepta hasta 10.000 caracteres por peticion pensada para narracion de formato largo, de modo que un capitulo puede enviarse en pocas llamadas y recibirse como MP3.
- Locucion publicitaria y de video: elevenlabs-v4 con hasta 2.000 caracteres por peticion y voces predefinidas (`voice_daniel`, `voice_liam`) cubre guiones cortos de anuncios y voiceovers sin gestionar infraestructura de sintesis.
- Audio de aplicacion y generacion masiva: elevenlabs-v4-turbo eleva el limite a 5.000 caracteres con menor latencia y coste declarados, adecuado para lotes de locuciones y audio embebido en apps.
- Ajuste de prosodia en produccion: elevenlabs-tts-turbo-2-5 permite desplazar `speed`, `stability` y `similarity_boost` por peticion, lo que sirve para adaptar la locucion a duraciones concretas o a un tono fijo de marca.
- Dialogos y escenas multi-personaje: elevenlabs-text-to-dialogue-v3 genera conversaciones expresivas con seleccion de idioma entre mas de 70 codigos, util para audiodescripcion dramatizada, formacion o audio para videojuegos.
- Automatizacion en asistentes con MCP: el servidor MCP remoto permite que un cliente compatible (por ejemplo, Claude Code via `claude mcp add`) invoque la sintesis como herramienta durante una sesion de agente, sin escribir codigo de integracion adicional.
- Internacionalizacion de contenido: aunque la model card declara `en`, las rutas de dialogo y Turbo 2.5 admiten codigos linguisticos adicionales, lo que habilita variantes por idioma dentro de un mismo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad MOS, latencia medida ni comparativas objetivas entre las cinco rutas.

## Requisitos de hardware

- No se requiere GPU local: la inferencia ocurre en los servidores de MuAPI y el repositorio no contiene pesos que ejecutar.
- Hardware del lado cliente: practicamente ninguno, solo conectividad de red con TLS y un almacen de secretos para `MUAPI_API_KEY`.
- Opciones de despliegue local: no aplicables. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI porque no existen pesos publicados.
- Formas de integracion documentadas: `curl` contra `https://api.muapi.ai/api/v1`, script de Python para enviar y sondear (`generate.py`), y servidor MCP remoto.
- Latencia y throughput: no disponibles. El proceso es asincrono (envio y sondeo con `request_id`), por lo que la latencia depende del motor elegido y de la cola del servicio; elevenlabs-v4-turbo se presenta como la opcion de menor latencia y coste, sin cifras concretas.

## Comparativa con modelos similares

| Criterio | Muapi/Text-to-Speech-API | ElevenLabs (API oficial) | Fish Audio S2.1 Pro (API oficial) |
|---|---|---|---|
| Naturaleza | Repositorio de integracion sobre API de terceros | API del creador del modelo | API del creador del modelo |
| Pesos publicados | No | No | No |
| Parametros | No disponible | No disponible | No disponible |
| Contexto / limite de entrada | 2.000 a 10.000 caracteres segun ruta | No disponible en esta informacion | Hasta 10.000 caracteres segun la documentacion de MuAPI |
| Idiomas | `en` declarado; rutas con soporte multiidioma adicional | No disponible en esta informacion | No disponible en esta informacion |
| Licencia del codigo | MIT | No disponible | No disponible |
| Coste | Pago por uso a traves de MuAPI | Pago directo al proveedor | Pago directo al proveedor |
| Ventaja diferencial | Una clave y una URL para cinco motores, mas MCP y OpenAPI | Acceso directo al motor propietario | Acceso directo al motor propietario |

No se dispone de datos de rendimiento de ninguna de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a aspectos de acceso y licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible inferencia local, auditoria del modelo ni ajuste fino. Cualquier intento de descargar el modelo de esta URL fracasara.
- MuAPI es un servicio independiente y no la API oficial de ElevenLabs ni de Fish Audio: el contrato, los precios y la disponibilidad de las rutas pueden cambiar sin control del usuario.
- La model card declara `en` como unico idioma a nivel de metadatos, aunque las rutas Turbo 2.5 y Text To Dialogue V3 acepten otros codigos linguisticos. La calidad en castellano u otros idiomas no esta verificada en la informacion disponible.
- La licencia MIT se aplica unicamente al codigo de ejemplo; no otorga derechos sobre los modelos subyacentes ni sobre el servicio alojado.
- El uso es de pago por consumo y, segun la propia model card, los resultados deben cumplir los terminos de MuAPI y la legislacion aplicable. Es necesario revisar los terminos de servicio antes de un uso comercial o de publicar audio generado.
- No hay benchmarks ni evaluacion subjetiva de calidad publicados: la eleccion entre las cinco rutas debe hacerse con pruebas propias de MOS, latencia y coste.
- Riesgos habituales no auditados en esta informacion: sesgos de voz y de pronunciacion, clonacion indebida de identidades vocales y responsabilidad sobre el contenido sintetizado. El flujo asincrono de envio y sondeo exige gestionar errores de transporte y reintentos en produccion.
- No hay garantias de privacidad documentadas sobre el tratamiento del texto enviado a la API.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Text-to-Speech-API
- Producto Text to Speech de MuAPI: https://muapi.ai/text-to-speech
- Playground: https://muapi.ai/playground/elevenlabs-v4
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- URL base de la API: https://api.muapi.ai/api/v1
