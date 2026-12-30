# beatapi/Muse-Video-2-API

## Resumen

Muse Video 2 es un modelo de generacion y edicion de video multimodal desarrollado por Meta, disenado para tareas de text-to-video, image-to-video y video-to-video. El repositorio `beatapi/Muse-Video-2-API` no contiene los pesos del modelo: es un paquete de integracion mantenido por BeatAPI que documenta el acceso REST, un subconjunto OpenAPI 3.1 y la configuracion de cliente para MCP remoto.

BeatAPI expone el modelo `muse-video-2` a traves de un endpoint REST unificado y un servidor MCP remoto, con un precio de 0,01 USD por segundo de video generado y facturacion nula por video de referencia de entrada. El servicio admite composiciones multi-escena de hasta 300 segundos, hasta 20 referencias multimodales combinadas (imagenes, videos y audios) y operaciones de `edit` y `extend` sobre material existente. Segun los datos publicados, el modelo ocupa el primer puesto en la categoria text-to-video de Artificial Analysis con 1260 +/- 13 y el primer puesto de 52 en Arena.ai con 1595 Elo.

Es relevante porque permite acceder a un modelo de generacion de video de primer nivel sin infraestructura propia y a un coste anunciado como ocho veces inferior al de la API oficial de Meta, con validacion previa a la facturacion y reembolso automatico en tareas fallidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de video generativo, pesos cerrados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; admite hasta 300 s de video en escenas encadenadas y hasta 20 referencias multimodales |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (repositorio de integracion; el modelo de Meta es de pesos cerrados y uso comercial) |
| Formato de pesos | no disponible; no hay checkpoints publicos en `.safetensors` ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de Muse Video 2: no se especifica si emplea un transformer de difusion, un modelo de espacio latente para video u otra variante, ni se publican recuentos de parametros. Se trata de un modelo multimodal de generacion y edicion de video con pesos cerrados, sin checkpoints publicos ni artefactos de entrenamiento en el repositorio de Hugging Face.

Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste por preferencias como RLHF o DPO. Unicamente se indica la disponibilidad de generacion de audio asociada (`generate_audio: false` para desactivarla), `audio_prompt` y control por `keyframes` en la linea de tiempo, lo que implica que el modelo maneja senales temporales y de audio de forma conjunta.

A nivel de API, las innovaciones destacables son la generacion multi-escena de hasta 10 escenas de entre 4 y 30 segundos cada una, ensambladas automaticamente en un unico MP4 a 720p sin coste de montaje, y la referencia multimodal mediante etiquetas `@Image1`, `@Video1` y `@Audio1`, con un limite combinado de 20 referencias y hasta 50 MB por archivo.

## Capacidades

- Generacion de texto a video (text-to-video) en resolucion 720p.
- Generacion de imagen a video (image-to-video) con hasta 20 referencias combinadas.
- Video a video (video-to-video), incluidas las operaciones `edit` y `extend` sobre video de entrada.
- Composicion multi-escena: entre 1 y 10 escenas de 4 a 30 segundos, ensambladas en un MP4 final de hasta 300 segundos.
- Duracion de clip de hasta 30 segundos por peticion directa y 300 segundos acumulados mediante escenas.
- Referencias multimodales etiquetadas: hasta 20 `reference_images`, 5 `reference_videos` y 5 `reference_audios`, con tope conjunto de 20 elementos.
- Control temporal mediante `keyframes` en la linea de tiempo.
- Generacion de audio condicionada por `audio_prompt`, con opcion de desactivarla.
- Integracion con agentes mediante servidor MCP remoto en `https://beatapi.io/mcp` y herramientas de agente.
- Llamadas por API REST (`POST https://api.beatapi.io/v1/videos/tasks`), con contrato OpenAPI 3.1.
- Validacion HTTP 400 previa a la facturacion y reembolso automatico en tareas fallidas.
- Idiomas de prompt documentados: ingles, chino, japones y coreano.

## Casos de uso

- Publicidad y anuncios de producto: generar piezas de una sola toma continua con tipografia de marca preservada desde el plano inicial hasta el cierre, usando varias imagenes de referencia para fijar el producto.
- Explicativos y animaciones tecnicas: construir animaciones de diagramas en varias etapas con etiquetas bloqueadas, encadenando escenas de 4 a 30 segundos en una sola peticion.
- Contenido para redes sociales: producir clips de 8 a 10 segundos a 0,08-0,10 USD por pieza, lo que permite iterar sobre variantes creativas sin coste fijo mensual.
- Edicion y extension de metraje existente: alargar conversaciones o planos de video de entrada con `task_type: extend` sin pagar por el video de referencia, util en postproduccion y ambientes en bucle.
- Generacion de video con audio: crear piezas con dialogo o ambiente sincronizado usando `audio_prompt`, util para animaticos, doblaje previo y prototipado de anuncios.
- Automatizacion agente-driven: integrar la generacion de video como herramienta de un agente mediante MCP remoto, de modo que un asistente produzca clips bajo demanda dentro de un flujo de trabajo mayor.
- Prototipado de storyboards: convertir guiones con referencias de personaje consistentes (por ejemplo, marionetas o personajes recurrentes) en secuencias multi-plano antes de pasar a produccion.

## Benchmarks y rendimiento

| Leaderboard (fecha de instantanea) | Posicion y puntuacion | Modelos cercanos |
|---|---|---|
| Artificial Analysis Video Arena - Text-to-Video (2026-12-17) | 1.º, 1260 +/- 13 (6.090 votos) | 2.º PixVerse V7 (1209 +/- 13); 3.º HappyWan (1197 +/- 14); 9.º Seedance 2.5 (1151 +/- 11) |
| Artificial Analysis Video Arena - Image-to-Video (2026-12-17) | 3.º, 1185 +/- 13 (6.324 votos) | 1.º HappyWan (1186 +/- 16); 2.º PixVerse V7 (1186 +/- 13); 4.º Seedance 2.5 (1158 +/- 12) |
| Arena.ai Video Leaderboards (2026-12-16) | 1.º / 52 (1595 Elo); 1.º / 52 (1580 Elo); 1.º / 13 (1451 Elo) | Primer puesto en las categorias T2V, I2V y video con audio |

## Requisitos de hardware

- VRAM para inferencia local: no aplica. El modelo es de pesos cerrados y no se distribuye en el repositorio; no hay forma de ejecutarlo en hardware propio.
- GPU recomendadas: no disponibles, al ser un servicio hospedado.
- Consumo en GPU de consumidor: no procede, no hay ejecucion local.
- Opciones de despliegue: llamada REST a `POST https://api.beatapi.io/v1/videos/tasks`, servidor MCP remoto en `https://beatapi.io/mcp` o cliente generado desde el contrato OpenAPI 3.1 incluido en el repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada; el modelo card no publica tiempos de generacion. Si se documentan los precios por segundo: 0,01 USD/s de salida y 0,00 USD/s de video de entrada en BeatAPI, frente a 0,08 USD/s en la API oficial de Meta y Runware, o 0,0844 USD/s en OpenRouter.

## Comparativa con modelos similares

| Modelo | Contexto / duracion | Rendimiento | Licencia | Disponibilidad | Precio de salida |
|---|---|---|---|---|---|
| Muse Video 2 (via BeatAPI) | hasta 300 s en escenas; 20 referencias | T2V 1.º (1260); I2V 3.º (1185) | MIT en el repo de integracion; modelo de pesos cerrados | API REST y MCP | 0,01 USD/s |
| PixVerse V7 | no disponible | T2V 2.º (1209); I2V 2.º (1186) | no disponible | no disponible | no disponible |
| HappyWan | no disponible | T2V 3.º (1197); I2V 1.º (1186) | no disponible | no disponible | no disponible |
| Seedance 2.5 | no disponible | T2V 9.º (1151); I2V 4.º (1158) | no disponible | no disponible | no disponible |

Comparativa de acceso al mismo modelo Muse Video 2:

| Plataforma | Output / s | Input video / s | 10 s por defecto | Edicion 10 s entrada + 10 s salida |
|---|---:|---:|---:|---:|
| BeatAPI (`muse-video-2`) | 0,01 USD | 0,00 USD | 0,10 USD | 0,10 USD |
| fal.ai (`meta/muse-video-2/*`, promo hasta 2027-01-01) | 0,04 USD | 0,04 USD | 0,40 USD | 0,80 USD promocional / 1,60 USD estandar |
| Meta Model API (`muse-video-2.0`) | 0,08 USD | 0,08 USD | 0,80 USD | 1,60 USD |
| Runware (`meta:muse@video-2`) | 0,08 USD | 0,08 USD | 0,80 USD | 1,60 USD |
| OpenRouter (`meta/muse-video-2`, con 5,5 % de comision de tarjeta) | 0,0844 USD | 0,0844 USD | 0,84 USD | 1,69 USD |

## Limitaciones y advertencias

- Este repositorio no contiene pesos, datasets ni artefactos de entrenamiento: es unicamente documentacion de integracion de un servicio de terceros. No es posible desplegarlo ni auditarlo a nivel de modelo.
- El modelo subyacente es de pesos cerrados y su uso comercial esta sujeta a las condiciones de Meta y de BeatAPI, no a la licencia MIT del repositorio de integracion.
- Las puntuaciones de los leaderboards son evaluaciones ciegas por preferencia humana o Elo publicadas en diciembre de 2026; los margenes de confianza de +/- 13 a +/- 16 puntos indican solapamiento con los competidores inmediatamente posteriores.
- Riesgo de alucinacion visual y de deriva temporal en planos largos y en escenas encadenadas, no cuantificado en la informacion disponible.
- Las referencias multimodales tienen un tope de 20 elementos combinados y 50 MB por archivo; superar estos limites devuelve un error HTTP 400 previo a la facturacion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo.
- El soporte de idiomas de prompt se limita a ingles, chino, japones y coreano; no se garantiza el rendimiento en castellano.
- El precio de 0,01 USD/s corresponde a una promo comercial de un tercero; puede variar y conviene verificar los terminos vigentes antes de integrarlo en produccion.
- No se ofrecen garantias de disponibilidad, latencia ni SLA en la informacion proporcionada.

## Enlaces

- [Repositorio en Hugging Face: beatapi/Muse-Video-2-API](https://huggingface.co/beatapi/Muse-Video-2-API)
- [Pagina del servicio Muse Video 2 API](https://beatapi.io/muse-video-2-api)
- [Referencia de API de Muse Video 2](https://beatapi.io/docs/api-reference/video-api/muse-video-2)
- [Space: beatapi/Muse-Video-2-API-Studio](https://huggingface.co/spaces/beatapi/Muse-Video-2-API-Studio)
- [Dataset: beatapi/muse-video-2-api-benchmarks](https://huggingface.co/datasets/beatapi/muse-video-2-api-benchmarks)
- [Servidor MCP remoto](https://beatapi.io/mcp)
- [Endpoint REST de generacion de tareas](https://api.beatapi.io/v1/videos/tasks)
