# beatapi/PixVerse-V7-API

## Resumen

PixVerse V7 es un modelo cerrado de generación de vídeo multimodal desarrollado por AISphere, especializado en tareas de referencia a vídeo (reference-to-video), imagen a vídeo y vídeo a vídeo. El modelo genera clips de 4 a 60 segundos en una sola pasada, con hasta 40 planos conectados, resolución de hasta 2K y audio nativo, además de permitir cues temporales a nivel de 0,1 segundos en el prompt. En la Artificial Analysis Video Arena del 16 de diciembre de 2026 ocupó el puesto #1 en texto a vídeo con audio (1209±13 Elo) y el #2 en imagen a vídeo (1186±13 Elo).

El repositorio de Hugging Face `beatapi/PixVerse-V7-API` no contiene pesos ni artefactos de entrenamiento: es una guía de integración maintained por BeatAPI que documenta el acceso REST (`POST https://api.beatapi.io/v1/videos/tasks`), un subconjunto de OpenAPI 3.1 y configuración de cliente MCP remoto. PixVerse V7 es de pesos cerrados y solo está disponible como API comercial, con precios por segundo según resolución (480p, 720p, 1080p y 2K).

La relevancia del modelo radica en su contrato de referencia múltiple: acepta hasta 30 `reference_images`, 5 `reference_videos` y 5 `reference_audios`, lo que habilita casos de uso como intercambio de producto en vídeo manteniendo voz y ritmo, o continuidad de vestuario e iluminación entre planos. El modelo está orientado a inglés, chino, japonés y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal de difusión para vídeo (OmniCore, según la documentación del autor); detalles internos no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (ventana de generación de 4 a 60 s; hasta 40 planos conectados) |
| Tipos de cuantización | No disponible (modelo de pesos cerrados, solo API) |
| Idiomas soportados | Inglés, chino, japonés y coreano |
| Licencia | MIT (aplicable al repositorio de documentación; el modelo en sí es de pesos cerrados) |
| Formato de pesos | No disponible (sin checkpoints `.safetensors`; integración vía REST y MCP) |

## Arquitectura y entrenamiento

La documentación del autor denomina OmniCore a la arquitectura de PixVerse V7, pero no se especifican detalles internos como tipo de backbone, número de parámetros, composición del dataset ni uso de RLHF o DPO. Se conoce que el modelo soporta generación de vídeo en una sola pasada con duración configurable de 4 a 60 segundos (más de 30 segundos en fase Beta) y cues de temporización en el prompt a resolución de 0,1 segundos.

La innovación destacable es el modo de referencia múltiple: hasta 30 imágenes, 5 vídeos y 5 audios de referencia en una misma petición, con soporte de audio nativo y lip-sync. El contrato de la API exige al menos una referencia (imagen, vídeo o audio; se admite solo audio), y rechaza con HTTP 400 antes de facturar las llamadas solo de texto o de primer/último fotograma.

## Capacidades

- Generación de vídeo de 4 a 60 segundos en una sola pasada, con hasta 40 planos conectados.
- Generación en resoluciones 480p, 720p, 1080p y 2K.
- Audio nativo con `generate_audio: true/false` al mismo precio por segundo.
- Lip-sync multilingüe (demostrado en francés en la model card).
- Modos imagen a vídeo, vídeo a vídeo y referencia a vídeo.
- Uso de hasta 30 imágenes, 5 vídeos y 5 audios de referencia combinables.
- Cues de temporización en el prompt a 0,1 segundos (`[0.5s]`, `0–7 s:`).
- Intercambio de producto en vídeo preservando habla, iluminación y ritmo.
- Acceso vía REST (`POST /v1/videos/tasks`) y MCP remoto (`https://beatapi.io/mcp`) para uso como herramienta de agentes.
- `Idempotency-Key` con 24 horas de validez y reembolso automático en tareas fallidas.

## Casos de uso

- **Publicidad de comercio electrónico con intercambio de SKU**: usar `@video1` + `@image1` para sustituir un producto en un vídeo existente manteniendo la voz en off, la iluminación y el ritmo de montaje. Adecuado gracias al modo referencia a vídeo y al límite de 30 imágenes de referencia.
- **Vídeo explicativo de producto con demostración hablada**: generar una pieza de hasta 60 s en 2K con audio nativo y lip-sync en inglés, chino, japonés o coreano, sin postproducción de doblaje.
- **Anuncios cortos multicanal**: producir variantes de 8 s en 1080p a 1,08 USD por pieza para投放 en redes sociales, ajustando resoluciones (480p–2K) según el canal.
- **Continuidad narrativa en piezas largas**: construir escenas de 60 s con 8 planos conectados que preserven vestuario e iluminación entre planos; útil para storytelling de marca o cortos promocionales.
- **Integración en pipelines de agentes**: exponer PixVerse V7 como herramienta MCP en un agente orquestador que reciba una descripción de producto y una imagen y solicite el vídeo, con reintentos seguros gracias a `Idempotency-Key` de 24 h.
- **Creación de contenido localizado**: adaptar un mismo vídeo base a varios idiomas mediante prompts con cues temporales y referencias de audio, generando versiones por mercado.
- **Prototipado de vídeo a partir de una única imagen**: usar imagen a vídeo para animar una fotografía de producto o un storyboard y validar concepto antes de una producción mayor.

## Benchmarks y rendimiento

Resultados publicados en la Artificial Analysis Video Arena (16 de diciembre de 2026), según la model card:

| Modelo | T2V con audio (Elo) | I2V con audio (Elo) | Tarifa AA / min |
|---|---:|---:|---:|
| **PixVerse V7** | **#1 · 1209±13** (5.755 votos) | **#2 · 1186±13** (6.137 votos) | 8,45 USD |
| HappyWan | #2 · 1197±14 (4.154 votos) | #1 · 1186±16 (3.481 votos) | 12,00 USD |
| Seedance 2.5 | #8 · 1151±11 (10.831 votos) | #3 · 1158±12 (8.877 votos) | 34,12 USD |
| MAGI-2 | #10 · 1149±12 (7.020 votos) | #4 · 1156±12 (7.359 votos) | 4,80 USD |
| Kling 4.0 | #14 · 1143±13 (5.527 votos) | #9 · 1137±14 (5.108 votos) | 12,60 USD |
| PixVerse V6 Max | #26 · 1042±13 (5.079 votos) | #26 · 1050±14 (5.097 votos) | 7,47 USD |

No hay benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- No aplica VRAM local: PixVerse V7 no tiene pesos públicos y solo se accede vía API REST o MCP remoto.
- No es posible ejecutar el modelo en GPU de consumo (RTX 4090, etc.) ni en A100/H100 locales.
- Despliegue recomendado: llamadas HTTPS a `https://api.beatapi.io/v1/videos/tasks` o conexión a `https://beatapi.io/mcp` desde un cliente MCP.
- Latencia y throughput no disponibles; la duración de la tarea depende de la duración del vídeo (4–60 s) y resolución.
- La model card cita precios por segundo: 480p 0,033744 USD/s, 720p 0,067488 USD/s, 1080p 0,134976 USD/s, 2K 0,253080 USD/s en BeatAPI (5% por debajo de la tarifa oficial).

## Comparativa con modelos similares

| Aspecto | PixVerse V7 (vía BeatAPI) | HappyWan | Seedance 2.5 | Kling 4.0 |
|---|---|---|---|---|
| T2V con audio (Elo) | 1209±13 (#1) | 1197±14 (#2) | 1151±11 (#8) | 1143±13 (#14) |
| I2V con audio (Elo) | 1186±13 (#2) | 1186±16 (#1) | 1158±12 (#3) | 1137±14 (#9) |
| Tarifa AA / min | 8,45 USD | 12,00 USD | 34,12 USD | 12,60 USD |
| Duración máxima | 60 s en una pasada | No disponible | No disponible | No disponible |
| Referencias | Hasta 30 imágenes, 5 vídeos, 5 audios | No disponible | No disponible | No disponible |
| Licencia | MIT para la documentación; pesos cerrados | No disponible | No disponible | No disponible |

PixVerse V7 destaca en T2V con audio y en precio por minuto frente a Seedance 2.5 y Kling 4.0, mientras que HappyWan le empata en I2V y le supera ligeramente en precio de lista AA.

## Limitaciones y advertencias

- Modelo de pesos cerrados: no hay checkpoints públicos ni cuantizaciones; el uso en producción depende íntegramente de la API de BeatAPI o del proveedor oficial.
- El repositorio `beatapi/PixVerse-V7-API` no contiene el modelo, solo documentación, OpenAPI y configuración de MCP. La licencia MIT cubre esos artefactos, no los pesos.
- Restricción contractual: toda petición requiere al menos una referencia (imagen, vídeo o audio); las llamadas solo de texto o con `images[]` de primer/último fotograma se rechazan con HTTP 400.
- Duración superior a 30 segundos marcada como Beta: puede presentar inestabilidad o menor consistencia.
- Riesgo de alucinación visual y artefactos en escenas complejas o con múltiples referencias cruzadas; no hay métricas públicas de fidelidad por dominio.
- Idiomas soportados: inglés, chino, japonés y coreano; el castellano no figura en la lista oficial, aunque la demostración de lip-sync en francés sugiere capacidad multilingüe no documentada.
- Sesgos demográficos y culturales del dataset de entrenamiento no disponibles.
- Coste: a 2K y 60 s, una sola pieza cuesta 15,18 USD en BeatAPI; conviene presupuestar cuotas y validar prompts en 480p/720p.
- No se han publicado detalles de seguridad, filtros de contenido ni política de retención de datos; verificar antes de enviar material sensible.
- El listado no muestra descargas ni likes, lo que sugiere un repositorio recién creado (20 de diciembre de 2026) y sin validación comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/PixVerse-V7-API
- Página del modelo en BeatAPI: https://beatapi.io/pixverse-v7-api
- Referencia de la API: https://beatapi.io/docs/api-reference/video-api/pixverse-v7
- Space de demostración: https://huggingface.co/spaces/beatapi/PixVerse-V7-API-Studio
- Dataset de benchmarks y contratos: https://huggingface.co/datasets/beatapi/pixverse-v7-api-benchmarks
- Endpoint REST: https://api.beatapi.io/v1/videos/tasks
- Endpoint MCP remoto: https://beatapi.io/mcp
