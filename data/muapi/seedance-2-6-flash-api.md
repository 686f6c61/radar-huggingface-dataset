# Muapi/Seedance-2.6-Flash-API

## Resumen

Seedance 2.6 Flash es un modelo de generacion de video de ByteDance que se ofrece en modo hosted a traves de la API REST de MuAPI, un servicio independiente que actua como capa de acceso gestionado. No se publican pesos: el repositorio de Hugging Face funciona unicamente como guia de integracion. El modelo cubre cinco modalidades: texto a video, imagen a video, video a video (edicion), extension de video y transicion entre primer y ultimo fotograma, ademas de generacion guiada por referencias multimodales.

La propuesta es de coste y latencia bajos: el tier Flash produce clips de 4 a 30 segundos en 480p, 720p o 1080p con audio sincronizado nativo a partir de un prompt de texto, con un precio de partida de 0,36 USD por peticion. Es relevante ahora porque traslada la generacion de video con audio a un modelo de facturacion por llamada, integrable mediante REST y servidores MCP, sin necesidad de aprovisionar GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de ByteDance, solo acceso via API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 50.000 caracteres) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (segun metadatos del repositorio) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; no hay pesos) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

Parametros adicionales de la API:

| Parametro | Valores aceptados |
|---|---|
| Duracion | 4-30 segundos, por defecto 5 |
| Resolucion | 480p, 720p, 1080p (por defecto 720p) |
| Relacion de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 (por defecto 16:9) |
| Audio | generacion nativa, activada por defecto (`generate_audio`) |
| Semilla | -1 a 2147483647 |
| Bitrate alto | opcional, desactivado por defecto |
| Referencias | hasta 30 imagenes, 10 videos y 10 audios |
| Filtrado | filtrado de seguridad de contenido estandar en todos los endpoints |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de Seedance 2.6 Flash, los parametros del modelo, el volumen de datos de entrenamiento, la composicion del corpus ni el uso de tecnicas de alineacion como RLHF o DPO. El repositorio no publica pesos ni documentacion tecnica del modelo base.

Lo unico verificable es la interfaz de servicio: seis endpoints REST bajo `https://api.muapi.ai/api/v1` (texto a video, edicion de video, extension de video, imagen a video, primer y ultimo fotograma, y referencia a video), con soporte de audio nativo sincronizado, control de semilla para reproducibilidad y un endpoint `estimate-cost` para consultar el precio antes de lanzar lotes grandes. Las referencias multimodales se invocan en el prompt con marcadores del tipo `@Image1`, `@Video1` y `@Audio1`.

## Capacidades

- Texto a video: clips de 4 a 30 segundos en 480p, 720p y 1080p con audio nativo sincronizado.
- Imagen a video: animacion de una imagen conservando su relacion de aspecto.
- Video a video: reestilizado, cambio de iluminacion o modificacion de elementos de un clip existente manteniendo su duracion.
- Extension de video: continuacion de un clip hacia delante entre 4 y 30 segundos, con imagen final opcional.
- Transicion entre primer y ultimo fotograma: interpolacion controlada entre dos imagenes de entrada.
- Generacion guiada por referencias: hasta 30 imagenes, 10 videos y 10 audios combinados en una misma peticion.
- Audio nativo generado junto al video, activable o desactivable.
- Control de reproducibilidad mediante semilla y de calidad de fichero con `high_bitrate`.
- Integracion programatica mediante API REST y soporte de MCP.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo generativo de video, no un modelo de lenguaje conversacional.

## Casos de uso

- Publicidad y contenido promocional de forma rapida: generar variantes de 5 a 15 segundos en 720p a 0,72 USD por clip permite iterar creatividades sin equipo de produccion.
- Prototipado de storyboards: convertir fotogramas clave en clips con audio para validar ritmo y encuadre antes de rodar, usando el endpoint de primer y ultimo fotograma.
- Animacion de material fotografico existente: el endpoint de imagen a video respeta la relacion de aspecto de la imagen de entrada, util para catalogo de producto o inmobiliaria.
- Edicion de video sin rodaje adicional: reestilizar o recambiar elementos de un clip grabado con el endpoint de edicion, manteniendo la duracion original.
- Series de contenido social vertical: relaciones 9:16 y 1:1 con audio nativo y duraciones de hasta 30 segundos cubren formatos de Reels, Shorts y TikTok desde una unica interfaz.
- Extendido de tomas cortas: alargar clips existentes 4-30 segundos para cerrar planos o completar secuencias sin volver a generar desde cero.
- Generacion con consistencia de personaje o estilo: los endpoints de referencia admiten hasta 30 imagenes y 10 videos de apoyo para fijar identidad visual entre planos.
- Integracion en pipelines automatizados: la API REST con control de semilla y consulta de coste previa encaja en flujos batch de generacion de video con presupuesto controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se documentan metricas objetivas de calidad (FVD, CLIP-Sim), latencia por peticion ni throughput del servicio.

## Requisitos de hardware

- No aplica para inferencia local: el repositorio no contiene pesos y el modelo solo es accesible mediante API gestionada.
- No se requiere VRAM ni GPU propia; el computo se ejecuta en la infraestructura de MuAPI.
- Cliente: cualquier entorno capaz de emitir peticiones HTTP, incluido curl, o un cliente MCP.
- Despliegue: no es posible con vLLM, llama.cpp, Ollama ni TGI al no existir pesos descargables.
- Latencia y throughput: no disponibles; el coste por peticion si esta documentado (desde 0,36 USD en 480p/5 s hasta 8,64 USD en 1080p/30 s para texto a video, imagen a video, primer y ultimo fotograma y referencia a video).

Tarifas publicadas (USD por peticion, consultadas el 30 de diciembre de 2026):

| Endpoint | 480p | 720p | 1080p |
|---|---|---|---|
| Texto a video / imagen a video / primer y ultimo fotograma / referencia a video (5 s) | 0,36 | 0,72 | 1,44 |
| Texto a video / imagen a video / primer y ultimo fotograma / referencia a video (30 s) | 2,16 | 4,32 | 8,64 |
| Edicion de video | 0,45 | 0,855 | 1,71 |
| Extension de video (5 s) | 0,45 | 0,855 | 1,71 |
| Extension de video (30 s) | 2,25 | 4,275 | 8,55 |

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables, por lo que la comparativa no esta disponible. Cabe senalar que, al tratarse de un servicio hosted sin pesos publicados, la comparacion con modelos abiertos de generacion de video exigiria datos de terceros no incluidos en esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una guia de integracion de una API de pago, no un modelo descargable.
- MuAPI es un servicio independiente; no es la API oficial de ByteDance y su disponibilidad y precios pueden cambiar sin aviso.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el modelo ni el servicio.
- Todos los endpoints aplican filtrado de seguridad de contenido estandar, que puede rechazar prompts legitimos.
- El prompt esta limitado a 50.000 caracteres; el idioma declarado es unicamente ingles, sin garantias de calidad en otros idiomas.
- El coste puede incrementarse con medios de referencia adicionales; se recomienda consultar `estimate-cost` antes de ejecuciones grandes.
- No hay informacion sobre sesgos, tasas de alucinacion visual, fidelidad de audio ni comportamiento en dominios sensibles.
- Sin datos publicados de latencia ni de limites de tasa, la planificacion de produccion debe hacerse con pruebas propias.
- El modelo no ofrece razonamiento multi-paso ni tool calling; no es adecuado como componente de agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.6-Flash-API
- Pagina del modelo en MuAPI: https://muapi.ai/seedance-2.6-flash
- Playground texto a video: https://muapi.ai/playground/seedance-2.6-flash-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2.6-Flash-API
