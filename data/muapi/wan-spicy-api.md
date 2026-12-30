# Muapi/Wan-Spicy-API

## Resumen

Muapi/Wan-Spicy-API es un repositorio de integracion, no un modelo con pesos descargables: documenta el acceso mediante API REST alojada de MuAPI a la familia Wan Spicy de generacion de video (texto a video e imagen a video) atribuida a Alibaba. MuAPI es un servicio independiente y no la API oficial de Alibaba, y el repositorio no contiene pesos del modelo. La licencia MIT cubre unicamente el codigo de ejemplo publicado.

El repositorio expone seis endpoints bajo la URL base `https://api.muapi.ai/api/v1`, que cubren texto a video (Wan 3.0 Spicy), imagen a video (Wan 2.2, 2.6, 2.7 y 3.0 Spicy) y referencia a video (Wan 3.0 Spicy, con hasta 10 imagenes, 5 videos y 5 audios de referencia). La propuesta de valor es el acceso gestionado con una sola clave y facturacion por peticion, con precios que van desde 0,20 USD por una peticion de 480p y 5 segundos hasta 6,60 USD por 1080p y 30 segundos en los endpoints Wan 3.0.

Es relevante ahora por la aparicion de la version Wan 3.0 con audio sincronizado, modos de pensamiento opcionales (`thinking_mode`), expansiones de prompt y duraciones de hasta 30 segundos, en un contexto en el que el acceso local a modelos de video de alta calidad sigue siendo costoso en hardware. La arquitectura, el numero de parametros y la longitud de contexto no se publican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se publican detalles de arquitectura; es una API alojada, no un modelo en este repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en la nube; no hay pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio de API es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |
| Familia de tarea | text-to-video, image-to-video, reference-to-video |
| Endpoints | 6: `wan3.0-spicy-text-to-video`, `wan2.2-spicy-image-to-video`, `wan2.6-image-to-video-spicy`, `wan2.7-image-to-video-spicy`, `wan3.0-spicy-image-to-video`, `wan3.0-spicy-reference-to-video` |
| Duraciones | 2-30 s (Wan 3.0); 5/8 s (Wan 2.2); 5/10/15 s (Wan 2.6 y 2.7) |
| Resoluciones | 480p, 720p, 1080p segun endpoint |
| Audio | Audio sincronizado en Wan 3.0 (`enable_audio`, por defecto `true`); audio de entrada opcional en Wan 2.6, 2.7 y 3.0 referencia |
| Precio | Desde 0,20 USD por peticion (wan2.2, 480p, 5 s) hasta 6,60 USD (Wan 3.0, 1080p, 30 s) |
| Inferencia local | No (`inference: false`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura (transformer de difusion, DiT, hibride u otra), el numero de parametros, el volumen o composicion de los datos de entrenamiento ni si se aplicaron tecnicas de RLHF, DPO o alineacion. El repositorio, segun su propia model card, actua como guia de integracion de una API alojada y de pago, no como model card tecnica del modelo.

Lo unico documentado son las interfaces y capacidades de los endpoints:

- Wan 3.0 Spicy text-to-video incluye `thinking_mode` (por defecto `false`), `enable_audio` (por defecto `true`), `seed` configurable, relacion de aspecto adaptativa (`adaptive`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`) y duraciones de 2 a 30 segundos.
- Wan 2.6 Spicy imagen a video incorpora `shot_type` (`single` o `multi`), `enable_prompt_expansion` (por defecto `false`), `negative_prompt` y `audio_url` opcional.
- Wan 3.0 Spicy referencia a video acepta hasta 10 imagenes, 5 videos y 5 audios de referencia.
- El endpoint `estimate-cost` permite consultar en vivo el precio de una peticion antes de lanzar ejecuciones grandes.

## Capacidades

- Generacion de video a partir de texto (Wan 3.0 Spicy) con alta dinamica, alto contraste y audio sincronizado.
- Generacion de video a partir de imagen (Wan 2.2, 2.6, 2.7 y 3.0 Spicy) con movimiento estilizado y efectos visuales expresivos.
- Generacion guiada por referencias multimodales: hasta 10 imagenes, 5 videos y 5 audios de referencia (Wan 3.0 Spicy referencia a video).
- Audio sincronizado activable o desactivable en Wan 3.0 (`enable_audio`).
- Generacion guiada por audio de entrada en Wan 2.6, 2.7 y 3.0 imagen a video (`audio_url`).
- Modo de pensamiento opcional (`thinking_mode`) en Wan 3.0 texto a video.
- Expansión de prompt opcional (`enable_prompt_expansion`) en Wan 2.6 y 2.7.
- Encuadre de toma unico o multipoma (`shot_type`: `single`, `multi`).
- Control de relacion de aspecto (`adaptive`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`), resolucion (480p, 720p, 1080p) y duracion (2-30 s en Wan 3.0).
- Semilla configurable (`seed`, por defecto `-1`) y prompt negativo.
- Integracion via REST API y soporte de MCP (etiqueta `mcp` en el repositorio).
- Soporte de imagen final opcional en Wan 3.0 imagen a video (end-frame).
- No se documentan capacidades de texto general, codigo, matematicas, razonamiento textual ni vision analitica.

## Casos de uso

- Publicidad y anuncios cortos para redes: generar clips verticales de 5 a 15 segundos con `aspect_ratio` `9:16` y audio sincronizado a partir de un prompt, reduciendo el coste frente a produccion tradicional.
- Animacion de producto para comercio electronico: usar `wan3.0-spicy-image-to-video` con la foto de catalogo, un prompt de movimiento y una imagen final opcional para obtener un video de 5-10 segundos en 1080p.
- Prototipado de storyboards y previsualizacion: enviar una secuencia de imagenes clave a `wan2.6-image-to-video-spicy` con `shot_type: multi` para obtener un montaje con varias tomas antes de rodar.
- Sincronizacion musical y videos con audio: emplear `audio_url` en Wan 2.6/2.7 para guiar la generacion con una pista y obtener un clip ajustado al ritmo.
- Video a partir de referencias de marca: `wan3.0-spicy-reference-to-video` permite pasar hasta 10 imagenes, 5 videos y 5 audios de referencia para mantener coherencia visual y sonora en una campana.
- Generacion de fondos y B-roll para produccion audiovisual: clips de 720p de 5-30 segundos con alta dinamica para insertar en piezas mayores; `estimate-cost` permite presupuestar por escena.
- Integracion en pipelines de agentes: mediante REST API o MCP, un agente puede generar clips bajo demanda y encadenar texto a video con imagen a video en un flujo multi-paso.
- Prototipado rapido con prompt expansion: activar `enable_prompt_expansion` en Wan 2.6/2.7 para convertir prompts breves en descripciones detalladas antes de generar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad de video (FVD, IS, CLIP score), latencias ni comparativas frente a otros modelos de generacion de video.

## Requisitos de hardware

- No aplica inferencia local: el modelo se ejecuta en los servidores de MuAPI y el repositorio no contiene pesos (`inference: false`).
- No se requiere VRAM en el cliente; basta un cliente HTTP con acceso a `https://api.muapi.ai/api/v1` y una clave de API.
- GPU recomendadas: no aplica en cliente. El hardware de servidor no se documenta.
- No cabe en GPU de consumo porque no hay artefactos descargables.
- Opciones de despliegue: llamadas REST directas (por ejemplo con `curl` o `requests`) o integracion via servidor MCP; no se ofrecen opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La duracion de la generacion (2-30 s) es la del video resultante, no el tiempo de computo.
- Coste operativo estimado segun la documentacion: desde 0,20 USD por peticion (wan2.2, 480p, 5 s) hasta 6,60 USD (Wan 3.0, 1080p, 30 s); los precios pueden cambiar y las entradas de referencia pueden encarecer la peticion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Precio |
|---|---|---|---|---|---|---|
| Muapi/Wan-Spicy-API (Wan 2.2/2.6/2.7/3.0 Spicy) | API alojada de video (T2V, I2V, referencia) | no disponible | no disponible | MIT (solo codigo de ejemplo) | API de pago de MuAPI | 0,20-6,60 USD por peticion |
| Wan 2.x oficial de Alibaba | Modelo abierto de generacion de video | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | no disponible |
| Alternativas de generacion de video (Runway, Kling, Veo) | APIs alojadas | no disponible | no disponible | propietaria | no disponible en la informacion | no disponible |

La informacion proporcionada no incluye datos de otros modelos de generacion de video, por lo que las filas comparativas quedan sin valores verificables; no se dispone de comparativa cuantitativa de calidad, precio ni parametros.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar ni ejecutar el modelo localmente.
- MuAPI es un servicio independiente y no la API oficial de Alibaba; el contrato, la disponibilidad y la calidad dependen de un tercero.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del servicio de generacion esta sujeto a la facturacion por peticion y a las condiciones de MuAPI.
- Los precios indicados son los leidos el 30 de diciembre de 2026 en el endpoint `estimate-cost`; pueden cambiar y las entradas de referencia (hasta 10 imagenes, 5 videos y 5 audios) pueden incrementar el coste.
- No se documentan datos de sesgo, riesgo de alucinacion visual ni evaluaciones de seguridad o moderacion de contenido.
- Idioma declarado: unicamente en; el comportamiento con prompts en otros idiomas no esta documentado.
- La arquitectura, el numero de parametros y el contexto no se publican, lo que impide estimar limites tecnicos o comparar con precision.
- El endpoint `wan2.7-image-to-video-spicy` aparece en la model card con la lista de campos truncada, por lo que sus campos exactos no estan completos en la informacion disponible.
- El endpoint Wan 2.2 limita la duracion a 5 u 8 segundos y la resolucion a 480p o 720p; verificar los limites por endpoint antes de automatizar.
- No hay informacion sobre latencias, tasa de errores, disponibilidad o soporte empresarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muapi/Wan-Spicy-API
- Wan Spicy en MuAPI: https://muapi.ai/wan-spicy
- Playground de Wan 3.0 Spicy texto a video: https://muapi.ai/playground/wan3.0-spicy-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Wan-3.0-Spicy-API
