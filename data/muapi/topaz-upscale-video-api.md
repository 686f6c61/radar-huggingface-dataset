# Muapi/Topaz-Upscale-Video-API

## Resumen

Muapi/Topaz-Upscale-Video-API no es un modelo de pesos abiertos, sino un repositorio de integración que documenta el acceso, a través de la API REST alojada de MuAPI, a los modelos de reescalado de vídeo de Topaz Labs. El repositorio no contiene pesos: incluye ejemplos de código, definiciones OpenAPI y configuración de MCP para invocar tres endpoints distintos (creative, precision y generative) mediante una única clave de API.

La propuesta resuelve el reescalado de vídeo hasta 4x y hasta 4K combinando tres familias de modelos de Topaz: Astra 2 (difusión creativa, que genera detalle plausible nuevo), la biblioteca de precisión (Proteus, Artemis, Iris, Dione, Gaia, Rhea y Theia, orientada a fuentes limpias de broadcast, CGI y animación) y los modelos generativos Starlight (reconstrucción de detalle temporalmente consistente en material muy degradado). El precio por petición va de 0,08 a 0,70 USD según el endpoint.

Es relevante ahora porque evita desplegar infraestructura GPU propia para tareas de restauración y ampliación de vídeo: basta una llamada HTTP, con soporte de MCP para integrarlo en agentes, y una tarifa por uso consultable en tiempo real mediante el endpoint `estimate-cost`. MuAPI es un servicio independiente y no la API oficial de Topaz Labs; la licencia MIT cubre únicamente el código de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. Servicio de API alojada sobre modelos de reescalado de vídeo de Topaz Labs (Astra 2, biblioteca de precisión y Starlight); no se publican detalles de arquitectura |
| Parametros totales | No disponible (no se distribuyen pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; no aplica) |
| Tipos de cuantizacion | No disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el código de ejemplo; no incluye pesos ni servicio) |
| Formato de pesos | No disponible: el repositorio no contiene pesos; la salida es vídeo (con opción `H264_output`, por defecto `false`) |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste de los modelos subyacentes. El repositorio actúa como capa de integración: expone tres rutas bajo la base `https://api.muapi.ai/api/v1` con autenticación mediante cabecera `x-api-key` y un patrón asíncrono de envío y consulta (`request_id` seguido de `GET /predictions/REQUEST_ID/result`).

Cada ruta encapsula una familia distinta de modelos de Topaz. `topaz-upscale-video-creative` usa Astra 2 con parámetros `creativity`, `realism` y `sharp` (0–1). `topaz-upscale-video-precision` permite elegir entre 21 variantes (Proteus, Proteus Natural, Iris, Dione en varias versiones, Artemis en varias versiones, Gaia HQ/CG/2, Rhea y Theia Fine Tune Detail/Fidelity) y ajustar `compression`, `noise`, `halo`, `grain` y `recover_detail`. `topaz-upscale-video-generative` expone cinco variantes de Starlight (Precise 2.6, HQ, Mini, Sharp y Fast 2) con un parámetro `softness` de 1 a 5. Todos los endpoints aceptan `video_url` obligatorio, `upscale_factor` de 1 a 4 (por defecto 2) y `target_fps` de 16 a 60.

## Capacidades

- Reescalado de vídeo hasta 4x y hasta 4K mediante tres modos: creativo (difusión con generación de detalle plausible), de precisión (restauración fiel para fuentes limpias) y generativo (reconstrucción temporalmente consistente en material muy degradado).
- Control de la ampliación con `upscale_factor` (1–4) y del framerate de salida con `target_fps` (16–60).
- Ajuste fino del resultado mediante parámetros específicos: `creativity`, `realism` y `sharp` en modo creativo; `compression`, `noise`, `halo`, `grain` y `recover_detail` en modo precisión; `softness` en modo generativo.
- Soporte de prompt textual opcional (hasta 1024 caracteres) en el endpoint creativo para guiar el detalle generado.
- Salida opcional en H.264 mediante el campo `H264_output` (por defecto `false`).
- Integración mediante REST API con patrón asíncrono de envío y sondeo de resultados.
- Soporte de MCP sobre HTTP con streaming y token bearer para su uso desde agentes y asistentes compatibles.
- Estimación de coste previa a la ejecución mediante el endpoint `estimate-cost`.
- No incluye tool calling propio de un LLM, generación de texto, visión por imagen ni capacidades de razonamiento: es un servicio de transformación de vídeo.

## Casos de uso

- Restauración de archivo audiovisual degradado: el endpoint generativo con Starlight Precise 2.6 reconstruye detalle limpio y temporalmente consistente en metraje de baja resolución o muy comprimido, un escenario en el que los métodos de interpolación clásicos producen artefactos entre fotogramas.
- Remasterización de contenido broadcast: la ruta de precisión con Proteus o Artemis permite ampliar hasta 4x material ya limpio, controlando halo y grano, sin la introducción de detalle inventado que caracteriza al modo creativo.
- Mejora de animación y CGI: las variantes Gaia CG, Gaia 2 y Artemis están orientadas específicamente a fuentes de animación e imágenes generadas por ordenador, lo que evita tratamientos pensados para vídeo de cámara.
- Preparación de material para distribución en 4K: el parámetro `upscale_factor` hasta 4 y `target_fps` hasta 60 permiten adaptar clips de menor resolución y framerate a los requisitos de una plataforma de publicación.
- Eliminación de artefactos de compresión y ruido: los controles `compression`, `noise`, `halo` y `grain` permiten atacar problemas concretos de fuentes de baja calidad (Dione Robust, Dione Dehalo) en lugar de aplicar un filtro genérico.
- Automatización de pipelines de postproducción vía MCP: el servidor MCP en `https://api.muapi.ai/mcp` permite que un agente con acceso a una herramienta de ampliación procese lotes de clips a partir de instrucciones en lenguaje natural y consulte el coste antes de lanzar la ejecución.
- Integración en aplicaciones sin GPU propia: al ser una API REST, un servicio web o una app móvil puede ofrecer ampliación de vídeo subiendo un `video_url` y sondeando el `request_id`, sin infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio únicamente documenta precios por petición consultados el 30 de diciembre de 2026:

| Endpoint | Precio por petición (opciones por defecto) |
|---|---|
| `topaz-upscale-video-creative` | 0,70 USD |
| `topaz-upscale-video-precision` | 0,08 USD |
| `topaz-upscale-video-generative` | 0,36 USD |

## Requisitos de hardware

- No se requiere GPU local: la inferencia se ejecuta en la infraestructura de MuAPI y se consume vía HTTPS.
- El cliente solo necesita capacidad de red y, para los ejemplos en Python, un entorno con el script `generate.py` del repositorio.
- No hay VRAM mínima, GPU recomendada ni opciones de cuantización aplicables, ya que no se descargan pesos.
- El despliegue no se realiza con vLLM, llama.cpp, Ollama ni TGI: las opciones de integración documentadas son REST (base `https://api.muapi.ai/api/v1`), MCP sobre HTTP con streaming y bearer token, y la definición OpenAPI del repositorio.
- No se publican datos de latencia ni throughput. El patrón es asíncrono (envío y sondeo del resultado), por lo que la duración depende del clip y del modelo elegido.
- El coste se puede estimar antes de ejecutar llamando a `POST /models/{endpoint}/estimate-cost`; los inputs adicionales como medios de referencia pueden incrementar el precio.

## Comparativa con modelos similares

| Modelo / servicio | Tipo | Rescalado máximo | Licencia / modelo comercial | Disponibilidad |
|---|---|---|---|---|
| Muapi/Topaz-Upscale-Video-API | API alojada sobre Topaz (Astra 2, precisión, Starlight) | Hasta 4x y hasta 4K | MIT en el código de ejemplo; API de pago desde 0,08 USD por petición | Repositorio en Hugging Face; servicio en muapi.ai |
| Alternativas de reescalado de vídeo | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto o rendimiento) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo. Cualquier uso depende de un servicio de terceros.
- MuAPI es un servicio independiente y no la API oficial de Topaz Labs; la disponibilidad y la calidad dependen del proveedor intermediario.
- La licencia MIT cubre únicamente el código de ejemplo del repositorio, no los modelos subyacentes ni las condiciones de uso del servicio de pago.
- Los precios indicados (0,08, 0,36 y 0,70 USD por petición) corresponden a la lectura del endpoint `estimate-cost` el 30 de diciembre de 2026 con las opciones por defecto; pueden cambiar y los inputs adicionales pueden encarecer la petición.
- El único idioma declarado es inglés (`en`), y el campo `prompt` del endpoint creativo está limitado a 1024 caracteres.
- El modo creativo (Astra 2) genera detalle plausible nuevo, por lo que puede alterar el contenido real del material: es inadecuado cuando se requiere fidelidad forense o documental.
- El repositorio declara `inference: false`: no se ofrece inferencia gratuita a través del Hub de Hugging Face.
- Con 0 descargas y 0 likes en el momento de la consulta, el repositorio no cuenta con validación comunitaria publicada.
- No se publican métricas objetivas de calidad (PSNR, SSIM, VMAF) ni evaluaciones de sesgo; no hay garantía documentada sobre el tratamiento de contenido sensible.
- Las salidas deben cumplir los términos de MuAPI y la legislación aplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Topaz-Upscale-Video-API
- Página del servicio en MuAPI: https://muapi.ai/topaz-upscale-video
- Playground: https://muapi.ai/playground/topaz-upscale-video-creative
- Obtención de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimación de coste (ejemplo): https://api.muapi.ai/api/v1/models/topaz-upscale-video-creative/estimate-cost
