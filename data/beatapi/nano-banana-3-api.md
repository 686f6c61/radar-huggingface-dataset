# beatapi/Nano-Banana-3-API

## Resumen

Nano Banana 3 API es un punto de integración gestionado, publicado en Hugging Face por BeatAPI, para el modelo comercial de generación y edición de imágenes Nano Banana 3 de Google DeepMind. No se distribuyen pesos: el repositorio contiene guías de integración REST, un subconjunto OpenAPI 3.1 (`openapi_nano_banana_3.json`) y configuraciones de cliente MCP (`mcp_config.json`), lo que lo convierte en documentación operativa más que en un artefacto de modelo descargable.

El modelo subyacente se orienta a gráficos comerciales no destructivos: genera y edita imágenes con transparencia RGBA nativa, descompone composiciones en 3 a 6 capas PNG alineadas (primer plano, sujeto, tipografía, fondo) y aplica reescalado hasta 8K preservando la composición. Admite entre 1 y 14 imágenes de referencia y 15 relaciones de aspecto, incluidas variantes ultraanchas de 4:1 y 8:1.

Su relevancia radica en el modelo de precios y de acceso: una tarifa plana por imagen en la variante `nano-banana-3-beta` (0,020 USD en 1K/2K, 0,028 USD en 4K y 0,036 USD en 8K, con hasta 14 referencias sin coste adicional) y una validación previa a la facturación que devuelve HTTP 400 sin cargo. El autor declara descuentos de hasta el 89,4 % frente a los precios oficiales de Google en el tramo de 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo cerrado de Google DeepMind; el repositorio no publica detalles arquitectónicos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica: no se distribuyen pesos; la inferencia se realiza en servidor vía API |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja), coreano (ko) |
| Licencia | MIT (para el repositorio de documentación e integración; el modelo subyacente es de pesos cerrados) |
| Formato de pesos | No disponible: no hay checkpoints `.safetensors` ni GGUF; se ofrecen OpenAPI 3.1 y configuración MCP |

## Arquitectura y entrenamiento

El repositorio no proporciona información sobre la arquitectura del modelo, el volumen o la composición de los datos de entrenamiento, ni sobre el uso de técnicas de alineación como RLHF o DPO. La model card describe únicamente capacidades funcionales: generación texto-imagen, imagen-imagen, edición, descomposición en capas, exportación con transparencia RGBA y reescalado a 8K.

La innovación destacable que sí documenta el autor es de tipo operativo, no arquitectónico: la API expone tareas asíncronas con `POST /v1/images/tasks` y clave de idempotencia, sondeo mediante `GET /v1/tasks/{task_id}` cada 5 segundos, validación previa a la facturación (HTTP 400 = 0 USD), reembolso automático de tareas fallidas en tarifa plana y conservación de las imágenes generadas durante al menos 72 horas. También se ofrece un MCP remoto alojado en `https://beatapi.io/mcp` para integración con agentes y herramientas.

## Capacidades

- Generación de imágenes a partir de texto en resoluciones de 1K, 2K, 4K y 8K.
- Edición de imagen a partir de hasta 14 imágenes de referencia sin coste adicional en la tarifa plana.
- Descomposición de composiciones en 3 a 6 capas PNG alineadas (primer plano, sujeto, tipografía y fondo).
- Exportación con transparencia RGBA nativa para recortes y activos de diseño.
- Reescalado hasta 8K preservando la composición original.
- 15 relaciones de aspecto, incluidas ultraanchas de 4:1 y 8:1 para banners.
- Tipografía densa en la imagen generada (según descripción del autor).
- Integración con agentes mediante MCP remoto y una configuración de cliente proporcionada en el repositorio.
- Soporte multilingüe de prompts en inglés, chino, japonés y coreano.
- No se documentan capacidades de visión por comprensión de imagen, audio, vídeo, código ni razonamiento de texto.

## Casos de uso

- Producción de banners de tienda en línea: con relaciones de aspecto 4:1 y 8:1 y salida hasta 8K, el modelo permite generar cabeceras de escaparate en formato ultraancho sin recortes manuales ni reescalado posterior.
- Gráficos no destructivos para diseño editorial: la descomposición en 3 a 6 capas PNG alineadas permite reutilizar sujeto, tipografía y fondo por separado en plantillas de póster y creatividades de campaña.
- Recortes con transparencia para catálogo: la transparencia RGBA nativa evita pasos de segmentación previa al componer fichas de producto sobre fondos variables.
- Reescritura de creatividades publicitarias: editar a partir de hasta 14 imágenes de referencia en una sola llamada con tarifa plana ayuda a mantener coherencia de estilo entre variantes sin coste adicional por referencia.
- Evaluación de prompts y control de costes en pipelines de agentes: la validación previa a facturación (HTTP 400 sin cargo) y la idempotencia permiten reintentar y depurar peticiones sin consumo.
- Escalado de maquetas a arte final: una imagen de baja resolución generada o aportada por el usuario puede reescalarse a 4K u 8K manteniendo la composición, reduciendo la necesidad de rehacer el diseño.
- Flujos multimodal con agentes: el MCP remoto facilita exponer la generación de imágenes como herramienta invocable desde un asistente, en combinación con la integración documentada en `SKILL.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor incluye una tabla de precios verificada (`checkedAt: 2026-12-23`) para la variante de tarifa plana `nano-banana-3-beta` frente a los precios oficiales de Google:

| Tramo de resolución | Precio BeatAPI (USD) | Precio oficial Google (USD) | Diferencia | Referencias incluidas |
|---|---:|---:|---:|---|
| 1K (1 imagen) | 0,020 | 0,0336 | -40,5 % | Hasta 14 (+0 USD) |
| 2K (1 imagen) | 0,020 | 0,0504 | -60,3 % | Hasta 14 (+0 USD) |
| 4K (1 imagen) | 0,028 | 0,1130 | -75,2 % | Hasta 14 (+0 USD) |
| 8K (1 imagen) | 0,036 | 0,3402 | -89,4 % | Hasta 14 (+0 USD) |

Estos datos son tarifas declaradas por el proveedor, no mediciones independientes de calidad.

## Requisitos de hardware

- VRAM para inferencia local: no aplica. El modelo es de pesos cerrados y se sirve exclusivamente a través de la API de BeatAPI, por lo que no hay requisitos de GPU en el cliente.
- GPU recomendadas: no disponibles. La inferencia queda del lado del proveedor; el consumidor solo necesita conectividad HTTPS.
- Ejecución en GPU de consumo: no es posible ejecutar el modelo en local, ya que el repositorio no incluye checkpoints.
- Opciones de despliegue: cliente HTTP contra `POST https://api.beatapi.io/v1/images/tasks`; MCP remoto en `https://beatapi.io/mcp`. No son aplicables vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las tareas son asíncronas y la guía recomienda sondear el estado cada 5 segundos; no se publican cifras de tiempo de generación ni de imágenes por minuto.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos en la informacion disponible; las alternativas listadas a continuación se basan en las recomendaciones del propio autor dentro de la misma plataforma, por lo que la comparación se limita a posicionamiento de coste y cometido.

| Modelo | Parametros | Contexto | Rendimiento | Licencia del repositorio | Disponibilidad |
|---|---|---|---|---|---|
| Nano Banana 3 (`nano-banana-3-beta`) | No disponible | No disponible | Sin benchmarks publicados; descomposición en capas y 8K | MIT (repositorio de integración) | API REST y MCP de BeatAPI |
| Muse Image 2 (`muse-image-2`) | No disponible | No disponible | Sin benchmarks publicados; orientado a coste unitario bajo | No disponible | API de BeatAPI; 0,008 USD/imagen en 1K-2K |
| Midjourney (`mj-v9` / `mj-v8.2`) | No disponible | No disponible | Sin benchmarks publicados; estética editorial y rejillas de 4 imágenes | No disponible | API de BeatAPI |
| GPT Image 2.6 | No disponible | No disponible | Sin datos numéricos en la información proporcionada | No disponible | Comparativa publicada en el blog del autor |

Según el autor, el cambio a Muse Image 2 se recomienda cuando no se necesita 8K ni separación en capas, y el cambio a Midjourney cuando el objetivo es dirección de arte estilizada.

## Limitaciones y advertencias

- No hay pesos descargables: cualquier uso requiere la API del proveedor, lo que impide ejecución local, ajuste fino y auditoría del modelo.
- La licencia MIT del repositorio cubre la documentación y los archivos de integración, no el modelo subyacente, que es de pesos cerrados y propiedad de Google DeepMind; las condiciones de uso comercial vienen determinadas por los términos del proveedor de la API.
- El autor advierte de que este repositorio no contiene pesos ni artefactos de entrenamiento, por lo que no puede verificarse la calidad ni la fidelidad del modelo subyacente.
- No se publican benchmarks de calidad de imagen, fidelidad de texto renderizado ni precisión de la descomposición en capas, de modo que las afirmaciones sobre tipografía densa y capas alineadas proceden únicamente de la descripción del proveedor.
- Las imágenes generadas se conservan al menos 72 horas; conviene archivarlas localmente para evitar pérdidas en pipelines de producción.
- Los precios y comparativas de ahorro son datos del proveedor con fecha declarada del 23 de diciembre de 2026 y pueden cambiar.
- Los descuentos indicados en la model card se contradicen entre sí: el titular afirma hasta un 89 % frente a precios oficiales, mientras que la sección de comparativas menciona un 75 % en 4K y un 89 % en 8K; conviene verificar la tabla de precios vigente.
- Solo se documentan cuatro idiomas (inglés, chino, japonés y coreano); el comportamiento con prompts en castellano no está verificado.
- El texto de la model card está truncado en el ejemplo de cURL, por lo que los parámetros completos de la petición deben consultarse en `openapi_nano_banana_3.json` o en la documentación oficial.
- No se documentan sesgos conocidos ni riesgos de alucinación visual por parte del autor; al tratarse de un modelo cerrado, no existe información pública de evaluación al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/Nano-Banana-3-API
- Página principal de la API: https://beatapi.io/nano-banana-3-api (también en https://beatapi.io/zh/nano-banana-3-api, https://beatapi.io/ja/nano-banana-3-api y https://beatapi.io/ko/nano-banana-3-api)
- Documentación de la tarifa plana `nano-banana-3-beta`: https://beatapi.io/docs/api-reference/image-api/nano-banana-3-beta
- Documentación del modelo facturado por tokens `nano-banana-3`: https://beatapi.io/docs/api-reference/image-api/nano-banana-3
- Guía de integración MCP: https://beatapi.io/docs/integrations/mcp
- Skill para agentes (`SKILL.md`): https://beatapi.io/SKILL.md
- Space interactivo de capas, 8K y costes: https://huggingface.co/spaces/beatapi/Nano-Banana-3-Layer-Cost-Workbench
- Space del kit MCP: https://huggingface.co/spaces/beatapi/Nano-Banana-3-MCP-Kit
- Dataset de 157 prompts de producción: https://huggingface.co/datasets/beatapi/nano-banana-3-production-prompts
- Galería visual de 157 casos: https://beatapi.io/nano-banana-3-prompts
- Artículo técnico de introducción: https://beatapi.io/blog/what-is-nano-banana-3
- Artículo de precios: https://beatapi.io/blog/nano-banana-3-api-pricing
- Comparativa con GPT Image 2.6: https://beatapi.io/blog/nano-banana-3-vs-gpt-image-2-6
- Alternativa econímica Muse Image 2: https://beatapi.io/muse-image-2-api
- Alternativa de vídeo Muse Video 2: https://beatapi.io/muse-video-2-api
- Endpoint REST de tareas de imagen: `POST https://api.beatapi.io/v1/images/tasks` y `GET /v1/tasks/{task_id}`
- Endpoint MCP remoto: https://beatapi.io/mcp
