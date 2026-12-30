# Muapi/HappyWan-API

## Resumen

Muapi/HappyWan-API no es un modelo de pesos abiertos, sino la ficha de integracion de una API REST alojada y de pago que da acceso a la familia de modelos de generacion de video HappyWan a traves del servicio MuAPI. El repositorio no contiene pesos: incluye documentacion, endpoints, campos de peticion y tarifas por peticion para las variantes HappyWan y HappyWan Prime en modalidades texto-a-video, imagen-a-video y referencia-a-video.

El problema que resuelve es el acceso programatico a generacion de video de alta calidad (hasta 45 segundos, con audio nativo, resoluciones de 480p a 1080p y hasta 4K con HDR en la gama Prime) sin necesidad de infraestructura GPU propia ni de gestionar el modelo subyacente. Se ofrece como API REST con una unica clave y tambien con soporte MCP para integracion en flujos de agentes.

Es relevante ahora porque el coste por peticion es bajo (desde 0,25 USD por un clip de 5 segundos a 480p) y porque cubre casos de referencia multimodal poco frecuentes en APIs comerciales: hasta 10 imagenes, 5 videos y 5 audios como referencias en un mismo prompt. La ficha solo documenta el envoltorio de integracion; la arquitectura interna y el entrenamiento de HappyWan no se detallan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo alojado; el repositorio solo documenta la API) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el campo `prompt` admite hasta 20000 caracteres |
| Tipos de cuantizacion | No disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | MIT, aplicable unicamente al codigo de ejemplo; los pesos y el modelo no se distribuyen |
| Formato de pesos | No disponible; no se publican pesos |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles de arquitectura, numero de parametros, datos de entrenamiento ni proceso de alineacion (RLHF, DPO u otros). El repositorio es una guia de integracion de un servicio alojado de terceros: MuAPI se declara como servicio independiente y no como la API oficial del fabricante del modelo.

Lo unico verificable a nivel tecnico es la interfaz de inferencia. Se exponen seis endpoints bajo el prefijo `https://api.muapi.ai/api/v1`: `happywan-text-to-video`, `happywan-prime-text-to-video`, `happywan-image-to-video`, `happywan-reference-to-video`, `happywan-prime-image-to-video` y `happywan-prime-reference-to-video`. Las variantes Prime anaden resolucion 4K y seleccion de rango dinamico (`sdr` o `hdr`); las modalidades de referencia aceptan hasta 10 imagenes, 5 videos y 5 audios, referenciados en el prompt como `Image1`, `Video1` y `Audio1`. Todas las variantes permiten audio nativo (activo por defecto) y relaciones de aspecto de `21:9` a `9:16`, con opcion `adaptive`.

## Capacidades

- Generacion de video a partir de texto (texto-a-video) con audio nativo, clips de hasta 45 segundos y resoluciones de 480p, 720p y 1080p; la gama Prime llega a 4K en SDR o HDR.
- Generacion de video a partir de imagen (imagen-a-video), animando un primer fotograma y, opcionalmente, fijando un fotograma final mediante el campo `last_image`.
- Generacion guiada por referencias multimodales: hasta 10 imagenes, 5 videos y 5 audios en un mismo prompt.
- Control de relacion de aspecto: `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4` y `9:16`; en Prime tambien `UHD` y `DCI`.
- Prompts largos de hasta 20000 caracteres.
- Audio nativo activable o desactivable por peticion (`audio`, por defecto `true`).
- Integracion mediante API REST con una sola clave y soporte MCP para entornos de agentes.
- Consulta de coste previa a la ejecucion mediante el endpoint `estimate-cost`.

## Casos de uso

- Publicidad y video social automatizado: generar clips verticales de 9:16 a 1080p desde texto o desde una imagen de producto, con audio nativo, por 0,25 a 1 USD por clip de 5 segundos, lo que permite iterar creatividades a bajo coste.
- Animacion de material fotografico existente: usar `happywan-image-to-video` con `image_url` y `last_image` para convertir un fotograma inicial y otro final en una transicion coherente, util en montajes de archivo o presentaciones de producto.
- Produccion con continuidad de personaje o estilo: la modalidad de referencia permite fijar hasta 10 imagenes y 5 videos de referencia e invocarlos como `Image1`, `Video1` en el prompt, lo que sirve para mantener consistencia visual entre planos de una misma pieza.
- Generacion de video con banda sonora o locucion: el audio nativo evita un paso posterior de sincronizacion; combinado con referencias de audio (`Audio1`), permite condicionar el ritmo del clip a una pista concreta.
- Flujos agente-driven via MCP: el soporte MCP permite que un agente solicite clips dentro de una cadena de tareas mayor (por ejemplo, guion, generacion de imagenes y montaje) sin salir del entorno de herramientas.
- Prototipado rapido de storyboards: con prompts de hasta 20000 caracteres se puede describir una secuencia completa en una sola peticion y evaluar encuadres y relaciones de aspecto en 480p a 0,25 USD antes de escalar a 1080p o 4K.
- Entrega en cine o pantalla grande: las variantes Prime ofrecen 4K con HDR y relaciones `DCI` y `UHD` a 2,75 USD por clip de 5 segundos, adecuadas para previsualizacion o piezas de alta gama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia local: no aplica. El repositorio no contiene pesos y el campo `inference` de la model card esta marcado como `false`; toda la generacion ocurre en la infraestructura de MuAPI.
- VRAM: no disponible, al no existir opcion de despliegue propio documentada.
- GPU recomendadas: no aplica; el cliente solo necesita conectividad HTTPS hacia `https://api.muapi.ai/api/v1`.
- Cabe en GPU consumer: no aplica, porque no hay ejecucion local.
- Opciones de despliegue: llamada HTTP directa (por ejemplo con `curl`), integracion MCP y cualquier cliente HTTP; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de coste, un clip de 5 segundos cuesta 0,25 USD en 480p, 0,5 USD en 720p y 1 USD en 1080p en las modalidades estandar, y 0,375, 0,75, 1,5 y 2,75 USD en 480p, 720p, 1080p y 4K en las Prime. Los precios pueden cambiar y las entradas de referencia pueden incrementar el coste, por lo que se recomienda consultar `estimate-cost` antes de ejecuciones grandes.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion maxima | Duracion | Audio nativo | Referencias multimodales | Licencia / acceso | Precio |
|---|---|---|---|---|---|---|---|
| HappyWan (MuAPI) | Texto/imagen/referencia a video | 1080p | Hasta 45 s | Si | Hasta 10 imagenes, 5 videos, 5 audios | MIT en el codigo de ejemplo; API de pago | Desde 0,25 USD por 5 s a 480p |
| HappyWan Prime (MuAPI) | Texto/imagen/referencia a video | 4K con SDR/HDR | Hasta 45 s | Si | Hasta 10 imagenes, 5 videos, 5 audios | MIT en el codigo de ejemplo; API de pago | Desde 0,375 USD por 5 s a 480p |
| Otras APIs de video generativo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a las dos gamas documentadas por el propio proveedor.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia: es una guia de integracion de un servicio de pago de terceros, y MuAPI no es la API oficial del fabricante del modelo.
- La licencia MIT cubre exclusivamente el codigo de ejemplo; no otorga derechos sobre el modelo subyacente ni sobre los resultados, cuyos terminos no se detallan en la informacion disponible.
- Los precios son dinamicos: se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas de referencia pueden aumentar el coste.
- El idioma declarado es unicamente ingles (`en`); el comportamiento con prompts en castellano no esta documentado.
- No hay informacion sobre sesgos, tasas de alucinacion visual, fidelidad temporal, ni sobre limites de moderacion de contenido.
- La duracion maxima de 45 segundos y los limites de referencias (10 imagenes, 5 videos, 5 audios) son restricciones duras del servicio.
- No se documentan acuerdos de nivel de servicio, latencias garantizadas, disponibilidad ni politica de retencion de datos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; conviene verificar la calidad del servicio antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/HappyWan-API
- HappyWan en MuAPI: https://muapi.ai/happywan
- Playground de texto a video: https://muapi.ai/playground/happywan-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/HappyWan-API
- Endpoint base de la API: https://api.muapi.ai/api/v1
