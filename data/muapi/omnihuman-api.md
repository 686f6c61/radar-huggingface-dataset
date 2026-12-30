# Muapi/OmniHuman-API

## Resumen

Muapi/OmniHuman-API es un repositorio de integracion que documenta el acceso al modelo OmniHuman, desarrollado por ByteDance, a traves de la API REST alojada de MuAPI. No contiene pesos del modelo: es una guia para invocar dos endpoints (`omnihuman-1-5` y `omnihuman-2-0`) que generan video de avatar a partir de una imagen retrato y una pista de audio, con sincronizacion labial realista. MuAPI es un servicio independiente y no la API oficial de ByteDance.

El modelo resuelve la generacion de video talking head y avatares cantando desde una sola imagen y audio, con control opcional mediante texto en la version 2.0 (escena, movimiento y camara). Es relevante para creadores y desarrolladores que necesitan produccion de video con avatar sin gestionar infraestructura de inferencia, a un precio de entre 0,4 USD por peticion (segun la tabla publicada para `omnihuman-2-0`).

El repositorio esta publicado bajo licencia MIT, que cubre unicamente el codigo de ejemplo. La arquitectura interna, el numero de parametros y la longitud de contexto del modelo subyacente no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generacion de video audio-to-video / image-to-video alojado por MuAPI, desarrollado por ByteDance) |
| Parametros totales | No disponible (el repositorio no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia exclusivamente via API alojada) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT (solo cubre el codigo de ejemplo del repositorio) |
| Formato de pesos | No disponible (sin pesos en el repositorio; salida en video via API) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo subycentrico. El pipeline declarado es `image-to-video`, con etiquetas que indican `audio-to-video`, `image-to-video` y versiones 1.5 y 2.0 del modelo OmniHuman de ByteDance. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO.

La innovacion practica que documenta el repositorio es la exposicion del modelo como API REST con dos endpoints: `POST /omnihuman-1-5` (talking head realista desde retrato y audio, con mascara opcional, resolucion 720/1080, modo rapido y semilla) y `POST /omnihuman-2-0` (avatar hablando o cantando, con prompt de texto opcional de hasta 300 caracteres para controlar escena, movimiento y camara, y marca de agua configurable). Se ofrece tambien un servidor MCP remoto en `https://api.muapi.ai/mcp` (HTTP con streaming, token bearer) y una especificacion OpenAPI.

## Capacidades

- Generacion de video talking head realista a partir de una imagen retrato y audio (sincronizacion labial).
- Generacion de avatar cantando (OmniHuman 2.0, segun la descripcion del endpoint).
- Control de escena, movimiento y camara mediante prompt de texto en la version 2.0 (maximo 300 caracteres).
- Seleccion de resolucion de salida 720 o 1080 en la version 1.5.
- Modo rapido (`pe_fast_mode`) y semilla configurable (`seed`) en la version 1.5.
- Mascara opcional (`mask_url`) en la version 1.5.
- Control de marca de agua (`enable_watermark`) en la version 2.0.
- Integracion via API REST, SDK de ejemplo en Python (`generate.py`) y servidor MCP compatible con Claude y Cursor.
- Soporte de ingles en la etiqueta de idioma; no hay informacion sobre otros idiomas.

## Casos de uso

- Produccion de videos de avatar para marketing: a partir de un retrato del portavoz y una locucion grabada, generar un video con sincronizacion labial para campanas o piezas de producto, sin rodaje ni estudio.
- Contenido formativo y e-learning: convertir guiones narrados en videos con un presentador virtual para cursos y tutoriales, usando el prompt de la version 2.0 para controlar el encuadre y la camara.
- Clips musicales con avatares cantando: la version 2.0 permite generar un avatar que canta sobre una pista de audio, util para maquetas o piezas de redes sociales.
- Prototipado rapido de personajes para videojuegos o animacion: generar lineas de dialogo animadas a partir de un concepto de personaje y una pista de voz antes de pasar a produccion.
- Automatizacion de comunicaciones internas: generar mensajes de video personalizados para empleados o clientes a partir de plantillas de imagen y audio, llamando al endpoint REST desde un pipeline.
- Integracion en agentes y flujos MCP: usar el servidor MCP de MuAPI para que un agente genere videos de avatar bajo demanda dentro de un flujo de trabajo mayor, con la misma clave de API.
- Localizacion de contenido: regenerar videos de portavoz con pistas de audio en otro idioma (sujeto a la calidad de la sincronizacion y al soporte de idioma no documentado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para inferencia local: el modelo se ejecuta en la infraestructura de MuAPI y se consume via API REST o MCP.
- No se requiere VRAM en el cliente; solo conectividad HTTP y una clave de API (`MUAPI_API_KEY`).
- GPU recomendadas: no disponible (la inferencia es remota).
- Capacidad en GPU de consumo: no aplica, al no haber pesos descargables en el repositorio.
- Opciones de despliegue: llamadas REST a `https://api.muapi.ai/api/v1` (`POST /omnihuman-1-5` y `POST /omnihuman-2-0`), polling del resultado en `GET /predictions/REQUEST_ID/result`, SDK de ejemplo en Python y servidor MCP remoto en `https://api.muapi.ai/mcp`.
- Latencia y throughput: no disponibles. El coste publicado para `omnihuman-2-0` es de 0,4 USD por peticion por defecto (leido del endpoint `estimate-cost` el 30 de diciembre de 2026); los precios pueden cambiar y las entradas adicionales pueden incrementar el coste.
- La generacion es asincrona: la API devuelve un `request_id` que debe consultarse hasta obtener el resultado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables (parametros, contexto, benchmarks o licencias de alternativas).

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: es una guia de integracion para una API alojada y de pago.
- MuAPI es un servicio independiente y no la API oficial de ByteDance; la disponibilidad, los precios y los terminos pueden cambiar sin aviso.
- La licencia MIT cubre solo el codigo de ejemplo, no el modelo ni el servicio subyacente.
- Las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable; el uso de imagenes y audio de terceros requiere los derechos correspondientes.
- Riesgo de alucinacion y artefactos de generacion: no hay informacion sobre la tasa de fallos, la fidelidad de la sincronizacion labial ni la coherencia temporal en videos largos.
- La model card solo declara ingles como idioma; no hay informacion sobre el rendimiento en otros idiomas.
- No hay informacion sobre sesgos, limites de duracion de audio o video, ni sobre la resolucion maxima de la imagen de entrada.
- La version 2.0 limita el prompt a 300 caracteres; la version 1.5 expone menos controles de escena.
- El precio de referencia (0,4 USD por peticion) puede variar y las entradas como medios de referencia pueden anadir coste; conviene consultar `estimate-cost` antes de ejecuciones grandes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/OmniHuman-API
- OmniHuman en MuAPI: https://muapi.ai/omnihuman
- Playground: https://muapi.ai/playground/omnihuman-1-5
- Obtener clave de API: https://muapi.ai/access-keys
- Servidor MCP: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
- Archivos del repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
