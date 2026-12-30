# Muapi/Video-to-Audio-API

## Resumen
Muapi/Video-to-Audio-API es una guia de integracion para una API REST alojada y de pago distribuida a traves de MuAPI, que expone los modelos mmAudio-v2 de texto a audio y de video a video. El repositorio no contiene pesos: unicamente documenta endpoints, precios, campos de peticion, ejemplos en cURL y Python, y la configuracion de un servidor MCP remoto. El problema que resuelve es el de generar audio sincronizado con video o a partir de una descripcion textual sin desplegar infraestructura de inferencia propia.

Los endpoints disponibles son POST /mmaudio-v2/text-to-audio (generacion de audio desde un prompt de texto) y POST /mmaudio-v2/video-to-video (generacion de audio sincronizado a partir de un video y un prompt). Ambos aceptan un parametro duration entre 1 y 30 segundos, con valor por defecto de 8. El precio publicado oscila entre 0,008 USD por peticion de 8 segundos y 0,03 USD por 30 segundos.

Su relevancia para desarrolladores es practica: ofrece una via rapida de integrar generacion de audio y doblaje o sonorizacion de video mediante una clave unica, con soporte de MCP para agentes y con una licencia MIT limitada al codigo de ejemplo del repositorio. La model card no describe arquitectura, tamano de parametros, contexto ni corpus de entrenamiento, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se trata de una API alojada sobre mmAudio-v2; sin pesos en el repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de video o prompt de texto; ventana de duracion de 1 a 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | mit (cubre unicamente el codigo de ejemplo; el servicio de MuAPI es de pago) |
| Formato de pesos | no disponible; el repositorio no contiene pesos |

Parametros adicionales del servicio:

| Parametro | Valor |
|---|---|
| URL base de la API | https://api.muapi.ai/api/v1 |
| Endpoints | POST /mmaudio-v2/text-to-audio y POST /mmaudio-v2/video-to-video |
| Precio (duration 8) | 0,008 USD por peticion |
| Precio (duration 30) | 0,03 USD por peticion |
| Duracion aceptada | 1 a 30 segundos; por defecto 8 |
| Campos obligatorios text-to-audio | prompt |
| Campos obligatorios video-to-video | prompt y video_url |
| Servidor MCP | https://api.muapi.ai/mcp (streamable HTTP, bearer token) |
| Inferencia local | no (inference: false) |
| Descargas y likes en Hugging Face | 0 y 0 |

## Arquitectura y entrenamiento
La informacion disponible no incluye detalles de arquitectura del modelo subyacente mmAudio-v2: no se indica si es un transformer, un modelo de difusion, un codificador de audio o una combinacion, ni el numero de parametros, la longitud de contexto o los tipos de cuantizacion. El repositorio es una guia de integracion y no publica codigo de inferencia ni artefactos de entrenamiento.

Tampoco se documentan la composicion del dataset de entrenamiento, el numero de tokens, la existencia de fases de ajuste con refuerzo o preferencias (RLHF/DPO) ni innovaciones tecnicas concretas. Los unicos datos operativos son los de la API: dos rutas de generacion (texto a audio y video a video), un parametro de duracion acotado entre 1 y 30 segundos y un flujo asincrono de envio y consulta de resultados mediante request_id contra /predictions/{id}/result.

## Capacidades
- Generacion de audio a partir de texto: convierte un prompt descriptivo en audio (la model card menciona voz, narracion y content narration, ademas de musica; el ejemplo de la guia genera un beat lo-fi con piano y ruido de vinilo).
- Generacion de audio sincronizado a partir de video: el endpoint video-to-video recibe una URL de video junto con un prompt y devuelve audio asociado a ese material.
- Control de duracion: parametro duration entre 1 y 30 segundos con valor por defecto de 8.
- Ejecucion asincrona: la API devuelve un request_id y el resultado se consulta en un endpoint distinto, apto para colas y trabajos de larga duracion.
- Integracion con agentes mediante MCP remoto sobre streamable HTTP con autenticacion por bearer token.
- Consumo programatico en cURL y Python: el repositorio incluye generate.py con un esquema de submit-and-poll reutilizable para cualquier ruta.
- Especificacion OpenAPI incluida en openapi.json.
- No se declaran capacidades de tool calling en el propio modelo, ni vision, ni razonamiento multi-paso, ni soporte multilingue distinto del ingles.

## Casos de uso
- Sonorizacion automatica de clips de video: enviar la URL del video y un prompt con la atmosfera deseada al endpoint video-to-video para obtener una pista de audio sincronizada; el coste de 0,008 USD por 8 segundos hace viable procesar lotes de clips cortos.
- Efectos de sonido para prototipos de videojuegos o demos interactivas: generar audios breves con prompts de texto y duration ajustado al evento, con coste predecible por peticion.
- Locucion y voz en off para contenido de marketing: usar text-to-audio con prompts que describan tono y estilo para narraciones de hasta 30 segundos, con el precio maximo publicado de 0,03 USD por peticion.
- Generacion de musica de fondo para piezas cortas: el ejemplo de la propia guia produce un loop lo-fi; adecuado para demos y borradores antes de una produccion musical real.
- Pipelines de postproduccion automatizados: orquestar desde Python con generate.py y el esquema submit-and-poll, encolando peticiones y consultando /predictions/{id}/result para no bloquear el proceso.
- Agentes conversacionales que generan audio bajo demanda: registrar el servidor MCP remoto en clientes compatibles (por ejemplo, con el comando claude mcp add) para que un agente invoque la generacion de audio como una herramienta mas.
- Doblaje rapido de material audiovisual interno: combinar video_url y prompt para obtener una pista sonora provisional en documentos y tutoriales sin montar un estudio de grabacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de audio, MOS, similitud perceptual ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware
- No se requiere hardware propio: inference esta marcado como false y la inferencia se ejecuta en la infraestructura de MuAPI.
- No hay VRAM, GPU recomendadas ni requisitos de cuantizacion aplicables, dado que no se distribuyen pesos.
- Opciones de despliegue: cliente HTTP contra https://api.muapi.ai/api/v1, cliente MCP contra https://api.muapi.ai/mcp y el script generate.py para Python. No procede vLLM, llama.cpp, Ollama ni TGI al no haber pesos.
- Latencia y throughput: no disponibles. El modelo de ejecucion es asincrono, con envio de la peticion y consulta posterior del resultado por request_id.
- Coste como sustituto del dimensionamiento: entre 0,008 y 0,03 USD por peticion segun duracion; el autor advierte de que las entradas adicionales, como medios de referencia, pueden incrementar el coste y recomienda consultar el endpoint estimate-cost antes de ejecuciones grandes.
- Requisito de red y credenciales: clave de API (MUAPI_API_KEY) enviada en la cabecera x-api-key o como bearer token en el caso de MCP.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones tecnicas de mmAudio-v2, por lo que no es posible una comparacion cuantitativa fiable. La informacion disponible solo permite comparar condiciones de acceso.

| Aspecto | Muapi Video-to-Audio-API | Alternativas autoalojadas de audio |
|---|---|---|
| Parametros | no disponible | no disponible en la informacion suministrada |
| Longitud de contexto | no disponible; duracion de 1 a 30 s por peticion | no disponible |
| Rendimiento | no disponible | no disponible |
| Licencia | MIT limitada al codigo de ejemplo; servicio de pago | no disponible |
| Disponibilidad | API REST alojada con clave unica, mas MCP remoto | no disponible |
| Pesos descargables | no | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene pesos; no es posible descargar el modelo ni ejecutarlo en local. Cualquier expectativa de despliegue propio es invalida.
- MuAPI es un servicio independiente y no la API oficial del creador del modelo; la calidad, la disponibilidad y los cambios de comportamiento dependen de un tercero.
- Licencia: la MIT cubre unicamente el codigo de ejemplo. El uso del servicio esta sujeto a los terminos de MuAPI y a la legislacion aplicable.
- Precio variable: los importes publicados (0,008 USD por 8 segundos y 0,03 USD por 30 segundos) pueden cambiar y las entradas adicionales pueden encarecer la peticion; conviene consultar estimate-cost antes de lotes grandes.
- Idioma: la unica lengua declarada es el ingles, por lo que no hay garantia de resultados correctos en castellano u otros idiomas.
- Duracion acotada: el maximo por peticion es de 30 segundos; clips mas largos exigen troceado y posterior ensamblaje manual del audio.
- Ejecucion asincrona: no hay respuesta en linea en una sola llamada; hay que consultar el resultado con el request_id, lo que implica gestionar reintentos, tiempos de espera y estados de error.
- Sin datos de sesgos, tasas de alucinacion ni calidad acustica: la model card no reporta evaluaciones; en produccion se recomienda validacion humana del audio generado.
- El campo prompt es obligatorio en ambos endpoints y, en video-to-video, tambien video_url; la ausencia de cualquiera de ellos provoca la peticion fallida.
- Repositorio sin traccion publica (0 descargas, 0 likes, creado y actualizado el mismo dia): no existe evidencia de uso en produccion ni de soporte a largo plazo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Muapi/Video-to-Audio-API
- Pagina del servicio Video to Audio en MuAPI: https://muapi.ai/video-to-audio
- Playground de mmAudio-v2 text-to-audio: https://muapi.ai/playground/mmaudio-v2/text-to-audio
- Obtencion de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/mmaudio-v2-text-to-audio/estimate-cost
- Archivos del repositorio citados en la model card: generate.py, mcp_config.json, openapi.json
