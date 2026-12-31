# Muapi/Magi-2-Uncensored-API

## Resumen

Magi 2 Uncensored API es la integración de la capa "Spicy" de MuAPI sobre los modelos de generación de vídeo Magi 2 de Sand AI. No es un modelo de pesos abiertos ni un producto oficial de Sand AI: el repositorio de Hugging Face contiene únicamente guía de integración y código de ejemplo para consumir la API REST alojada en `https://api.muapi.ai/api/v1`. La denominación "Uncensored" describe un nivel de moderación de contenido más relajado en las rutas de vídeo, no una ausencia total de restricciones.

El servicio ofrece tres rutas: texto a vídeo, imagen a vídeo y vídeo a partir de referencias multimodales (hasta 10 imágenes, 5 vídeos y 5 clips de audio). Todas generan clips de entre 4 y 30 segundos en 540p, 720p o 1080p, con audio sincronizado (diálogo, efectos de sonido y música) activado por defecto. El precio por petición va de 0,1875 a 3 USD según resolución y duración, y se consulta en el endpoint `estimate-cost`.

Es relevante ahora por su enfoque de consumo mediante API REST y servidor MCP remoto, que permite integrar generación de vídeo con audio en agentes y flujos automatizados sin gestionar infraestructura de GPU. La petitoria incluye campos como `prompt` (hasta 8000 caracteres), ratios de aspecto configurables (`16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9`), `seed` y `generate_audio`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (servicio gestionado por API) |
| Idiomas soportados | inglés (en) según metadatos |
| Licencia | MIT (solo cubre el código de ejemplo; el servicio es de pago) |
| Formato de pesos | no aplica: el repositorio no incluye pesos; se consume vía API REST |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo Magi 2 de Sand AI, ni el volumen de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El repositorio de Hugging Face no distribuye pesos ni documentación técnica del modelo base; únicamente describe la interfaz de la API y sus parámetros.

La capa "Spicy" añade una moderación más permisiva sobre las rutas de vídeo. Las modalidades cubiertas por las rutas son texto a vídeo, imagen a vídeo (con opción de imagen final de referencia, `last_image`) y referencia a vídeo, que admite entradas multimodales de hasta 10 imágenes, 5 vídeos y 5 clips de audio. La generación de audio sincronizado está activada por defecto (`generate_audio: true`). El acceso se ofrece mediante REST (con clave `x-api-key` y sondeo de `request_id`) y mediante un servidor MCP remoto en `https://api.muapi.ai/mcp` con token bearer.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado: diálogo, efectos de sonido y música.
- Generación de vídeo a partir de una imagen inicial (image-to-video), con guía opcional de fotograma final mediante `last_image`.
- Generación de vídeo guiada por referencias: hasta 10 imágenes, 5 vídeos y 5 clips de audio.
- Selección de resolución: 540p, 720p y 1080p.
- Duraciones de 4 a 30 segundos por clip.
- Ratios de aspecto múltiples: `16:9`, `9:16`, `1:1`, `4:3`, `3:4` y `21:9`.
- Prompts extensos de hasta 8000 caracteres.
- Reproducibilidad mediante `seed` (rango 0–2147483647).
- Integración con agentes mediante MCP (streamable HTTP con bearer token).
- Estimación de coste previa mediante el endpoint `estimate-cost` por modelo.
- Descripción de la API mediante OpenAPI (`openapi.json`).
- No se documentan capacidades de razonamiento, código, matemáticas ni visión más allá del uso de imágenes y vídeos como referencias de generación.

## Casos de uso

- **Generación de clips publicitarios cortos**: con duraciones de 4 a 30 segundos y resoluciones hasta 1080p, se pueden producir spots para redes sociales por API, eligiendo ratio vertical (`9:16`) o cuadrado (`1:1`) y audio sincronizado activado por defecto.
- **Prototipado rápido de previsualizaciones audiovisuales**: usar la ruta texto a vídeo en 540p a 5 segundos (0,1875 USD por petición) para validar ideas de escena antes de escalar a 1080p y 30 segundos (3 USD), controlando el gasto mediante `estimate-cost`.
- **Animación de imágenes fijas para prensa o catálogo**: la ruta imagen a vídeo permite animar una fotografía de producto o una ilustración con un prompt descriptivo y, opcionalmente, fijar el fotograma final con `last_image`.
- **Consistencia de personajes o estilos con referencias**: la ruta reference-to-video admite hasta 10 imágenes, 5 vídeos y 5 audios de referencia, adecuada para mantener coherencia visual entre tomas de un mismo personaje o entorno.
- **Integración en agentes y automatizaciones vía MCP**: conectar el servidor MCP remoto (`https://api.muapi.ai/mcp`) a clientes como Claude o Cursor para que un agente lance peticiones de vídeo y consulte resultados dentro de un flujo multi-paso.
- **Pipelines de contenido para redes sociales**: automatizar la creación de clips con diálogo o música generados por el propio modelo, aprovechando `aspect_ratio` y `duration` para adaptar el formato a cada plataforma.
- **Generación de audio-guiones y escenas narradas**: con `generate_audio` activo, producir clips con voz, efectos y música sincronizados a partir de un prompt detallado de hasta 8000 caracteres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El servicio es una API alojada: no requiere VRAM ni GPU local para la inferencia; la capacidad de cómputo reside en MuAPI.
- Cliente: cualquier máquina con acceso HTTPS, siendo suficiente un entorno con `curl` o Python para llamar a los endpoints.
- Opciones de despliegue recomendadas por el autor: llamadas REST a `https://api.muapi.ai/api/v1` con `x-api-key`, o conexión al servidor MCP en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token).
- No se documentan despliegues locales tipo vLLM, llama.cpp, Ollama o TGI, ni pesos para ejecutarlos en GPU de consumo (RTX 4090, A100, H100, etc.), porque el repositorio no incluye pesos.
- Latencia y throughput: no disponibles en la información proporcionada; el flujo de ejemplo indica que las peticiones son asíncronas y se sondean mediante `request_id` y el endpoint `/predictions/{id}/result`.
- Estimación de coste por petición (consultada el 31 de diciembre de 2026): de 0,1875 USD (540p, 5 s) a 3 USD (1080p, 30 s) en las tres rutas.

## Comparativa con modelos similares

No hay datos de benchmarks ni especificaciones de modelos comparables en la información disponible. La ficha se limita a los datos del proveedor y no permite establecer una comparación cuantitativa fiable con alternativas.

| Criterio | Magi 2 Uncensored API (MuAPI) | Modelos de vídeo open source comparables |
|---|---|---|
| Parámetros | no disponible | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | no publicado | no disponible |
| Licencia | MIT (solo código de ejemplo; servicio de pago) | no disponible |
| Disponibilidad | API REST y MCP gestionados por MuAPI | no disponible |

## Limitaciones y advertencias

- Restricción de uso comercial: el servicio es de pago y su uso está sujeto a los términos de MuAPI; la licencia MIT solo ampara el código de ejemplo del repositorio, no los pesos ni la operación del servicio.
- Contenido no apropiado para menores: la documentación exige uso exclusivo para mayores de 18 años y prohíbe contenido sexual con menores o que represente a personas reales en contextos sexuales sin consentimiento.
- "Uncensored" no equivale a "sin moderación": las peticiones pueden ser rechazadas por moderación y el uso debe ajustarse a la legislación aplicable.
- Riesgo de alucinación y de artefactos visuales o de audio: no hay benchmarks ni evaluaciones públicas en la información disponible que cuantifiquen calidad o tasa de fallos.
- Idioma: los metadatos indican inglés como único idioma soportado; no se garantiza el comportamiento correcto de prompts en castellano.
- Dependencia de terceros: MuAPI no es la API oficial de Sand AI y el modelo base Magi 2 pertenece a Sand AI; cambios en el servicio, precios o disponibilidad dependen del proveedor.
- El repositorio no contiene pesos: no es posible inspeccionar la arquitectura, cuantizar ni ejecutar el modelo en local, lo que limita la auditoría técnica.
- Los precios son susceptibles de cambio y las referencias multimodales pueden incrementar el coste; conviene consultar `estimate-cost` antes de lotes grandes.
- Sin réplicas locales por defecto: el servicio se consume por API, lo que implica consideraciones de privacidad sobre los prompts y materiales subidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Magi-2-Uncensored-API
- Magi 2 Uncensored en MuAPI: https://muapi.ai/magi-spicy
- Playground: https://muapi.ai/playground/magi-2-spicy-text-to-video
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Magi-Spicy-API
- Servidor MCP: https://api.muapi.ai/mcp
