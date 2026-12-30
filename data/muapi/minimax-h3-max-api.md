# Muapi/MiniMax-H3-Max-API

## Resumen

MiniMax H3 Max API es una integracion de terceros que expone mediante REST un modelo de generacion de video de MiniMax (texto a video e imagen a video) a traves de la plataforma Muapi. El repositorio de Hugging Face no contiene pesos: es una guia de integracion de una API alojada y de pago, operada por Muapi, un servicio independiente que no constituye la API oficial de MiniMax.

El modelo subyacente, MiniMax H3 Max, resuelve la generacion de video de alta fidelidad de hasta 1080p a partir de prompts de texto, imagenes de origen, o combinaciones de referencias multimodales (imagenes, videos y audio). Ofrece dos variantes operativas, la estandar y la Turbo, esta ultima con menor coste por peticion (desde 0,125 USD en 480p y 5 segundos) y menor latencia.

Es relevante para desarrolladores que necesitan integrar generacion de video en productos sin gestionar infraestructura de inferencia: la API expone cinco endpoints (texto a video, imagen a video, referencia a video y sus versiones Turbo), con parametros de duracion de 5 a 15 segundos, resoluciones de 480p, 768p y 1080p, relaciones de aspecto configurables y control mediante semilla. Los detalles de arquitectura, parametros y contexto del modelo subyacente no han sido publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (cubre solo el codigo de ejemplo; el modelo es de pago via API) |
| Formato de pesos | No aplica (repositorio sin pesos; API REST alojada) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo MiniMax H3 Max en la documentacion disponible. El repositorio describe exclusivamente la capa de integracion: una API REST con base en `https://api.muapi.ai/api/v1` que expone cinco endpoints (`minimax-h3-max-text-to-video`, `minimax-h3-max-turbo-text-to-video`, `minimax-h3-max-image-to-video`, `minimax-h3-max-reference-to-video` y `minimax-h3-max-turbo-image-to-video`).

Los parametros de generacion incluyen `prompt`, `aspect_ratio` (21:9, 16:9, 4:3, 1:1, 3:4 y 9:16, con opcion `adaptive` en el endpoint de referencia), `resolution` (480p, 768p y 1080p), `duration` (de 5 a 15 segundos), `prompt_expansion_mode` (disabled, balanced o quality) y `seed`. El endpoint de referencia a video admite hasta 9 imagenes, 3 videos y 3 audios como referencias. No hay datos sobre datos de entrenamiento, tokens, componentes del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto hasta 1080p, con duracion configurable de 5 a 15 segundos.
- Generacion de video a partir de una imagen de origen, con soporte opcional de imagen final (`end_image_url`) para interpolar la secuencia.
- Generacion de video a partir de referencias multimodales: hasta 9 imagenes, 3 videos y 3 audios combinados con un prompt.
- Variantes Turbo con menor coste y menor latencia para los modos texto a video e imagen a video.
- Control de la relacion de aspecto entre seis formatos (21:9, 16:9, 4:3, 1:1, 3:4 y 9:16).
- Expansion de prompt configurable en tres modos (disabled, balanced y quality).
- Reproducibilidad mediante semilla.
- Integracion por codigo mediante REST API y soporte anunciado de MCP.
- Consulta de coste previo a la ejecucion mediante el endpoint `estimate-cost`.

## Casos de uso

- Generacion automatica de clips publicitarios para redes sociales: el modelo permite elegir entre formatos vertical (9:16) y cuadrado (1:1) con duraciones de 5 a 15 segundos, adecuado para campanas de pago por impresion.
- Animacion de imagenes de producto en comercio electronico: el endpoint imagen a video convierte una fotografia de catalogo en un clip de producto sin necesidad de equipo de produccion de video.
- Prototipado rapido de guiones para cine y publicidad: la generacion texto a video sirve para validar escenas antes de produccion, con el modo de expansion de prompt en calidad para obtener mayor detalle.
- Produccion musical y creacion audiovisual con referencias: el endpoint de referencia a video admite hasta 3 audios y 3 videos de referencia, util para generar videos musicales sincronizados con material existente.
- Automatizacion de contenido editorial y periodistico: la API permite integrar la generacion en un CMS mediante una peticion REST que devuelve un video generado a partir de un titular o resumen.
- Generacion de video en pipelines de agentes: el soporte de MCP y REST permite que un agente automatizado solicite videos en funcion de los resultados de otras herramientas del flujo.
- Personalizacion de plantillas de video para aplicaciones moviles: la combinacion de imagen inicial, imagen final y prompt permite crear transiciones controladas y reproducibles gracias al parametro `seed`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el modelo se consume como API alojada mediante REST; el cliente solo necesita conectividad de red y una clave de API (`MUAPI_API_KEY`).
- No se requiere GPU local ni VRAM: toda la inferencia ocurre en la infraestructura de Muapi.
- No hay requisitos de despliegue local con vLLM, llama.cpp, Ollama o TGI; la unica opcion documentada es consumir los endpoints `https://api.muapi.ai/api/v1`.
- La latencia y el throughput no estan documentados; el repositorio distingue una modalidad Turbo de menor coste y velocidad mayor, sin cifras concretas.
- El limitante operativo es el coste por peticion: segun la tarifa consultada el 30 de diciembre de 2026, 480p y 5 segundos cuesta 0,25 USD en modalidad estandar y 0,125 USD en Turbo; 1080p y 15 segundos cuesta 3,12 USD en estandar y 1,56 USD en Turbo.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resolucion maxima | Duracion | Licencia | Precio orientativo |
|---|---|---|---|---|---|
| MiniMax H3 Max (via Muapi) | API REST de pago | 1080p | 5-15 s | MIT (codigo); API de pago | Desde 0,125 USD/peticion |
| MiniMax H3 Max Turbo (via Muapi) | API REST de pago | 1080p | 5-15 s | MIT (codigo); API de pago | Desde 0,125 USD/peticion |
| Otros modelos de generacion de video comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada sobre sesgos del modelo.
- Riesgo de alucinacion: no evaluado; la generacion de video a partir de textos cortos puede producir contenido no fiel al prompt, y el modo de expansion de prompt altera el resultado.
- Limitacion de idioma: la informacion disponible indica solo ingles (`en`) como idioma declarado.
- Restriccion de licencia: la licencia MIT del repositorio cubre unicamente el codigo de ejemplo; el uso del modelo esta sujeto a los terminos y precios del servicio de Muapi.
- Muapi es un servicio independiente y no la API oficial de MiniMax; la continuidad, calidad del servicio y la politica de cambios dependen de ese tercero.
- Los precios pueden variar y los medios de referencia (imagenes, videos, audio) pueden incrementar el coste; conviene consultar el endpoint `estimate-cost` antes de ejecuciones masivas.
- El repositorio no contiene pesos, por lo que no es posible ejecutar el modelo en local ni auditar su arquitectura.
- No hay datos de benchmarks, por lo que no es posible estimar su calidad objetiva frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/MiniMax-H3-Max-API
- Pagina del modelo en Muapi: https://muapi.ai/minimax-h3-max
- Playground de texto a video: https://muapi.ai/playground/minimax-h3-max-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
