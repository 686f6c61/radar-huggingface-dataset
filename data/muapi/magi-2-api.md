# Muapi/Magi-2-API

## Resumen

Magi-2-API es el repositorio de integracion que documenta el acceso a Magi 2, un modelo de generacion de video de Sand AI, a traves de la API REST alojada de MuAPI. No contiene pesos del modelo: es una guia de integracion para un servicio de pago operado por un tercero independiente (MuAPI) y no por el proveedor original. El modelo genera video a partir de texto, de una imagen inicial o de un conjunto de referencias multimodales, con audio sincronizado (dialogo, efectos de sonido y musica) y duraciones de 4 a 30 segundos en 540p, 720p o 1080p.

La relevancia de esta ficha es practica: permite evaluar un modelo de video generativo sin descarga de pesos ni infraestructura GPU propia, con un coste por peticion que parte de 0,15 USD (540p, 5 segundos) y llega a 2,40 USD (1080p, 30 segundos). Incluye tres endpoints REST diferenciados (texto a video, imagen a video y referencia a video) y un servidor MCP remoto para integracion con clientes de agentes. La arquitectura interna, el numero de parametros y la longitud de contexto de Magi 2 no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el acceso es via API alojada, sin pesos publicados) |
| Idiomas soportados | en |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el servicio es de pago y esta sujeto a los terminos de MuAPI) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo Magi 2 en los datos disponibles: no se indica si es un transformer de difusion, un modelo hibrido de video y audio, ni si emplea un modulo de generacion de audio acoplado. Tampoco constan datos sobre volumen de entrenamiento, composicion del dataset, proceso de alineacion (RLHF, DPO) o innovaciones tecnicas como decodificacion especulativa.

Lo unico documentado es la capa de servicio: MuAPI expone tres rutas sobre la base `https://api.muapi.ai/api/v1`, con autenticacion mediante cabecera `x-api-key`, un modelo asincrono de envio de peticion y consulta posterior del resultado mediante `request_id`, un endpoint `estimate-cost` para consultar el precio antes de lanzar lotes grandes y un servidor MCP remoto en `https://api.muapi.ai/mcp` sobre HTTP con bearer token.

## Capacidades

- Generacion de video texto a video en 540p, 720p y 1080p, con duraciones de 4 a 30 segundos.
- Generacion de audio sincronizado integrada en la salida: dialogo, efectos de sonido y musica, controlable con el campo `generate_audio` (activo por defecto).
- Imagen a video a partir de una imagen inicial, con guia opcional de fotograma final mediante el campo `last_image`.
- Referencia a video a partir de hasta 10 imagenes, 5 videos y 5 audios de referencia, para controlar estilo, personajes o composicion.
- Control de formato de imagen mediante `aspect_ratio` con valores 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9.
- Prompts de hasta 15000 caracteres y control de reproducibilidad mediante `seed` en el rango 0-2147483647.
- Integracion con clientes de agentes via MCP (transporte streamable HTTP con bearer token) y especificacion OpenAPI incluida en el repositorio.
- No se documentan capacidades de razonamiento, codigo, matematicas ni vision de entrada arbitraria mas alla de las imagenes de referencia.

## Casos de uso

- Generacion de clips publicitarios cortos: el endpoint de texto a video produce piezas de 4 a 30 segundos en 16:9 o 9:16 con audio incorporado, lo que evita un pipeline separado de locucion y musica para anuncios de social media.
- Animacion de fotografias de producto: el endpoint de imagen a video toma una imagen fija y aplica movimiento de camara descrito en el prompt, util para fichas de ecommerce que necesitan video sin rodaje.
- Prototipado de storyboards con continuidad de planos: el campo `last_image` de la ruta de imagen a video fija el fotograma final, lo que permite encadenar planos con un estado visual coherente entre clip y clip.
- Consistencia de personaje en series cortas: la ruta de referencia a video admite hasta 10 imagenes y 5 videos de referencia, de modo que se puede mantener la identidad visual de un personaje entre multiples generaciones.
- Doblaje y rediseno de audio de material existente: con hasta 5 audios de referencia en la ruta de referencia a video se pueden condicionar timbre y estilo sonoro de la salida para adaptar un clip a una campana o idioma concretos.
- Integracion en agentes conversacionales: el servidor MCP en `https://api.muapi.ai/mcp` permite que un cliente compatible invoque la generacion de video como una herramienta mas, por ejemplo para producir clips bajo demanda desde un asistente de marketing.
- Estimacion de costes en herramientas internas: el endpoint `estimate-cost` devuelve el precio antes de ejecutar, lo que permite construir presupuestos por pieza y limitar el gasto en lots de generacion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware propio: el modelo se consume como API alojada en `https://api.muapi.ai/api/v1`, con autenticacion por clave.
- No hay datos de VRAM, GPU recomendadas ni de si el modelo cabe en tarjetas de consumo, porque no se distribuyen pesos.
- Opciones de despliegue: llamadas HTTP directas (ejemplo `curl` en la guia), un script Python de envio y consulta (`generate.py`) y el servidor MCP remoto configurable en clientes como Claude o Cursor mediante `mcp_config.json`.
- Latencia y throughput: no disponibles. El flujo documentado es asincrono (envio de peticion, obtencion de `request_id`, consulta posterior del resultado), por lo que la latencia real depende del servicio.
- Coste por peticion (USD, leido del endpoint `estimate-cost` el 30 de diciembre de 2026): 540p/5 s 0,15; 540p/30 s 0,90; 720p/5 s 0,30; 720p/30 s 1,80; 1080p/5 s 0,40; 1080p/30 s 2,40. Las opciones no listadas usan valores por defecto y el precio puede variar; el material de referencia añade coste.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos alternativos de generacion de video, ni parametros, contexto, benchmarks o licencias comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo descargable ni ejecutable en local. Cualquier dato de arquitectura o tamaño queda fuera del alcance de esta integracion.
- MuAPI es un servicio independiente y no la API oficial de Sand AI; la disponibilidad, los precios y los terminos pueden cambiar sin aviso.
- La licencia MIT cubre solo el codigo de ejemplo. El uso del servicio esta sujeto a los terminos de MuAPI, y las salidas deben cumplir esos terminos y la legislacion aplicable.
- Idioma documentado: unicamente ingles (`en`) para los prompts; no se garantiza el rendimiento con prompts en castellano u otros idiomas.
- Riesgo de artefactos visuales y de audio no cuantificado: no hay benchmarks ni evaluaciones publicadas en la informacion disponible.
- El coste es variable: las opciones no listadas usan valores por defecto y el uso de medios de referencia puede incrementar el precio, por lo que conviene consultar `estimate-cost` antes de ejecuciones grandes.
- La duracion maxima es de 30 segundos por peticion, lo que obliga a encadenar clips para piezas mas largas.
- Los campos `prompt` e `image_url` son obligatorios en las rutas correspondientes: una peticion sin ellos falla.
- No se documentan politicas de sesgo, moderacion ni retencion de datos en el material disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Magi-2-API
- Magi 2 en MuAPI: https://muapi.ai/magi-2
- Playground de texto a video: https://muapi.ai/playground/magi-2-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Magi-2-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
