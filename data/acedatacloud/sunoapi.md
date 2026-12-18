# acedatacloud/SunoAPI

## Resumen

Este repositorio, `acedatacloud/SunoAPI`, no contiene pesos de un modelo de IA, sino la documentación y el código de ejemplo para acceder a la familia de modelos de generación musical Suno a través de la API gestionada de Ace Data Cloud. El pipeline declarado es `text-to-audio` y la inferencia se ejecuta de forma remota en `api.acedata.cloud`, no en local; el propio repositorio indica `inference: false`. La licencia MIT cubre únicamente el código de ejemplo y la documentación, no los pesos ni los detalles de entrenamiento de Suno, que no se distribuyen aquí.

El modelo subyacente expuesto es la familia Suno `chirp`, con las variantes `chirp-v6`, `chirp-v6-mini` y `chirp-v6-wild`. A partir de un prompt textual corto genera una canción completa con voz y acompañamiento, o una pista instrumental si se solicita. El acceso se realiza mediante dos endpoints HTTP (`/suno/audios` y `/suno/tasks`), con un flujo asíncrono basado en `task_id` y sondeos periódicos hasta obtener las URL de audio resultantes.

La relevancia de este repositorio es práctica: documenta de forma reproducible cómo integrar la generación musical de Suno en pipelines propios mediante una API con autenticación por token, sin necesidad de infraestructura de GPU. No aporta información sobre arquitectura, tamaño, datos de entrenamiento ni benchmarks del modelo Suno, por lo que buena parte de las especificaciones técnicas de esta ficha figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia remota vía API; no se distribuyen pesos) |
| Idiomas soportados | no disponible (los prompts de ejemplo están en inglés) |
| Licencia | MIT (solo código de ejemplo y documentación del repositorio) |
| Formato de pesos | no disponible (no se distribuyen pesos; salida en audio MP3) |

Otros datos relevantes del repositorio: ID `acedatacloud/SunoAPI`, autor `acedatacloud`, pipeline `text-to-audio`, `inference: false`, 0 descargas y 0 likes en el momento de la consulta, creado el 8 de diciembre de 2026 y actualizado el mismo día. Variantes de modelo expuestas: `chirp-v6`, `chirp-v6-mini`, `chirp-v6-wild`.

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo Suno en este repositorio. La model card indica explícitamente que los pesos, los detalles de entrenamiento y los resultados de benchmarks no se distribuyen aquí, y que Ace Data Cloud mantiene una integración independiente. Por tanto, no hay datos disponibles sobre tipo de red (transformer, difusión, híbrido), número de parámetros, volumen de tokens o audios de entrenamiento, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO.

Lo único documentado a nivel de sistema es la interfaz de inferencia: una API HTTP asíncrona con dos endpoints, `/suno/audios` (para enviar la petición de generación) y `/suno/tasks` (para consultar el estado y recuperar el resultado). El flujo habitual es enviar un `POST` con `action: "generate"`, el campo `model`, un `prompt` y `async: true`; la respuesta devuelve un `task_id`, y el cliente debe sondear `/suno/tasks` con `action: "retrieve"` hasta que el campo `finished_at` esté presente. El resultado incluye un array `data` con objetos que contienen `audio_url`, `title` e `id` de cada canción generada. El ejemplo de la model card muestra una petición con el prompt "A song for Christmas" y el modelo `chirp-v6` que produce dos pistas de aproximadamente 3:51 y 3:52 minutos.

Parámetros de control documentados: `instrumental: true` para generar solo acompañamiento, `custom: true` junto con `lyric`, `style` y `title` para aportar letra propia, y la selección de variante de modelo (`chirp-v6` para canciones terminadas, `chirp-v6-mini` para borradores o pruebas rápidas, `chirp-v6-wild` para exploración estilística).

## Capacidades

- Generación de canciones completas (voz y acompañamiento) a partir de un prompt textual descriptivo.
- Generación de pistas instrumentales mediante el parámetro `instrumental: true`, describiendo instrumentos y tempo.
- Soporte de letra personalizada con `custom: true`, aportando `lyric`, `style` y `title`.
- Exploración estilística con la variante `chirp-v6-wild` y generación rápida de borradores con `chirp-v6-mini`.
- Generación asíncrona con gestión de tareas (`task_id`) y reanudación de sondeos.
- Extensión o versión de una pista concreta usando el `song_id` (`response.data[].id`).
- Salida en audio MP3 accesible mediante URL.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni otras modalidades.

## Casos de uso

- Generación de música de fondo para vídeo y podcast: enviar un prompt con género, estado de ánimo y tempo, con `instrumental: true`, para obtener una pista sin voz que se usa como banda sonora en postproducción.
- Creación de jingles y sintonías publicitarias: describir el estilo y la duración deseada para generar varias alternativas (el ejemplo de la model card devuelve dos pistas por petición) y seleccionar la más adecuada.
- Composición con letra propia: usar `custom: true` con `lyric`, `style` y `title` para musicalizar letras escritas por el usuario, útil en proyectos de autor o prototipado creativo.
- Prototipado rápido de ideas musicales: emplear `chirp-v6-mini` para generar borradores en menos tiempo y `chirp-v6-wild` para explorar variantes estilísticas antes de producir una versión final con `chirp-v6`.
- Integración en aplicaciones y flujos creativos: mediante los endpoints `/suno/audios` y `/suno/tasks` y el `task_id` persistido, un backend puede lanzar generaciones asíncronas, reanudar sondeos tras reinicios y entregar las URL de audio al usuario final.
- Extensión o versionado de pistas existentes: conservar el `song_id` para solicitar extensiones o variantes de una canción ya generada, útil en plataformas de música generativa con edición iterativa.
- Automatización de contenido para redes o demos: generar múltiples pistas temáticas a partir de prompts breves y encadenar la descarga de las URL MP3 en un pipeline de publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que Suno no distribuye resultados de benchmarks en este repositorio.

## Requisitos de hardware

- No se requiere GPU local: la inferencia se ejecuta en `api.acedata.cloud` y el repositorio declara `inference: false`.
- El cliente solo necesita un entorno con Python y la librería `requests` (`python -m pip install requests`), según el ejemplo oficial.
- No aplica el cálculo de VRAM por cuantización, ya que no se distribuyen pesos del modelo.
- No aplica el despliegue con vLLM, llama.cpp, Ollama o TGI: el acceso es exclusivamente mediante la API HTTP de Ace Data Cloud.
- Latencia y throughput: no disponibles. El flujo es asíncrono y el ejemplo oficial sondea cada 5 segundos hasta un máximo de 120 intentos (aproximadamente 10 minutos).
- Requisitos de cuenta: token de API (`ACEDATACLOUD_API_TOKEN`) obtenido desde Ace Data Cloud Applications; para claves restringidas hay que permitir `/suno/audios` y `/suno/tasks`. Cada generación consume créditos de Ace.

## Comparativa con modelos similares

No se dispone de datos de arquitectura, parámetros, contexto ni benchmarks de Suno en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa rigurosa con alternativas de generación musical (como MusicGen, Stable Audio o Udio). A continuación se resume únicamente lo que sí está documentado sobre el modo de acceso:

| Aspecto | SunoAPI (Ace Data Cloud) | Alternativas de generación musical |
|---|---|---|
| Tipo de acceso | API gestionada en la nube | Variable según proyecto (pesos abiertos o API) |
| Pesos distribuidos | No | No disponible en esta ficha |
| Licencia del código de integración | MIT | No disponible |
| Licencia de los pesos del modelo | No disponible | No disponible |
| Benchmarks publicados | No disponibles | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni detalles del modelo: no es posible ejecutar Suno en local ni auditar su funcionamiento interno.
- La licencia MIT cubre solo el código de ejemplo y la documentación del repositorio, no los pesos ni el uso del modelo Suno subyacente; las condiciones de uso comercial del modelo deben consultarse con Ace Data Cloud y con Suno.
- El acceso requiere una clave de API y consume créditos de Ace Data Cloud por cada generación; no es un servicio gratuito ni ilimitado.
- Cada ejecución con el mismo prompt produce pistas distintas (comportamiento no determinista documentado en la model card), lo que complica la reproducibilidad exacta.
- Riesgo de contenido no autorizado: la model card advierte de subir únicamente audio y letras sobre los que se tenga permiso.
- No hay información sobre sesgos, idiomas soportados, límites de longitud del prompt ni calidad de la voz en idiomas distintos del inglés.
- Manejo de errores documentado de forma parcial: HTTP 401 por clave incorrecta, HTTP 429 por límite de peticiones (esperar antes de reintentar) y campo `response.error` para generaciones fallidas.
- El flujo asíncrono exige persistir el `task_id` para reanudar sondeos; si el cliente no lo guarda, se pierde el seguimiento de la tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/SunoAPI
- Ejemplo de integración de audios (inglés): https://platform.acedata.cloud/documents/suno-audios-integration
- Ejemplo de integración de audios (chino): https://platform.acedata.cloud/documents/suno-audios-integration (sección en chino enlazada desde la model card)
- Referencia de tareas y errores: https://platform.acedata.cloud/documents/suno-tasks-integration
- Consola de aplicaciones y claves de API: https://platform.acedata.cloud/console/applications
- Tarifas de Suno: https://platform.acedata.cloud/services/f2b646d8-3cfd-46ef-969a-1ea9eebde329?tab=pricing
- Ejemplo de audio 1 (MP3, 3:52): https://cdn.acedata2.cloud/suno/15b56d7a-1ad1-4dc6-bc74-79b102caceeb.mp3
- Ejemplo de audio 2 (MP3, 3:51): https://cdn.acedata2.cloud/suno/555bf85a-907c-4573-b6f3-e816c04aabb9.mp3
