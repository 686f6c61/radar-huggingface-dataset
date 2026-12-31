# Muapi/Vidu-Q4-Uncensored-API

## Resumen

Vidu Q4 Uncensored API es un repositorio de Hugging Face que no contiene pesos de modelo, sino una guia de integracion para una API REST alojada y de pago operada por MuAPI. El servicio expone la ruta "Spicy" de Vidu Q4, una variante con moderacion de contenido relajada orientada a generacion de video a partir de imagenes (image-to-video) y de imagenes y audio de referencia (reference-to-video). El autor del repositorio es Muapi y la licencia MIT declarada cubre unicamente el codigo de ejemplo, no el modelo ni el servicio.

El modelo subyacente (Vidu Q4) permite animar una imagen de primer fotograma en clips de 3 a 16 segundos, hasta 4K, con dialogo sincronizado y efectos de sonido, o construir clips equivalentes a partir de hasta 15 imagenes de referencia y 3 clips de audio. La etiqueta "Uncensored" describe el nivel de moderacion de la ruta, no implica ausencia de restricciones y el propio autor advierte de que las solicitudes pueden seguir siendo rechazadas por moderacion.

Es relevante ahora porque ofrece una via de acceso gestionada (REST API, servidor MCP remoto y playground) a una capacidad de generacion de video con audio integrado sin necesidad de infraestructura propia. El repositorio se limita a documentar endpoints, campos de peticion, precios por peticion y ejemplos de cliente; no publica especificaciones tecnicas del modelo de difusion subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo se consume como API alojada; el repositorio no contiene pesos ni describe la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 20.000 caracteres en ambos endpoints) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun el metadato `language: en`) |
| Licencia | MIT (cubre solo el codigo de ejemplo; el modelo y el servicio no se distribuyen) |
| Formato de pesos | no disponible (no se publican pesos; la integracion es REST y MCP) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo de generacion de video: el repositorio declara explicitamente que no contiene pesos y que es una guia de integracion para una API alojada de terceros. No hay datos sobre numero de parametros, corpus de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

Los detalles operativos documentados se refieren a la interfaz del servicio: el endpoint `POST /vidu-q4-spicy-image-to-video` anima una imagen de primer fotograma y hereda su relacion de aspecto; el endpoint `POST /vidu-q4-spicy-reference-to-video` combina hasta 15 imagenes de referencia y hasta 3 clips de audio con relacion de aspecto configurable. Ambos generan clips de 3 a 16 segundos, con resolucion entre 540p y 4k, audio activado por defecto y prompt opcional (obligatorio en reference-to-video). La integracion se realiza mediante REST sobre `https://api.muapi.ai/api/v1`, con autenticacion por cabecera `x-api-key`, un flujo asincrono basado en `request_id` y consulta posterior del resultado, y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP en streaming y token bearer.

## Capacidades

- Generacion de video (image-to-video): anima una imagen de primer fotograma combinada con un prompt de movimiento opcional.
- Generacion de video condicionada por referencias (reference-to-video): hasta 15 imagenes y 3 clips de audio, con relacion de aspecto seleccionable (16:9, 9:16, 1:1, 4:3, 3:4).
- Duracion configurable de 3 a 16 segundos por clip.
- Resoluciones de salida de 540p, 720p, 1080p, 2k y 4k.
- Audio sincronizado: dialogo y efectos de sonido generados junto al video, activables o desactivables (`audio`, por defecto `true`).
- Consistencia de sujetos entre tomas mediante referencia a multiples imagenes.
- Prompts extensos de hasta 20.000 caracteres.
- Integracion como API REST con identificacion por API key y como servidor MCP remoto para clientes tipo Claude o Cursor.
- Estimacion de coste por peticion mediante el endpoint `estimate-cost`.
- No disponible: capacidades multimodales de entrada de texto, vision, razonamiento, codigo o tool calling generico propias de un LLM.

## Casos de uso

- Prototipado de anuncios de video corto: animar una imagen de producto en un clip de 5 segundos a 1080p o 2k con audio, a coste de entre 0,69 y 1,0925 USD por peticion, sin entrenar ni alojar un modelo de difusion de video.
- Produccion editorial con personajes recurrentes: usar el endpoint reference-to-video con hasta 15 imagenes para mantener la coherencia del personaje entre planos a lo largo de varios clips de 3 a 16 segundos.
- Generacion de clips con locucion o efectos: aprovechar la generacion de audio sincronizado para crear piezas con dialogo integrado, evitando un pipeline separado de TTS y sincronizacion.
- Automatizacion mediante MCP: registrar el servidor `https://api.muapi.ai/mcp` en un agente que reciba demandas en lenguaje natural y solicite clips via referencias y audio, con seguimiento del estado por `request_id`.
- Iteracion de relaciones de aspecto para redes sociales: generar variantes 16:9, 9:16, 1:1, 4:3 y 3:4 del mismo material de referencia sin rehacer la ingesta.
- Validacion de costes antes de lotes grandes: integrar `POST /models/vidu-q4-spicy-image-to-video/estimate-cost` en un pipeline de control de gasto para calcular el coste de 540p a 4k con 5 o 16 segundos antes de lanzar la generacion.
- Previsualizacion de animatic o storyboard: convertir una imagen fija de una escena en un clip de 3 a 5 segundos a 720p (0,5462 USD para 5 segundos) para validar el encuadre antes de una produccion mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No hay requisitos de GPU locales: el servicio se consume como API REST alojada, por lo que toda la computacion se ejecuta en la infraestructura de MuAPI.
- Cualquier maquina capaz de realizar peticiones HTTPS y de almacenar los ficheros de salida (clips de hasta 4k y 16 segundos con audio) puede integrarse.
- No es necesario instalar vLLM, llama.cpp, Ollama ni TGI, ni disponer de VRAM de consumo.
- El cliente MCP remoto requiere un entorno compatible con transporte HTTP en streaming (por ejemplo, Claude o Cursor) y el token bearer de la API.
- Latencia y throughput: no disponibles. El flujo documentado es asincrono (envio de la peticion, recepcion de `request_id` y consulta del resultado), sin cifras de tiempo de respuesta ni concurrencia publicadas.
- Coste por peticion como sustituto de los requisitos de calculo: 0,2587 USD por 540p y 5 segundos, hasta 7,176 USD por 4k y 16 segundos, segun la lectura del endpoint `estimate-cost` el 31 de diciembre de 2026.

## Comparativa con modelos similares

| Aspecto | Vidu Q4 Uncensored API (MuAPI) | Otros modelos image-to-video | No disponible |
|---|---|---|---|
| Distribucion | API REST alojada de pago, sin pesos publicados | no disponible | no disponible |
| Tarifa | Desde 0,2587 USD por peticion | no disponible | no disponible |
| Duracion de salida | 3-16 segundos | no disponible | no disponible |
| Resolucion maxima | 4k | no disponible | no disponible |
| Audio integrado | Si (dialogo y efectos de sonido) | no disponible | no disponible |
| Referencias de entrada | Hasta 15 imagenes y 3 clips de audio | no disponible | no disponible |
| Licencia | MIT solo para el codigo de ejemplo | no disponible | no disponible |

No se han encontrado en la informacion proporcionada modelos concretos comparables con especificaciones o precios verificables, por lo que el resto de la comparativa queda como no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni informacion arquitectonica del modelo: cualquier evaluacion tecnica del modelo subyacente (calidad, sesgos, entrenamiento) no puede realizarse con los datos disponibles.
- "Uncensored" designa el nivel de moderacion de la ruta Spicy, no una ausencia de restricciones: las peticiones pueden seguir siendo rechazadas por moderacion.
- Uso exclusivo para adultos (18+) y prohibicion estricta de contenido sexual con menores, de sexualizar a personas reales y de usar la imagen de otros sin consentimiento.
- MuAPI es un servicio independiente y no es la API oficial de Vidu; no se ofrece ninguna garantia de disponibilidad o continuidad del servicio.
- Los precios son dinamicos: la propia model card advierte de que pueden cambiar y de que las entradas adicionales (materiales de referencia) pueden incrementar el coste. Conviene consultar `estimate-cost` antes de lotes grandes.
- Idioma declarado: unicamente ingles; se desconoce el comportamiento del servicio con prompts en castellano.
- Riesgo de alucinacion: no es aplicable en el sentido de un LM de texto, pero los prompts solo restringen parcialmente el resultado y el resultado real depende del modelo no documentado.
- Todos los usos deben cumplir los terminos de MuAPI y la legislacion aplicable; la licencia MIT no exime de esa exigencia.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta; no hay evidencia publica de adopcion.
- Los datos de la ficha reflejan la informacion disponible a 31 de diciembre de 2026.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Muapi/Vidu-Q4-Uncensored-API
- Vidu Q4 Uncensored en MuAPI: https://muapi.ai/vidu-spicy
- Playground: https://muapi.ai/playground/vidu-q4-spicy-image-to-video
- Obtencion de API key: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Vidu-Spicy-API
- Cliente Python de referencia: `generate.py` (en el repositorio)
- Configuracion MCP para Cursor: `mcp_config.json` (en el repositorio)
- Especificacion OpenAPI: `openapi.json` (en el repositorio)
- Endpoint base de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Paper: no disponible
- Blog o anuncio oficial: no disponible
