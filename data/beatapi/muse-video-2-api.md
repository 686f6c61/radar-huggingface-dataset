# beatapi/Muse-Video-2-API

## Resumen

Muse Video 2 es un modelo de generación de vídeo de pesos cerrados desarrollado por Meta, accesible a través de la API REST de BeatAPI y de un servidor MCP remoto alojado. El repositorio de Hugging Face `beatapi/Muse-Video-2-API` no contiene pesos ni artefactos de entrenamiento: es un paquete de integración con guías de REST, un subconjunto OpenAPI 3.1 y configuraciones de cliente MCP. El modelo cubre las modalidades text-to-video, image-to-video y video-to-video, con soporte de narración multi-escena de hasta 300 segundos y hasta 20 referencias multimodales combinadas.

La propuesta de valor del servicio es económica y operativa: 0,01 USD por segundo de vídeo generado y 0,00 USD por segundo de vídeo de referencia en tareas de edición y extensión, sin mínimo mensual y con validación previa a la facturación mediante HTTP 400. El modelo se posiciona en los primeros puestos de leaderboards independientes de vídeo generativo (Artificial Analysis y Arena.ai) en diciembre de 2026, lo que lo convierte en una opción relevante para pipelines de producción que necesitan generar vídeo de forma programática sin desplegar infraestructura propia de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de pesos cerrados; no se publica la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (duración máxima de vídeo por escena: 4-30 s; hasta 10 escenas encadenadas, 300 s totales) |
| Tipos de cuantizacion | no disponible (servicio gestionado por API; no hay pesos descargables) |
| Idiomas soportados | en, zh, ja, ko (aplicable a prompts y audio) |
| Licencia | MIT (repositorio de integración; el modelo subyacente es comercial de pesos cerrados) |
| Formato de pesos | no disponible (no se distribuyen pesos; el repositorio contiene OpenAPI 3.1 y configuración MCP) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni las técnicas de alineación (RLHF, DPO u otras) de Muse Video 2. Meta lo distribuye como modelo comercial de pesos cerrados y no existen checkpoints públicos en formato `.safetensors` ni de otro tipo. El repositorio de Hugging Face actúa exclusivamente como capa de documentación e integración: incluye `openapi_muse_video_2.json`, `mcp_config.json` y guías de consumo del endpoint `POST https://api.beatapi.io/v1/videos/tasks`.

Las capacidades técnicas documentadas a nivel de servicio incluyen: generación multi-escena con encadenado automático de 1 a 10 escenas de 4 a 30 segundos cada una, renderizado y montaje en un único MP4 a 720p sin coste de montaje; hasta 20 referencias multimodales combinadas (imágenes, vídeos y audios, con límite de 50 MB por archivo); keyframes de línea temporal; `audio_prompt`; conmutador `generate_audio`; y un parámetro `task_type` con valores `edit` y `extend` para edición y extensión de vídeo existente.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con prompts en inglés, chino, japonés y coreano.
- Generación de vídeo a partir de imagen (image-to-video) con hasta 20 referencias multimodales combinadas.
- Edición y extensión de vídeo existente (video-to-video) mediante `task_type=edit` y `task_type=extend`, con facturación de vídeo de referencia a 0,00 USD/s.
- Narración multi-escena: encadenado automático de 1 a 10 escenas de 4-30 s hasta un total de 300 s en un único MP4 a 720p.
- Control de línea temporal mediante keyframes (`@Image1`, `@Video1`, `@Audio1`) para mantener coherencia de personajes, tipografía y composición entre planos.
- Generación de audio asociada al vídeo, con `audio_prompt` y conmutador `generate_audio`.
- Integración con agentes mediante servidor MCP remoto (`https://beatapi.io/mcp`) y skill de agente (`SKILL.md`).
- Validación previa a la facturación: los payloads inválidos devuelven HTTP 400 sin coste, con reembolso automático del 100 % en tareas fallidas.
- No disponible: tool calling genérico, razonamiento multi-paso fuera del flujo de generación de vídeo, visión de entrada más allá de las referencias de imagen admitidas.

## Casos de uso

- Publicidad de producto a partir de una sola imagen: usando image-to-video con `@Image1` como referencia de producto y keyframes de línea temporal, el modelo mantiene la tipografía y el logotipo desde el plano inicial hasta la tarjeta de cierre, como se muestra en el ejemplo BRIGHTWATER del repositorio.
- Vídeo explicativo multi-escena para formación o marketing: dividir el guion en 4-10 escenas de 4-30 s y dejar que el encadenado automático produzca un único MP4 de hasta 300 s evita tener que montar manualmente los cortes y mantiene la coherencia visual entre planos.
- Locución y vídeo con audio sincronizado: el parámetro `audio_prompt` y `generate_audio` permiten generar piezas con narración o ambiente sin un pipeline de TTS separado, útil para vídeos cortos de redes sociales en inglés, chino, japonés o coreano.
- Edición y extensión de material ya rodado: con `task_type=edit` o `extend` y vídeo de referencia facturado a 0,00 USD/s, se pueden alargar planos existentes o corregir contenido sin coste adicional por el material de entrada, lo que abarata iteraciones sobre piezas ya producidas.
- Agentes autónomos de generación de vídeo: el servidor MCP remoto y el `SKILL.md` permiten que un agente LLM construya el payload, lance la tarea y recupere el MP4 sin intervención humana, con validación HTTP 400 previa que evita gasto en peticiones mal formadas.
- Prototipado rápido de anuncios y loops ambientales: con coste de 0,01 USD/s y sin mínimo mensual, equipos pequeños pueden generar variantes de un mismo concepto (por ejemplo, loops de tienda o fondos animados) y comparar resultados antes de comprometerse con una producción mayor.
- Generación de diagramas animados y explicadores técnicos: el ejemplo Moka vs Siphon del repositorio muestra animaciones de diagramas de 20 s en cuatro etapas con etiquetas bloqueadas, un caso habitual en documentación técnica y vídeos de producto.

## Benchmarks y rendimiento

| Leaderboard (instantánea) | Posición y puntuación de Muse Video 2 | Modelos cercanos |
|---|---|---|
| Artificial Analysis Video Arena — Text-to-Video (2026-12-17) | #1 · 1260±13 (6.090 votos) | #2 PixVerse V7 (1209±13) · #3 HappyWan (1197±14) · #9 Seedance 2.5 (1151±11) |
| Artificial Analysis Video Arena — Image-to-Video (2026-12-17) | #3 · 1185±13 (6.324 votos) | #1 HappyWan (1186±16) · #2 PixVerse V7 (1186±13) · #4 Seedance 2.5 (1158±12) |
| Arena.ai Video Leaderboards (2026-12-16) | #1 / 52 · 1595 Elo | no disponible en la información proporcionada |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que Muse Video 2 es un modelo de generación de vídeo y no de texto.

## Requisitos de hardware

- No aplica despliegue local: Muse Video 2 es un modelo de pesos cerrados sin checkpoints públicos, por lo que no es posible ejecutarlo en GPU propia.
- El consumo se realiza exclusivamente a través de la API REST de BeatAPI (`POST https://api.beatapi.io/v1/videos/tasks`) o del servidor MCP remoto (`https://beatapi.io/mcp`).
- No se requiere VRAM, GPU ni infraestructura de inferencia en el lado del cliente; basta con conectividad HTTP y credenciales de la API.
- Opciones de despliegue: cliente REST propio, cliente MCP compatible con agentes, o el espacio de Hugging Face `beatapi/Muse-Video-2-API-Studio` como constructor de payloads y validador HTTP 400.
- Latencia y throughput: no disponibles en la información proporcionada. La facturación se expresa por segundo de vídeo generado (0,01 USD/s de salida, 0,00 USD/s de vídeo de referencia).
- Límites operativos relevantes: 1-10 escenas de 4-30 s cada una, hasta 300 s totales, 20 referencias multimodales combinadas y 50 MB máximo por archivo de referencia.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Posición en Artificial Analysis T2V (2026-12-17) | Posición en I2V (2026-12-17) | Licencia / disponibilidad |
|---|---|---|---|---|
| Muse Video 2 (Meta, vía BeatAPI) | API REST y MCP remoto; pesos cerrados | #1 · 1260±13 | #3 · 1185±13 | Servicio comercial; repositorio de integración MIT |
| PixVerse V7 | no disponible | #2 · 1209±13 | #2 · 1186±13 | no disponible |
| HappyWan | no disponible | #3 · 1197±14 | #1 · 1186±16 | no disponible |
| Seedance 2.5 | no disponible | #9 · 1151±11 | #4 · 1158±12 | no disponible |

La información disponible solo permite comparar posiciones y puntuaciones en los leaderboards de Artificial Analysis; no se detallan parámetros, contexto, licencia ni condiciones de acceso de los modelos competidores. El repositorio incluye comparativas propias con Seedance 2.6 y HappyWan en el blog de BeatAPI.

## Limitaciones y advertencias

- Modelo de pesos cerrados: no se pueden inspeccionar pesos, reproducir el entrenamiento ni auditar sesgos a nivel de modelo; cualquier evaluación de sesgo depende de pruebas de caja negra sobre la API.
- Riesgo de alucinación visual y de incoherencia entre escenas en generaciones largas (hasta 300 s), especialmente en coherencia de personajes y tipografía cuando se encadenan muchas escenas.
- Cobertura de idiomas limitada a inglés, chino, japonés y coreano; no se documenta soporte para castellano en prompts ni en audio.
- Dependencia total de un proveedor externo (BeatAPI): cambios de precio, cuotas o disponibilidad del endpoint afectan directamente a los pipelines de producción.
- La licencia MIT del repositorio cubre únicamente los artefactos de integración (OpenAPI, configuración MCP, guías); no otorga derechos sobre el modelo subyacente de Meta, que es comercial y de pesos cerrados.
- Los datos de benchmarks proceden de leaderboards de diciembre de 2026 con intervalos de confianza de ±11 a ±16 puntos; las diferencias entre los primeros puestos (por ejemplo, 1185 frente a 1186 en image-to-video) no son estadísticamente significativas.
- No se documentan límites de tasa, SLA ni latencias de la API en la información disponible, lo que dificulta dimensionar cargas de producción.
- Los ejemplos de showcase del repositorio son demos de Meta con licencia MIT; no constituyen una evaluación independiente del rendimiento en dominios concretos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/beatapi/Muse-Video-2-API
- Página de producto (inglés): https://beatapi.io/muse-video-2-api
- Página de producto (chino): https://beatapi.io/zh/muse-video-2-api
- Página de producto (japonés): https://beatapi.io/ja/muse-video-2-api
- Página de producto (coreano): https://beatapi.io/ko/muse-video-2-api
- Espacio interactivo de desarrollo: https://huggingface.co/spaces/beatapi/Muse-Video-2-API-Studio
- Dataset de contratos y benchmarks: https://huggingface.co/datasets/beatapi/muse-video-2-api-benchmarks
- Dataset de prompts y recetas: https://huggingface.co/datasets/karmen-beatapi/muse-video-2-prompts
- Servidor Gradio MCP: https://huggingface.co/spaces/karmen-beatapi/muse-video-2-mcp
- Documentación de la API REST: https://docs.beatapi.io/api-reference/video-api/muse-video-2
- Guía de integración MCP: https://docs.beatapi.io/integrations/mcp
- Skill de agente: https://beatapi.io/SKILL.md
- Artículo "What Is Muse Video 2?": https://beatapi.io/blog/what-is-muse-video-2
- Artículo sobre precios: https://beatapi.io/blog/muse-video-2-api-pricing
- Comparativa con Seedance 2.6: https://beatapi.io/blog/muse-video-2-vs-seedance-2-6
- Comparativa con HappyWan: https://beatapi.io/blog/muse-video-2-vs-happywan
