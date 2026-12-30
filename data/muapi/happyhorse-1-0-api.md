# Muapi/HappyHorse-1.0-API

## Resumen

HappyHorse 1.0 API es un repositorio de integracion, no un modelo de pesos abiertos. Documenta el acceso al modelo de generacion de video HappyHorse 1.0 de Alibaba a traves de la API REST alojada y de pago de MuAPI, un servicio independiente que no es la API oficial de Alibaba. El repositorio no contiene pesos: solo guia de endpoints, ejemplos de codigo y precios, y la licencia MIT cubre exclusivamente el codigo de ejemplo. El pipeline declarado en Hugging Face es text-to-video y el unico idioma soportado es ingles.

El modelo subyacente cubre cuatro modalidades: texto a video, imagen a video, referencias a video (condicionado por entre 1 y 9 imagenes de referencia mas un prompt textual) y edicion de video mediante instruccion en lenguaje natural. Los clips generados tienen una duracion configurable de 3 a 15 segundos, resolucion seleccionable de 720p o 1080p y relaciones de aspecto 16:9, 9:16, 1:1, 4:3 y 3:4. Los precios por peticion van de 0,21 USD (edicion de video a 720p) a 6,3 USD (reference-to-video a 1080p y 15 segundos), segun la tabla publicada el 30 de diciembre de 2026.

Es relevante para desarrolladores que necesitan generar o editar video sin gestionar infraestructura propia, ya que MuAPI expone una clave unica, un endpoint de estimacion de coste y un servidor MCP remoto compatible con clientes como Claude o Cursor. Conviene tener presente que la informacion disponible no incluye arquitectura, numero de parametros ni datos de entrenamiento del modelo de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el servicio es una API gestionada; no se distribuyen pesos) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo del repositorio) |
| Formato de pesos | no disponible: el repositorio no contiene pesos |
| Pipeline (Hugging Face) | text-to-video |
| Proveedor del modelo | Alibaba |
| Proveedor de la API | MuAPI (servicio independiente, no oficial de Alibaba) |
| Modalidades | texto a video, imagen a video, referencias a video, edicion de video |
| Duracion del clip | 3 a 15 segundos (por defecto 5) |
| Resolucion de salida | 720p o 1080p (por defecto 720p) |
| Relaciones de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4 (por defecto 16:9) |
| Imagenes de entrada | 1 en imagen a video; hasta 9 en referencias a video; hasta 5 en edicion de video |
| Audio | ajuste `auto` u `origin` en edicion de video |
| Semilla | rango 0 a 2147483647 en referencias a video y edicion de video |
| URL base de la API | https://api.muapi.ai/api/v1 |
| Precio minimo | 0,21 USD por peticion (edicion de video a 720p) |
| Precio maximo publicado | 6,3 USD por peticion (referencias a video, 1080p, 15 s) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible ningun dato sobre la arquitectura del modelo HappyHorse 1.0 de Alibaba: ni tipo de red, ni numero de parametros, ni longitud de contexto, ni metodologia de entrenamiento, ni uso de datos sinteticos, RLHF o ajuste por preferencias. El repositorio de MuAPI es exclusivamente una guia de integracion de la API alojada y la model card del autor no describe el modelo subyacente.

Lo unico documentado a nivel tecnico es la interfaz de servicio: cuatro endpoints REST con parametros de resolucion, duracion, relacion de aspecto, semilla e imagenes de referencia, un endpoint de estimacion de coste por modelo, un flujo de envio y consulta asincrona basado en `request_id`, y un servidor MCP remoto sobre streamable HTTP con autenticacion por token bearer. El repositorio incluye `generate.py` (ejemplo de envio y sondeo en Python), `openapi.json` y `mcp_config.json` para Cursor.

## Capacidades

- Generacion de video a partir de texto: el endpoint `happy-horse-1-text-to-video` produce clips estilizados y expresivos con duracion de 3 a 15 segundos y resolucion hasta 1080p.
- Animacion de imagenes fijas: `happy-horse-1-image-to-video` admite una imagen de entrada y un prompt opcional.
- Generacion condicionada por referencias: `happy-horse-1-reference-to-video` acepta entre 1 y 9 imagenes de referencia junto a un prompt obligatorio, lo que permite fijar identidad o estilo visual.
- Edicion de video por instruccion en lenguaje natural: `happy-horse-1-video-edit` modifica un video de entrada y admite hasta 5 imagenes de referencia opcionales.
- Control de la relacion de aspecto entre cinco formatos (16:9, 9:16, 1:1, 4:3 y 3:4).
- Control de semilla para reproducir o variar resultados en los endpoints de referencias a video y edicion de video.
- Gestion del audio en edicion de video con los ajustes `auto` u `origin`.
- Integracion mediante API REST con clave unica y flujo asincrono de sondeo de resultados.
- Integracion con agentes y asistentes mediante servidor MCP remoto (streamable HTTP, token bearer), con instrucciones para Claude y Cursor.
- Estimacion de coste por peticion antes de lanzar lotes grandes.
- No se documentan capacidades de razonamiento, generacion de codigo, matematicas, vision general, tool calling ni modo de pensamiento.

## Casos de uso

- Prototipado rapido de anuncios publicitarios: generar clips de 5 a 15 segundos en formato 16:9 o 9:16 para redes sociales con un prompt de texto, a 0,9 USD por clip de 720p y 5 segundos, sin aprovisionar GPU.
- Animacion de fotografias de producto: con `image-to-video` se convierte una imagen fija de catalogo en un clip corto animado, util para fichas de comercio electronico y evitar sesiones de rodaje.
- Consistencia de personaje en series de contenido: `reference-to-video` con hasta 9 imagenes de referencia permite mantener la apariencia de un personaje entre planos de una misma pieza.
- Postproduccion y edicion de video existente: `video-edit` modifica metraje grabado con instrucciones en lenguaje natural y hasta 5 imagenes de referencia, a 0,21 USD por operacion en 720p y 0,42 USD en 1080p.
- Creacion de fondos y transiciones para aplicaciones de edicion: generar clips de 3 a 5 segundos en cuatro formatos de relacion de aspecto distintos para cubrir horizontal, vertical y cuadrado desde el mismo prompt.
- Automatizacion de pipelines de contenido dentro de agentes: el servidor MCP en `https://api.muapi.ai/mcp` permita que un asistente como Claude o Cursor invoque la generacion de video como una herramienta mas en un flujo de trabajo.
- Estimacion y control de presupuesto en produccion: consultar el endpoint `estimate-cost` antes de lanzar procesamiento por lotes permite calcular el coste exacto multipliendo por la resolucion y la duracion elegidas (el precio escala linealmente: 720p y 5 s cuesta 0,9 USD; 720p y 15 s cuesta 2,7 USD; 1080p y 15 s cuesta 5,4 USD).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica en cliente. El modelo se ejecuta en la infraestructura de MuAPI y el usuario solo necesita un cliente HTTP o un cliente MCP.
- GPU recomendadas: no disponibles; el repositorio declara `inference: false` y no distribuye pesos.
- Ejecucion en GPU de consumo: no aplica, al no existir pesos publicados del modelo.
- Opciones de despliegue: consumo remoto mediante REST contra `https://api.muapi.ai/api/v1`, mediante el ejemplo en Python `generate.py`, o mediante MCP en `https://api.muapi.ai/mcp`. No se documenta despliegue local con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El flujo de la API es asincrono (se envia la peticion y se consulta `/predictions/REQUEST_ID/result`), pero no se publican tiempos de generacion ni limites de concurrencia.
- Coste como sustituto del requisito de hardware: 0,9 USD por clip de 720p y 5 s; 1,8 USD por clip de 1080p y 5 s; 2,7 USD y 5,4 USD respectivamente para 15 s. En `reference-to-video` los precios son 1,05, 3,15, 2,1 y 6,3 USD en los mismos escenarios. En `video-edit`, 0,21 USD a 720p y 0,42 USD a 1080p.

## Comparativa con modelos similares

| Modelo / servicio | Parametros | Contexto | Modalidades documentadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HappyHorse 1.0 via MuAPI | no disponible | no disponible | texto a video, imagen a video, referencias a video, edicion de video | MIT en el codigo de ejemplo; API de pago | Hugging Face (guia de integracion), API REST y MCP en muapi.ai |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de generacion de video (parametros, contexto, rendimiento o licencia), por lo que la comparativa cuantitativa con alternativas se marca como no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible ejecutar HappyHorse 1.0 en local ni auditar el modelo subyacente.
- MuAPI es un servicio independiente y no la API oficial de Alibaba; la disponibilidad, el comportamiento y los precios del modelo dependen de un tercero.
- La licencia MIT del repositorio cubre unicamente el codigo de ejemplo. Las condiciones de uso del modelo y del servicio de pago son las que fijen MuAPI y Alibaba, y el propio README advierte de que las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable.
- Los precios indicados son los leidos del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas opcionales como medios de referencia pueden incrementar el coste.
- El unico idioma declarado es el ingles, lo que limita los prompts en otros idiomas.
- La duracion maxima del clip es de 15 segundos, insuficiente para piezas de video largo sin encadenar generaciones.
- No hay resultados de benchmarks publicados, por lo que la calidad no se puede verificar con metricas objetivas.
- No se documentan sesgos, riesgos de alucinacion visual ni politicas de filtrado de contenido; no se dispone de datos para evaluar esos riesgos.
- Riesgo de dependencia de un unico proveedor y de la API de terceros: cualquier cambio de endpoints, de parametros o de precio afecta a la integracion.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face en la fecha de consulta, sin historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/HappyHorse-1.0-API
- HappyHorse 1.0 en MuAPI: https://muapi.ai/happyhorse-1
- Playground de texto a video: https://muapi.ai/playground/happy-horse-1-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Archivos del repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
