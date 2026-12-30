# Muapi/Seedance-2.5-API

## Resumen

Seedance 2.5 es un modelo de generacion de video de ByteDance accesible a traves de la API REST alojada de MuAPI. Este repositorio de Hugging Face no contiene pesos del modelo: es una guia de integracion para consumir el servicio de pago de MuAPI, un proveedor independiente que no constituye la API oficial de ByteDance. La licencia MIT declarada cubre unicamente el codigo de ejemplo incluido en el repositorio.

El modelo cubre cuatro modos de generacion: texto a video, imagen a video, transicion entre primer y ultimo fotograma, y referencia multimodal (omni reference), que combina imagenes, clips de video y audio como guia. Admite resoluciones de salida de 480p, 720p, 1080p y 4K, relaciones de aspecto configurables (16:9, 9:16, 1:1, 4:3, 3:4, 21:9, 9:21 y adaptive) y clips de hasta 30 segundos de duracion.

Su relevancia radica en que expone un modelo de generacion de video de ultima generacion mediante una API REST con precios por peticion que escalan con la resolucion y la duracion, lo que permite integrarlo en pipelines de produccion sin infraestructura propia de inferencia. El precio base es de 0,85 USD por peticion a 480p y 5 segundos, y llega a 51 USD por peticion a 4K y 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de video; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; generacion de video de hasta 30 segundos) |
| Tipos de cuantizacion | no disponible (servicio alojado; no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el acceso al modelo es mediante API de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo (tipo de transformer, difusion o modelo hibrido), el numero de parametros, el volumen de datos de entrenamiento ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card del repositorio se limita a describir la interfaz de la API y sus parametros de entrada, sin detallar el diseno del modelo subyacente.

La unica informacion tecnica disponible se refiere a la capa de servicio: cuatro endpoints REST (`text-to-video`, `image-to-video`, `first-last-frame` y `omni-reference`) bajo la URL base `https://api.muapi.ai/api/v1`, con campos configurables como `duration` (4 a 30 segundos), `aspect_ratio`, `seed` (de -1 a 4294967295), `high_bitrate`, `resolution`, `draft` y `draft_request_id`. El endpoint `omni-reference` admite hasta 30 imagenes, 10 videos y 10 audios como referencias, con un campo `omni_reference_task_type` que acepta los valores `auto`, `reference`, `edit` y `extend`. Se menciona tambien soporte MCP (Model Context Protocol) en las etiquetas del repositorio.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con resoluciones de 480p, 720p, 1080p y 4K.
- Animacion de una imagen fija a video (image-to-video).
- Generacion de transiciones entre un fotograma inicial y uno final (first-last-frame), con hasta 2 imagenes.
- Generacion guiada por referencias multimodales (omni-reference): hasta 30 imagenes, 10 videos y 10 audios combinados.
- Control de duracion del clip entre 4 y 30 segundos.
- Seleccion de relacion de aspecto: adaptive, 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 y 9:21.
- Control de reproducibilidad mediante semilla (`seed`).
- Modo borrador (`draft`) con identificador de peticion para generaciones preliminares.
- Opcion de alto bitrate (`high_bitrate`).
- Integracion mediante API REST y soporte MCP.
- Tareas de edicion y extension de video en el modo omni-reference (`edit`, `extend`).

## Casos de uso

- Produccion de anuncios y piezas de marketing: generacion de clips de hasta 30 segundos en 1080p o 4K a partir de un prompt detallado, con control de relacion de aspecto para adaptar la misma pieza a formatos horizontales (16:9), verticales (9:16) y cuadrados (1:1) sin reentrenamiento.
- Prototipado rapido de storyboards: uso del modo borrador (`draft`) y de resolucion 480p a 0,85 USD por peticion para validar ideas de escenas antes de lanzar la renderizacion final en 4K.
- Animacion de material grafico existente: conversion de ilustraciones, fotos de producto o concept art en clips animados mediante el endpoint `image-to-video`, util en catalogos de e-commerce y presentaciones.
- Transiciones cinematograficas: generacion de interpolaciones entre dos fotogramas clave con `first-last-frame`, aplicable a montajes, aperturas de video y efectos de continuidad entre escenas.
- Edicion y extension de video con referencias: el modo `omni-reference` permite combinar hasta 30 imagenes, 10 videos y 10 audios para guiar la generacion, lo que sirve para extender clips existentes (`extend`) o reeditar tomas (`edit`) manteniendo coherencia visual y sonora.
- Integracion en pipelines automatizados de contenido: al ser una API REST con precios por peticion y soporte MCP, puede invocarse desde agentes y orquestadores para generar variaciones de video de forma programatica, por ejemplo en campanas con multiples versiones por audiencia.
- Generacion de video para redes sociales: clips verticales de 9:16 de 5 a 30 segundos con coste controlado (1,70 USD por peticion a 720p y 5 segundos), adecuados para publicacion directa en plataformas de video corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica en local; el modelo se consume como servicio alojado mediante API REST, por lo que no se requieren GPU propias.
- GPU recomendadas: no disponible (la inferencia se ejecuta en la infraestructura de MuAPI).
- Compatibilidad con GPU de consumo: no aplica, al no distribuirse pesos del modelo.
- Opciones de despliegue: cliente HTTP contra la API REST (`https://api.muapi.ai/api/v1`) o integracion mediante MCP; no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no hay pesos disponibles.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Coste por peticion como metrica operativa: 0,85 USD (480p, 5 s), 1,70 USD (720p, 5 s), 4,25 USD (1080p, 5 s), 8,50 USD (4K, 5 s); a 30 segundos, 5,10 USD (480p), 10,20 USD (720p), 25,50 USD (1080p) y 51 USD (4K). Los precios pueden variar y las referencias multimodales pueden incrementar el coste; existe un endpoint `estimate-cost` para consultarlos antes de ejecuciones grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seedance 2.5 (via MuAPI) | no disponible | clips de hasta 30 s; 480p a 4K | no disponible | MIT (solo codigo de ejemplo) | API REST de pago |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: es unicamente una guia de integracion de una API alojada y de pago.
- MuAPI es un servicio independiente y no la API oficial de ByteDance; la disponibilidad, el comportamiento y los precios dependen de ese proveedor.
- La licencia MIT cubre solo el codigo de ejemplo, no el modelo ni el servicio; el uso del modelo implica aceptar las condiciones comerciales de MuAPI.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026, pueden cambiar y las entradas de referencia (imagenes, videos, audio) pueden anadir coste.
- La duracion maxima por generacion es de 30 segundos; no se documenta soporte para clips mas largos en una sola peticion.
- El idioma declarado es unicamente ingles (`en`); no se documenta soporte multilingue en los prompts.
- No se detallan sesgos, tasas de alucinacion ni limitaciones de contenido del modelo en la informacion disponible.
- No hay datos de latencia, throughput ni benchmarks publicados, lo que dificulta estimar el rendimiento en produccion.
- El campo `prompt` aparece sin marca de obligatoriedad ni valores aceptados en las tablas de campos de la model card; conviene consultar la documentacion de la API para confirmar su comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.5-API
- Pagina del modelo en MuAPI: https://muapi.ai/seedance-2.5
- Playground de text-to-video: https://muapi.ai/playground/seedance-2.5-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos de prompts en GitHub: https://github.com/Anil-matcha/awesome-seedance-2.5-api-prompts
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/seedance-2.5-text-to-video/estimate-cost
