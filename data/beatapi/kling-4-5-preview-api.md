# beatapi/Kling-4.5-Preview-API

## Resumen

Kling 4.5 Preview es un modelo cerrado de generación de vídeo a partir de texto e imagen desarrollado por Kling y distribuido comercialmente a través de la API de BeatAPI. El repositorio de Hugging Face `beatapi/Kling-4.5-Preview-API` no contiene pesos: es un paquete de integración con guías REST, un subconjunto de OpenAPI 3.1 y configuraciones de cliente MCP remoto.

El modelo destaca por generar tomas únicas de 4 a 45 segundos en resolución 1080p, con audio nativo sincronizado sin coste adicional y soporte para seis relaciones de aspecto (16:9, 9:16, 1:1, 4:3, 3:4 y 21:9). Su principal innovación de producto es el flujo «draft-to-video»: se itera a 480p por 0,049 USD/s y se promociona la toma ganadora a 1080p en un plazo de 7 días mediante `draft_task_id`, lo que reduce el coste de múltiples tomas entre un 18,9 % y un 43,9 % frente a generar directamente en 1080p.

Es relevante ahora porque encabeza la categoría de animación en la arena ciega del 15 de diciembre de 2026 con 1174 Elo y un 72,7 % de tasa de victoria, y porque su precio público de 0,1576 USD/s en 1080p queda un 20 % por debajo de las tarifas promocionales de Kling AI oficial, fal.ai y Replicate (0,197 USD/s) y un 36 % por debajo de la lista oficial (0,246 USD/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo cerrado, sin pesos publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo acceso vía API) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | MIT (repositorio de integración; los pesos del modelo no son públicos) |
| Formato de pesos | no disponible (no se distribuyen checkpoints ni archivos `.safetensors`) |

Especificaciones adicionales de la API:

| Parametro | Valor |
|---|---|
| Modalidad de entrada | texto, imagen (primer fotograma, primer y último fotograma) |
| Duracion por toma | 4 a 45 s |
| Relaciones de aspecto | 16:9, 9:16, 1:1, 4:3, 3:4, 21:9 |
| Resoluciones | 480p (borrador) y 1080p (final) |
| Audio | nativo y sincronizado, incluido en el precio |
| Endpoint REST | `POST https://api.beatapi.io/v1/videos/tasks` |
| MCP remoto | `https://beatapi.io/mcp` |
| Precio 1080p | 0,1576 USD/s (1,2608 USD por 8 s; 4,73 USD por 30 s; 7,09 USD por 45 s) |
| Precio 480p borrador | 0,049 USD/s |
| Ventana de promocion draft a 1080p | 7 días |
| Validacion previa | HTTP 400 antes de facturar (0 USD) |
| Politica de fallos | reembolso automatico del 100 % en tareas fallidas |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, el volumen o la composicion de los datos de entrenamiento, ni sobre el uso de tecnicas como RLHF o DPO. Kling 4.5 Preview es un modelo de pesos cerrados de caracter comercial y la documentacion disponible solo describe su comportamiento externo a traves de la API.

Las innovaciones documentadas son de producto y de flujo de trabajo, no de arquitectura: audio nativo sincronizado generado junto al vídeo, coherencia entre primer y último fotograma para diálogo con lip-sync, y el mecanismo de promocion bloqueada de borrador 480p a 1080p, que reutiliza exactamente la toma aceptada en lugar de regenerarla.

## Capacidades

- Generacion de vídeo a partir de texto (text-to-video) en resoluciones de 480p y 1080p.
- Generacion de vídeo a partir de imagen (image-to-video), incluyendo control por primer fotograma y por primer y último fotograma.
- Tomas unicas de 4 a 45 segundos de duracion, sin necesidad de encadenar clips.
- Audio nativo sincronizado con la imagen, incluido sin sobrecoste.
- Lip-sync de diálogo hablado entre fotogramas de referencia.
- Movimiento de camara controlable y seguimiento de sujetos (tracking) en escenas complejas.
- Seis relaciones de aspecto configurables, cubriendo formatos horizontales, verticales y de cine (21:9).
- Flujo de trabajo de borrador a final: iteracion a 480p y promocion posterior a 1080p de la toma elegida.
- Integracion mediante API REST y mediante servidor MCP remoto para uso como herramienta de agente.
- Capacidades de seguimiento de instrucciones y consistencia de personaje valoradas en la arena ciega (67 % en prompt following y consistencia).
- Soporte linguistico de los prompts en ingles, chino, japones y coreano.

## Casos de uso

- Produccion publicitaria con iteracion de alto volumen: generar cinco o diez variantes de una toma a 480p por 0,049 USD/s, seleccionar la mejor y promocionarla a 1080p con `draft_task_id`. El ahorro frente a generar todas las variantes directamente en 1080p se situa entre el 18,9 % y el 43,9 % segun el numero de tomas.
- Creacion de contenido vertical para redes sociales: la relacion 9:16 junto con tomas de hasta 45 segundos permite producir piezas completas sin montaje intermedio ni reescalado.
- Anuncios y trailers con audio nativo: al incluir audio sincronizado sin coste extra, se evita un paso separado de doblaje o de generacion musical para piezas cortas de menos de un minuto.
- Storyboards animados y previsualizacion de rodaje: usar la modalidad de primer y último fotograma para verificar transiciones entre planos y el lip-sync de un personaje antes de rodar.
- Pipelines de agentes y automatizacion: el servidor MCP remoto (`https://beatapi.io/mcp`) y el endpoint REST permiten que un agente solicite tomas como llamada a herramienta, con validacion HTTP 400 previa a la facturacion para no incurrir en costes por peticiones mal formadas.
- Prototipado de VFX y motion graphics: la arena ciega otorga un 76 % en motion y un 74 % en VFX, lo que lo hace apto para pruebas conceptuales de efectos antes de un render final en estudio.
- Generacion de material para documentales con toma fija: la consistencia de primer plano y movimiento mecanico controlado permite animar fotografias o ilustraciones historicas con audio ambiental integrado.

## Benchmarks y rendimiento

Arena ciega del 15 de diciembre de 2026, con 196.765 votos totales:

| Metrica | Resultado |
|---|---|
| Categoria animacion | Puesto 1 (1174 Elo) |
| Tasa de victoria | 72,7 % |
| Ventaja sobre HappyWan | +81 Elo |
| Motion | 76 % |
| VFX | 74 % |
| Acting | 69 % |
| Consistency | 67 % |
| Prompt following | 67 % |
| Realism | 61 % |

Comparativas directas (head-to-head):

| Rival | Resultado de Kling 4.5 Preview |
|---|---|
| HappyWan | 55 % |
| Seedance 2.5 | 65 % |
| MAGI-2 | 71 % |
| Kling 4.0 | 77 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos previos proceden de una arena comparativa de generacion de video, no de evaluaciones estandarizadas de texto o razonamiento.

Precios verificados en diciembre de 2026 en seis plataformas:

| Concepto | BeatAPI | Referencia oficial / fal.ai / Replicate |
|---|---|---|
| 1080p por segundo | 0,1576 USD | 0,197 USD (promocional) / 0,246 USD (lista) |
| 480p borrador por segundo | 0,049 USD | no disponible |
| Toma de 8 s en 1080p | 1,2608 USD | no disponible |
| Toma de 30 s en 1080p | 4,73 USD | no disponible |
| Toma de 45 s en 1080p | 7,09 USD | no disponible |

## Requisitos de hardware

- No aplica: el modelo es de pesos cerrados y solo se consume como servicio gestionado a traves de la API REST o del servidor MCP remoto. No hay inferencia local posible.
- VRAM estimada para inferencia: no disponible, al no distribuirse pesos.
- GPU recomendadas: no aplica; el calculo se ejecuta en la infraestructura del proveedor.
- Cabe en GPU de consumo: no, al no existir formato GGUF, cuantizaciones ni checkpoints descargables.
- Opciones de despliegue: `POST https://api.beatapi.io/v1/videos/tasks` (REST) y `https://beatapi.io/mcp` (MCP remoto). No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no se publican pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Si se documenta el comportamiento ante errores: la validacion devuelve HTTP 400 antes de facturar y las tareas fallidas se reembolsan al 100 % de forma automatica.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Duracion por toma | Resolucion maxima | Audio nativo | Precio 1080p/s | Rendimiento comparado |
|---|---|---|---|---|---|---|
| Kling 4.5 Preview | API cerrada (BeatAPI) | 4 a 45 s | 1080p | Si, incluido | 0,1576 USD | 1174 Elo, 72,7 % win rate |
| HappyWan | no disponible | no disponible | no disponible | no disponible | no disponible | 55 % frente a Kling 4.5 Preview; -81 Elo |
| Seedance 2.5 | no disponible | no disponible | no disponible | no disponible | no disponible | 65 % frente a Kling 4.5 Preview |
| Kling 4.0 | no disponible | no disponible | no disponible | no disponible | no disponible | 77 % frente a Kling 4.5 Preview |
| MAGI-2 | no disponible | no disponible | no disponible | no disponible | no disponible | 71 % frente a Kling 4.5 Preview |

La comparativa se limita al rendimiento relativo publicado en la arena ciega; no hay datos disponibles sobre parametros, ventana de contexto, licencias ni sobre los precios de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio `beatapi/Kling-4.5-Preview-API` no contiene pesos ni artefactos de entrenamiento: es unicamente material de integracion. Desplegar el modelo en local o auditarlo no es posible.
- La licencia MIT etiquetada en Hugging Face se refiere al repositorio de documentacion e integracion, no a un uso abierto de los pesos, que son de una empresa comercial y de acceso exclusivo por API.
- El estado es de vista previa («preview») con pesos cerrados, por lo que el comportamiento, la disponibilidad y los precios pueden cambiar sin previo aviso.
- La arena ciega con 196.765 votos es una evaluacion comparativa de formato estandarizado, no una validacion en dominios especializados; las puntuaciones mas bajas en realism (61 %) y en prompt following y consistencia (67 %) advierten de posibles desviaciones en escenas de alta fidelidad o de instrucciones muy detalladas.
- La ventana de promocion de borrador a 1080p se limita a 7 días: un borrador caducado obliga a regenerar la toma.
- El soporte linguistico de los prompts se documenta para en, zh, ja y ko; no se indica cobertura para castellano ni para otras lenguas.
- No se publica arquitectura ni parametros, lo que impide auditar el origen de los datos de entrenamiento o los sesgos incorporados.
- Todo el calculo ocurre en un servicio de terceros: el entorno eseno de la aplicacion debe asumir el envio de prompts e imagenes a la API de BeatAPI.
- Los precios (0,1576 USD/s en 1080p y 0,049 USD/s en 480p) corresponden a diciembre de 2026 y estan sujetos a variacion.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/beatapi/Kling-4.5-Preview-API
- Pagina y playground del modelo: https://beatapi.io/kling-4.5-api
- Pagina en chino: https://beatapi.io/zh/kling-4.5-api
- Pagina en japones: https://beatapi.io/ja/kling-4.5-api
- Pagina en coreano: https://beatapi.io/ko/kling-4.5-api
- Space interactivo (constructor de payloads, validador y calculadora de ROI): https://huggingface.co/spaces/beatapi/Kling-4.5-Preview-API-Studio
- Dataset de benchmarks y contratos de validacion: https://huggingface.co/datasets/beatapi/kling-4-5-api-benchmarks
- Dataset de 53 prompts con audio sincronizado: https://huggingface.co/datasets/karmen-beatapi/kling-4-5-prompts
- Space de MCP con Gradio: https://huggingface.co/spaces/karmen-beatapi/kling-4-5-mcp
- Referencia REST de Kling 4.5 Preview: https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview
- Guia de integracion MCP: https://beatapi.io/docs/integrations/mcp
- Agent Skill: https://beatapi.io/SKILL.md
- Blog: que es Kling 4.5 Preview: https://beatapi.io/blog/what-is-kling-4-5-preview
- Blog: precios y ROI del modo borrador: https://beatapi.io/blog/kling-4-5-api-pricing
- Blog: Kling 4.5 Preview frente a HappyWan: https://beatapi.io/blog/kling-4-5-preview-vs-happywan
- Blog: Kling 4.5 Preview frente a Seedance 2.5: https://beatapi.io/blog/kling-4-5-preview-vs-seedance-2-5
