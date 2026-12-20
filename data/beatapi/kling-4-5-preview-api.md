# beatapi/Kling-4.5-Preview-API

## Resumen

Kling 4.5 Preview (`kling-v4.5-preview`) es un modelo comercial de generación de vídeo de pesos cerrados, accesible únicamente a través de API REST y servidores MCP gestionados. El repositorio de Hugging Face `beatapi/Kling-4.5-Preview-API` no contiene pesos del modelo: es un paquete de integración mantenido por BeatAPI que reúne guías de integración REST, un subconjunto de OpenAPI 3.1 y configuraciones de cliente MCP.

El modelo resuelve la generación de vídeo texto-a-vídeo e imagen-a-vídeo con audio nativo sincronizado, en tomas únicas de 4 a 45 segundos, seis relaciones de aspecto (`16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`) y resolución 1080p. Su rasgo diferencial es el flujo "draft-to-video": se itera a 480p con un coste reducido y se promociona la toma ganadora a 1080p en un plazo de 7 días mediante el identificador de tarea del borrador.

Es relevante ahora porque, según los datos de la model card, encabeza la categoría de animación en una arena ciega con 1174 Elo y un 72,7 % de tasa de victoria, y porque su precio de API en 1080p (0,1576 USD/s) se sitúa un 20 % por debajo de las promociones oficiales de Kling AI, fal.ai y Replicate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de pesos cerrados; no se publica arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (duración de vídeo: 4 a 45 s en toma única) |
| Tipos de cuantizacion | No disponible (inferencia solo vía API) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (licencia del repositorio de integración; el modelo es propietario y de pesos cerrados) |
| Formato de pesos | No disponible; no se distribuyen checkpoints `.safetensors` ni GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo: la model card indica explícitamente que Kling 4.5 Preview es un modelo comercial de pesos cerrados sin checkpoints públicos y que el repositorio contiene únicamente material de integración (guías REST, `openapi_kling_4_5.json` y `mcp_config.json`).

Tampoco hay datos sobre volumen de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones de inferencia. Lo único verificable en la documentación es la capacidad funcional declarada: generación texto-a-vídeo e imagen-a-vídeo con audio nativo sincronizado, control de primer y último fotograma, y promoción de borradores 480p a 1080p.

## Capacidades

- Generación texto-a-vídeo (T2V) en resolución 1080p.
- Generación imagen-a-vídeo (I2V) con control de primer fotograma y de primer y último fotograma.
- Audio nativo sincronizado incluido sin coste adicional, con soporte de diálogo con lip-sync.
- Tomas únicas de 4 a 45 segundos de duración.
- Seis relaciones de aspecto: `16:9`, `9:16`, `1:1`, `4:3`, `3:4` y `21:9`.
- Flujo draft-to-video: generación a 480p con `draft: true` y promoción posterior a 1080p mediante `draft_task_id` dentro de 7 días.
- Integración mediante API REST (`POST https://api.beatapi.io/v1/videos/tasks`) y servidor MCP remoto (`https://beatapi.io/mcp`), orientado a agentes y herramientas de agente.
- Validación previa a facturación con HTTP 400 (coste 0 USD) y reembolso automático del 100 % en tareas fallidas.
- Idiomas declarados: inglés, chino, japonés y coreano.

## Casos de uso

- Publicidad y contenido de marca en formato corto: generación de piezas de 4 a 45 s en 1080p con audio sincronizado incluido, útil para anuncios verticales (`9:16`) y horizontales (`16:9`) sin pipeline de audio separado.
- Iteración creativa de bajo coste: uso del modo borrador a 480p (0,049 USD/s) para probar movimientos de cámara, interpretación y lip-sync, y promoción a 1080p solo de la toma ganadora, con un ahorro declarado de entre el 18,9 % y el 43,9 % frente a 1080p directo.
- Vídeo con diálogo y lip-sync: control de primer y último fotograma para insertar una línea hablada entre dos imágenes de referencia, adecuado para doblaje, avatares y demostraciones de producto.
- Automatización mediante agentes: exposición del modelo como herramienta MCP permite que un agente orqueste generación, validación de payload y reintentos sin intervención humana.
- Localización multilingüe de vídeo: con soporte declarado de en, zh, ja y ko, generación de variantes de una misma pieza para mercados asiáticos y anglosajones.
- Prototipado en estudios de animación y VFX: con puntuaciones declaradas de 76 % en movimiento y 74 % en VFX, resulta adecuado para previsualización de secuencias antes de producción final.
- Contenido para redes sociales a escala: la API REST con validación previa a facturación y reembolso automático facilita pipelines de generación masiva con control de costes.

## Benchmarks y rendimiento

Datos declarados en la model card (instantánea de arena ciega del 15 de diciembre de 2026, 196.765 votos totales):

| Metrica | Valor |
|---|---|
| Categoría animación (ranking) | #1 |
| Elo (animación) | 1174 |
| Tasa de victoria | 72,7 % |
| Ventaja sobre HappyWan | +81 Elo |
| Motion | 76 % |
| VFX | 74 % |
| Acting | 69 % |
| Consistency | 67 % |
| Prompt Following | 67 % |
| Realism | 61 % |

Comparativas cara a cara declaradas:

| Rival | Tasa de victoria de Kling 4.5 Preview |
|---|---|
| HappyWan | 55 % |
| Seedance 2.5 | 65 % |
| MAGI-2 | 71 % |
| Kling 4.0 | 77 % |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- No aplica VRAM local: el modelo es de pesos cerrados y solo se ofrece mediante API REST y MCP remoto; no hay checkpoints descargables.
- No es posible ejecutar inferencia en GPU propia (A100, H100, RTX 4090 u otras); la model card indica `inference: false`.
- Opciones de despliegue: cliente HTTP contra `https://api.beatapi.io/v1/videos/tasks`, cliente MCP contra `https://beatapi.io/mcp`, o el Space de desarrollo `beatapi/Kling-4.5-Preview-API-Studio` para construir payloads y validar peticiones.
- Latencia y throughput: no disponibles en la información proporcionada.
- Coste de referencia declarado: 0,049 USD/s en borrador 480p y 0,1576 USD/s en 1080p final (1,2608 USD por 8 s, 4,73 USD por 30 s, 7,09 USD por 45 s).

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Duración | Resolución | Audio nativo | Precio 1080p | Licencia |
|---|---|---|---|---|---|---|
| Kling 4.5 Preview (BeatAPI) | API REST / MCP | 4-45 s | 480p draft / 1080p | Sí, incluido | 0,1576 USD/s | Propietaria (repo MIT) |
| Kling 4.5 Preview (oficial / fal.ai / Replicate) | API | No disponible | 1080p | Sí | 0,197 USD/s (promo) | Propietaria |
| HappyWan | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Seedance 2.5 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| MAGI-2 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Los tres competidores aparecen únicamente como rivales en la arena ciega declarada; no se dispone de sus especificaciones técnicas ni de sus precios en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos ni artefactos de entrenamiento: no es posible descargar ni autoalojar el modelo.
- La licencia MIT del repositorio cubre el material de integración, no el modelo subyacente, que es propietario y de pesos cerrados; el uso comercial está sujeto a los términos del proveedor de la API.
- Los benchmarks proceden de una arena ciega declarada por el propio proveedor (instantánea del 15 de diciembre de 2026); no son resultados reproducibles de forma independiente ni benchmarks académicos.
- La duración máxima de 45 s en toma única limita escenas largas, que requieren composición de múltiples generaciones.
- El flujo draft-to-video exige promocionar el borrador en un plazo de 7 días; pasado ese plazo, el identificador de tarea puede no ser válido.
- El soporte de idiomas se limita a en, zh, ja y ko; no se declara español.
- No hay información sobre sesgos, tasas de alucinación visual, ni comportamiento en dominios sensibles.
- Al depender de un único proveedor de API (BeatAPI), la disponibilidad y el precio están sujetos a cambios unilaterales.
- Los datos de la ficha corresponden a una versión "Preview", con posible inestabilidad de API y cambios de comportamiento entre actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/Kling-4.5-Preview-API
- Página del producto (inglés): https://beatapi.io/kling-4.5-api
- Página del producto (chino): https://beatapi.io/zh/kling-4.5-api
- Página del producto (japonés): https://beatapi.io/ja/kling-4.5-api
- Página del producto (coreano): https://beatapi.io/ko/kling-4.5-api
- Space interactivo (constructor de payloads y validador): https://huggingface.co/spaces/beatapi/Kling-4.5-Preview-API-Studio
- Dataset de benchmarks y contratos de validación: https://huggingface.co/datasets/beatapi/kling-4-5-api-benchmarks
- Dataset de 53 prompts con audio sincronizado: https://huggingface.co/datasets/karmen-beatapi/kling-4-5-prompts
- Servidor Gradio MCP: https://huggingface.co/spaces/karmen-beatapi/kling-4-5-mcp
- Documentación de la API REST: https://docs.beatapi.io/api-reference/video-api/kling-v4-5-preview
- Guía de integración MCP: https://docs.beatapi.io/integrations/mcp
- Agent Skill (SKILL.md): https://beatapi.io/SKILL.md
- Artículo técnico "What Is Kling 4.5 Preview?": https://beatapi.io/blog/what-is-kling-4-5-preview
- Artículo sobre precios y ROI del modo borrador: https://beatapi.io/blog/kling-4-5-api-pricing
- Comparativa con HappyWan: https://beatapi.io/blog/kling-4-5-preview-vs-happywan
- Comparativa con Seedance 2.5: https://beatapi.io/blog/kling-4-5-preview-vs-seedance-2-5
