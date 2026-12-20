# beatapi/PixVerse-V7-API

## Resumen

PixVerse V7 es un modelo cerrado de generacion de video de AISphere, distribuido unicamente como servicio a traves de API REST y servidor MCP remoto gestionado por BeatAPI. El repositorio de Hugging Face no contiene pesos ni artefactos de entrenamiento: es un paquete de integracion con guias REST, un subconjunto de OpenAPI 3.1 (`openapi_pixverse_v7.json`) y configuraciones de cliente MCP (`mcp_config.json`).

El modelo cubre text-to-video con audio nativo, image-to-video, video-to-video y reference-to-video, con clips de 4 a 60 segundos en una sola pasada (hasta 40 planos conectados, y mas de 30 segundos en fase beta), resoluciones de 480p a 2K y marcas temporales en el prompt con precision de 0,1 segundos. Acepta hasta 30 imagenes de referencia, 5 videos y 5 audios, y permite activar o desactivar la generacion de audio sin cambio de tarifa.

Su relevancia actual viene del ranking de Artificial Analysis Video Arena del 16 de diciembre de 2026, donde ocupa el puesto 1 en text-to-video con audio (Elo 1209 ± 13) y el puesto 2 en image-to-video con audio (1186 ± 13), por delante de HappyWan, Seedance 2.5, MAGI-2 y Kling 4.0, con una tarifa de lista de 8,45 USD por minuto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo cerrado; el material del autor menciona un diagrama denominado "OmniCore") |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo inferencia via API; no se publican pesos) |
| Idiomas soportados | en, zh, ja, ko (la model card declara estos cuatro; hay demos con lip-sync en frances) |
| Licencia | MIT (aplica al repositorio de integracion; el modelo es de pesos cerrados y se usa bajo los terminos del servicio) |
| Formato de pesos | no disponible (sin checkpoints `.safetensors`; entrega via REST y MCP) |

## Arquitectura y entrenamiento

No se ha publicado informacion tecnica sobre la arquitectura interna de PixVerse V7: ni tipo de red (transformer, difusion, hibrido), ni numero de parametros, ni volumen o composicion de los datos de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El unico material grafico del autor es un diagrama de flujo llamado "OmniCore", sin detalles de capas ni de entrenamiento.

Las capacidades tecnicas documentadas son de nivel de producto: generacion en una sola pasada de clips de 4 a 60 segundos con hasta 40 planos conectados, control temporal mediante marcas en el prompt con resolucion de 0,1 segundos (por ejemplo `[0.5s]` o `0–7 s:`), condicionamiento multimodal con hasta 30 imagenes, 5 videos y 5 audios de referencia, y generacion de audio nativo con sincronizacion labial. El contrato de la API exige al menos una referencia (imagen, video o audio, incluido audio solo); las llamadas solo-texto y las de primer/ultimo fotograma (`images[]`) se rechazan con HTTP 400 antes de facturar.

## Capacidades

- Text-to-video con audio nativo integrado.
- Image-to-video y video-to-video.
- Reference-to-video con hasta 30 imagenes, 5 videos y 5 audios de referencia; las imagenes y el audio no incrementan el coste.
- Duracion de 4 a 60 segundos en una sola pasada, con hasta 40 planos conectados; duraciones superiores a 30 segundos en beta.
- Control temporal fino con marcas en el prompt a 0,1 segundos de precision.
- Resoluciones de 480p, 720p, 1080p y 2K.
- Intercambio de producto (product swap) manteniendo voz, iluminacion y ritmo en videos de referencia.
- Generacion de audio con sincronizacion labial, con `generate_audio: true/false` a la misma tarifa por segundo.
- Integracion mediante API REST (`POST https://api.beatapi.io/v1/videos/tasks`) y MCP remoto alojado (`https://beatapi.io/mcp`) para uso como herramienta de agentes.
- Claves de idempotencia con ventana de 24 horas y reembolso automatico de tareas fallidas.
- Idiomas declarados: ingles, chino, japones y coreano; existe una demo publica de lip-sync en frances.

## Casos de uso

- Publicidad de producto a partir de una sola imagen: se envia una foto del articulo como `reference_image` y se genera un clip de 4 a 60 segundos con audio; el coste no cambia al anadir imagenes de referencia, lo que abarata iterar variantes de plano.
- Intercambio de SKU en videos ya producidos: con `reference_video` mas `reference_image` el modelo sustituye el producto conservando voz, iluminacion y ritmo, util para catalogos con muchos acabados o colores.
- Demos habladas multilingues: la generacion de audio nativo con lip-sync permite producir piezas en ingles, chino, japones y coreano sin pipeline de doblaje separado.
- Contenido largo con continuidad: las duraciones de 30 a 60 segundos con hasta 40 planos conectados y marcas temporales de 0,1 segundos sirven para piezas narrativas donde la continuidad de vestuario e iluminacion es critica.
- Automatizacion en agentes: el servidor MCP remoto expone la generacion de video como herramienta, de modo que un agente puede lanzar tareas, consultar estado con `Idempotency-Key` y reintentar sin duplicar cargos.
- Prototipado rapido en 480p y 720p: las tarifas por segundo mas bajas permiten validar guiones y encuadres antes de renderizar en 1080p o 2K.
- Postproduccion sobre metraje existente: video-to-video con referencias de audio permite reanadir ambiente o voz sobre clips rodados.

## Benchmarks y rendimiento

Datos de Artificial Analysis Video Arena del 16 de diciembre de 2026 (Elo con intervalo de confianza y numero de votos):

| Modelo | T2V con audio (AA-Video-T2V v2.1) | I2V con audio (AA-Video-I2V v2.1) | Tarifa de lista AA / min |
|---|---|---|---|
| PixVerse V7 | #1 · 1209 ± 13 (5.755 votos) | #2 · 1186 ± 13 (6.137 votos) | 8,45 USD |
| HappyWan | #2 · 1197 ± 14 (4.154 votos) | #1 · 1186 ± 16 (3.481 votos) | 12,00 USD |
| Seedance 2.5 | #8 · 1151 ± 11 (10.831 votos) | #3 · 1158 ± 12 (8.877 votos) | 34,12 USD |
| MAGI-2 | #10 · 1149 ± 12 (7.020 votos) | #4 · 1156 ± 12 (7.359 votos) | 4,80 USD |
| Kling 4.0 | #14 · 1143 ± 13 (5.527 votos) | #9 · 1137 ± 14 (5.108 votos) | 12,60 USD |
| PixVerse V6 Max | #26 · 1042 ± 13 (5.079 votos) | #26 · 1050 ± 14 (5.097 votos) | 7,47 USD |

No se han publicado resultados de benchmarks tecnicos adicionales (FVD, VBench u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia local: no disponible. El modelo no publica pesos y solo se ofrece como API, por lo que no hay requisitos de GPU para el usuario.
- GPU recomendadas: no aplica en cliente; el calculo se ejecuta en la infraestructura de BeatAPI/AISphere.
- Ejecucion en GPU de consumo: no es posible, al no existir checkpoints descargables.
- Opciones de despliegue: llamadas REST a `POST https://api.beatapi.io/v1/videos/tasks` o cliente MCP contra `https://beatapi.io/mcp`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada. La API ofrece `Idempotency-Key` con ventana de 24 horas y reembolso automatico en tareas fallidas, lo que sugiere procesamiento asincrono por tareas.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Elo T2V con audio | Elo I2V con audio | Tarifa de lista / min | Licencia |
|---|---|---|---|---|---|
| PixVerse V7 | API cerrada (BeatAPI/AISphere) | 1209 ± 13 | 1186 ± 13 | 8,45 USD | MIT en el repo de integracion; pesos cerrados |
| HappyWan | API | 1197 ± 14 | 1186 ± 16 | 12,00 USD | no disponible |
| Seedance 2.5 | API | 1151 ± 11 | 1158 ± 12 | 34,12 USD | no disponible |
| MAGI-2 | API | 1149 ± 12 | 1156 ± 12 | 4,80 USD | no disponible |
| Kling 4.0 | API | 1143 ± 13 | 1137 ± 14 | 12,60 USD | no disponible |

No se dispone de datos de parametros, contexto ni arquitectura de los modelos comparados en la informacion proporcionada. En la comparativa de Elo, PixVerse V7 lidera text-to-video con audio y empata practicamente con HappyWan en image-to-video, con una tarifa inferior a HappyWan, Kling 4.0 y Seedance 2.5, y superior a MAGI-2.

## Limitaciones y advertencias

- Modelo de pesos cerrados: no es posible inspeccionar, auditar ni ejecutar localmente; cualquier uso depende de la disponibilidad y los terminos del servicio de BeatAPI.
- El repositorio de Hugging Face no contiene pesos ni artefactos de entrenamiento; quien busque checkpoints descargables no los encontrara aqui. La licencia MIT del repositorio cubre el material de integracion, no el modelo.
- Contrato de la API restrictivo: toda peticion exige al menos una referencia (imagen, video o audio). Las llamadas solo-texto y las de primer/ultimo fotograma se rechazan con HTTP 400, lo que limita el uso puramente text-to-video a traves de este proveedor.
- Duraciones superiores a 30 segundos estan marcadas como beta, con el riesgo de calidad o estabilidad que ello implica en produccion.
- Idiomas declarados limitados a ingles, chino, japones y coreano; el soporte de otros idiomas (como el frances de la demo) no esta garantizado de forma oficial.
- No hay informacion publica sobre sesgos, tasas de alucinacion visual, comportamiento con contenido sensible ni politica de moderacion del proveedor.
- Los datos de benchmarks proceden de una arena de comparacion por votos humanos con intervalos de confianza de ±13 puntos Elo; las diferencias entre los puestos 1 y 2 estan dentro del margen de error.
- Al ser un servicio de pago por segundo, los costes escalan linealmente con la duracion; los clips de 60 segundos en 2K son la combinacion mas cara.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/beatapi/PixVerse-V7-API
- Landing page y playground (ingles): https://beatapi.io/pixverse-v7-api
- Landing page (chino): https://beatapi.io/zh/pixverse-v7-api
- Landing page (japones): https://beatapi.io/ja/pixverse-v7-api
- Landing page (coreano): https://beatapi.io/ko/pixverse-v7-api
- Space interactivo de desarrollador: https://huggingface.co/spaces/beatapi/PixVerse-V7-API-Studio
- Dataset de contratos, reglas de validacion y precios: https://huggingface.co/datasets/beatapi/pixverse-v7-api-benchmarks
- Referencia de la API REST: https://docs.beatapi.io/api-reference/video-api/pixverse-v7
- Guia de integracion MCP: https://docs.beatapi.io/integrations/mcp
- Agent Skill (`SKILL.md`): https://beatapi.io/SKILL.md
- Articulo "What Is PixVerse V7?": https://beatapi.io/blog/what-is-pixverse-v7
- Auditoria de precios en cinco plataformas: https://beatapi.io/blog/pixverse-v7-api-pricing
- Comparativa PixVerse V7 vs HappyWan: https://beatapi.io/blog/pixverse-v7-vs-happywan
- Comparativa PixVerse V7 vs Seedance 2.5: https://beatapi.io/blog/pixverse-v7-vs-seedance-2-5
- Endpoint REST: https://api.beatapi.io/v1/videos/tasks
- Servidor MCP remoto: https://beatapi.io/mcp
