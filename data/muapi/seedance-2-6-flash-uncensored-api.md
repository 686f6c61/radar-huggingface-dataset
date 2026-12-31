# Muapi/Seedance-2.6-Flash-Uncensored-API

## Resumen
`Muapi/Seedance-2.6-Flash-Uncensored-API` no es un modelo con pesos descargables, sino una guia de integracion para un servicio de generacion de video alojado y de pago. El repositorio expone la API REST de MuAPI que enruta a la variante "Spicy" de Seedance 2.6 Flash de ByteDance, una version con moderacion de contenido relajada orientada a material creativo para adultos. El proposito del repositorio es documentar endpoints, campos de peticion y precios, no distribuir artefactos de modelo.

La oferta cubre text-to-video, image-to-video, edicion de video, extension de clips, generacion por primer y ultimo fotograma y reference-to-video con hasta 30 imagenes, 10 videos y 10 audios de referencia. Los clips duran entre 4 y 30 segundos en 480p, 720p o 1080p, con audio sincronizado nativo, y el precio arranca en 0,46 USD por peticion en 480p y 5 segundos.

Es relevante para equipos que necesitan generacion de video sin infraestructura propia, pero conviene tener claro que el termino "Uncensored" describe un nivel de moderacion mas permisivo, no la ausencia de moderacion, y que MuAPI es un servicio independiente y no la API oficial de ByteDance.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; el repositorio no contiene pesos ni detalles de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 50 000 caracteres en text-to-video) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el servicio es de pago y se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible (sin pesos: acceso via REST API) |

## Arquitectura y entrenamiento
No se publica informacion sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni el proceso de alineacion del modelo subyacente. El repositorio declara explicitamente que no aloja pesos y que su contenido es una guia de integracion de la API alojada de MuAPI, que a su vez enruta hacia Seedance 2.6 Flash de ByteDance en su tier "Spicy".

Las unicas capacidades tecnicas documentadas son de nivel de producto: generacion de clips de 4 a 30 segundos, resoluciones de 480p, 720p y 1080p, audio sincronizado nativo, soporte de proporciones 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9, parametro de semilla para reproducibilidad, opcion de bitrate alto y reference-to-video con hasta 30 imagenes, 10 videos y 10 clips de audio referenciados mediante `@Image1`, `@Video1` y `@Audio1` en el prompt.

## Capacidades
- Generacion de video a partir de texto (text-to-video) con audio nativo sincronizado.
- Animacion de una imagen fija a video (image-to-video), respetando la proporcion de la imagen de origen.
- Edicion de video: restilizado, reiluminacion y modificacion de elementos de un clip existente conservando la duracion original.
- Extension de video: continuacion de un clip hacia delante en tramos de 4 a 30 segundos con audio.
- Interpolacion entre primer y ultimo fotograma para generar transiciones suaves.
- Reference-to-video: generacion condicionada por hasta 30 imagenes, 10 videos y 10 audios de referencia.
- Salidas en 480p, 720p y 1080p, con duraciones de 4 a 30 segundos y control de semilla.
- Integracion mediante API REST con clave unica y soporte de MCP.
- Capa de moderacion relajada ("tier Spicy"): la propia documentacion indica que las peticiones siguen pudiendo ser rechazadas.

## Casos de uso
- Integracion agente mediante MCP: el flujo de Seedance 2.6 Flash permite invocar la generacion de video desde un agente orquestado por MCP, con llamadas REST agrupadas y objeto de control de coste via el endpoint `estimate-cost`.
- Pipelines automatizados de creacion de anuncios: image-to-video sobre un catalogo de fotogramas de producto, con control de `aspect_ratio` y `duration` para adaptar cada pieza a formatos 16:9, 9:16 o 1:1.
- Prototipado rapido de videos explicativos: text-to-video en 480p a 0,46 USD por peticion permite iterar decenas de borradores antes de escalar a 1080p.
- Postproduccion y retoque de redaccion: video-edit sobre clips existentes para cambiar iluminacion o estilo sin rehacer la generacion completa, manteniendo la duracion original.
- Generacion de transiciones y continuaciones: first-last-frame y video-extend para unir escenas o alargar clips grabados, con audio generado de forma nativa.
- Control de continuidad de personaje y estilo: reference-to-video con varios fotogramas de referencia (hasta 30 imagenes) y clips de audio para mantener coherencia estetica en series de cortos.
- Contenido creativo para adultos: la capa de moderacion relajada permite material maduro, siempre que se respeten las restricciones legales y los terminos de MuAPI (los menores, la difusion de sexualidad y el uso de imagen de personas reales sin consentimiento estan prohibidos).
- Aplicaciones de generacion asistida por lotes: el control de semilla y la estimacion de coste previa facilitan atencion en pipelines por lotes con presupuesto controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad de video, FVD, CLIPSIM ni comparativas cuantitativas con otros modelos de generacion de video.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en infraestructura remota y el cliente solo necesita conexion a internet.
- GPU recomendadas: ninguna; no hay inferencia local.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: llamadas HTTPS a `https://api.muapi.ai/api/v1`, autenticacion con clave mediante el flujo de access-keys de MuAPI, y uso de MCP desde agentes; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Aspecto | Seedance 2.6 Flash Spicy (MuAPI) | Otros tiers de Seedance 2.6 Flash | Modelos de video open source (p. ej. codigos abiertos de video generativo) |
|---|---|---|---|
| Naturaleza | API REST alojada sobre Seedance 2.6 Flash de ByteDance | API alojada, con moderacion estandar | Pesos descargables |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | prompt hasta 50 000 caracteres | no disponible | no disponible |
| Duracion y resolucion | 4-30 s; 480p, 720p, 1080p | no disponible | no disponible |
| Precio | Desde 0,46 USD por peticion (480p, 5 s) | no disponible | Coste de GPU propio |
| Licencia | MIT (solo codigo de ejemplo); servicio bajo terminos de MuAPI | no disponible | variable |
| Disponibilidad | REST y MCP via `api.muapi.ai` | no disponible | no disponible |
| Benchmarks | no disponibles | no disponibles | no disponibles |

No hay datos proporcionados que permitan comparar rendimiento numerico con alternativas concretas.

## Limitaciones y advertencias
- El repositorio no contiene pesos: no existe ejecucion local ni auditoria del modelo subyacente.
- "Uncensored" describe un tier con moderacion relajada, no la ausencia de moderacion; las peticiones pueden seguir siendo rechazadas.
- Solo se documenta idioma ingles; el rendimiento en otros idiomas no esta especificado.
- Uso restringido a mayores de 18 anos; prohibido cualquier contenido sexual con menores y el uso de imagen o semejanza de personas reales sin consentimiento.
- El servicio es de pago y los precios pueden cambiar; las entradas adicionales (imagenes, videos y audios de referencia) pueden incrementar el coste.
- MuAPI es un servicio independiente y no la API oficial de ByteDance; la designacion Seedance 2.6 Flash es la del modelo subyacente enrutado.
- La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no concede derechos sobre el modelo ni sobre el servicio.
- No hay informacion sobre sesgos, precision, tasas de alucinacion visual ni comportamiento en produccion, al no publicarse documentacion tecnica del modelo.
- Los datos de precios se leyeron del endpoint `estimate-cost` el 31 de diciembre de 2026 y pueden no estar vigentes.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.6-Flash-Uncensored-API
- Pagina del tier en MuAPI: https://muapi.ai/seedance-2.6-spicy
- Playground: https://muapi.ai/playground/seedance-2.6-flash-spicy-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2.6-Spicy-API
- Base URL de la API: https://api.muapi.ai/api/v1
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/seedance-2.6-flash-spicy-text-to-video/estimate-cost
