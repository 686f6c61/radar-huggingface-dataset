# Muapi/Video-Upscaler-API

## Resumen

Muapi/Video-Upscaler-API es un repositorio de Hugging Face que actúa como guía de integración para una API REST alojada de reescalado de vídeo (video upscaling), comercializada a través del servicio independiente MuAPI. El repositorio no contiene pesos de modelo: no se distribuye un modelo entrenado, sino documentación, ejemplos de código y ficheros de configuración (OpenAPI y configuración de MCP) para invocar los endpoints `ai-video-upscaler`, `topaz-video-upscale` y `ai-video-upscaler-pro`.

El problema que resuelve es el acceso programático a la mejora de resolución y calidad de vídeo sin gestionar infraestructura de inferencia: el desarrollador envía una URL de vídeo a la API REST, que devuelve un `request_id` para consultar el resultado de forma asíncrona (patrón submit-and-poll). Es relevante por la integración con el protocolo MCP, que permite exponer la capacidad de reescalado a agentes y asistentes que soporten dicho protocolo.

La ficha es atípica: no hay arquitectura, número de parámetros ni contexto declarados, porque el modelo subyacente pertenece a un tercero y no se documenta en el repositorio. Todos los datos de especificaciones se marcan como "no disponible" cuando la información no los proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo subyacente propietario, inferencia remota) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un MoE declarado) |
| Longitud de contexto | No aplica (tarea de vídeo a vídeo, no de generación de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | MIT (cubre únicamente el código de ejemplo; no hay pesos) |
| Formato de pesos | No disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se documenta ninguna arquitectura. El repositorio declara `inference: false` y no distribuye pesos; la inferencia se ejecuta en servidores de MuAPI, un servicio independiente que no es la API oficial del fabricante del modelo. El endpoint `topaz-video-upscale` sugiere que al menos una de las rutas se apoya en un modelo de otro proveedor, pero el repositorio no especifica de dónde proviene ninguno de los modelos subyacentes.

Tampoco se publican detalles de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo ajuste por preferencias (RLHF/DPO). La única información técnica operativa del repositorio son los campos de entrada y los parámetros de salida de los tres endpoints:

| Endpoint | Campos | Valores aceptados |
|---|---|---|
| `POST /ai-video-upscaler` | `video_url` (obligatorio), `resolution`, `copy_audio` | `720p`, `1080p`, `2k`, `4k` (por defecto `720p`); `copy_audio` por defecto `true` |
| `POST /topaz-video-upscale` | `video_url` (obligatorio), `upscale_factor` | `1`, `2`, `4` (por defecto `2`) |
| `POST /ai-video-upscaler-pro` | `video_url` (obligatorio), `resolution` | `720p`, `1080p`, `2k`, `4k` (por defecto `720p`) |

La URL base es `https://api.muapi.ai/api/v1`, con autenticación mediante cabecera `x-api-key`. Los resultados se recuperan consultando `GET /predictions/REQUEST_ID/result`.

## Capacidades

- Reescalado de vídeo hasta 4K (`720p`, `1080p`, `2k`, `4k`) mediante el endpoint `ai-video-upscaler` y su variante `ai-video-upscaler-pro`.
- Factor de reescalado multiplicativo por 1, 2 o 4 veces mediante la ruta `topaz-video-upscale`.
- Conservación del audio en el vídeo de salida mediante el campo `copy_audio` (activado por defecto en `ai-video-upscaler`).
- Procesamiento asíncrono: el envío devuelve un `request_id` que se consulta posteriormente hasta obtener el resultado.
- Integración mediante API REST documentada con un fichero `openapi.json`.
- Integración con agentes mediante un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token), configurable en clientes como Claude o Cursor.
- Idiomas: la etiqueta de idioma del repositorio es `en`, aunque la tarea es audiovisual y no de generación textual.

## Casos de uso

- Restauración de archivo audiovisual: digitalizar grabaciones antiguas en 480p o 720p y reescalarlas a 1080p o 4K llamando a `/ai-video-upscaler-pro` con `resolution` fijado a `4k`. Es adecuado porque el modelo de reescalado se ocupa de la mejora de detalle sin que el equipo mantenga infraestructura de GPU.
- Publicación de contenido en plataformas de vídeo: normalizar material enviado por usuarios con `/topaz-video-upscale` y un `upscale_factor` de 2, conservando el audio con `copy_audio`, en un pipeline automatizado que consulte `GET /predictions/REQUEST_ID/result` hasta completar.
- Enriquecimiento de monetización publicitaria: reconstruir piezas creativas de baja resolución antes de su difusión, dado que el campo `resolution` permite fijar el objetivo (720p a 4K) por petición.
- Integración en flujos de agentes: registrar el servidor MCP `https://api.muapi.ai/mcp` en un asistente (Claude o Cursor) para que el agente pueda invocar el reescalado como una herramienta más dentro de una conversación, sin escribir código de cliente HTTP.
- Procesamiento por lotes de catálogos: el patrón submit-and-poll permite encolar cientos de vídeos y recuperar los resultados por `request_id`, lo que encaja en trabajos nocturnos o colas de procesos.
- Evaluación y prototipado rápido: usar el playground de MuAPI o el script `generate.py`, que acepta el nombre del endpoint y el cuerpo JSON de cualquier ruta, para comparar el resultado de `ai-video-upscaler` frente a `topaz-video-upscale` antes de comprometerse con una integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no proporciona métricas objetivas (PSNR, SSIM, LPIPS ni mediciones perceptuales) sobre la calidad del reescalado.

## Requisitos de hardware

- VRAM estimada: no aplica en el cliente; la inferencia se ejecuta en la infraestructura de MuAPI y el repositorio no contiene pesos que puedan ejecutarse localmente.
- GPU recomendadas: no disponible; el usuario no ejecuta el modelo.
- Cabe en consumer GPU: no relevante, al tratarse de un servicio remoto. Cualquier máquina con conexión HTTPS puede consumir la API.
- Opciones de despliegue: llamada directa mediante `curl` o Python (script `generate.py`), integración por cliente HTTP a partir de `openapi.json`, y servidor MCP remoto para clientes compatibles con el protocolo (`claude mcp add --transport http muapi https://api.muapi.ai/mcp --header "Authorization: Bearer $MUAPI_API_KEY"`).
- Latencia y throughput: no disponibles en el repositorio; el procesamiento es asíncrono y depende del vídeo y de la resolución solicitada.

## Comparativa con modelos similares

| Aspecto | Muapi/Video-Upscaler-API | Topaz Video AI (producto de escritorio) | Herramientas de reescalado locales de código abierto |
|---|---|---|---|
| Parámetros | No disponible | No disponible | Variable según modelo |
| Contexto | No aplica | No aplica | No aplica |
| Rendimiento | No publicado | No publicado en el repositorio | No publicado en el repositorio |
| Licencia | MIT (solo código de ejemplo) | Propietaria | MIT/GPL según proyecto |
| Disponibilidad | API REST alojada y MCP | Aplicación local | Pesos descargables |
| Ejecución local | No | Sí | Sí |

La información disponible no permite una comparación empírica de calidad: el repositorio no publica métricas. Solo consta que una de las rutas de la API lleva el nombre de Topaz, lo que sugiere uso de un modelo de ese proveedor sin confirmación técnica en la documentación.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la licencia MIT se aplica exclusivamente al código de ejemplo, no al modelo subyacente ni a los resultados.
- Es un servicio de pago por petición en USD; los precios pueden cambiar y cambiar los campos de entrada (por ejemplo, medios de referencia) puede incrementar el coste. Se recomienda consultar `POST /models/ai-video-upscaler/estimate-cost` antes de un proceso masivo.
- MuAPI es un servicio independiente y no la API oficial del fabricante del modelo; no hay compromiso de disponibilidad ni de paridad de versiones documentado en el repositorio.
- Requiere clave de API y conectividad con `api.muapi.ai`; no hay modo offline.
- Idiomas declarados: solo `en`. El repositorio no documenta el comportamiento con contenido en otros idiomas.
- Sesgos y riesgo de alucinación no aplicables en el mismo sentido que en un modelo de lenguaje: el riesgo relevante es la generación de artefactos visuales falsos o inexistentes en el reescalado, que el repositorio no evalúa.
- Riesgo legal: los resultados deben cumplir los términos de MuAPI y la legislación aplicable; el proceso de subida de vídeo a un tercero implica consideraciones de privacidad y derechos de autor que no se detallan.
- No se documenta la duración máxima de vídeo, el tamaño máximo de fichero ni los formatos de vídeo aceptados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Video-Upscaler-API
- Producto en MuAPI: https://muapi.ai/video-upscaler
- Playground: https://muapi.ai/playground/ai-video-upscaler
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Video-Upscaler-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/ai-video-upscaler/estimate-cost
