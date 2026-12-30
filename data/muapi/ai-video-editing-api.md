# Muapi/AI-Video-Editing-API

## Resumen

Muapi/AI-Video-Editing-API no es un modelo de IA al uso, sino un repositorio de integracion que documenta una API REST alojada y de pago para edicion de video mediante IA. Lo publica Muapi, un servicio independiente que actua como intermediario sobre modelos de terceros (Wan 2.7, Seedance 2.0/2.5 y Runway Aleph) y expone sus capacidades bajo una unica clave de API en `https://api.muapi.ai/api/v1`.

El repositorio no contiene pesos: es una guia de integracion con endpoints, campos de peticion, ejemplos con `curl` y tarifas por peticion. Resuelve el problema de acceder a varios modelos de video-to-video sin gestionar infraestructura GPU propia ni contratar multiples proveedores, a precios que van desde 0,01 USD por peticion en la composicion de clips hasta 51 USD en una generacion en 4K de 30 segundos.

Su relevancia radica en la combinacion de edicion de video guiada por prompt, soporte de imagenes de referencia (hasta 30 en Seedance 2.5), salida con audio y resolucion hasta 4K, y la exposicion de los endpoints tambien mediante MCP, lo que facilita integrarlos en flujos de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (API alojada sobre modelos de terceros: Wan 2.7, Seedance 2.0/2.5 y Runway Aleph) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (duracion de video de entrada/salida entre 4 y 30 s segun endpoint) |
| Tipos de cuantizacion | No disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el uso de la API se rige por los terminos de Muapi) |
| Formato de pesos | No disponible (no se distribuyen pesos; se consumen resultados via REST) |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura de los modelos subyacentes ni sobre sus datos de entrenamiento, numero de tokens, composicion del dataset o tecnicas de alineacion (RLHF, DPO). El repositorio describe exclusivamente la capa de servicio: una API REST con base `https://api.muapi.ai/api/v1`, autenticacion mediante cabecera `x-api-key`, un patron asincrono de envio de trabajos (`POST` con devolucion de `request_id`) y consulta de resultados mediante `predictions/REQUEST_ID/result`, y un endpoint `estimate-cost` para consultar el coste antes de lanzar una peticion.

Los endpoints disponibles cubren seis funciones: `wan2.7-video-edit` (edicion guiada por prompt con imagenes de referencia opcionales, resolucion 720p/1080p, duracion 0-10 s y ajuste de audio en modo `auto` u `origin`), `seedance-v2.0-video-edit` (hasta 1 video, 9 imagenes y 3 audios; calidad `basic`/`high`; duracion 4-15 s), `seedance-2.5-video-edit` (hasta 30 imagenes y 10 audios, generacion de audio activada por defecto, resolucion hasta 4K, duracion 4-30 s y relacion de aspecto adaptable o de 16:9 a 9:21), `runway-aleph-v2v` (transformacion de estilo preservando movimiento y estructura), `video-combiner` (union secuencial de clips con relacion de aspecto final configurable) y `autocrop` (recorte y reencuadre de un segmento temporal con seguimiento de sujeto por IA). La capa de servicio es agnostica al idioma, pero el repositorio se etiqueta solo en ingles.

## Capacidades

- Edicion de video a partir de prompt en lenguaje natural (video-to-video) con preservacion de identidad, composicion y movimiento del video de referencia.
- Condicionamiento con imagenes de referencia de sujeto u objeto (hasta 30 en Seedance 2.5, 9 en Seedance 2.0, `images_list` en Wan 2.7).
- Prompt negativo para controlar elementos no deseados (endpoint Wan 2.7).
- Generacion y gestion de audio: generacion automatica por defecto en Seedance 2.5, carga de hasta 10 archivos de audio en 2.5 y 3 en 2.0, y ajuste `auto`/`origin` en Wan 2.7.
- Salida configurable en resolucion (480p, 720p, 1080p, 4K), duracion (hasta 30 s), relacion de aspecto (adaptativa, 16:9, 9:16, 1:1, 4:3, 3:4, 21:9, 9:21) y bitrate alto.
- Control reproducible mediante semilla (`seed` de -1 a 4294967295 en Seedance 2.5).
- Transformacion de estilo y escena sobre footage existente manteniendo la estructura de movimiento (Runway Aleph).
- Composicion de multiples clips en un video continuo y reencuadre automatico con seguimiento de sujeto.
- Integracion con agentes y flujos automatizados via REST y MCP.
- Consulta de coste previa por peticion (`estimate-cost`) y modo sincrono opcional en `autocrop` (`sync`).
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling generico ni modo de pensamiento; el repositorio no menciona etiquetas think.

## Casos de uso

- Reestilizacion de piezas de archivo para redes sociales: usar `runway-aleph-v2v` para transformar footage existente en un look cinematografico manteniendo el movimiento original, con relacion de aspecto ajustada a 9:16 para vertical.
- Localizacion de spots publicitarios sin rodaje adicional: `wan2.7-video-edit` reescribe iluminacion, clima o elementos concretos del plano; las imagenes de referencia fijan el producto para que la edicion no lo altere.
- Produccion de variantes creativas a escala: `seedance-2.5-video-edit` genera versiones con diferentes referencias visuales (hasta 30 imagenes) y relaciones de aspecto por un coste desde 0,85 USD en 480p de 5 s, lo que permite A/B testing de creatividades.
- Montaje automatizado de piezas largas: `video-combiner` une clips de 5 y 10 s en un video final continuo, con opcion `auto` para conservar el aspecto del primer clip, util en pipelines de contenido generado por lotes.
- Reencuadre de video para publicacion multiplataforma: `autocrop` toma un segmento delimitado por `start_time` y `end_time` y lo recorta a 9:16 o 4:5 con seguimiento de sujeto, eliminando el trabajo manual de encuadre.
- Noticiero o pieza con audio integrado: `seedance-2.5-video-edit` ofrece generacion de audio activada por defecto y hasta 10 pistas de audio, apto para piezas donde el prompt define ambiente sonoro o narracion.
- Agentes que operan sobre video: exponer los endpoints por MCP permite que un agente decida entre combinar, recortar o editar segmentos segun la instruccion del usuario, sin orquestacion manual de varios proveedores.
- Prototipado rapido de edicion en productos: una unica clave de API y un patron asincrono con `request_id` simplifican construir demos de edicion de video sin provisionar GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad perceptual, FID, CLIP score ni comparaciones cuantitativas entre los endpoints; solo ofrece precios por peticion y restricciones de parametros.

## Requisitos de hardware

- No se requiere hardware propio: la inferencia se ejecuta en la infraestructura del proveedor y se consume por REST.
- El cliente solo necesita conectividad HTTPS y una clave de API en la cabecera `x-api-key`.
- No aplica VRAM, ni GPU especificas (A100, H100, RTX 4090) para el consumidor del servicio.
- Despliegue: cliente HTTP propio, `curl` en scripts de linea de comandos o integracion MCP para asistentes y agentes. No aplica vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada; el patron de envio con `request_id` y consulta posterior implica procesamiento asincrono.
- Coste como sustituto de la capacidad de computo: entre 0,01 USD (`video-combiner`) y 51 USD (`seedance-2.5-video-edit`, 4K, 30 s).

## Comparativa con modelos similares

| Alternativa | Tipo | Acceso | Precio por peticion | Licencia / condiciones | Observaciones |
|---|---|---|---|---|---|
| Muapi AI Video Editing API | Agregador de API sobre Wan 2.7, Seedance 2.0/2.5 y Runway Aleph | REST y MCP, clave unica | 0,01 a 51 USD | MIT en el codigo de ejemplo; terminos del servicio para el uso | Repositorio sin pesos; interfaz unificada para varios modelos |
| Wan 2.7 (video edit) | Modelo de edicion de video | Acceso directo a traves del proveedor original | No disponible | No disponible | Endpoint `wan2.7-video-edit` de esta API lo expone; el repositorio advierte que Muapi no es la API oficial del fabricante |
| Seedance 2.0 / 2.5 | Modelos de edicion de video | Acceso directo a traves del proveedor original | No disponible | No disponible | Expuestos por `seedance-v2.0-video-edit` y `seedance-2.5-video-edit`; el repositorio no es la API oficial |
| Runway Aleph V2V | Modelo de transformacion video-to-video | Acceso directo a traves del proveedor original | No disponible | No disponible | Expuesto por `runway-aleph-v2v`; el repositorio no es la API oficial |

No se dispone de datos propios de los modelos originales (parametros, contexto, licencia oficial) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no se puede ejecutar en local ni auditar el modelo; todo pasa por un servicio de terceros con coste por peticion.
- Muapi es un servicio independiente y no la API oficial de los fabricantes de los modelos (Wan, Seedance, Runway); su disponibilidad, precios y politicas pueden cambiar.
- La licencia MIT cubre unicamente el codigo de ejemplo; la licencia del modelo subyacente y las condiciones de uso comercial de las salidas deben verificarse con el proveedor y los terminos de Muapi, no estan documentadas aqui.
- Los precios listados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026, ignorando opciones no indicadas, y pueden variar; las entradas como medios de referencia pueden incrementar el coste.
- Idioma declarado: solo ingles (`en`); no se documenta el comportamiento de los prompts en otros idiomas.
- Duracion de salida acotada por endpoint: 0-10 s en Wan 2.7, 4-15 s en Seedance 2.0 y 4-30 s en Seedance 2.5; no hay videos largos en una sola peticion.
- No se documentan sesgos, tasa de alucinacion ni limites de moderacion de contenido; en edicion de video los fallos se manifiestan como artefactos, perdida de identidad del sujeto o incoherencias temporales.
- No hay informacion sobre retencion de datos, privacidad de los videos subidos ni limites de tasa (rate limits) en la documentacion disponible.
- Descargas y likes del repositorio son cero, y tiene pocas horas de vida (creado el 30 de diciembre de 2026): madurez y soporte no verificados.
- El ejemplo de `curl` de la guia queda truncado en el README al consultar el resultado de la prediccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/AI-Video-Editing-API
- Playground de Wan 2.7 Video Edit: https://muapi.ai/playground/wan2.7-video-edit
- Portal de MuAPI: https://muapi.ai/
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/AI-Video-Editing-API
- Base de la API: https://api.muapi.ai/api/v1
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/wan2.7-video-edit/estimate-cost
