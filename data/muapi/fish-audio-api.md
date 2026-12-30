# Muapi/Fish-Audio-API

## Resumen

Muapi/Fish-Audio-API no es un modelo de pesos abiertos, sino un repositorio de integracion que documenta como invocar Fish Audio S2.1 Pro, un modelo de sintesis de voz (text-to-speech) alojado, a traves de la API REST gestionada por MuAPI. El autor del repositorio es Muapi, un servicio independiente que no debe confundirse con la API oficial de Fish Audio, y el contenido se limita a scripts de ejemplo, configuracion MCP y una especificacion OpenAPI del endpoint.

El modelo subyacente, Fish S2.1 Pro, esta orientado a narracion de formato largo: acepta prompts de hasta 10.000 caracteres en una unica peticion y devuelve audio MP3, con facturacion por byte UTF-8 de texto. Es relevante como ejemplo de patron de consumo de TTS por API en flujos de agentes (soporte MCP con transporte HTTP streamable) mas que como artefacto descargable para inferencia local.

No se publican parametros, arquitectura, longitud de contexto ni datos de entrenamiento en la informacion disponible. La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no los pesos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de prompt de 10.000 caracteres por peticion) |
| Tipos de cuantizacion | no disponible (servicio alojado, sin pesos publicados) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo Fish S2.1 Pro en la documentacion disponible: se desconoce si emplea un transformer autoregresivo sobre tokens de audio, un modelo de difusion o un hibrido, asi como el numero de parametros. Tampoco hay datos sobre volumen de entrenamiento, composicion del dataset ni uso de tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica documentada es de caracter de integracion, no de modelado: un endpoint `POST /fish-s2-1-pro` con un campo `prompt` de hasta 10.000 caracteres y un campo opcional `voice_id` (por defecto `voice_fish_narrator`), con patron asincrono de envio y sondeo (`request_id` seguido de consulta a `/predictions/REQUEST_ID/result`). Se expone ademas un servidor MCP remoto en `https://api.muapi.ai/mcp` sobre HTTP streamable con autenticacion por bearer token.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto plano, con salida en MP3.
- Soporte de narracion de formato largo: hasta 10.000 caracteres por peticion.
- Seleccion de voz mediante `voice_id`, con una voz narradora por defecto.
- Integracion con agentes mediante servidor MCP remoto (transporte HTTP streamable, bearer token).
- Flujo asincrono por API REST con identificador de peticion y consulta posterior de resultado.
- No se documentan capacidades de clonacion de voz, control de emociones, traduccion, vision ni audio de entrada.

## Casos de uso

- Narracion de articulos y boletines: el limite de 10.000 caracteres por peticion permite convertir articulos completos en audio en una sola llamada, reduciendo el numero de peticiones y la latencia total.
- Generacion de audiolibros por capitulos: cada capitulo se envia como un prompt independiente con un `voice_id` fijo para mantener coherencia de voz entre segmentos.
- Locucion de contenido para video corporativo: el flujo submit-and-poll encaja con pipelines donde la generacion de audio se lanza en segundo plano y se recupera al finalizar.
- Accesibilidad en aplicaciones web: conversion de articulos o documentacion tecnica en ingles a audio bajo demanda mediante una unica clave de API.
- Integracion en agentes conversacionales: el servidor MCP permite que un cliente compatible (Claude, Cursor) invoque la sintesis como herramienta sin escribir cliente HTTP propio.
- Automatizacion de avisos y resumenes hablados: generar mensajes de estado o resumenes de informes en ingles para consumo en movilidad, con facturacion por volumen de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: no aplica, el modelo se consume como servicio alojado y no se distribuyen pesos.
- GPU recomendadas: no aplica; el hardware lo aporta el proveedor del servicio.
- Ejecucion en GPU de consumo: no aplica, no hay opcion de despliegue local documentada.
- Opciones de despliegue: ninguna para inferencia local (no hay pesos, GGUF ni safetensors). El consumo es exclusivamente via `https://api.muapi.ai/api/v1` (REST) o `https://api.muapi.ai/mcp` (MCP).
- Latencia y throughput: no disponibles; el patron asincrono de envio y sondeo sugiere que la peticion puede tardar mas que una respuesta inmediata, pero no se publican cifras.

## Comparativa con modelos similares

| Caracteristica | Muapi/Fish-Audio-API (Fish S2.1 Pro) | Modelos TTS abiertos (tipo Tortoise, XTTS, Kokoro) | APIs TTS comerciales (tipo ElevenLabs, OpenAI TTS) |
|---|---|---|---|
| Tipo | API alojada de pago, sin pesos | Pesos descargables | API alojada |
| Parametros | no disponible | publicados por cada proyecto | no disponibles |
| Contexto / limite de entrada | 10.000 caracteres por peticion | variable (por fragmento) | variable |
| Idiomas | en | normalmente multilingue | habitualmente multilingue |
| Licencia | MIT para el codigo de ejemplo | segun proyecto (MIT, Apache, otras) | comercial |
| Despliegue local | no | si | no |
| Soporte MCP | si | no | no habitualmente |

La comparativa con proyectos concretos no puede elaborarse con datos verificables a partir de la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible la inferencia local ni la auditoria del modelo subyacente.
- MuAPI es un servicio independiente, no la API oficial de Fish Audio; la calidad, disponibilidad y continuidad del servicio dependen de este intermediario.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el modelo: no concede derechos de uso sobre el servicio ni sobre el modelo subyacente.
- El servicio es de pago y se factura por byte UTF-8 de texto, lo que exige control presupuestario en produccion.
- Solo se declara soporte de ingles (`en`); no se documenta calidad en castellano.
- No se publican arquitectura, parametros ni benchmarks, por lo que no es posible evaluar el rendimiento frente a alternativas.
- Riesgo de uso indebido de voz sintetica: la documentacion indica que las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable, pero no detalla politicas de contenido ni mecanismos de deteccion.
- El modelo card proviene de un repositorio con 0 descargas y 0 likes, por lo que la informacion no esta contrastada por terceros.
- La documentacion no especifica politicas de privacidad ni retencion de los textos enviados al endpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Fish-Audio-API
- Fish Audio en MuAPI: https://muapi.ai/fish-audio-api
- Playground: https://muapi.ai/playground/fish-s2-1-pro
- Obtencion de clave de API: https://muapi.ai/access-keys
