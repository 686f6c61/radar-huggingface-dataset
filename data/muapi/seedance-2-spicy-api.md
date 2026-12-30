# Muapi/Seedance-2-Spicy-API

## Resumen

Muapi/Seedance-2-Spicy-API es un repositorio de integracion, no un modelo con pesos: documenta el acceso a traves de una API REST alojada y de pago gestionada por MuAPI, un servicio independiente no oficial de ByteDance, que expone la familia Seedance 2 Spicy de generacion de video a partir de texto e imagen. La variante Spicy se describe en la model card como un ajuste de la familia Seedance 2 VIP orientado a mayor contraste y movimiento mas dramatico, manteniendo el enrutado prioritario de nivel VIP, la sincronizacion audiovisual nativa y resoluciones de hasta 2K en los endpoints principales (4K seleccionable en el endpoint omni-reference).

El repositorio resulta relevante porque permite a desarrolladores integrar generacion de video de ByteDance sin desplegar infraestructura propia: se ofrece una clave unica, una base URL REST (`https://api.muapi.ai/api/v1`) y seis endpoints que cubren texto-a-video, imagen-a-video, texto-a-video rapido, mini, mini con imagen y omni-reference con hasta nueve imagenes, tres videos y tres audios de referencia. El precio es por peticion, con tarifas publicadas que van desde 0,4 USD por una generacion mini a 480p y 5 segundos hasta 20,25 USD por una generacion a 4K de 15 segundos.

La informacion disponible no incluye parametros del modelo, arquitectura interna ni datos de entrenamiento: la model card se limita a describir la API, los campos de peticion, la tabla de precios y los limites de los prompt (4.000 caracteres en los endpoints Spicy y 20.000 en Mini). La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no los pesos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de ByteDance expuesto via API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limite de prompt: 4.000 caracteres en endpoints Spicy; 20.000 en Mini) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (solo cubre el codigo de ejemplo del repositorio) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna del modelo Seedance 2 Spicy. La model card indica que se trata de un modelo de ByteDance accesible de forma hospedada a traves de MuAPI, con `inference: false` en los metadatos del repositorio, lo que confirma que el modelo no se ejecuta en local y que el Hub solo aloja documentacion de la API.

Los datos de entrenamiento, el numero de tokens, la composicion del dataset y el uso de tecnicas de alineacion como RLHF o DPO no estan disponibles. La unica informacion tecnica relevante es operativa: los endpoints comparten el enrutado prioritario de Seedance 2 VIP, sincronizacion audiovisual nativa, resoluciones de 480p, 720p, 1080p y 4K segun el endpoint, duraciones de 4 a 15 segundos, seis relaciones de aspecto (`21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`) y la opcion `high_bitrate`. El endpoint `seedance-2-spicy-omni-reference` admite hasta nueve imagenes, tres videos y tres audios de referencia, referenciados en el prompt mediante `@image1` a `@image9`, `@video1` a `@video3` y `@audio1` a `@audio3`.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con duraciones de 4 a 15 segundos.
- Generacion de video a partir de imagen (image-to-video) usando hasta nueve imagenes de referencia.
- Generacion omni-reference combinando imagenes, videos y audios como referencias en una misma peticion.
- Sincronizacion audiovisual nativa, con generacion de audio activada por defecto en la variante Mini (`generate_audio`, `true` por defecto).
- Resolucion seleccionable: 720p, 1080p y 4K en los endpoints Spicy VIP; 480p y 720p en los endpoints Mini.
- Relaciones de aspecto configurables: `21:9`, `16:9`, `4:3`, `1:1`, `3:4` y `9:16`.
- Enrutado prioritario de nivel VIP y una variante Fast con cola acelerada.
- Acceso via REST API y menciones a MCP en los tags del repositorio.
- No se documentan capacidades de razonamiento, codigo, matematicas ni tool calling: el repositorio es una guia de integracion de generacion de video.

## Casos de uso

- Prototipado rapido de anuncios en video: usar `seedance-2-spicy-text-to-video` con prompt de hasta 4.000 caracteres para generar piezas de 5 segundos a 720p por 1,5 USD, utiles para validar conceptos creativos antes de una produccion mayor.
- Generacion de video de formato social vertical: fijar `aspect_ratio` a `9:16` y `duration` a 15 segundos en el endpoint text-to-video para obtener clips pensados para historias y shorts, a un coste de 4,5 USD a 720p.
- Animacion de fotogramas clave de producto: usar `seedance-2-spicy-image-to-video` con la imagen principal del producto en `images_list` para animarla a 1080p o 4K, manteniendo la fidelidad visual respecto a la referencia.
- Composicion de escenas con multiples referencias: emplear `seedance-2-spicy-omni-reference` con hasta nueve imagenes, tres videos y tres audios referenciados con `@imageN`, `@videoN` y `@audioN` para construir videos con continuidad de personajes, estilo y banda sonora.
- Generacion masiva de variantes a bajo coste: optar por `seedance-2-mini-spicy-text-to-video` a 480p y 5 segundos (0,4 USD por peticion) para iterar sobre multiples prompts antes de promocionar las mejores variantes a los endpoints VIP.
- Tuberias de postproduccion automatizada: integrar el endpoint Fast (`seedance-2-spicy-text-to-video-fast`) en un flujo donde la latencia importa, por ejemplo generacion de clips de relleno o cabeceras para un editor automatizado.
- Estimacion de costes previa a lotes grandes: consultar `POST /api/v1/models/{modelo}/estimate-cost` antes de lanzar un lote para calcular el gasto segun resolucion y duracion, dado que las tarifas pueden cambiar y las referencias multimedia pueden incrementar el coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, FVD, CLIP score ni comparaciones numericas con otros modelos de generacion de video. El unico dato cuantitativo publicado es la tabla de precios por peticion y las restricciones de los campos de entrada (por ejemplo, prompt de 4.000 caracteres en los endpoints Spicy y de 20.000 en Mini, duraciones de 4 a 15 segundos y resoluciones de 480p a 4K).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en local. El modelo se ejecuta en la infraestructura de MuAPI y el repositorio no contiene pesos que puedan cargarse en una GPU.
- GPU recomendadas: no disponible. Al ser un servicio hospedado, el usuario no elige ni gestiona el hardware.
- Compatibilidad con GPU de consumo: no aplica; no existe una ruta de ejecucion local documentada.
- Opciones de despliegue: integracion via REST API contra `https://api.muapi.ai/api/v1` con una clave de API; el repositorio menciona soporte MCP en sus tags. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se menciona un enrutado prioritario VIP y una variante Fast con cola acelerada, pero no se publican cifras de tiempo por peticion ni de peticiones por minuto.
- Coste por peticion como sustituto del coste de hardware: desde 0,4 USD (Mini, 480p, 5 s) hasta 20,25 USD (Spicy VIP, 4K, 15 s).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo subyacente, por lo que no es posible construir una comparativa tecnica con alternativas de la misma categoria. A continuacion se compara unicamente la variante comercial expuesta por MuAPI frente a otras variantes de la misma familia, usando los datos de precio y resolucion publicados.

| Variante | Resolucion maxima | Duracion | Precio minimo (5 s) | Precio maximo (15 s) | Enrutado |
|---|---|---|---|---|---|
| `seedance-2-spicy-text-to-video` | 4K | 4-15 s | 1,5 USD (720p) | 20,25 USD (4K) | VIP |
| `seedance-2-spicy-text-to-video-fast` | 4K | 4-15 s | 1,05 USD (720p) | 14,175 USD (4K) | VIP Fast |
| `seedance-2-spicy-image-to-video` | 4K | 4-15 s | 1,5 USD (720p) | 20,25 USD (4K) | VIP |
| `seedance-2-spicy-omni-reference` | 4K | 4-15 s | 1,5 USD (720p) | 20,25 USD (4K) | VIP |
| `seedance-2-mini-spicy-text-to-video` | 720p | 4-15 s | 0,4 USD (480p) | 2,25 USD (720p) | Mini |
| `seedance-2-mini-spicy-image-to-video` | 720p | 4-15 s | 0,4 USD (480p) | 2,25 USD (720p) | Mini |

Comparacion con modelos de terceros: no disponible. La model card no incluye referencias a modelos competidores ni datos que permitan una comparacion objetiva.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: es una guia de integracion para una API de pago, no un modelo descargable ni ejecutable en local.
- MuAPI es un servicio independiente y no la API oficial de ByteDance; la disponibilidad, el precio y la fidelidad del servicio dependen de un tercero.
- La licencia MIT declarada cubre exclusivamente el codigo de ejemplo del repositorio. Los terminos de uso del modelo subyacente y de la API no se detallan en la informacion disponible.
- Los precios son por peticion y pueden cambiar; las referencias multimedia pueden incrementar el coste. Se recomienda consultar el endpoint `estimate-cost` antes de ejecutar lotes grandes.
- Limite de prompt de 4.000 caracteres en los endpoints Spicy, sensiblemente inferior al de los endpoints Mini (20.000 caracteres).
- Idioma declarado: unicamente ingles (`en`); no se documenta soporte multilingue para los prompts.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad del video generado. Al ser un servicio discontinuado de pesos, no es posible auditar el modelo ni reproducir los resultados de forma local.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 30 de diciembre de 2026; no hay historial de mantenimiento ni de incidencias.
- La model card aparece truncada en el apartado de campos de peticion de `seedance-2-spicy-omni-reference`, por lo que no se dispone de la lista completa de campos aceptados por ese endpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2-Spicy-API
- Producto Seedance 2 Spicy en MuAPI: https://muapi.ai/seedance-2.5-spicy
- Playground: https://muapi.ai/playground/seedance-2-spicy-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2-Spicy-API
- Base URL de la API: https://api.muapi.ai/api/v1
