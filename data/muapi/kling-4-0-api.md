# Muapi/Kling-4.0-API

## Resumen

Muapi/Kling-4.0-API no es un modelo con pesos abiertos, sino una guia de integracion para acceder a Kling 4.0 (el generador de video de Kling AI) a traves de la API REST alojada de MuAPI, un servicio independiente que no constituye la API oficial de Kling AI. El repositorio no contiene ningun archivo de pesos: unicamente documenta endpoints, campos de peticion, precios y ejemplos de codigo bajo licencia MIT.

La API expone tres rutas principales: texto a video, keyframe a video (primer fotograma, hasta 8 fotogramas intermedios y ultimo fotograma) y referencia a video (imagenes, videos, elementos con nombre y voces referenciables mediante etiquetas @ en el prompt). Genera clips de 3 a 30 segundos en 720p, 1080p y 4K, con audio nativo y opcion de rango dinamico HDR en 1080p y 4K.

Es relevante ahora porque permite probar y automatizar generacion de video con audio sincronizado sin desplegar infraestructura de inferencia propia, con precios publicados por peticion que parten de 0,785 USD (720p, 5 segundos) y alcanzan 16,47 USD (4K, 30 segundos), y con soporte de servidor MCP remoto para integrarlo en agentes y asistentes de codigo. No se dispone de informacion sobre arquitectura, numero de parametros ni contexto del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 8000 caracteres) |
| Tipos de cuantizacion | no disponible (servicio alojado, sin pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo para el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente (tipo de red, parametros, datos de entrenamiento, tecnicas de alineacion o innovaciones como decodificacion especulativa). La model card solo describe la interfaz de servicio: tres endpoints REST (`/kling-4.0-text-to-video`, `/kling-4.0-keyframe-to-video` y `/kling-4.0-reference-to-video`) sobre la base `https://api.muapi.ai/api/v1`, con un flujo asincrono de envio de peticion y sondeo de resultado mediante `request_id`.

El unico detalle tecnico relevante documentado es la capacidad de condicionar la generacion con multiples tipos de entrada: hasta 8 keyframes intermedios, hasta 10 imagenes de referencia, hasta 5 videos de referencia, hasta 7 elementos con nombre y hasta 3 voces, todos direccionables en el prompt con etiquetas @. Tambien se documenta la generacion de audio nativo y el soporte HDR en 1080p y 4K. No consta si el modelo usa difusion, transformers o un enfoque hibrido.

## Capacidades

- Generacion de video a partir de texto (texto a video) con audio nativo y duraciones de 3 a 30 segundos.
- Generacion condicionada por keyframes: primer fotograma, hasta 8 fotogramas intermedios y ultimo fotograma, cada uno referenciable en el prompt.
- Generacion condicionada por referencias: hasta 10 imagenes, hasta 5 videos, hasta 7 elementos con nombre y hasta 3 voces, direccionables con etiquetas @ en el prompt.
- Salida en 720p, 1080p y 4K, con rango dinamico SDR o HDR (HDR disponible en 1080p y 4K).
- Relaciones de aspecto configurables: 16:9, 9:16, 1:1 y 21:9 (en los endpoints con keyframes y referencias se anade `auto`).
- Conservacion del sonido original de los videos de referencia mediante `keep_original_sound`.
- Integracion via REST API con autenticacion por cabecera `x-api-key`.
- Integracion con agentes mediante servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con token bearer).
- Consulta de costes previa a la ejecucion mediante el endpoint `estimate-cost`.

## Casos de uso

- Prototipado rapido de anuncios: un equipo de marketing puede generar clips de 5 a 15 segundos en 1080p con audio nativo a partir de un prompt y validar ideas creativas antes de producir con herramientas tradicionales. El coste por peticion (por ejemplo, 1,175 USD por 5 segundos en 1080p) hace viable iterar decenas de variantes.
- Animacion de storyboards: usando el endpoint de keyframe a video, se parte de un primer fotograma, se insertan hasta 8 keyframes intermedios y un fotograma final para producir una animacion coherente de hasta 30 segundos, util en previsualizacion de cine, videojuegos o presentaciones.
- Videos con personajes consistentes: el endpoint de referencia a video permite aportar hasta 10 imagenes y 7 elementos con nombre para mantener la apariencia de personajes y objetos a lo largo del clip, referenciandolos con etiquetas @ en el prompt.
- Doblaje y mezcla de audio: el campo `keep_original_sound` y hasta 3 voces de referencia permiten conservar o sustituir el audio de clips existentes en flujos de localizacion o remezcla.
- Automatizacion en pipelines de contenido: la API REST con envio y sondeo de `request_id` encaja en tareas programadas que generan clips a partir de guiones o datos estructurados, por ejemplo en redes sociales con formato 9:16.
- Asistentes y agentes con MCP: registrando el servidor MCP de MuAPI en Claude o Cursor, un agente puede invocar la generacion de video como una herramienta mas dentro de una conversacion tecnica, sin escribir codigo HTTP manualmente.
- Generacion de material en 4K o HDR para emision y carteleria digital: los endpoints admiten 4K y HDR a 1080p y 4K, con costes de hasta 16,47 USD por 30 segundos en 4K, adecuado para piezas finales de escasa duracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad de video, fidelidad al prompt, sincronizacion de audio ni comparaciones con otros generadores.

## Requisitos de hardware

- No aplica para inferencia local: el modelo se ejecuta en la infraestructura de MuAPI y se consume via REST o MCP; no se distribuyen pesos.
- No se requiere VRAM ni GPU en el cliente; basta con conexion a internet y una clave de API (`MUAPI_API_KEY`).
- El cliente puede ejecutarse en cualquier maquina capaz de hacer peticiones HTTP: estacion de trabajo, servidor, contenedor o funcion serverless.
- Opciones de despliegue: llamadas directas con `curl` o Python (ejemplo `generate.py`), integracion mediante el servidor MCP remoto (`https://api.muapi.ai/mcp`) o generacion de cliente a partir de `openapi.json`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Latencia y throughput: no disponibles. El flujo es asincrono (envio y sondeo de resultado), pero no se documentan tiempos de generacion ni limites de concurrencia.

## Comparativa con modelos similares

| Aspecto | Kling 4.0 via MuAPI | Generadores de video autoalojados (p. ej. familias abiertas tipo Wan o Mochi) | APIs oficiales de video de otros proveedores |
|---|---|---|---|
| Pesos disponibles | No | Si, segun modelo | No |
| Coste | Por peticion, desde 0,785 USD | Coste de GPU propia | Por peticion o suscripcion |
| Duracion maxima documentada | 30 s | No disponible en esta ficha | No disponible en esta ficha |
| Resolucion | 720p, 1080p, 4K, HDR en 1080p y 4K | No disponible en esta ficha | No disponible en esta ficha |
| Audio nativo | Si | No disponible en esta ficha | No disponible en esta ficha |
| Control por keyframes y referencias | Si (hasta 8 keyframes, 10 imagenes, 5 videos, 7 elementos, 3 voces) | No disponible en esta ficha | No disponible en esta ficha |
| Licencia | MIT solo para el codigo de ejemplo | Variable segun modelo | Terminos del proveedor |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa de calidad con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una guia de integracion de un servicio de pago y no un modelo descargable.
- MuAPI es un servicio independiente, no la API oficial de Kling AI; la disponibilidad, la calidad y las condiciones dependen de un intermediario.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el uso del servicio ni los contenidos generados; las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas de referencia (imagenes, videos) pueden incrementar el coste, por lo que conviene consultar el coste antes de ejecuciones grandes.
- El campo de idioma declarado es solo `en`; no se documenta soporte multilingue de prompts.
- El prompt esta limitado a 8000 caracteres.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad; como cualquier generador de video, puede producir contenido inconsistente con el prompt o fisicamente inverosimil.
- No se publican limites de tasa, acuerdos de nivel de servicio ni politica de retencion de datos; son aspectos a verificar antes de un uso en produccion.
- Los resultados de generacion son asincronos: el cliente debe implementar sondeo de `request_id` y gestion de reintentos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Kling-4.0-API
- Kling 4.0 en MuAPI: https://muapi.ai/kling-4
- Playground de texto a video: https://muapi.ai/playground/kling-4.0-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base de la API REST: https://api.muapi.ai/api/v1
