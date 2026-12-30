# beatapi/Seedance-2.6-API

## Resumen

Seedance 2.6 y Seedance 2.6 Flash son modelos de generacion de video multimodal desarrollados por ByteDance que convierten texto, imagenes, videos y audio en clips de 4 a 30 segundos con audio nativo sincronizado. La variante principal (`seedance-2.6`) alcanza resolucion 4K nativa y admite hasta 50 referencias multimodales simultaneas (30 imagenes, 10 videos y 10 archivos de audio); la variante Flash (`seedance-2.6-flash`) prioriza coste y latencia sobre fidelidad maxima.

Se trata de modelos de pesos cerrados sometidos a licencia comercial propietaria, sin checkpoints publicos en `.safetensors` ni artefactos de entrenamiento. El repositorio de Hugging Face `beatapi/Seedance-2.6-API` no contiene pesos: es una guia de integracion REST mantenida por BeatAPI con un subconjunto OpenAPI 3.1, configuraciones de cliente MCP remoto y documentacion de precios. Ambas variantes se consumen mediante un unico endpoint de pago por uso (`POST https://api.beatapi.io/v1/videos/tasks`) y un servidor MCP alojado en `https://beatapi.io/mcp`.

Es relevante ahora porque la generacion de video con audio nativo y referencias multimodales multiples deja de ser experimental y pasa a ofrecerse como API con validacion de pago previo (HTTP 400 con coste 0), reembolsos automaticos del 100 % en tareas fallidas y operaciones de edicion y extension sobre video existente (`task_type: "edit"` y `"extend"`). El anuncio de la version 2.6 se produjo en el keynote FORCE de Volcengine del 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion de video multimodal, pesos cerrados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, chino, japones y coreano |
| Licencia | MIT declarada en el repositorio para la documentacion de integracion; los modelos tienen pesos cerrados y licencia comercial propietaria |
| Formato de pesos | No disponible (sin checkpoints publicos; solo JSON de configuracion OpenAPI y MCP) |

Parametros adicionales relevantes del servicio:

| Parametro | Valor |
|---|---|
| Duracion de clip | 4 a 30 segundos |
| Resolucion maxima | 4K nativa en `seedance-2.6` |
| Relaciones de aspecto | 16:9, `adaptive` |
| Referencias multimodales | Hasta 50 (30 imagenes, 10 videos, 10 audios) |
| Audio | Generacion nativa de audio sincronizado (`generate_audio: true`) |
| Modos de tarea | Generacion, `edit`, `extend` |
| Endpoint | `POST https://api.beatapi.io/v1/videos/tasks` |
| MCP | `https://beatapi.io/mcp` |

## Arquitectura y entrenamiento

No se ha publicado informacion tecnica sobre la arquitectura interna, el numero de parametros, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de alineacion como RLHF o DPO. La model card del repositorio se limita a describir capacidades de servicio: generacion de video condicionada por texto, imagen, video y audio, con hasta 50 referencias multimodales combinadas y audio nativo sincronizado.

Las innovaciones destacables documentadas son de nivel de producto y no de arquitectura: soporte de cuatro modalidades de entrada en una misma peticion, extension de video por continuidad (devolviendo solo el clip nuevo con duracion de extension de 4 a 30 segundos), edicion que preserva la duracion y relacion de aspecto del video original, validacion de la peticion antes de facturar con respuesta HTTP 400 a coste cero, idempotencia mediante cabecera `Idempotency-Key` y reembolso automatico del 100 % en tareas fallidas.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video condicionada por imagen (image-to-video).
- Transformacion de video existente (video-to-video), con edicion (`edit`) y extension (`extend`).
- Audio nativo sincronizado con la imagen, generado en la misma peticion.
- Entrada multimodal combinada: hasta 30 imagenes, 10 videos y 10 audios como referencias en una sola tarea.
- Mastering a 4K nativa en la variante `seedance-2.6`.
- Clips de 4 a 30 segundos con relaciones de aspecto configurables.
- Integracion mediante API REST y MCP remoto para uso como herramienta de agentes.
- Soporte multilingue en ingles, chino, japones y coreano para las instrucciones.
- Consistencia multi-plano en composiciones largas segun los ejemplos de lanzamiento del propio proveedor.

## Casos de uso

- Produccion publicitaria automatizada: generar piezas de 8 a 30 segundos en 4K con audio sincronizado a partir de un guion, usando varias imagenes de producto como referencias para mantener coherencia de marca entre planos.
- Prototipado rapido de storyboards: convertir un guion de escenas en clips de 4 a 8 segundos a 720p o 1080p antes de comprometer presupuesto de rodaje, empleando `edit` para ajustar plano a plano sin regenerar la pieza completa.
- Extension de material rodado: dado un plano existente, usar `extend` para prolongar la accion por tramos de 4 a 30 segundos manteniendo la gradacion filmica, util en postproduccion publicitaria y de documental.
- Creacion de contenido editorial en redes: generar clips cortos con relacion de aspecto adaptativa (`aspect_ratio: "adaptive"`) y audio nativo para formatos verticales y horizontales a partir de la misma peticion base.
- Agentes autonomos con MCP: integrar el servidor MCP remoto en un agente que reciba una solicitud en lenguaje natural, construya la peticion de video, sondee el estado de la tarea y entregue el clip final, con idempotencia para evitar duplicados en reintentos.
- Localizacion multilingue de campañas: generar variantes de un mismo clip con instrucciones en ingles, chino, japones o coreano para mercados asiaticos a partir de las mismas referencias visuales.
- Preproduccion de videoclips y piezas musicales: usar hasta 10 archivos de audio como referencia para condicionar el ritmo y generar imagen sincronizada con la pista.
- Validacion de costes en pipelines de CI: aprovechar la validacion HTTP 400 sin facturacion y el calculador de costes del Space `beatapi/Seedance-2.6-API-Studio` para comprobar contratos de peticion antes de disparar generaciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible: son modelos de generacion de video y el repositorio solo incluye un grafico de radar Elo interno de seis ejes, adaptado del keynote FORCE de Volcengine, sin cifras numericas recuperables en el texto proporcionado.

| Dato | Disponibilidad |
|---|---|
| Benchmarks academicos | No disponible |
| Elo interno (seis ejes) | Grafico publicado por el proveedor, sin valores numericos en el texto del repositorio |
| Contratos de peticion y reglas de validacion | Publicados en el dataset `beatapi/seedance-2-6-api-benchmarks` |
| Precios por nivel | Publicados en `beatapi.io/seedance-2.6-api` con un 20 % de descuento de lanzamiento |

## Requisitos de hardware

- VRAM estimada para inferencia local: no disponible. Los modelos tienen pesos cerrados y no se distribuyen checkpoints, por lo que no existe inferencia local posible.
- GPU recomendadas: no aplica en local; el servicio se ejecuta en la infraestructura del proveedor y se consume por red.
- Ejecucion en GPU de consumo: no aplica, es un servicio gestionado.
- Opciones de despliegue: unicamente API REST (`POST https://api.beatapi.io/v1/videos/tasks`), sondeo del estado en `GET /v1/tasks/{id}` y servidor MCP remoto (`https://beatapi.io/mcp`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la documentacion sondea la tarea hasta 120 veces con pausa de un segundo con la finalidad de cubrir tareas de hasta ese orden de duracion, lo que indica procesos de generacion por lotes de minutos, sin cifras oficiales de latencia o throughput publicadas.

## Comparativa con modelos similares

| Modelo | Desarrollador | Pesos abiertos | Duracion | Audio nativo | Resolucion maxima | Referencias multimodales | Licencia de servicio |
|---|---|---|---|---|---|---|---|
| Seedance 2.6 | ByteDance | No | 4 a 30 s | Si | 4K nativa | Hasta 50 (30 img, 10 vid, 10 aud) | Comercial propietaria, via API |
| Seedance 2.6 Flash | ByteDance | No | 4 a 30 s | Si | No especificada en la informacion disponible | No especificado | Comercial propietaria, via API |
| Otras alternativas de generacion de video | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos sobre modelos competidores de la misma categoria, por lo que no se puede completar una comparativa cuantitativa con cifras de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Ausencia total de pesos: el repositorio no contiene `.safetensors` ni ningun artefacto de entrenamiento; no es posible inspeccionar, ajustar ni ejecutar el modelo en entorno propio.
- Dependencia de un proveedor intermedio: el acceso se ofrece a traves de BeatAPI y no de una plataforma oficial de ByteDance, con lo que la disponibilidad, el precio y los limites dependen de ese intermediario.
- La licencia MIT del repositorio cubre unicamente la documentacion y los archivos de configuracion OpenAPI y MCP, no los modelos subyacentes, cuyo uso comercial se rige por las condiciones del servicio de pago por uso.
- Sesgos conocidos: no documentados en la informacion disponible. Como modelo generativo de video cabe esperar los sesgos propios de sus datos de entrenamiento, que no se han publicado.
- Riesgo de alucinacion visual y de incoherencia temporal en clips largos y con referencias multiples; la consistencia multi-plano se presenta a partir de ejemplos del proveedor y no de metricas publicas.
- Cobertura de idiomas limitada a ingles, chino, japones y coreano en las instrucciones; no se especifica soporte de castellano.
- La generacion `edit` deja de aceptar `duration` y obliga a omitir `aspect_ratio` o usar `adaptive`; la generacion `extend` devuelve exclusivamente el clip nuevo, no la pieza completa, lo que exige recomponer en el cliente.
- La facturacion depende de un flujo asincrono con sondeo; los fallos se reembolsan al 100 %, pero es necesario implementar la logica de reintento y el uso de `Idempotency-Key` para evitar cargos duplicados.
- No se publican garantias de latencia, disponibilidad ni limites de tasa en la informacion disponible.

## Enlaces

- Repositorio de Hugging Face: [beatapi/Seedance-2.6-API](https://huggingface.co/beatapi/Seedance-2.6-API)
- Pagina del servicio y precios: [https://beatapi.io/seedance-2.6-api](https://beatapi.io/seedance-2.6-api)
- Referencia de API Seedance 2.6: [https://beatapi.io/docs/api-reference/video-api/seedance-2-6](https://beatapi.io/docs/api-reference/video-api/seedance-2-6)
- Documentacion Seedance 2.6 Flash: [https://beatapi.io/docs/api-reference/video-api/seedance-2-6-flash](https://beatapi.io/docs/api-reference/video-api/seedance-2-6-flash)
- Space con constructor de payload, validador y calculadora de costes: [https://huggingface.co/spaces/beatapi/Seedance-2.6-API-Studio](https://huggingface.co/spaces/beatapi/Seedance-2.6-API-Studio)
- Dataset de contratos de peticion y precios: [https://huggingface.co/datasets/beatapi/seedance-2-6-api-benchmarks](https://huggingface.co/datasets/beatapi/seedance-2-6-api-benchmarks)
- Panel de claves API: [https://beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys)
- Servidor MCP remoto: [https://beatapi.io/mcp](https://beatapi.io/mcp)
- Archivos incluidos en el repositorio: `openapi_seedance_2_6.json` y `mcp_config.json`
- Ejemplos audiovisuales de lanzamiento: [searching-for-jet-li.webm](https://cdn.beatapi.io/blog/what-is-seedance-2-6/searching-for-jet-li.webm) y [cike-now.webm](https://cdn.beatapi.io/blog/what-is-seedance-2-6/cike-now.webm)
- Grafico Elo de seis ejes: [elo-radar-en-1536x1024.webp](https://cdn.beatapi.io/blog/what-is-seedance-2-6/elo-radar-en-1536x1024.webp)
- Diagrama de facturacion por video de referencia: [reference-video-billing-1536x1024.webp](https://cdn.beatapi.io/blog/seedance-2-6-api-pricing/reference-video-billing-1536x1024.webp)
