# Muapi/Wan-2.7-API

## Resumen

Muapi/Wan-2.7-API no es un modelo con pesos publicados, sino una guia de integracion para acceder mediante API REST alojada y de pago al modelo generativo Wan 2.7 de Alibaba, distribuida por el proveedor independiente MuAPI. El repositorio de Hugging Face no contiene checkpoints ni safetensors: unicamente documentacion, ejemplos de codigo y archivos auxiliares (OpenAPI, configuracion MCP y un script de Python para envio y sondeo de peticiones).

El modelo subyacente, Wan 2.7, cubre generacion de video a partir de texto, imagen y referencias (personajes o props), generacion de imagen a partir de texto con modo de razonamiento, y edicion de imagen guiada por prompt con multiples referencias. La API expone cinco endpoints bajo `https://api.muapi.ai/api/v1` y un servidor MCP remoto para integracion con asistentes como Claude o Cursor.

Su relevancia practica es que permite consumir generacion de video de hasta 15 segundos a 720p o 1080p sin infraestructura GPU propia, con precios por peticion que arrancan en 0,65 USD para video 720p de 5 segundos y 0,05 USD para imagen. La licencia MIT del repositorio cubre solo el codigo de ejemplo; el uso del modelo subyacente esta sujeto a los terminos del servicio MuAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no publica detalles del modelo subyacente Wan 2.7) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio gestionado por API, sin pesos descargables) |
| Idiomas soportados | en (ingles, segun metadatos del repositorio) |
| Licencia | MIT (solo para el codigo de ejemplo; el acceso al modelo se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible (no se distribuyen pesos; inferencia remota via REST API) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, el volumen o composicion de los datos de entrenamiento ni las tecnicas de ajuste (RLHF, DPO u otras) del modelo Wan 2.7 en la documentacion disponible. El repositorio de Hugging Face corresponde a una capa de integracion de terceros (MuAPI) y no al modelo original de Alibaba, por lo que no incluye model card tecnica del modelo subyacente ni artefactos de entrenamiento.

La unica innovacion tecnica documentada en la interfaz es la exposicion de un campo `thinking_mode` (activo por defecto) en el endpoint `wan2.7-text-to-image`, descrito como un modo de razonamiento que mejora la calidad de la imagen generada. El resto de capacidades se exponen como parametros de peticion: `resolution` (720p/1080p), `aspect_ratio`, `duration` (2 a 15 segundos en text-to-video e image-to-video, 2 a 10 en reference-to-video), `negative_prompt`, `audio_url` para video con audio, `last_image` para image-to-video y listas de imagenes y videos de referencia en reference-to-video.

## Capacidades

- Generacion de video a partir de texto (`POST /wan2.7-text-to-video`), con resolucion 720p o 1080p, duracion de 2 a 15 segundos, cinco relaciones de aspecto (16:9, 9:16, 1:1, 4:3, 3:4) y soporte de `negative_prompt` y `audio_url`.
- Generacion de video a partir de imagen (`POST /wan2.7-image-to-video`), con imagen inicial obligatoria, imagen final opcional (`last_image`) y audio opcional.
- Generacion de video a partir de referencias (`POST /wan2.7-reference-to-video`), aceptando listas de imagenes y videos de referencia para mantener personajes o props entre planos, con duracion de 2 a 10 segundos.
- Generacion de imagen a partir de texto (`POST /wan2.7-text-to-image`), con nueve relaciones de aspecto (incluidas 21:9, 9:21, 3:2 y 2:3) y modo de razonamiento (`thinking_mode`) activado por defecto.
- Edicion de imagen guiada por prompt (`POST /wan2.7-image-edit`), con soporte de multiples imagenes de referencia (`images_list` obligatorio).
- Integracion via API REST con autenticacion por cabecera `x-api-key` y patron asincrono de envio y sondeo (`request_id` y endpoint `/predictions/{id}/result`).
- Soporte de servidor MCP remoto sobre HTTP con streaming (`https://api.muapi.ai/mcp`) y autenticacion bearer, compatible con clientes como Claude Code y Cursor.
- No se documentan capacidades de tool calling generico, agentes multi-paso, matematicas, codigo ni vision por comprension mas alla de las tareas generativas descritas.

## Casos de uso

- Produccion de clips publicitarios cortos: el endpoint `wan2.7-text-to-video` genera planos de 5 a 15 segundos a 1080p a partir de un prompt, adecuado para prototipado rapido de anuncios sin equipo de rodaje ni GPU propia.
- Animacion de imagenes de producto o fotografia fija: `wan2.7-image-to-video` convierte una imagen existente en un plano en movimiento, con opcion de imagen final para controlar el punto de llegada del plano y audio para ambientacion.
- Consistencia de personajes en series de planos: `wan2.7-reference-to-video` acepta listas de imagenes y videos de referencia para mantener la apariencia de personajes o props entre tomas, util en storyboards y previsualizacion de guiones.
- Generacion de ilustraciones y keyframes: `wan2.7-text-to-image` con `thinking_mode` activo por defecto y relaciones de aspecto panoramicas (21:9) o verticales (9:21) para fondos de web, portadas y material editorial.
- Edicion de imagenes por prompt en flujos de diseno: `wan2.7-image-edit` permite modificar imagenes existentes con instrucciones en lenguaje natural y multiples referencias, adecuado para variaciones de estilo o sustitucion de elementos.
- Integracion en asistentes y agentes mediante MCP: el servidor remoto `https://api.muapi.ai/mcp` permite que un asistente como Claude o Cursor invoque la generacion de video o imagen como herramienta, por ejemplo para crear clips a partir de descripciones durante una sesion de trabajo.
- Automatizacion de contenido para redes sociales: un script en Python con el patron de envio y sondeo de `generate.py` puede encolar peticiones por lotes con distintas relaciones de aspecto (9:16 para vertical, 16:9 para horizontal) y controlar el coste con el endpoint `estimate-cost`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU para el usuario: la inferencia se ejecuta en la infraestructura de MuAPI y se consume mediante API REST o MCP.
- No hay pesos descargables, por lo que no aplican estimaciones de VRAM, opciones de cuantizacion ni despliegue local con vLLM, llama.cpp, Ollama o TGI.
- El cliente solo necesita conectividad HTTPS y una clave de API (`MUAPI_API_KEY`); los ejemplos usan `curl` y Python.
- Latencia y throughput no disponibles: el patron es asincrono (envio de peticion y sondeo del resultado por `request_id`), sin cifras publicadas de tiempo de generacion.
- Coste por peticion como restriccion practica: video 720p de 5 s a 0,65 USD; 720p de 15 s a 1,95 USD; 1080p de 5 s a 1 USD; 1080p de 15 s a 3 USD; reference-to-video desde 1,15 USD (720p, 5 s) hasta 2,90 USD (1080p, 10 s); text-to-image e image-edit a 0,05 USD por peticion por defecto. Los precios pueden cambiar y las entradas de referencia pueden incrementar el coste; se recomienda consultar `estimate-cost` antes de ejecuciones grandes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones tecnicas del modelo Wan 2.7 subyacente en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable con alternativas de generacion de video texto-a-video. La unica comparativa posible es de modelo de acceso: frente a modelos open source con pesos descargables, esta integracion ofrece acceso gestionado por API de pago sin requisitos de hardware, a cambio de depender de un proveedor externo y de un coste por peticion.

| Aspecto | Muapi/Wan-2.7-API | Modelos open source con pesos (generico) |
|---|---|---|
| Distribucion | API REST y MCP alojada por MuAPI | Pesos descargables (safetensors, GGUF) |
| Hardware requerido | Ninguno en cliente | GPU propia para inferencia |
| Coste | Por peticion (desde 0,05 USD imagen, 0,65 USD video) | Coste de infraestructura |
| Licencia | MIT solo para codigo de ejemplo; servicio sujeto a terminos de MuAPI | Segun cada modelo |
| Detalles tecnicos del modelo | No disponibles | Habitualmente publicados |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni model card tecnica del modelo Wan 2.7: no hay informacion verificable sobre arquitectura, parametros, datos de entrenamiento ni evaluaciones.
- MuAPI es un servicio independiente y no la API oficial de Alibaba; la disponibilidad, los precios y el comportamiento pueden cambiar sin aviso.
- La licencia MIT cubre unicamente el codigo de ejemplo del repositorio; el uso de la API esta sujeto a los terminos de MuAPI y a la legislacion aplicable, y los resultados deben cumplir dichos terminos.
- El idioma declarado es solo ingles (`en`), lo que puede limitar la calidad de prompts y resultados en castellano.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden variar; las entradas de referencia (imagenes, videos, audio) pueden incrementar el coste.
- El acceso es asincrono mediante sondeo de `request_id`, lo que exige gestionar colas y reintentos en produccion.
- No se documentan garantias de consistencia temporal, fidelidad al prompt ni limites de uso aceptable mas alla de la remision a los terminos de MuAPI.
- Riesgo de dependencia de proveedor: no existe ruta de migracion a inferencia local al no publicarse pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Wan-2.7-API
- Pagina de Wan 2.7 en MuAPI: https://muapi.ai/wan-2
- Playground de text-to-video: https://muapi.ai/playground/wan2.7-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
- Archivos del repositorio citados en la model card: `generate.py`, `mcp_config.json`, `openapi.json` (disponibles en el propio repositorio de Hugging Face)
