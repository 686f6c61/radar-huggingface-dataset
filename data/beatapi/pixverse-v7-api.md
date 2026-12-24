# beatapi/PixVerse-V7-API

## Resumen

PixVerse V7 es un modelo comercial de generacion de video desarrollado por AISphere, accesible unicamente a traves de API gestionada. El repositorio de Hugging Face `beatapi/PixVerse-V7-API` no contiene pesos: es un paquete de integracion mantenido por BeatAPI con guias REST, un subconjunto OpenAPI 3.1 y configuraciones de cliente MCP para consumir el modelo mediante `POST https://api.beatapi.io/v1/videos/tasks` o el servidor MCP remoto `https://beatapi.io/mcp`.

El modelo destaca por generar clips de 4 a 60 segundos en una sola pasada (hasta 40 planos conectados, con tramos superiores a 30 segundos en fase beta), resolucion de hasta 2K, audio nativo con lip-sync y marcas temporales de prompt con precision de 0,1 segundos. Admite modos image-to-video, video-to-video y reference-to-video con hasta 30 imagenes, 5 videos y 5 audios de referencia.

Su relevancia actual radica en el ranking de Artificial Analysis Video Arena del 16 de diciembre de 2026, donde ocupa el puesto 1 en text-to-video con audio (Elo 1209) y el puesto 2 en image-to-video con audio (Elo 1186), con una tarifa de lista de 8,45 USD por minuto, por debajo de HappyWan (12 USD) y Seedance 2.5 (34,12 USD).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo propietario, diagrama interno denominado OmniCore en material del proveedor) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos publicos) |
| Idiomas soportados | Ingles, chino, japones y coreano (segun metadatos; la model card muestra ejemplos con lip-sync en frances) |
| Licencia | MIT (solo para el material de integracion del repositorio; el modelo es de pesos cerrados) |
| Formato de pesos | No disponible (sin checkpoints `.safetensors`; solo contratos OpenAPI 3.1, JSON de configuracion MCP y guias) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna de PixVerse V7. La model card de BeatAPI no documenta parametros, tipo de red (transformer, difusion, hibrida u otra), datos de entrenamiento, numero de tokens, composicion del dataset ni uso de tecnicas de alineacion como RLHF o DPO. El diagrama de flujo publicado se etiqueta como "OmniCore", pero no se acompanan detalles tecnicos verificables.

Las innovaciones tecnicas que si aparecen documentadas son de nivel de producto: generacion de video en una sola pasada con duraciones de 4 a 60 segundos y hasta 40 planos encadenados; control temporal de prompt con marcas de 0,1 segundo (`[0.5s]`, `0-7 s:`); audio nativo generado junto al video con sincronizacion labial; y modo de referencia con hasta 30 imagenes, 5 videos y 5 audios de entrada. El modelo esta cerrado: no existen pesos descargables ni artefactos de entrenamiento en el repositorio.

## Capacidades

- Generacion de video text-to-video con audio nativo, hasta 60 segundos y hasta 2K de resolucion.
- Image-to-video, video-to-video y reference-to-video con hasta 30 `reference_images`, 5 `reference_videos` y 5 `reference_audios`.
- Consistencia entre planos: hasta 40 planos conectados en una sola pasada, con ejemplos documentados de 8 planos de 60 segundos manteniendo vestuario e iluminacion.
- Control temporal por prompt con marcas de 0,1 segundos.
- Sincronizacion labial multilingue y generacion de audio ambiente.
- Intercambio de producto en video mediante referencias combinadas (`@video1` + `@image1`).
- Consumo mediante REST (`POST https://api.beatapi.io/v1/videos/tasks`) y via MCP remoto (`https://beatapi.io/mcp`), pensado para agentes y flujos automatizados.
- Restriccion operativa del proveedor: toda peticion a `pixverse-v7` exige al menos una referencia (imagen, video o audio); las llamadas solo texto y las de primer/ultimo fotograma (`images[]`) se rechazan antes de facturar con HTTP 400.
- Niveles de resolucion disponibles: 480p, 720p, 1080p y 2K.

## Casos de uso

- Produccion de anuncios cortos de producto: una sola llamada genera clips de hasta 60 segundos con hasta 40 planos conectados, lo que permite montar una pieza publicitaria completa sin encadenar generaciones y mantener continuidad de iluminacion y vestuario.
- Demostraciones de e-commerce con intercambio de SKU: la combinacion de `@video1` y `@image1` permite sustituir el producto de un video existente conservando voz, iluminacion y ritmo, util para catalogos con muchas variantes.
- Localizacion de material audiovisual: con audio nativo y lip-sync en varios idiomas (ingles, chino, japones, coreano; con ejemplos en frances), se puede regenerar una demo hablada en otro idioma sin doblaje posterior.
- Guiones con marcas de tiempo precisas: las marcas de 0,1 segundos (`[0.5s]`, `0-7 s:`) permiten forzar cortes y acciones a instantes exactos, adecuado para storyboards, animaticas y publicidad con sincronia musical.
- Automatizacion mediante agentes: la exposicion por MCP remoto y REST con `Idempotency-Key` de 24 horas facilita integrar la generacion de video en pipelines de agentes que producen y verifican activos de forma automatica.
- Prototipado de shots para cine o videojuegos: el modo reference-to-video con hasta 5 videos y 30 imagenes de referencia sirve para mantener coherentes personajes y paletas antes del render final.
- Generacion de clips educativos o explicativos con narracion: el audio nativo y la duracion de hasta 60 segundos cubren piezas breves sin necesidad de combinar audio externo.

## Benchmarks y rendimiento

Datos de Artificial Analysis Video Arena del 16 de diciembre de 2026:

| Modelo | T2V con audio (AA-Video-T2V v2.1) | I2V con audio (AA-Video-I2V v2.1) | Tarifa AA / min |
| --- | --- | --- | ---: |
| PixVerse V7 | 1 · 1209 +/- 13 (5.755 votos) | 2 · 1186 +/- 13 (6.137 votos) | 8,45 USD |
| HappyWan | 2 · 1197 +/- 14 (4.154 votos) | 1 · 1186 +/- 16 (3.481 votos) | 12,00 USD |
| Seedance 2.5 | 8 · 1151 +/- 11 (10.831 votos) | 3 · 1158 +/- 12 (8.877 votos) | 34,12 USD |
| MAGI-2 | 10 · 1149 +/- 12 (7.020 votos) | 4 · 1156 +/- 12 (7.359 votos) | 4,80 USD |
| Kling 4.0 | 14 · 1143 +/- 13 (5.527 votos) | 9 · 1137 +/- 14 (5.108 votos) | 12,60 USD |
| PixVerse V6 Max | 26 · 1042 +/- 13 (5.079 votos) | 26 · 1050 +/- 14 (5.097 votos) | 7,47 USD |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es de generacion de video y pesos cerrados.

## Requisitos de hardware

- VRAM estimada para inferencia local: no disponible. El modelo no tiene pesos publicos y no se puede ejecutar en hardware propio.
- GPU recomendadas: no aplica en modo local; la inferencia se realiza exclusivamente en la infraestructura de BeatAPI/AISphere.
- Compatibilidad con GPU de consumo: no aplica, al no existir distribucion de pesos (GGUF, safetensors ni similar).
- Opciones de despliegue: REST (`POST https://api.beatapi.io/v1/videos/tasks`) y MCP remoto (`https://beatapi.io/mcp`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que estos requieren checkpoints descargables.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Notas de facturacion: precio con un 5% de descuento frente a la tarifa oficial de PixVerse en todos los niveles (480p, 720p, 1080p, 2K); las imagenes y el audio de referencia no incrementan el coste; `generate_audio: true` y `false` tienen la misma tarifa por segundo; sin minimo mensual, saldo sin caducidad y reembolso automatico del 100% en tareas fallidas.

## Comparativa con modelos similares

| Modelo | T2V con audio (Elo) | I2V con audio (Elo) | Tarifa / min | Acceso | Licencia del modelo |
| --- | --- | --- | ---: | --- | --- |
| PixVerse V7 | 1209 +/- 13 (puesto 1) | 1186 +/- 13 (puesto 2) | 8,45 USD | API gestionada (BeatAPI) | Pesos cerrados; repositorio de integracion MIT |
| HappyWan | 1197 +/- 14 (puesto 2) | 1186 +/- 16 (puesto 1) | 12,00 USD | No disponible en la informacion | No disponible |
| Seedance 2.5 | 1151 +/- 11 (puesto 8) | 1158 +/- 12 (puesto 3) | 34,12 USD | No disponible en la informacion | No disponible |
| MAGI-2 | 1149 +/- 12 (puesto 10) | 1156 +/- 12 (puesto 4) | 4,80 USD | No disponible en la informacion | No disponible |
| Kling 4.0 | 1143 +/- 13 (puesto 14) | 1137 +/- 14 (puesto 9) | 12,60 USD | No disponible en la informacion | No disponible |

PixVerse V7 lidera en text-to-video con audio y empata en Elo de image-to-video con HappyWan (1186), pero con una tarifa un 30% inferior. Frente a Seedance 2.5 la ventaja en T2V es de 58 puntos Elo con un coste cuatro veces menor. MAGI-2 es mas barato (4,80 USD/min) pero queda 60 puntos Elo por debajo en T2V.

## Limitaciones y advertencias

- Este repositorio de Hugging Face no contiene pesos ni artefactos de entrenamiento; solo documentacion de integracion. No es posible ejecutar el modelo en local ni auditarlo.
- La ficha tecnica de arquitectura, parametros, contexto y cuantizacion no esta disponible publicamente, lo que impide evaluar coste computacional o replicabilidad.
- Toda peticion requiere al menos una referencia (imagen, video o audio); las llamadas solo texto y las de primer/ultimo fotograma se rechazan con HTTP 400, lo que limita el uso puramente text-to-video a traves de BeatAPI.
- Las duraciones superiores a 30 segundos estan marcadas como beta.
- El modelo es una dependencia de servicio externo: la disponibilidad, latencia y politica de precios quedan sujetas al proveedor (BeatAPI/AISphere).
- Riesgo de alucinacion visual y de deriva de identidad en generaciones largas con muchas referencias; no se publican tasas de fallo ni evaluaciones de sesgo.
- Los idiomas declarados en metadatos son ingles, chino, japones y coreano; el soporte de otros idiomas (como el frances mostrado en un ejemplo) no esta garantizado de forma uniforme.
- La licencia MIT del repositorio cubre el material de integracion, no el modelo subyacente, cuyos terminos de uso comercial dependen del contrato con el proveedor.
- No se han publicado datos de latencia, throughput ni limites de tasa en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/PixVerse-V7-API
- Pagina del producto (BeatAPI): https://beatapi.io/pixverse-v7-api
- Versiones localizadas: https://beatapi.io/zh/pixverse-v7-api · https://beatapi.io/ja/pixverse-v7-api · https://beatapi.io/ko/pixverse-v7-api
- Space interactivo (constructor de payloads y validador HTTP 400): https://huggingface.co/spaces/beatapi/PixVerse-V7-API-Studio
- Dataset de contratos, reglas de validacion y precios: https://huggingface.co/datasets/beatapi/pixverse-v7-api-benchmarks
- Documentacion REST: https://beatapi.io/docs/api-reference/video-api/pixverse-v7
- Guia de integracion MCP: https://beatapi.io/docs/integrations/mcp
- Agent Skill (`SKILL.md`): https://beatapi.io/SKILL.md
- Articulos tecnicos: https://beatapi.io/blog/what-is-pixverse-v7 · https://beatapi.io/blog/pixverse-v7-api-pricing · https://beatapi.io/blog/pixverse-v7-vs-happywan · https://beatapi.io/blog/pixverse-v7-vs-seedance-2-5
