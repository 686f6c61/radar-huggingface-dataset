# beatapi/Seedance-3.0-API

## Resumen

Seedance 3.0 API es un repositorio de Hugging Face publicado por el proveedor tercero BeatAPI que documenta el estado de lanzamiento de Seedance 3.0, el próximo modelo de generación de vídeo de ByteDance Seed (Volcano Engine), sucesor de Seedance 2.5 y Seedance 2.6. A fecha de diciembre de 2026 el modelo no está disponible públicamente: el repositorio recoge notas de estado, un subconjunto de OpenAPI 3.1 y configuraciones MCP para preparar integraciones contra el contrato compartido `POST /v1/videos/tasks` de BeatAPI.

El punto relevante es operativo: Volcano Engine confirmó el 10 de diciembre de 2026 que el acceso a la API de Seedance 3.0 se abrirá simultáneamente a todos los clientes en el momento del lanzamiento, sin acceso anticipado exclusivo. El repositorio no contiene pesos, artefactos de entrenamiento ni tarifas verificadas del modelo, sino una guía de migración y plantillas para construir hoy sobre la línea base en producción (Seedance 2.6) y cambiar únicamente el identificador de modelo cuando se abra el endpoint oficial.

Se trata, por tanto, de una ficha de integración y seguimiento de lanzamiento, no de un modelo desplegable con arquitectura y pesos públicos. El pipeline declarado en Hugging Face es `text-to-video`, con marca de inferencia desactivada y licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo propietario de ByteDance Seed; sin pesos ni detalles de arquitectura publicados) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (modelo de vídeo; la ventana de contexto no aplica como en LLM) |
| Tipos de cuantización | No disponible (acceso solo vía API; no hay pesos publicados en `.safetensors` ni GGUF) |
| Idiomas soportados | Inglés (en), chino (zh), japonés (ja), coreano (ko) |
| Licencia | MIT (repositorio de documentación e integración; el modelo propietario de ByteDance tiene licencia no disponible) |
| Formato de pesos | No disponible (el repositorio incluye `openapi_seedance_3.json` y `mcp_config.json`, sin pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura de Seedance 3.0: el modelo es propietario de ByteDance Seed y se distribuirá únicamente mediante API en Volcano Engine. El repositorio confirma su posición como sucesor directo de la familia Seedance (2.5 y 2.6) y su pipeline declarado `text-to-video`, sin datos sobre número de parámetros, composición del dataset, número de tokens o técnicas de entrenamiento (RLHF, DPO u otras). Tampoco hay detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal aplicada a la generación de vídeo.

La información técnica disponible se limita a la capa de integración: un contrato REST con `POST https://api.beatapi.io/v1/videos/tasks` para creación de tareas y `GET /v1/tasks/{task_id}` para consulta de estado con sondeo cada 8 segundos, cabecera `Idempotency-Key` y retención mínima de 72 horas. BeatAPI declara explícitamente que nunca redirige de forma silenciosa las peticiones a modelos anteriores: los identificadores de modelo, los límites finales de resolución y duración y las tarifas oficiales en USD se publicarán solo cuando el endpoint esté activo.

## Capacidades

- Generación de vídeo a partir de texto (`text-to-video`) según el pipeline declarado en Hugging Face.
- Generación de vídeo a partir de imagen (`image-to-video`), indicada en las etiquetas del repositorio.
- Soporte multilingüe a nivel de prompts en inglés, chino, japonés y coreano.
- Acceso vía API REST con un contrato de tareas compartido entre versiones del modelo.
- Integración con agentes de programación mediante servidor MCP remoto (`https://beatapi.io/mcp`) bajo una única clave de API.
- Flujo de migración config-driven: basta cambiar la variable de entorno `VIDEO_MODEL` para pasar de la línea base a Seedance 3.0 el día del lanzamiento.
- Capacidades específicas como edición o extensión de vídeo no están confirmadas para 3.0; sí existían en Seedance 2.6 según la documentación del repositorio.

## Casos de uso

- Pipeline de generación de vídeo publicitario en producción: el equipo puede construir hoy contra el endpoint `POST /v1/videos/tasks` y sustituir solo el identificador de modelo cuando se abra Seedance 3.0, minimizando el coste de migración.
- Integración con agentes de código: mediante el servidor MCP remoto, un agente puede lanzar y monitorizar tareas de vídeo dentro de su flujo de trabajo sin cambiar la clave de API.
- Evaluación comparativa de proveedores de vídeo: el repositorio incluye una tabla de tarifas verificadas de modelos en producción (Seedance 2.6, MAGI-2, HappyWan, Kling 4.5 Preview, Muse Video 2) que permite presupuestar antes del lanzamiento.
- Automatización de storyboards: los modelos de la línea base permiten generar clips cortos (4-30 s) de forma rápida, y el mismo contrato servirá para Seedance 3.0 sin reescribir el cliente.
- Aplicaciones de vídeo multiidioma: los prompts en inglés, chino, japonés y coreano permiten cubrir mercados de Asia Oriental con un único backend.
- Integración CI/CD para validar continuidad de API: los equipos pueden usar el subconjunto OpenAPI 3.1 para pruebas de contrato y detectar cambios cuando Seedance 3.0 se publique.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica: Seedance 3.0 se ofrece exclusivamente como API propietaria, sin pesos publicados. No es posible ejecutarlo en local.
- No hay requisitos de VRAM ni recomendaciones de GPU (A100, H100, RTX 4090) porque el modelo no se distribuye para inferencia local.
- No hay opciones de despliegue autoalojado (vLLM, llama.cpp, Ollama, TGI): el único acceso será el endpoint de Volcano Engine o intermediarios como BeatAPI.
- La latencia y el throughput no están disponibles. La capa de cliente documentada recomienda un sondeo de 8 segundos sobre `GET /v1/tasks/{task_id}` y retención de al menos 72 horas.

## Comparativa con modelos similares

| Modelo | Resolución | Duración | Referencias | Precio 8s 1080p USD | Estado |
|---|---|---|---|---|---|
| Seedance 3.0 (ByteDance Seed) | No disponible (anunciado al lanzamiento) | No disponible | No disponible | No disponible | Próximamente |
| Seedance 2.6 (`seedance-2.6`) | 720p / 1080p / 4K | 4-30 s | 30 img + 10 vídeo + 10 audio | 3,88 (1,57 en 720p; 6,25 en 4K) | Disponible |
| MAGI-2 (`magi-2`) | 1080p a 25 fps | 4-30 s | 10 img + 5 vídeo + 5 audio | 0,64 | Disponible |
| HappyWan (`happywan`) | 480p / 720p / 1080p | 4-45 s | 50 img + 10 vídeo + 10 audio | 1,13 | Disponible |
| Kling 4.5 Preview (`kling-v4.5-preview`) | 480p draft / 1080p | 4-45 s | 1-2 fotogramas | 1,26 | Disponible |
| Muse Video 2 (`muse-video-2`) | 720p a 24 fps | 4-30 s (escenas de 300 s) | 20 referencias combinadas | 0,08 (720p) | Disponible |

Tradeoffs indicados en el repositorio: `seedance-2.6` es la línea base más cercana en calidad de movimiento y soporta 4K, edición y extensión directas; `magi-2` (0,64 USD por 8 s a 1080p) y `happywan` (1,13 USD) son opciones de menor coste para alto volumen con audio sincronizado mientras se esperan las tarifas de Seedance 3.0.

## Limitaciones y advertencias

- Modelo no disponible: el endpoint oficial no está abierto a diciembre de 2026. El repositorio marca explícitamente su estado como "Coming soon".
- Ausencia de pesos: no existen archivos `.safetensors`, artefactos de entrenamiento ni tarifas verificadas del modelo; el repositorio es únicamente documentación de integración.
- Advertencia sobre terceros: según el repositorio, cualquier afirmación de acceso exclusivo o anticipado a la API de Seedance 3.0 es falsa, ya que Volcano Engine confirmó un lanzamiento simultáneo a todos los clientes.
- Riesgo de hardcodeo: los identificadores `model`, límites de resolución y duración y precios en USD se fijarán solo en el lanzamiento; conviene mantenerlos en configuración.
- Sesgos y alucinación: no hay información sobre sesgos, tasas de alucinación visual ni límites artísticos del modelo; tampoco sobre restricciones de contenido.
- Licencia: el repositorio de integración es MIT, pero la licencia del modelo propietario de ByteDance y los términos de uso comercial a través de la API no se detallan en la información disponible.
- Soporte idiomático: solo se confirman prompts en inglés, chino, japonés y coreano; no hay información sobre otros idiomas ni sobre la calidad relativa entre ellos.
- Retención y trazabilidad: la documentación del cliente indica retención mínima de 72 horas para tareas, insuficiente si se requiere auditoría a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/Seedance-3.0-API
- Página de la API Seedance 3.0 (BeatAPI): https://beatapi.io/seedance-3-api
- Notas y guía de migración: https://seedance3api.org/
- API Seedance 2.6 (línea base en producción): https://beatapi.io/seedance-2.6-api
- Referencia de la API de vídeo Seedance 2.6: https://beatapi.io/docs/api-reference/video-api/seedance-2-6
- Space de demostración: https://huggingface.co/spaces/beatapi/Seedance-3.0-API-Studio
- Dataset de benchmarks y plantillas de migración: https://huggingface.co/datasets/beatapi/seedance-3-0-api-benchmarks
