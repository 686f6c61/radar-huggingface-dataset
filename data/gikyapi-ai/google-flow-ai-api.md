# gikyapi-ai/google-flow-ai-api

## Resumen

`gikyapi-ai/google-flow-ai-api` no es un modelo de pesos abiertos: es una integración de API y servidor MCP publicada por GikyAPI que expone la generación de vídeo de Google Flow (texto a vídeo e imagen a vídeo) mediante un endpoint REST de pago por uso. El repositorio de Hugging Face actúa como punto de entrada y documentación, no como contenedor de pesos descargables.

La propuesta de valor es el acceso sin suscripción mensual a un servicio de vídeo generativo, con una única clave que cubre más de 54 modelos del catálogo del proveedor (vídeo, imagen, audio y 3D). El pipeline declarado en la ficha es `image-to-video` y la licencia indicada es MIT, aunque el servicio subyacente depende de la infraestructura de terceros.

Es relevante ahora porque documenta un patrón creciente de distribución de modelos cerrados vía intermediarios con API compatible con MCP, pero no aporta información sobre arquitectura interna, parámetros ni datos de entrenamiento del modelo de vídeo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (servicio de API sobre Google Flow; no se publican detalles de la arquitectura del modelo subyacente) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (la ficha no declara idiomas) |
| Licencia | MIT (según etiqueta del repositorio; aplica al envoltorio/SDK, no al modelo subyacente) |
| Formato de pesos | No disponible (no distribuye pesos; se consume vía API REST, SDK y servidor MCP) |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura del modelo generativo subyacente a Google Flow: ni tipo de backbone, ni número de parámetros, ni esquema de difusión o transformer, ni estrategia de acondicionamiento para texto e imagen. Tampoco se detallan datos de entrenamiento, volumen de tokens, composición del dataset ni fases de ajuste (RLHF, DPO u otras).

Lo que sí documenta el repositorio es la capa de acceso: un endpoint `POST https://gikyapi.com/v1/tasks` con autenticación por Bearer token, un parámetro `model: "google-flow"` y un objeto `input` con `prompt` y `aspect_ratio`. Se mencionan SDKs propios, un actor en Apify y un servidor MCP, lo que indica una orientación a integración programática y a orquestación por agentes, no a inferencia local.

## Capacidades

- Generación de vídeo a partir de texto (`text-to-video`) con control de relación de aspecto (por ejemplo, 16:9).
- Generación de vídeo a partir de imagen (`image-to-video`), según el pipeline declarado.
- Acceso mediante API REST con modelo de facturación de pago por uso, sin suscripción mensual.
- Integración con SDKs del proveedor (repositorio GitHub de GikyAPI).
- Soporte de servidor MCP, lo que permite invocación desde clientes compatibles con agentes.
- Consumo a través de un actor de Apify Store.
- Una única clave de API da acceso a 54+ modelos del catálogo: vídeo (`google-flow`, `seedance-2-5`, `wan-3-0`, `happy-wan`, `kling-4-0`, `veo-3-1-standard`, `sora-2`, `minimax-h3`), imagen (`nano-banana`, `nano-banana-3`, `nano-banana-pro`, `seedream-5-pro`, `gpt-image-2-5-flare`, `midjourney`) y audio/3D (`suno`, `udio`, `ai-lip-sync`, `ai-text-to-3d`).
- No se declaran capacidades de razonamiento, código, matemáticas, visión general ni tool calling más allá del propio acceso a la API.

## Casos de uso

- Prototipado rápido de clips de vídeo: para validar una idea de escena basta una petición REST con un `prompt` y `aspect_ratio`, sin gestionar credenciales de Google ni cuotas de suscripción.
- Generación de variantes de plano desde material rodado: usando `image-to-video` sobre fotogramas clave para producir animaciones cortas de storyboard o previsualizaciones de planos.
- Automatización de contenido para marketing: un pipeline que combine prompts predefinidos con la API puede generar clips de apertura o transiciones para redes sin intervención manual, pagando solo por petición.
- Integración en agentes y flujos MCP: al exponerse como servidor MCP, un agente puede decidir invocar la generación de vídeo como una herramienta más dentro de una cadena de tareas.
- Aplicaciones de vídeo generativo en plataformas de terceros: el actor de Apify permite conectar la generación a flujos de automatización sin servidor propio.
- Comparación interna de modelos: al compartir una misma clave y formato de petición con más de 54 modelos, se puede cambiar el campo `model` para contrastar resultados entre `google-flow`, `veo-3-1-standard` o `sora-2` en el mismo pipeline.
- Generación bajo demanda en aplicaciones low-code: usando el endpoint REST con un Bearer token sencillo en integraciones tipo Make, Zapier o n8n.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha no incluye métricas de calidad de vídeo (FVD, CLIP score, evaluación humana), ni latencias, throughput o tasas de error del endpoint.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el modelo no se ejecuta localmente, la generación curva en servidores del proveedor.
- GPU recomendadas: no aplica (no hay pesos descargables).
- Ejecución en GPU de consumo: no es posible en local; el único requisito es conectividad de red y una clave de API.
- Opciones de despliegue: cliente HTTP/REST, SDKs de GikyAPI, servidor MCP, actor de Apify. No se publican artefactos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se indican tiempos de generación ni límites de concurrencia en la documentación disponible.
- Requisitos de red: acceso HTTPS al dominio `gikyapi.com` y gestión de la clave con el encabezado `Authorization: Bearer`.

## Comparativa con modelos similares

| Modelo / vía de acceso | Tipo | Parámetros | Contexto | Licencia | Disponibilidad / forma de uso |
|---|---|---|---|---|---|
| `gikyapi-ai/google-flow-ai-api` (Google Flow vía GikyAPI) | API gestionada (texto/imagen a vídeo) | No disponible | No disponible | MIT en el envoltorio | Endpoint REST, SDK, MCP y Apify; pago por uso |
| `veo-3-1-standard` (mismo catálogo GikyAPI) | API gestionada | No disponible | No disponible | No disponible | Misma clave y endpoint, cambiar `model` |
| `sora-2` (mismo catálogo GikyAPI) | API gestionada | No disponible | No disponible | No disponible | Misma clave y endpoint, cambiar `model` |
| `kling-4-0` (mismo catálogo GikyAPI) | API gestionada | No disponible | No disponible | No disponible | Misma clave y endpoint, cambiar `model` |
| Modelos de vídeo de pesos abiertos (por ejemplo, familias open source de vídeo) | Pesos descargables | No disponible en esta ficha | No disponible | Variable | Requieren GPU propia; no comparables en condiciones de igualdad |

No se dispone de datos cuantitativos comparativos (calidad perceptiva, tiempo de generación, coste por clip) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo descargable: la licencia MIT del repositorio no describe los términos de uso del modelo subyacente de Google Flow, que se rige por las condiciones del proveedor de la API.
- Dependencia total de un intermediario: cualquier cambio de política, precio, nombre de modelo o cierre del servicio afecta a las integraciones.
- No hay información pública sobre arquitectura, parámetros, contexto, cuantización ni datos de entrenamiento, por lo que no se puede evaluar el comportamiento técnico más allá de las pruebas empíricas.
- Sin datos de benchmarks ni de calidad de vídeo: la elección frente a `veo-3-1-standard`, `sora-2` o `kling-4-0` deberá hacerse con evaluación propia.
- Riesgo de sesgos, alucinación visual y contenido inapropiado: no se documentan filtros, sistemas de moderación ni garantías de derechos de imagen sobre los resultados.
- Aspectos legales del vídeo generado: no se aclaran titularidad del resultado, derechos comerciales ni uso en piezas publicitarias; conviene revisar los términos del proveedor antes de producción.
- Seguridad operativa: la clave de API se envía en cada petición; su filtración compromete el saldo y el acceso a los 54+ modelos del catálogo.
- La ficha tiene 0 descargas y 0 likes y fue creada el 30 de diciembre de 2026: es un repositorio recién publicado, sin evidencia comunitaria de uso ni mantenimiento verificado.
- No se declaran idiomas soportados, lo que impide asegurar el rendimiento de los prompts en castellano.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/gikyapi-ai/google-flow-ai-api
- Página del modelo y precios: https://gikyapi.com/models/google-flow/
- Claves de API de pago por uso: https://gikyapi.com/api-keys/
- Actor en Apify Store: https://apify.com/gikyapi/google-flow-generator
- GitHub y SDKs: https://github.com/GikyAPI
- Endpoint REST documentado: https://gikyapi.com/v1/tasks
