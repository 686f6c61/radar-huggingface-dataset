# Muapi/Wan-3.0-API

## Resumen

Muapi/Wan-3.0-API es un repositorio de Hugging Face que documenta la integracion con la API REST alojada de MuAPI para acceder a la familia de modelos generativos Wan de Alibaba (versiones 2.5, 2.6, 3.0 y 3.0 Prime) en modalidades de texto a video y texto a imagen. No contiene pesos del modelo: es una guia de integracion de un servicio de pago operado por MuAPI, un proveedor independiente que no es la API oficial de Alibaba.

El modelo Wan 3.0 subyacente genera clips de video con audio sincronizado a partir de un prompt de texto, con resolucion, relacion de aspecto y duracion configurables (hasta 30 segundos y 1080p en el endpoint `wan3.0-text-to-video`), e incluye un modo de razonamiento opcional (`thinking_mode`) y control de semilla. Su relevancia radica en que expone un modelo de video generativo de ultima generacion mediante una API REST con precios por peticion desde 0,25 USD, sin necesidad de infraestructura GPU propia.

La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no el servicio ni los modelos subyacentes. La arquitectura, el numero de parametros y los datos de entrenamiento de Wan 3.0 no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (duracion de video configurable de 2 a 30 s en `wan3.0-text-to-video`) |
| Tipos de cuantizacion | no disponible (servicio alojado, sin pesos publicados) |
| Idiomas soportados | ingles (prompts) |
| Licencia | MIT (solo codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso via API REST) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de Wan 3.0 (tipo de red, parametros, mecanismo de atencion ni integracion del audio) en la documentacion disponible. El repositorio describe unicamente la interfaz de la API: endpoints REST bajo `https://api.muapi.ai/api/v1`, con soporte adicional de MCP segun las etiquetas del modelo.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. El repositorio indica explicitamente que no aloja pesos y que es una guia de integracion de un servicio alojado de pago.

## Capacidades

- Generacion de video a partir de texto con audio sincronizado (`enable_audio` activado por defecto en Wan 3.0).
- Control de resolucion (480p, 720p, 1080p), relacion de aspecto (`adaptive`, 16:9, 9:16, 1:1, 4:3, 3:4) y duracion (2 a 30 segundos) en `wan3.0-text-to-video`.
- Modo de razonamiento opcional (`thinking_mode`, desactivado por defecto).
- Control de semilla para reproducibilidad (`seed`, por defecto -1).
- Generacion de texto a imagen mediante el endpoint `wan2.5-text-to-image`.
- Generacion de video con audio de entrada opcional (`audio_url`) en los endpoints 2.5 y 2.6.
- Soporte de plano unico o multiple en `wan2.6-text-to-video` (`shot_type`: `single`, `multi`).
- Variante de mayor fidelidad (`wan3.0-prime-text-to-video`) y variante rapida (`wan2.5-text-to-video-fast`).
- Integracion mediante API REST con clave unica y soporte de MCP.

## Casos de uso

- Produccion de anuncios y piezas publicitarias: `wan3.0-text-to-video` genera clips de hasta 30 segundos en 1080p con audio sincronizado, adecuado para creatividades verticales (9:16) de redes sociales sin infraestructura GPU.
- Prototipado de conceptos audiovisuales: el modo `thinking_mode` y la relacion de aspecto `adaptive` permiten explorar escenas con coherencia narrativa antes de pasar a produccion.
- Video musical o narrativa breve: la duracion configurable de 2 a 30 segundos y el audio integrado facilitan secuencias sincronizadas a partir de un guion textual.
- Generacion de imagenes para productos y paisajes: `wan2.5-text-to-image` a 0,04 USD por peticion sirve para bocetos de producto, fondos y composiciones cinematograficas.
- Creacion de contenido para redes sociales con requisitos de coste: `wan2.5-text-to-video-fast` ofrece clips de 5 a 10 segundos en 720p/1080p desde 0,44 USD, util para volumen alto de piezas cortas.
- Integracion en agentes y automatizaciones: el soporte de MCP y la API REST permiten invocar la generacion de video desde flujos de trabajo automatizados (por ejemplo, pipelines de marketing que generan variantes a partir de un brief).
- Escenas multi-plano para fantasia o ciencia ficcion: `wan2.6-text-to-video` con `shot_type: multi` y 15 segundos maximos esta orientado a secuencias con profundidad atmosferica y movimiento de camara fluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU local: el modelo se consume como servicio alojado mediante API REST.
- Infraestructura minima: cualquier cliente capaz de realizar peticiones HTTPS a `https://api.muapi.ai/api/v1`.
- No aplican opciones de despliegue local como vLLM, llama.cpp, Ollama o TGI, ya que no se distribuyen pesos.
- Latencia y throughput no disponibles; dependen del servicio de MuAPI y de los parametros de resolucion y duracion solicitados.
- Coste por peticion como sustituto del coste de hardware: desde 0,25 USD (480p, 5 s en `wan3.0-text-to-video`) hasta 8,4 USD (1080p, 30 s en `wan3.0-prime-text-to-video`), segun la tabla publicada el 30 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan 3.0 via MuAPI | no disponible | hasta 30 s, 1080p, audio sincronizado | no disponible | MIT (solo codigo de ejemplo) | API de pago |
| Wan 3.0 Prime via MuAPI | no disponible | hasta 30 s, 1080p, audio sincronizado | no disponible | MIT (solo codigo de ejemplo) | API de pago, mayor coste |
| Wan 2.6 via MuAPI | no disponible | hasta 15 s, 1080p | no disponible | MIT (solo codigo de ejemplo) | API de pago |
| Wan 2.5 via MuAPI | no disponible | hasta 10 s, 1080p | no disponible | MIT (solo codigo de ejemplo) | API de pago |

No se dispone de datos de modelos comparables de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una guia de integracion de un servicio de pago de terceros (MuAPI), no la API oficial de Alibaba.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del servicio esta sujeto a las condiciones y precios de MuAPI.
- Los precios pueden cambiar y las entradas adicionales (como medios de referencia) pueden incrementar el coste; se recomienda consultar el endpoint `estimate-cost` antes de ejecuciones grandes.
- Los prompts solo estan soportados en ingles segun la etiqueta de idioma del repositorio.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, calidad real de salida ni limitaciones de contenido del modelo subyacente.
- No se dispone de datos de arquitectura, entrenamiento ni benchmarks que permitan evaluar el rendimiento de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Wan-3.0-API
- Pagina de Wan 3.0 en MuAPI: https://muapi.ai/wan-3
- Playground: https://muapi.ai/playground/wan2.5-text-to-video
- Obtencion de clave API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Wan-3.0-Prime-API
