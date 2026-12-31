# Muapi/Seedance-2-Uncensored-API

## Resumen

Muapi/Seedance-2-Uncensored-API no es un modelo de pesos abiertos, sino una guia de integracion para un API REST de pago alojado por MuAPI que expone las rutas de generacion de video de Seedance 2 en su nivel "Spicy", con moderacion de contenido relajada. El repositorio de Hugging Face no contiene pesos ni codigo de entrenamiento: solo documentacion de endpoints, precios y ejemplos de uso. ByteDance es el responsable del modelo subyacente Seedance 2; MuAPI es un servicio independiente y no la API oficial de ByteDance.

La propuesta resuelve la generacion de video texto-a-video, imagen-a-video, video-a-video con control de movimiento y generacion con multiples referencias (hasta 9 imagenes, 3 clips de video y 3 referencias de audio) mediante una clave unica y una API REST, con soporte declarado de MCP. La etiqueta "uncensored" describe el nivel de moderacion relajada de la ruta, no una ausencia de reglas: las solicitudes pueden seguir siendo rechazadas por moderacion y el uso esta restringido a mayores de 18 anos.

Es relevante ahora porque empaqueta rutas de video de alta resolucion (hasta 4K) con audio-visual sincronizado nativo y enrutado prioritario, a precios por peticion desde 1,05 USD, lo que permite evaluar el servicio sin desplegar infraestructura propia. No se dispone de datos sobre arquitectura, numero de parametros ni longitud de contexto del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Seedance 2 de ByteDance; el repositorio solo documenta el API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio alojado, sin pesos distribuidos) |
| Idiomas soportados | en |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el servicio se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente en la documentacion disponible. La model card indica que las rutas "Spicy" corresponden a Seedance 2 de ByteDance con enrutado prioritario de nivel VIP, sincronizacion audio-visual nativa y resolucion de salida de hasta 2K en las rutas de texto-a-video e imagen-a-video, y seleccionable entre 720p, 1080p y 4K en las rutas Omni Reference. El ajuste "Spicy" se describe como orientado a mayor contraste y movimiento mas dramatico.

Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. El repositorio es exclusivamente una guia de integracion: define la URL base `https://api.muapi.ai/api/v1`, ocho endpoints (texto-a-video, texto-a-video fast, imagen-a-video, imagen-a-video fast, motion control, omni reference y omni reference fast) y un endpoint de estimacion de coste. No hay innovaciones tecnicas documentadas a nivel de arquitectura mas alla del control de movimiento con preservacion de coreografia, bloqueo, camara y localizacion, y el sistema de referencias etiquetadas con @image1...@image9, @video1...@video3 y @audio1...@audio3.

## Capacidades

- Generacion de video texto-a-video con resolucion seleccionable de 720p, 1080p o 4K y duraciones de 5 o 15 segundos.
- Generacion de video imagen-a-video: anima un fotograma inicial en video cinematografico con enrutado prioritario.
- Control de movimiento (motion control): recastea un video de actuacion existente con nuevos interpretes preservando movimiento, coreografia, bloqueo, trabajo de camara y localizacion, a partir de un video de referencia e imagenes de personaje.
- Omni Reference: generacion de video a partir de hasta 9 imagenes, 3 clips de video y 3 referencias de audio, referenciadas en el prompt mediante etiquetas @image1 a @image9, @video1 a @video3 y @audio1 a @audio3.
- Sincronizacion audio-visual nativa en las rutas de generacion de video.
- Variantes "fast" con cola rapida equivalente a Seedance 2 VIP Fast para menor tiempo de generacion.
- Interfaz REST con una unica clave de API y soporte declarado de MCP en las etiquetas del repositorio.
- Nivel de moderacion relajada ("Spicy"), con rechazo posible por moderacion y restriccion a mayores de 18 anos.

## Casos de uso

- Prototipado de video publicitario: generar clips de 5 a 15 segundos en 720p o 1080p a partir de un prompt o de un fotograma inicial, con coste por peticion desde 1,05 USD en la variante fast, adecuado para iterar rapidamente sobre conceptos creativos sin infraestructura propia.
- Reelaboracion de actuaciones con nuevos interpretes: usar el endpoint de motion control con un video de referencia y retratos de los nuevos personajes para conservar coreografia, bloqueo y movimiento de camara y sustituir identidades.
- Montaje con multiples referencias: construir escenas a partir de hasta 9 imagenes, 3 clips y 3 audios mediante Omni Reference, manteniendo coherencia de personajes y ambiente entre planos dentro de una misma generacion.
- Generacion de video para campanas de alto contraste estetico: las rutas Spicy estan ajustadas para mayor contraste y movimiento dramatico, lo que encaja en piezas de marca que requieren intensidad visual superior a la ruta estandar.
- Animacion de material grafico existente: convertir ilustraciones o renders en video mediante imagen-a-video, util para marketing, presentaciones y pruebas de concepto donde ya existe un fotograma clave.
- Integracion en herramientas de creacion asistida: la API REST con clave unica y el soporte MCP declarado permiten conectarla a asistentes y flujos de automatizacion para generar clips bajo demanda.
- Estimacion de costes previa a produccion: el endpoint `estimate-cost` permite calcular el gasto por peticion antes de lanzar lotes grandes, con precios escalados por resolucion y duracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU: el modelo se ejecuta en la infraestructura de MuAPI y se consume como servicio alojado.
- La carga se factura por peticion, con precios que dependen de resolucion y duracion: 720p/5 s a 1,5 USD (fast: 1,05 USD), 1080p/15 s a 10,125 USD (fast: 7,087 USD), 4K/15 s a 20,25 USD (fast: 14,175 USD) en las rutas de texto-a-video e imagen-a-video.
- Motion control: calidad high a 1,786 USD por 5 s y 5,086 USD por 15 s; calidad basic a 1,291 USD por 5 s y 3,601 USD por 15 s.
- Omni Reference comparte las tarifas de texto-a-video e imagen-a-video y ofrece salida seleccionable de 720p/1080p/4K.
- Opciones de despliegue: consumo mediante HTTPS contra `https://api.muapi.ai/api/v1` con clave de API; no aplica despliegue local con vLLM, llama.cpp, Ollama o TGI porque no hay pesos publicados.
- Latencia y throughput: no disponible. Las variantes "fast" usan la misma cola rapida que Seedance 2 VIP Fast segun la documentacion.
- Los precios se leyeron del endpoint `estimate-cost` el 31 de diciembre de 2026, con opciones no listadas en sus valores por defecto, y pueden cambiar.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Entrada | Resolucion maxima documentada | Duracion | Licencia del repositorio | Precio |
|---|---|---|---|---|---|---|
| Muapi/Seedance-2-Uncensored-API | API REST de pago (MuAPI) | Texto, imagen, video, audio (multiples referencias) | 4K en Omni Reference; documentos de enrutado VIP hasta 2K en texto-a-video e imagen-a-video | 5 o 15 s | MIT para codigo de ejemplo | Desde 1,05 USD por peticion |
| Seedance 2 VIP / VIP Fast (rutas citadas en la documentacion) | Mismo proveedor, sin moderacion relajada | Texto e imagen con referencias | Igual que las rutas Spicy segun la model card | no especificada aparte | no aplica | no disponible |
| Alternativas de generacion de video por API | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el propio autor es frente a las rutas Seedance 2 VIP y VIP Fast: las Spicy comparten enrutado prioritario y cola rapida, pero relajan la moderacion y ajustan contraste y movimiento. No se aportan nombres ni datos de competidores externos.

## Limitaciones y advertencias

- Es un servicio alojado y de pago, no un modelo descargable: sin pesos, sin posibilidad de ejecucion local ni de auditoria del modelo.
- Restricciones de contenido: solo para mayores de 18 anos. Esta prohibido el contenido sexual con menores y representar a personas reales en contenido sexual o usar su imagen sin consentimiento. Las solicitudes pueden ser rechazadas por moderacion.
- La etiqueta "uncensored" no implica ausencia de limites: la model card aclara explicitamente que el termino no significa uso sin restricciones.
- Licencia MIT aplicada solo al codigo de ejemplo del repositorio; el uso del servicio se rige por los terminos de MuAPI y la legislacion aplicable.
- MuAPI declara ser un servicio independiente y no la API oficial de ByteDance, lo que afecta a garantias de disponibilidad, compromisos de nivel de servicio y estabilidad de las rutas.
- Los precios pueden cambiar y las entradas adicionales, como medios de referencia, pueden incrementar el coste; conviene consultar `estimate-cost` antes de ejecuciones masivas.
- Idioma: la documentacion y el modelo subyacente estan etiquetados solo para ingles (en).
- El repositorio registra 0 descargas y 0 likes, y el campo `inference: false` indica que no se ofrece inferencia a traves de Hugging Face.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas; al tratarse de generacion de video, la fidelidad a la instruccion y la coherencia temporal no estan cuantificadas en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2-Uncensored-API
- Pagina del producto en MuAPI: https://muapi.ai/seedance-2.5-spicy
- Playground: https://muapi.ai/playground/seedance-2-spicy-text-to-video
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2-Spicy-API
