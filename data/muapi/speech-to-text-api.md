# Muapi/Speech-to-Text-API

## Resumen

Muapi/Speech-to-Text-API es un repositorio de Hugging Face que no contiene pesos de modelo: es una guia de integracion para una API REST alojada y de pago de MuAPI que expone el endpoint `POST /openai-whisper` para convertir audio en texto. El autor del repositorio es Muapi, un servicio independiente que no es el proveedor oficial del modelo subyacente (el endpoint se denomina `openai-whisper`, pero el repositorio no documenta version, tamano ni arquitectura del modelo que se ejecuta detras).

El problema que resuelve es el de acceder a transcripcion automatica de voz sin desplegar infraestructura propia: se envia una URL de audio y se recibe una transcripcion en JSON, texto plano, SRT, VTT o JSON detallado, con soporte opcional de marcas de tiempo para subtitulos. Es relevante por su modelo de coste por peticion (0,012 USD por peticion por defecto, segun la lectura del endpoint `estimate-cost` del 30 de diciembre de 2026) y por exponer un servidor MCP remoto, lo que permite integrarlo en flujos de agentes.

La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no los pesos ni el servicio. El idioma declarado es ingles (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio API; el endpoint se denomina `openai-whisper`, sin especificar version ni arquitectura) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No aplica (no se describe un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (servicio alojado, sin control de cuantizacion por parte del usuario) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (cubre solo el codigo de ejemplo; el servicio es de pago y se rige por los terminos de MuAPI) |
| Formato de pesos | No disponible: el repositorio no aloja pesos; la interfaz es HTTP/JSON y MCP |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste como RLHF o DPO. Lo unico que se indica es que la tarea es reconocimiento automatico de voz (`automatic-speech-recognition`) y que la ruta se llama `openai-whisper`, lo que sugiere que el servicio subyacente ejecuta un modelo de la familia Whisper de OpenAI, pero no se especifica version, tamano ni configuracion.

La innovacion tecnica relevante no esta en el modelo sino en la interfaz: API REST con autenticacion por cabecera `x-api-key`, patron asincrono de envio y consulta (`POST /openai-whisper` devuelve un `request_id` que se consulta en `/predictions/REQUEST_ID/result`), endpoint `estimate-cost` para calcular el precio antes de ejecutar, y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y autenticacion por bearer token.

## Capacidades

- Transcripcion de audio a texto enviando una URL de audio (`audio_url`, campo obligatorio).
- Formatos de salida: `json` (por defecto), `text`, `srt`, `verbose_json` y `vtt`.
- Subtitulado con marcas de tiempo en SRT o VTT.
- Parametro `language` opcional para fijar el idioma de la transcripcion.
- Parametro `prompt` opcional para condicionar la transcripcion.
- Parametro `temperature` en el rango 0-1, con valor por defecto 0.0.
- Integracion con agentes mediante MCP remoto (HTTP streamable, bearer token).
- Consumo programatico mediante REST y cliente Python de ejemplo (`generate.py`) con patron submit-and-poll.
- No se documentan capacidades de razonamiento, generacion de codigo, vision, tool calling propio del modelo ni modo de pensamiento.

## Casos de uso

- Subtitulado de video: solicitar `response_format` igual a `srt` o `vtt` para obtener subtitulos con marcas de tiempo directamente consumibles por un reproductor o un pipeline de publicacion.
- Transcripcion de pauscasts: enviar la URL del episodio y recibir JSON o texto plano; el campo `prompt` permite incluir nombres propios y vocabulario especifico para mejorar la fidelidad terminologica.
- Actas de reuniones: transcribir grabaciones y pasar el texto a un sistema de resumen; el patron asincrono de `request_id` encaja con procesamiento en segundo plano sin bloquear la peticion.
- Flujos de voz en agentes: registrar MuAPI como servidor MCP en un cliente compatible (por ejemplo, la configuracion de Cursor incluida en `mcp_config.json`) para que un agente transcriba audio bajo demanda.
- Indexacion de archivo sonoro: procesar lotes de grabaciones y almacenar las transcripciones para busqueda posterior; el endpoint `estimate-cost` permite presupuestar antes de lanzar el lote.
- Entrada de voz en aplicaciones de accesibilidad: convertir notas de voz grabadas por usuarios en texto editable con una unica llamada REST.
- Extraccion de texto de material audiovisual en ingles: el idioma unico declarado es `en`, por lo que el caso encaja con contenido en ingles o con el parametro `language` fijado explicitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el modelo se ejecuta en la infraestructura de MuAPI y el usuario no aloja pesos.
- GPU recomendadas: no aplica al usuario. No hay datos sobre el hardware del proveedor.
- Ejecucion en GPU de consumo: no aplica, al ser un servicio remoto.
- Opciones de despliegue: llamadas HTTP a `https://api.muapi.ai/api/v1` con cabecera `x-api-key`, cliente Python `generate.py`, y servidor MCP en `https://api.muapi.ai/mcp`. No hay opciones de despliegue local (vLLM, llama.cpp, Ollama o TGI no son aplicables, ya que no se distribuyen pesos).
- Latencia y throughput: no disponibles. El patron de envio y consulta del `request_id` implica procesamiento asincrono; no se publican tiempos de ejecucion ni limites de peticiones.
- Coste: 0,012 USD por peticion por defecto para `openai-whisper`, segun la lectura del endpoint `estimate-cost` del 30 de diciembre de 2026; el precio puede cambiar y las opciones opcionales o los medios de referencia pueden incrementarlo.

## Comparativa con modelos similares

| Aspecto | Muapi/Speech-to-Text-API | Whisper autoalojado (open source) | API oficial de OpenAI para transcripcion |
|---|---|---|---|
| Tipo de acceso | API REST de pago de un tercero | Pesos descargables y ejecucion local | API de pago del proveedor oficial |
| Pesos disponibles | No | Si | No |
| Control de version y tamano del modelo | No documentado (ruta `openai-whisper`) | Total | Limitado a lo que ofrezca el proveedor |
| Formatos de salida | `json`, `text`, `srt`, `verbose_json`, `vtt` | Depende de la implementacion | No disponible en la informacion proporcionada |
| Integracion MCP | Si (servidor remoto HTTP streamable) | No nativo | No disponible en la informacion proporcionada |
| Coste | 0,012 USD por peticion por defecto | Coste propio de sitio y GPU | No disponible en la informacion proporcionada |
| Licencia | MIT solo para el codigo de ejemplo | Licencias abiertas segun modelo | Terminos del proveedor |

No hay datos de rendimiento del servicio que permitan comparar calidad de transcripcion frente a alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditar que version, tamano o configuracion del modelo hay detras del endpoint.
- MuAPI es un servicio independiente y no es la API oficial del fabricante del modelo; la continuidad, la calidad y el precio del servidor dependen de un tercero.
- El precio de 0,012 USD por peticion es una lectura puntual del 30 de diciembre de 2026 y puede cambiar; conviene consultar `estimate-cost` antes de ejecutar lotes.
- Idioma declarado unico: ingles. No hay garantia de calidad para otros idiomas aunque se pase el parametro `language`.
- La licencia MIT cubre solo el codigo de ejemplo; el uso del servicio se rige por los terminos de MuAPI y por la legislacion aplicable a las salidas.
- Riesgo de errores de transcripcion inherente a los sistemas de reconocimiento automatico de voz: no se publican tasas de error (WER) ni benchmarks.
- No hay informacion sobre limites de tamano de audio, duracion maxima, cuotas, concurrencia ni politica de retencion de datos; son veriifcaciones pendientes antes de uso en produccion.
- Al ser un servicio de pago con clave compartida, aplicar buenas practicas de gestion de secretos y no exponer `MUAPI_API_KEY` en codigo versionado.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Muapi/Speech-to-Text-API
- Servicio de transcripcion en MuAPI: https://muapi.ai/speech-to-text
- Playground: https://muapi.ai/playground/openai-whisper
- Obtencion de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Archivos del repositorio mencionados en la model card: `generate.py`, `mcp_config.json`, `openapi.json` (disponibles en el propio repositorio de Hugging Face)
