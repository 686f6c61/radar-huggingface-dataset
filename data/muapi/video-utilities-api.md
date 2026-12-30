# Muapi/Video-Utilities-API

## Resumen

Muapi/Video-Utilities-API no es un modelo de pesos publicados, sino una guia de integracion para un conjunto de utilidades de video ofrecidas como API REST alojada por MuAPI. El repositorio no contiene pesos ni codigo de inferencia: documenta cinco endpoints (`video-combiner`, `autocrop`, `ai-clipping`, `youtube-download` y `add-video-watermark`) agrupados bajo el pipeline `video-to-video`, con precios por peticion que van de 0 a 0,4 USD.

El servicio resuelve tareas de post-produccion y recorte de video: unir clips cortos en un video continuo, recortar y reencuadrar con seguimiento de sujeto, extraer clips cortos de videos largos, descargar videos de YouTube en distintos formatos y anadir marcas de agua. El acceso es mediante clave de API, con un servidor MCP remoto para integrarlo en agentes y clientes como Claude o Cursor.

Su relevancia es practica: permite incorporar estas operaciones de video en un pipeline sin desplegar infraestructura propia ni modelos de vision. La licencia MIT cubre unicamente el codigo de ejemplo; MuAPI es un servicio independiente y no la API oficial del fabricante del modelo subyacente, que no se identifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio de API; se desconoce el modelo subyacente; el repositorio no incluye pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (no se distribuyen pesos) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | MIT (solo cubre el codigo de ejemplo; el uso del servicio se rige por los terminos de MuAPI) |
| Formato de pesos | No disponible (no hay pesos; la integracion es HTTP/REST y MCP) |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura, datos de entrenamiento, tecnicas de ajuste ni proceso de entrenamiento, porque el repositorio no contiene un modelo entrenado. Lo que se documenta es una interfaz: una API REST con base `https://api.muapi.ai/api/v1`, autenticacion por cabecera `x-api-key`, patron asincrono de envio y consulta (`request_id` seguido de `GET /predictions/REQUEST_ID/result`) y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y token bearer.

Los endpoints expuestos son `POST /video-combiner`, `POST /autocrop`, `POST /ai-clipping`, `POST /youtube-download` y `POST /add-video-watermark`. El propio autor indica que la marca de agua se procesa localmente con FFmpeg, mientras que el resto depende de la infraestructura de MuAPI. Los parametros aceptados estan acotados: por ejemplo, `aspect_ratio` admite `auto`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9` y `9:21` en `video-combiner`, y el precio se consulta en vivo mediante `POST /models/video-combiner/estimate-cost`.

## Capacidades

- Union de varios clips cortos (5 s, 10 s, etc.) en un unico video continuo con relacion de aspecto seleccionable.
- Recorte y reencuadre automatico de un segmento concreto (`start_time`, `end_time`) mediante seguimiento de sujeto por IA.
- Extraccion de clips cortos a partir de video de formato largo, con numero de highlights configurable (por defecto 3) y opcion de devolver solo coordenadas.
- Descarga de videos de YouTube en resolucion de video (`144` a `4k`) o en audio (`mp3`, `m4a`, `aac`, `wav`, `opus`).
- Superposicion de marca de agua con posicion, opacidad (0 a 1), escala (0,1 a 1) y tamano configurables.
- Ejecucion sincrona o asincrona (`sync`, por defecto `false`) en los endpoints que lo soportan.
- Integracion con agentes mediante MCP y descripcion OpenAPI (`openapi.json`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision general.

## Casos de uso

- Montaje de anuncios cortos a partir de planos generados por IA: se envian los clips de 5 o 10 s a `video-combiner` con la relacion de aspecto de la plataforma destino (`9:16` para vertical) y se obtiene un video continuo por 0,01 USD por peticion.
- Republicacion de video horizontal en vertical: `autocrop` recorta un segmento concreto y mantiene al sujeto centrado gracias al seguimiento de sujeto, evitando recortes manuales cuadro a cuadro.
- Produccion de clips para redes a partir de webinars o podcasts: `ai-clipping` genera por defecto tres highlights con recorte vertical, y la opcion `return_coordinates_only` permite revisar los tramos antes de renderizar.
- Creacion de banco de audio y material de archivo: `youtube-download` extrae la pista en `mp3` o `wav` o descarga en `1080`/`4k` para alimentar pipelines de edicion.
- Marcado de contenido propio antes de su distribucion: `add-video-watermark` aplica logotipo con opacidad y escala controladas en una de cinco posiciones; el procesado es local con FFmpeg y no tiene coste.
- Automatizacion dentro de un agente: conectando el servidor MCP a Claude o Cursor, un asistente puede encadenar descarga, recorte y union de clips en una sola conversacion sin escribir codigo de integracion.
- Control de costes en lotes: la llamada a `estimate-cost` permite presupuestar antes de lanzar ejecuciones grandes, teniendo en cuenta que los precios pueden cambiar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU local: la inferencia ocurre en la infraestructura de MuAPI.
- El unico procesamiento local documentado es la marca de agua con FFmpeg, viable en CPU.
- El cliente solo necesita capacidad de hacer peticiones HTTP y almacenar las URLs de entrada y salida.
- Opciones de despliegue: llamadas REST directas con `curl` o el script `generate.py`, o integracion via MCP en clientes compatibles (Claude, Cursor).
- Latencia y throughput: no disponibles; el patron asincrono con `request_id` sugiere tiempos de espera variables segun el endpoint y la duracion del video.

## Comparativa con modelos similares

| Servicio | Tipo | Precio por peticion | Licencia del codigo | Disponibilidad |
|---|---|---|---|---|
| Muapi/Video-Utilities-API | API REST y MCP de utilidades de video | 0 a 0,4 USD | MIT (codigo de ejemplo) | Publica, requiere clave |
| Alternativas de edicion de video alojadas | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre servicios comparables en las fuentes consultadas; la unica referencia adicional encontrada es un perfil de Snapchat sin relacion tecnica con este servicio.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo: no es replicable en local ni auditable en cuanto a arquitectura o datos de entrenamiento.
- Es un servicio de pago de terceros: MuAPI es independiente y no la API oficial del fabricante del modelo subyacente.
- La licencia MIT cubre solo el codigo de ejemplo; el uso del servicio se rige por los terminos de MuAPI y la legislacion aplicable.
- Los precios pueden cambiar y las entradas de referencia pueden incrementar el coste; conviene consultar `estimate-cost` antes de ejecuciones grandes.
- El endpoint de descarga de YouTube plantea riesgos de derechos de autor: solo debe usarse con contenido propio o con permiso.
- El idioma declarado es unicamente ingles, aunque los endpoints de video no dependen del idioma del texto; no hay informacion sobre el tratamiento de audio en otros idiomas.
- No hay informacion sobre sesgos, tasa de alucinacion ni limites de duracion o tamano de los videos de entrada.
- Los resultados deben cumplir los terminos de MuAPI; no se especifican restricciones adicionales de uso comercial del servicio.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Video-Utilities-API
- Playground de MuAPI: https://muapi.ai/playground/video-combiner
- Claves de API: https://muapi.ai/access-keys
- Repositorio de ejemplos en GitHub: https://github.com/Anil-matcha/Video-Utilities-API
