# Muapi/Seedance-2.5-Flash-Uncensored-API

## Resumen

Muapi/Seedance-2.5-Flash-Uncensored-API no es un modelo con pesos descargables, sino una guia de integracion para una API REST alojada y de pago que expone el tier "Spicy" de Seedance 2.5 Flash, la familia de generacion de video de ByteDance. El repositorio de Hugging Face no contiene pesos y solo aloja codigo de ejemplo; la inferencia se realiza exclusivamente mediante llamadas HTTP a `https://api.muapi.ai/api/v1` con una clave de API.

El servicio cubre seis rutas de video: texto a video, imagen a video, edicion de video, extension de video, transicion primer/ultimo fotograma y referencia a video (hasta 10 imagenes, 5 videos y 5 audios de referencia). Genera clips de 4 a 30 segundos en 480p o 720p con audio nativo sincronizado y modulacion de contenido relajada respecto al tier estandar. El precio parte de 0,627 USD por peticion (480p, 5 s) y llega a 7,524 USD (720p, 30 s).

Es relevante porque documenta una via de acceso alterna a un modelo de video de ByteDance sin necesidad de gestionar infraestructura propia, pero conviene tratarlo como un producto de terceros: "uncensored" describe el tier comercial de MuAPI, no un nombre de producto de ByteDance, y no implica ausencia de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se publican detalles del backbone de video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 50.000 caracteres en los endpoints de generacion) |
| Tipos de cuantizacion | no disponible (servicio alojado; no se ofrecen pesos) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el acceso al modelo se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible (repositorio sin pesos; acceso via REST API y MCP) |
| Pipeline (Hugging Face) | text-to-video |
| Duracion de salida | 4 a 30 segundos (por defecto 5) |
| Resoluciones | 480p y 720p (por defecto 720p) |
| Relaciones de aspecto (texto a video) | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 (por defecto 16:9) |
| Audio | audio nativo generado y sincronizado (`generate_audio`, por defecto `true`) |
| Semilla | -1 a 2147483647 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo: ni tipo de backbone (transformer de difusion, modelo de video autoregresivo u otro), ni numero de parametros, ni datos de entrenamiento (volumen de tokens o fotogramas, composicion del dataset, uso de RLHF o DPO). El nombre "Seedance 2.5 Flash" asocia el servicio a la familia Seedance de ByteDance, y los tags del repositorio incluyen `bytedance`, pero MuAPI es un servicio independiente y no la API oficial de ByteDance.

Lo unico verificable a nivel tecnico es la superficie de la API: seis endpoints diferenciados, parametros de duracion, resolucion, semilla, relacion de aspecto y audio, y un endpoint `estimate-cost` para consultar el precio en vivo antes de lanzar ejecuciones. La variante "Spicy" se describe como una version de alta intensidad ajustada para mayor contraste y movimiento mas dramatico, con moderacion de contenido relajada, sin mas detalle tecnico disponible.

## Capacidades

- Generacion de video a partir de texto (4-30 s, 480p/720p) con audio nativo y control de relacion de aspecto.
- Animacion de imagen a video a partir de una unica imagen, respetando su relacion de aspecto.
- Edicion de video existente: restilado, recambio de iluminacion o cambio de elementos conservando la duracion de la fuente.
- Extension de video: continuacion hacia delante en tramos de 4-30 segundos con audio nativo.
- Transicion primer/ultimo fotograma con audio nativo.
- Video guiado por referencias: hasta 10 imagenes, 5 videos y 5 clips de audio, referenciables en el prompt con marcadores del tipo `@Image1`, `@Video1` y `@Audio1`.
- Generacion de audio sincronizado de forma nativa, activada por defecto.
- Control de reproducibilidad mediante semilla numerica.
- Acceso programatico por REST API con clave, y soporte de MCP segun los tags del repositorio.
- No es un modelo de texto, razonamiento, codigo ni vision general: su unica salida es video.

## Casos de uso

- **Produccion de anuncios cortos**: generar clips publicitarios de 5 a 15 segundos en 720p con audio nativo a partir de un prompt o de una imagen de producto, con relaciones de aspecto 16:9, 9:16 y 1:1 para reutilizar el mismo material en horizontal, vertical y cuadrado sin reencuadrar.
- **Prototipado rapido de ideas para guion**: iterar variantes de una escena antes de rodarla, usando la ruta de primer y ultimo fotograma para controlar exactamente el punto de partida y de llegada del plano.
- **Extension de material rodado**: alargar un plano existente entre 4 y 30 segundos adicionales con la ruta `video-extend`, util para cubrir huecos en montaje sin volver a rodar.
- **Restilado y correccion de color de clips**: aplicar la ruta `video-edit` para cambiar la iluminacion o el aspecto visual de una toma conservando su duracion, a un coste de 0,815 USD en 480p y 1,63 USD en 720p.
- **Continuidad de personajes y escenarios en series**: usar la ruta de referencia a video con hasta 10 imagenes, 5 videos y 5 audios para mantener el aspecto de un personaje o la ambientacion a lo largo de varios planos.
- **Pipelines automatizados con agentes**: integrar cualquiera de los endpoints en un flujo orquestado por un agente mediante MCP o REST, consultando antes `estimate-cost` para acotar el gasto por ejecucion antes de lanzar lotes grandes.
- **Generacion de fondos y clips para redes sociales**: producir clips verticales 9:16 de 4 a 10 segundos en 480p a 0,627 USD, adecuado para pruebas de formato o contenido de bajo presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Tampoco se publican metricas de latencia ni de throughput de generacion. Los unicos datos numericamente verificables son los precios por peticion, leidos del endpoint `estimate-cost` el 31 de diciembre de 2026:

| Endpoint | 480p, 5 s | 480p, 30 s | 720p, 5 s | 720p, 30 s |
|---|---|---|---|---|
| Text-to-video | 0,627 USD | 3,762 USD | 1,254 USD | 7,524 USD |
| Image-to-video | 0,627 USD | 3,762 USD | 1,254 USD | 7,524 USD |
| First & last frame | 0,627 USD | 3,762 USD | 1,254 USD | 7,524 USD |
| Reference-to-video | 0,627 USD | 3,762 USD | 1,254 USD | 7,524 USD |
| Video-extend | 0,815 USD | 2,853 USD | 1,630 USD | 5,706 USD |
| Video-edit | 0,815 USD | no aplica (conserva duracion) | 1,630 USD | no aplica |

Los precios pueden cambiar y las entradas adicionales, como los medios de referencia, pueden incrementar el coste.

## Requisitos de hardware

- No requiere GPU ni VRAM local: es un servicio alojado en la nube de MuAPI y toda la inferencia ocurre en servidores del proveedor.
- El unico requisito de cliente es capacidad de realizar peticiones HTTPS a `https://api.muapi.ai/api/v1` con una clave de API; puede ejecutarse desde un portatil, un contenedor sin GPU o una funcion lambda.
- No existe despliegue local mediante vLLM, llama.cpp, Ollama ni TGI, porque el repositorio no contiene pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La restriccion practica no es de computo sino de coste y de cuota de la API; conviene consultar `estimate-cost` antes de ejecuciones por lotes.

## Comparativa con modelos similares

| Criterio | Seedance 2.5 Flash Uncensored API (MuAPI) | Seedance 2.5 (tier estandar, via MuAPI) | Seedance 2.5 Flash base |
|---|---|---|---|
| Tipo de acceso | API REST alojada | API REST alojada | No disponible en la informacion |
| Duracion | 4-30 s | no disponible | no disponible |
| Resolucion | 480p / 720p | no disponible | no disponible |
| Audio nativo | Si | no disponible | no disponible |
| Moderacion | Relajada (tier Spicy) | Estandar | no disponible |
| Precio | Desde 0,627 USD por peticion | Superior al de la variante Flash segun la propia documentacion | no disponible |
| Pesos descargables | No | No | No disponible |
| Licencia | MIT (solo codigo de ejemplo) | Terminos de MuAPI | no disponible |

No hay datos publicados que permitan comparar rendimiento cualitativo frente a otros generadores de video como Veo, Sora, Kling o Runway; no disponible.

## Limitaciones y advertencias

- **No es un modelo descargable**: el repositorio no contiene pesos y el uso esta atado al servicio de pago de MuAPI. No hay opcion de ejecucion local ni de auditoria del modelo.
- **No es la API oficial de ByteDance**: MuAPI es un proveedor independiente; la denominacion "Seedance" y el tag `bytedance` no implican respaldo, soporte ni homologacion del fabricante.
- **"Uncensored" no significa sin restricciones**: la moderacion es mas laxa, pero las peticiones pueden seguir siendo rechazadas. El uso es solo para mayores de 18 anos, se prohibe de forma estricta cualquier contenido sexual con menores y no se permite representar a personas reales en contenido sexual ni usar su imagen sin consentimiento.
- **Restricciones legales**: todo uso debe cumplir los terminos de MuAPI y la legislacion aplicable; para produccion en la Union Europea conviene revisar implicaciones de derechos de imagen y de contenido generado.
- **Licencia MIT limitada**: cubre solo el codigo de ejemplo; la licencia del modelo subyacente y las condiciones del servicio no son verificables desde el repositorio.
- **Sesgos y alucinacion**: no hay informacion publicada sobre sesgos del modelo ni tasas de artefactos; en modelos de video es esperable distorsion de manos, texto y fisica, pero no hay datos que lo cuantifiquen aqui.
- **Idioma**: el servicio esta etiquetado solo en ingles (`en`), lo que limita la calidad de prompts y de audio en castellano.
- **Coste variable**: los precios de la tabla son una lectura puntual del 31 de diciembre de 2026 y pueden cambiar; los medios de referencia pueden encarecer la peticion.
- **Metricas ausentes**: no hay benchmarks, latencias ni datos de calidad objetiva; cualquier decision de produccion deberia apoyarse en pruebas propias.
- **Riesgo de reputacion**: el uso de un tier de moderacion relajada en productos comerciales o publicos puede acarrear problemas con plataformas de distribucion y politicas de anunciantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.5-Flash-Uncensored-API
- Pagina del producto en MuAPI: https://muapi.ai/seedance-2.5-spicy
- Playground (texto a video): https://muapi.ai/playground/seedance-2.5-flash-spicy-text-to-video
- Solicitud de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2.5-Spicy-API
