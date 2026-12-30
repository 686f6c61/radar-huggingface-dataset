# Muapi/Grok-Imagine-Video-1.5-API

## Resumen

Muapi/Grok-Imagine-Video-1.5-API es un repositorio de Hugging Face que actua como guia de integracion de la API REST alojada de MuAPI para acceder a Grok Imagine Video 1.5, el modelo de generacion de video de xAI. No contiene pesos del modelo: es un envoltorio comercial de terceros (MuAPI, servicio independiente, no la API oficial de xAI) que expone el modelo de xAI mediante endpoints REST con una unica clave de API. El repositorio ofrece endpoints para texto a video, imagen a video, referencia a video e imagen a video con la variante Lite, todos con audio nativo y hasta 15 segundos de duracion.

El modelo subyacente, Grok Imagine Video 1.5 de xAI, resuelve el problema de generar videos cortos con audio sincronizado a partir de un prompt de texto o de una imagen, con control de relacion de aspecto, resolucion (480p, 720p y 1080p) y duracion (1 a 15 segundos). Su relevancia practica radica en la disponibilidad inmediata mediante una API gestionada sin necesidad de infraestructura propia, con precios por peticion que van desde 0,16 USD (Lite, 480p, 8 s) hasta 3,75 USD (estandar, 1080p, 15 s). El repositorio tambien documenta soporte de MCP, lo que facilita su integracion en flujos de trabajo de agentes.

La informacion disponible no incluye datos sobre la arquitectura interna del modelo de xAI (numero de parametros, tipo de transformer, datos de entrenamiento), por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; el acceso al modelo implicaterminos comerciales de MuAPI/xAI) |
| Formato de pesos | no disponible (repositorio sin pesos; API REST alojada) |
| Pipeline | text-to-video |
| Proveedor del modelo | xAI (Grok Imagine Video 1.5) |
| Proveedor de la API | MuAPI (servicio independiente) |
| Endpoints | texto a video, Lite texto a video, imagen a video, referencia a video, Lite imagen a video |
| Duracion maxima | 15 segundos (1-15 configurable) |
| Resoluciones | 480p, 720p, 1080p |
| Relaciones de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4, 3:2, 2:3, 21:9, 5:2 |
| Audio nativo | si (`generate_audio`, por defecto true) |
| Entrada de referencia | hasta 7 imagenes en el endpoint de referencia a video |
| Precio minimo | 0,16 USD por peticion (Lite 480p, 8 s) |
| Precio maximo documentado | 3,75 USD por peticion (estandar 1080p, 15 s) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna de Grok Imagine Video 1.5: la model card no describe si se trata de un diffusion transformer, un modelo de video espaciotemporal, un modelo hibrido ni ningun otro detalle de red, tampoco el numero de parametros ni el tipo de codificacion de video o audio.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion. La unica informacion tecnica disponible en la model card se refiere a la interfaz de la API: metodos de generacion (texto a video, imagen a video, referencia a video con hasta 7 imagenes), parametros de control (resolucion, duracion, relacion de aspecto, generacion de audio nativo) y variables de entorno para autenticacion (`MUAPI_API_KEY`, cabecera `x-api-key`). El endpoint de texto a video permite generar audio nativo por defecto, lo que implica que el modelo produce pistas de audio junto con el video, aunque no se detalla el mecanismo.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio nativo, hasta 15 segundos.
- Generacion de video a partir de una imagen (image-to-video), incluyendo la posibilidad de especificar `last_image` para controlar el fotograma final.
- Generacion de video guiada por multiples imagenes de referencia (reference-to-video) con hasta 7 imagenes.
- Variante Lite de menor coste (desde 0,16 USD) para texto a video e imagen a video.
- Control de relacion de aspecto entre nueve opciones (16:9, 9:16, 1:1, 4:3, 3:4, 3:2, 2:3, 21:9, 5:2).
- Control de resolucion (480p, 720p, 1080p) y duracion (1 a 15 segundos).
- Generacion de audio nativo activable o desactivable (`generate_audio`, por defecto activado).
- Acceso mediante REST API con una unica clave (`x-api-key`), con patron de solicitud asincrono: se envia la peticion y se consulta el resultado con `request_id`.
- Integracion mediante MCP (Model Context Protocol), segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; el idioma declarado es unicamente ingles.

## Casos de uso

- Prototipado rapido de videos publicitarios: generar clips de 8 a 15 segundos con audio nativo a partir de un prompt de texto, usando la variante Lite a 480p para iterar sobre el guion y escalar a 1080p solo en las variantes finales, lo que reduce el coste por iteracion a partir de 0,16 USD.
- Animacion de imagenes de producto: el endpoint de imagen a video permite animar fotografias de catalogo con un prompt de movimiento y audio, util para generar demos de producto sin equipo de produccion.
- Consistencia de personajes con referencia a video: el endpoint de referencia a video acepta hasta 7 imagenes para mantener apariencia coherente entre planos, adecuado para piezas narrativas cortas o series de clips con un mismo personaje.
- Integracion en flujos agenticos via MCP: los desarrolladores pueden conectar el modelo a agentes y automatizaciones que necesiten generar video bajo demanda sin gestionar infraestructura de inferencia.
- Contenido para redes sociales en vertical: la relacion de aspecto 9:16 y la duracion configurable de 1 a 15 segundos encajan con formatos de historias y reels, con audio generado en la misma peticion.
- Generacion de clips de ambiente con audio: para escenas de relleno en montajes o demos, el audio nativo por defecto permite obtener video y sonido en una sola llamada, sin postproduccion adicional.
- Evaluacion comparativa de variantes Lite y estandar: al existir endpoints equivalentes con distinto precio, se puede medir la calidad percibida de la variante Lite frente a la estandar para decidir en que casos justifica el coste superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware local: el modelo se consume como API REST alojada en `https://api.muapi.ai/api/v1`.
- VRAM estimada para inferencia local: no disponible (no se distribuyen pesos ni se documenta la arquitectura).
- GPU recomendadas: no aplicable, ya que la inferencia se realiza en los servidores de MuAPI.
- Cabe en GPU de consumo: no aplica, el cliente solo necesita conectividad de red.
- Opciones de despliegue: cualquier cliente HTTP (curl, Python `requests`, etc.); el repositorio incluye ejemplos en bash con `curl` y las cabeceras `x-api-key` y `Content-Type`. No se documentan vLLM, llama.cpp, Ollama ni TGI porque no hay pesos abiertos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Recomendacion operativa: usar el endpoint `estimate-cost` antes de ejecuciones masivas, ya que el coste depende de resolucion y duracion y las entradas de referencia pueden incrementarlo.
- Nota de coste: el precio varia desde 0,16 USD (Lite, 480p, 8 s) hasta 3,75 USD (estandar, 1080p, 15 s) por peticion.

## Comparativa con modelos similares

| Modelo | Proveedor / acceso | Parametros | Contexto | Resolucion / duracion | Licencia / precio | Disponibilidad |
|---|---|---|---|---|---|---|
| Grok Imagine Video 1.5 (via MuAPI) | xAI / API gestionada por MuAPI | no disponible | no disponible | 480p-1080p, 1-15 s, audio nativo | MIT en codigo de ejemplo; precio desde 0,16 USD por peticion | Repositorio de integracion en Hugging Face |
| Grok Imagine Video 1.5 Lite (via MuAPI) | xAI / API gestionada por MuAPI | no disponible | no disponible | 480p-1080p, 1-15 s, audio nativo | MIT en codigo de ejemplo; precio desde 0,16 USD por peticion | Mismos endpoints Lite |
| Modelos competidores de generacion de video | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables (por ejemplo, de otros proveedores de generacion de video) en la informacion proporcionada, por lo que no se pueden contrastar parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible la inferencia local, el ajuste fino ni la inspeccion de la arquitectura.
- MuAPI es un servicio independiente de xAI: la licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio, no el modelo ni el acceso a la API.
- El acceso es comercial y de pago: los precios documentados van de 0,16 a 3,75 USD por peticion y pueden cambiar; las entradas de referencia pueden incrementar el coste, por lo que conviene consultar `estimate-cost`.
- Idioma declarado: solo ingles (`en`); el rendimiento con prompts en otros idiomas no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contenido del modelo.
- Duracion maxima de 15 segundos: no apto para videos largos en una sola llamada.
- La variante de referencia a video acepta un maximo de 7 imagenes y solo relaciones de resolucion 480p y 720p (no figura 1080p en ese endpoint).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que valide su estabilidad.
- No se documentan latencias, throughput ni garantias de disponibilidad del servicio.
- Las URLs de MuAPI y el precio minimo de 0,16 USD se presentan tal cual figuran en la model card; verificarlos antes de depends de ellos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Grok-Imagine-Video-1.5-API
- Pagina del modelo en MuAPI: https://muapi.ai/grok-imagine-video-1-5
- Playground de texto a video: https://muapi.ai/playground/grok-imagine-video-1-5-text-to-video
- Obtener clave de API: https://muapi.ai/access-keys
- Endpoint base de la API: https://api.muapi.ai/api/v1
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/grok-imagine-video-1-5-text-to-video/estimate-cost
- Resultado de busqueda web: https://www.facebook.com/ (no relevante al modelo; unico resultado devuelto por el buscador)
