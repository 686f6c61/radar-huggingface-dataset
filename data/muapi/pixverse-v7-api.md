# Muapi/PixVerse-V7-API

## Resumen

Muapi/PixVerse-V7-API no es un modelo de pesos abiertos, sino un repositorio de integracion que documenta el acceso, mediante la API REST alojada de MuAPI, al modelo de generacion de video PixVerse V7. MuAPI es un servicio independiente y no la API oficial de PixVerse; el repositorio no contiene pesos del modelo, solo codigo de ejemplo y guias de llamada. La licencia MIT declarada cubre unicamente ese codigo de ejemplo.

El modelo subyacente, PixVerse V7, resuelve generacion de video a partir de texto, de imagen y de referencias multimedia (hasta 30 imagenes, 5 videos y 5 audios), con duraciones de 3 a 60 segundos, resoluciones de 480p a 2K, ocho relaciones de aspecto y audio sincronizado nativo. La API expone tres endpoints: `pixverse-v7-text-to-video`, `pixverse-v7-image-to-video` y `pixverse-v7-reference-to-video`.

Su relevancia actual es practica: permite integrar generacion de video de larga duracion y alta resolucion en pipelines de produccion sin gestionar infraestructura de inferencia, con precios por peticion que van de 0,2 USD (480p, 5 s) a 18 USD (2K, 60 s), y soporte de servidor MCP remoto para agentes y entornos como Claude o Cursor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo alojado; el repositorio no publica detalles de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de hasta 20 000 caracteres) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (limitada al codigo de ejemplo; el modelo es un servicio de pago alojado) |
| Formato de pesos | no disponible (no hay pesos; acceso por API REST) |

Especificaciones funcionales de la API:

| Parametro | Valor |
|---|---|
| Duracion del video | 3 a 60 segundos (por defecto 5) |
| Resoluciones | 480p, 720p (por defecto), 1080p, 2k |
| Relaciones de aspecto | 16:9 (por defecto), 4:3, 3:2, 21:9, 1:1, 9:16, 3:4, 2:3; `auto` en reference-to-video |
| Audio | audio sincronizado nativo, activado por defecto (`generate_audio_switch`) |
| Referencias (reference-to-video) | hasta 30 imagenes, 5 videos y 5 audios; citadas como `@Image1`, `@Video1`, `@Audio1` |
| URL base | `https://api.muapi.ai/api/v1` |
| Autenticacion | cabecera `x-api-key`; bearer token en MCP |
| MCP remoto | `https://api.muapi.ai/mcp` (streamable HTTP) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (tipo de red, parametros, mecanismo de atencion o estrategia de difusion) en la documentacion disponible. El repositorio es unicamente una guia de integracion de una API alojada y de pago, y declara explicitamente que no contiene pesos.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO u otras). Las unicas capacidades tecnicas documentadas son las de la interfaz: generacion de video condicionada por texto, por imagen y por referencias multimedia multiples, con audio nativo sincronizado, resolucion hasta 2K y duracion hasta 60 segundos. La API ofrece un endpoint `estimate-cost` para consultar el precio antes de lanzar peticiones grandes.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con prompts de hasta 20 000 caracteres.
- Generacion de video a partir de una imagen (image-to-video): la relacion de aspecto de salida sigue a la imagen de entrada.
- Generacion condicionada por referencias multiples (reference-to-video): combinacion de hasta 30 imagenes, 5 videos y 5 audios citados en el prompt.
- Audio sincronizado nativo activado por defecto, controlable mediante `generate_audio_switch`.
- Duraciones largas: de 3 a 60 segundos en una sola peticion.
- Resoluciones de 480p a 2K y ocho relaciones de aspecto, incluidas verticales (9:16) y panoramicas (21:9).
- Integracion mediante REST API con clave unica, con patron de envio y sondeo (`request_id` y consulta de resultado).
- Soporte de servidor MCP remoto (streamable HTTP con bearer token) para agentes y clientes como Claude o Cursor, con `openapi.json` y `mcp_config.json` incluidos en el repositorio.
- No dispone de pesos descargables ni de inferencia local (`inference: false`).
- No se documentan capacidades de vision mas alla del condicionamiento por imagen de entrada, ni modos de razonamiento o etiquetas think.

## Casos de uso

- Generacion de anuncios y creatividades en redes sociales: creacion de clips verticales (9:16) de 5 a 15 segundos a 1080p o 2K con audio sincronizado nativo, a un coste por peticion de entre 0,2 y 9,6 USD segun resolucion y duracion, sin infraestructura de GPU.
- Animacion de ilustraciones y fotografia de producto: usando `pixverse-v7-image-to-video`, una imagen fija se convierte en un video de 3 a 60 segundos manteniendo su relacion de aspecto, adecuado para catalogos de comercio electronico y presentaciones de producto.
- Montaje con referencias de marca: `pixverse-v7-reference-to-video` permite fijar hasta 30 imagenes, 5 videos y 5 audios y citarlos en el prompt (`@Image1`, `@Video1`, `@Audio1`), lo que sirve para mantener personajes, logotipos o estilos coherentes en series de clips.
- Prototipado rapido de storyboards para produccion audiovisual: a 480p y 5 segundos el coste es de 0,2 USD por plano, lo que permite iterar sobre decenas de planos antes de comprometer render finales en 2K.
- Integracion en agentes y asistentes conversacionales: el servidor MCP remoto (`https://api.muapi.ai/mcp`) permite que un agente con acceso a ese endpoint solicite videos mediante contexto, por ejemplo para generar contenido visual a partir de una conversacion.
- Pipelines automatizados de contenido: el esquema de envio y sondeo con `request_id` encaja en tareas asincronas programadas, como la generacion diaria de clips de apertura para podcast o resumenes de noticias, con coste estimable de antemano via `estimate-cost`.
- Generacion de videos largos con audio para formacion y marketing: la duracion de hasta 60 segundos en una sola peticion reduce la necesidad de concatenar clips y simplifica la sincronizacion de voz y efectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se publican medidas de latencia ni de throughput.

## Requisitos de hardware

- Inferencia local: no es posible. El repositorio no contiene pesos y la model card indica `inference: false`; todo el calculo ocurre en la infraestructura de MuAPI.
- VRAM: no aplica para el cliente. No se requiere GPU en el lado del usuario.
- GPU recomendadas: no disponibles para el modelo subyacente, al estar alojado.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI; el acceso es por HTTPS contra `https://api.muapi.ai/api/v1` con clave en la cabecera `x-api-key`.
- Clientes soportados: cualquier cliente HTTP (el repositorio incluye `generate.py` con patron submit-and-poll y ejemplos en `curl`), mas clientes MCP compatibles con streamable HTTP.
- Latencia y throughput: no disponibles. El coste economico por peticion si esta documentado (de 0,2 USD para 480p y 5 s hasta 18 USD para 2K y 60 s).

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables. Los datos disponibles solo permiten comparar los precios y capacidades de los tres endpoints del propio servicio:

| Endpoint | Duracion | Resolucion maxima | Entradas de referencia | Precio 480p / 5 s | Precio 2K / 60 s |
|---|---|---|---|---|---|
| pixverse-v7-text-to-video | 3-60 s | 2K | no | 0,2 USD | 18 USD |
| pixverse-v7-image-to-video | 3-60 s | 2K | imagenes | 0,2 USD | 18 USD |
| pixverse-v7-reference-to-video | 3-60 s | 2K | hasta 30 imagenes, 5 videos, 5 audios | 0,2 USD | 18 USD |

Alternativas externas con pesos abiertos o API equivalente: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; no es posible descargarlo ni ejecutarlo en local. La licencia MIT solo cubre el codigo de ejemplo.
- MuAPI es un servicio independiente y no la API oficial de PixVerse; la estabilidad, el soporte y la continuidad dependen de MuAPI.
- Es un servicio de pago: las peticiones tienen coste por uso, con precios que pueden cambiar y que aumentan con la resolucion, la duracion y los medios de referencia.
- Idiomas: el modelo declara solo ingles; no hay informacion sobre calidad de prompts en castellano.
- Riesgo de alucinacion y sesgos: no hay informacion publicada; en generacion de video, los sesgos se manifiestan como estereotipos visuales y artefactos, pero no hay evaluaciones disponibles.
- Contexto: no se documenta ventana de contexto del modelo; para la API el limite es de 20 000 caracteres por prompt.
- Restricciones de uso: la model card indica que las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable; no se detallan restricciones adicionales.
- La documentacion advierte de que los medios de referencia pueden incrementar el coste, por lo que conviene consultar el endpoint `estimate-cost` antes de ejecuciones a gran escala.
- Arquitectura, parametros, entrenamiento y benchmarks no disponibles: imposibilita evaluar el modelo frente a alternativas mas alla de la interfaz y el precio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/PixVerse-V7-API
- PixVerse V7 en MuAPI: https://muapi.ai/pixverse-v7
- Playground: https://muapi.ai/playground/pixverse-v7-text-to-video
- Obtener clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/PixVerse-V7-API
- MCP remoto: https://api.muapi.ai/mcp
