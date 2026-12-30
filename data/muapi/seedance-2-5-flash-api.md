# Muapi/Seedance-2.5-Flash-API

## Resumen

Seedance 2.5 Flash es el nivel rapido y de bajo coste de la familia Seedance 2.5 de ByteDance para generacion de video a partir de texto, imagen o video, con audio nativo sincronizado. El repositorio Muapi/Seedance-2.5-Flash-API no contiene pesos del modelo: es una guia de integracion de una API REST alojada y de pago operada por MuAPI, un servicio independiente que no es la API oficial de ByteDance.

La integracion expone seis endpoints: texto a video, imagen a video, primer y ultimo fotograma, referencia a video (hasta 10 imagenes, 5 videos y 5 clips de audio de referencia), edicion de video y extension de video. Los clips generados tienen una duracion de entre 4 y 30 segundos, resolucion de 480p o 720p, audio nativo activado por defecto y una ventana de prompt de hasta 50000 caracteres.

Su relevancia practica esta en el precio por peticion, publicado el 30 de diciembre de 2026: desde 0,57 USD por un clip de 480p y 5 segundos hasta 6,84 USD por 720p y 30 segundos. Al ser una API gestionada, no requiere GPU propia; el coste computacional recae en el proveedor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de ByteDance; el repositorio solo documenta la API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 50000 caracteres por peticion) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; el modelo subyacente no se distribuye) |
| Formato de pesos | no disponible (no hay pesos en el repositorio; acceso mediante API REST) |

Tabla adicional de parametros de generacion por endpoint:

| Endpoint | Duracion | Resolucion | Audio nativo | Entradas obligatorias |
|---|---|---|---|---|
| `POST /seedance-2.5-flash-text-to-video` | 4-30 s (por defecto 5) | 480p, 720p (por defecto 720p) | si (por defecto `true`) | `prompt` |
| `POST /seedance-2.5-flash-image-to-video` | 4-30 s (por defecto 5) | 480p, 720p | si | `prompt`, `image_url` |
| `POST /seedance-2.5-flash-first-last-frame` | 4-30 s (por defecto 5) | 480p, 720p | si | `prompt`, `images_list` (hasta 2) |
| `POST /seedance-2.5-flash-reference-to-video` | 4-30 s (por defecto 5) | 480p, 720p | si | `prompt` |
| `POST /seedance-2.5-flash-video-edit` | conserva la longitud de origen | 480p, 720p | si | `prompt`, `video_url` |
| `POST /seedance-2.5-flash-video-extend` | extension de 4-30 s | 480p, 720p | si | no disponible (el campo `prompt` aparece truncado en la documentacion proporcionada) |

Otros parametros comunes: `seed` entre -1 y 2147483647, `aspect_ratio` en 16:9, 9:16, 1:1, 4:3, 3:4 o 21:9 (por defecto 16:9) en los endpoints de texto a video y de referencia a video, y `generate_audio` por defecto en `true`.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible: el repositorio es exclusivamente una guia de integracion de la API gestionada, por lo que no detalla si Seedance 2.5 Flash emplea un difusor latente de video, un transformer espaciotemporal, un modelo autoregresivo o una combinacion. Tampoco hay datos sobre numero de parametros, composicion del dataset de entrenamiento, volumen de tokens, fases de preentrenamiento o tecnicas de alineacion como RLHF o DPO.

Si se documenta el procedimiento de uso: las peticiones se envian a `https://api.muapi.ai/api/v1` mediante REST, con una clave de API unica que da acceso a los seis endpoints. En el endpoint de referencia a video, las entradas se referencian en el prompt mediante etiquetas del tipo `@Image1`, `@Video1` y `@Audio1`, con un maximo de 10 imagenes, 5 videos y 5 clips de audio. Existe un endpoint `POST /models/{endpoint}/estimate-cost` para consultar el coste real antes de una ejecucion grande.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio nativo sincronizado, en clips de 4 a 30 segundos y resolucion 480p o 720p.
- Generacion de video a partir de una sola imagen (image-to-video), respetando la relacion de aspecto de la imagen de entrada.
- Interpolacion entre un primer y un ultimo fotograma (first-last-frame) con hasta 2 imagenes, para crear transiciones suaves.
- Generacion guiada por referencias (reference-to-video) con hasta 10 imagenes, 5 videos y 5 clips de audio, referenciados en el prompt.
- Edicion de video existente (video-edit): reestilizacion, cambio de iluminacion o sustitucion de elementos conservando la duracion original.
- Extension de video existente (video-extend): continuacion hacia adelante de un clip en tramos de 4 a 30 segundos con audio nativo.
- Control de la relacion de aspecto (16:9, 9:16, 1:1, 4:3, 3:4, 21:9), del `seed` para reproducibilidad y del audio nativo mediante `generate_audio`.
- Prompts de hasta 50000 caracteres, lo que permite especificaciones de escena muy largas.
- Acceso mediante API REST y mencion de soporte MCP en las etiquetas del repositorio; no se detalla en la documentacion proporcionada el alcance de esa integracion MCP.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision de entrada general ni multilingueismo: el unico idioma declarado es `en`.

## Casos de uso

- Catalogos de anuncios a partir de imagen: usando `image-to-video`, a partir de la foto de un producto se genera un clip de 4-5 segundos en 480p a 0,57 USD que anima el articulo respetando su relacion de aspecto, util para probar creatividades a bajo coste.
- Variaciones de formato publicitario: con `aspect_ratio` configurable (16:9, 9:16, 1:1, 4:3, 3:4, 21:9) y el mismo `prompt`, se producen versiones para formatos horizontales, verticales y cuadrados sin recorte manual.
- Prototipado de storyboards: el endpoint `first-last-frame` permite encadenar fotogramas clave y obtener transiciones de 4-30 segundos con audio, adecuado para previsualizar planos antes de rodar.
- Continuacion de clips cortos: `video-extend` prolonga tomas existentes en bloques de 4-30 segundos a 0,741 USD (480p, 5 s) o 1,482 USD (720p, 5 s), util cuando el plano original se queda corto y no se quiere regrabar.
- Reestilizacion de metraje: `video-edit` modifica iluminacion o estilo de un clip conservando la duracion original, lo que simplifica correcciones cromaticas o cambios de ambientacion sin montaje adicional.
- Generacion de video con audio nativo para piezas sociales: el audio generado por defecto (`generate_audio: true`) evita acoplar una pista de audio por separado en piezas de 5 a 30 segundos.
- Composicion con referencias: en `reference-to-video` se combinan hasta 10 imagenes, 5 videos y 5 audios para fijar la apariencia de personajes y el estilo visual de una serie de clips coherentes.
- Evaluacion temprana de modelos de video en investigacion: el acceso por REST, sin infraestructura propia, permite generar conjuntos de clips controlados con `seed` fijo a 0,57 USD por muestra en 480p.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion del repositorio no incluye metricas de calidad de video, FVD, MOS, VBench ni comparativas numericas con otros modelos. Los unicos datos cuantitativos publicados son de precio por peticion:

| Endpoint | Opcion | Precio (USD) |
|---|---|---|
| Text-to-video, image-to-video, first-last-frame y reference-to-video | 480p, 5 s | 0,57 |
| Text-to-video, image-to-video, first-last-frame y reference-to-video | 480p, 30 s | 3,42 |
| Text-to-video, image-to-video, first-last-frame y reference-to-video | 720p, 5 s | 1,14 |
| Text-to-video, image-to-video, first-last-frame y reference-to-video | 720p, 30 s | 6,84 |
| Video-edit | 480p | 0,741 |
| Video-edit | 720p | 1,482 |
| Video-extend | 480p, 5 s | 0,741 |
| Video-extend | 480p, 30 s | 2,594 |
| Video-extend | 720p, 5 s | 1,482 |
| Video-extend | 720p, 30 s | 5,187 |

Precios leidos del endpoint `estimate-cost` el 30 de diciembre de 2026, con las opciones no indicadas en sus valores por defecto. El propio autor advierte de que los precios pueden cambiar y de que las entradas de referencia (imagenes, videos, audios) pueden incrementar el coste.

## Requisitos de hardware

- VRAM para inferencia: no disponible. Al tratarse de una API gestionada, la inferencia se ejecuta en la infraestructura de MuAPI y no requiere hardware local.
- GPU recomendadas: no disponibles ni necesarias por parte del usuario; el modelo no se distribuye en pesos.
- Compatibilidad con GPU de consumo: no aplica, al no existir pesos para ejecucion local.
- Opciones de despliegue: cliente HTTP contra `https://api.muapi.ai/api/v1` con clave de API; la documentacion menciona etiquetas de REST y MCP, pero no detalla SDK especificos, servidores de inferencia (vLLM, TGI, llama.cpp) ni despliegue on-premise.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos tecnicos (parametros, contexto, benchmarks) de Seedance 2.5 Flash ni de alternativas comparables en la informacion proporcionada, por lo que la comparativa numerica es "no disponible". A continuacion se comparan unicamente los aspectos de acceso y precio que si estan documentados:

| Aspecto | Seedance 2.5 Flash (via MuAPI) | Seedance 2.5 (estandar, segun referencias del propio repositorio) | Otras API de video a texto disponibles |
|---|---|---|---|
| Parametros y arquitectura | no disponible | no disponible | no disponible |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Duracion maxima por clip | 30 s | no disponible | no disponible |
| Resolucion | 480p, 720p | no disponible | no disponible |
| Audio nativo | si, por defecto | no disponible | no disponible |
| Precio de referencia | desde 0,57 USD (480p, 5 s) | segun el repositorio, los endpoints de edicion y extension tienen un precio inferior en Flash que en Seedance 2.5; no se publican cifras | no disponible |
| Licencia | MIT para el codigo de ejemplo; modelo propietario sin pesos | no disponible | no disponible |
| Acceso | API REST de terceros (MuAPI), no oficial | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible descargarlo, auditar su funcionamiento ni ejecutarlo en local. La licencia MIT cubre unicamente el codigo de ejemplo, no el modelo subyacente.
- Es una API de terceros: MuAPI se declara servicio independiente y no es la API oficial de ByteDance; la disponibilidad, el precio y los terminos pueden cambiar sin control del usuario.
- Precio variable: las cifras de esta ficha se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y el propio autor advierte de cambios; las entradas de referencia (hasta 10 imagenes, 5 videos y 5 audios clips) pueden encarecer cada peticion. Conviene consultar `estimate-cost` antes de ejecuciones grandes.
- Idioma: la unica lengua declarada es `en`, por lo que los prompts y el audio generado en otros idiomas no tienen soporte garantizado.
- Resolucion limitada a 480p y 720p; no se documenta generacion a 1080p o superior.
- Duracion acotada: clips de 4 a 30 segundos por peticion; las piezas largas exigen encadenar extensiones con el coste acumulado que ello implica.
- Riesgo de alucinacion y calidad: no se publican benchmarks de calidad de video, fidelidad al prompt ni metricas de coherencia temporal, por lo que no hay evidencia numerica sobre la fiabilidad de los resultados.
- Sesgos: no disponible; el autor no documenta evaluaciones de sesgo ni composicion del dataset de entrenamiento.
- Sin soporte documentado de tool calling, agentes o razonamiento multi-paso; no debe plantearse como un sustituto de un LLM.
- Reinversiones y coste por iteracion: al fijar `seed` entre -1 y 2147483647 se puede reproducir una generacion, pero cada reintento es una peticion facturable.
- Advertencia operativa: los modelos de video pueden reproducir marcas registradas, personas reales o estilos protegidos presentes en las referencias; la responsabilidad sobre los derechos de las entradas y las salidas recae en el usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.5-Flash-API
- Pagina de Seedance 2.5 Flash en MuAPI: https://muapi.ai/seedance-2.5-flash
- Playground de texto a video: https://muapi.ai/playground/seedance-2.5-flash-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Base de la API: https://api.muapi.ai/api/v1
