# beatapi/HappyWan-API

## Resumen

HappyWan y HappyWan Prime son dos variantes de los modelos comerciales de generacion de video de Alibaba (Wan 4.0), accesibles exclusivamente mediante API REST y servidor MCP remoto a traves de BeatAPI. Generan clips de 4 a 45 segundos con audio nativo sincronizado (dialogo, efectos de sonido y musica) en resoluciones de 480p, 720p y 1080p, e incorporan edicion y extension de video sobre material existente.

El modelo destaca por combinar generacion de video multi-plano, condicionamiento multimodal (imagenes, videos y pistas de audio de referencia) y audio nativo sin coste adicional en una unica pasarela asincrona. Es relevante porque cubre un nicho intermedio que otros modelos no atienden: duraciones largas (hasta 45 s) con coherencia de plano y sincronizacion labial, a precios por segundo mas bajos que la tarifa oficial de Alibaba.

Importante: se trata de modelos de pesos cerrados. Este repositorio de Hugging Face no contiene checkpoints `.safetensors` ni artefactos de entrenamiento, solo guias de integracion REST, un subconjunto OpenAPI 3.1 y configuraciones de cliente MCP. La arquitectura, el numero de parametros y los datos de entrenamiento no son publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo propietario, pesos cerrados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo inferencia via API; no se distribuyen pesos) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja), coreano (ko) |
| Licencia | MIT (aplicable al repositorio de integracion; los modelos subyacentes son comerciales) |
| Formato de pesos | No disponible; no se publican pesos (.safetensors ausente). El repo contiene `openapi_happywan.json` y `mcp_config.json` |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna de Wan 4.0 (tipo de transformer, mecanismo de atencion, estrategia de generacion de audio nativo o composicion del dataset de entrenamiento). La model card se limita a describir capacidades de producto y tarifas.

Lo unico verificable tecnicamente es la interfaz: una API REST asincrona con `POST /v1/videos/tasks` (cabecera `Idempotency-Key` y validacion previa sin coste que devuelve HTTP 400 ante payload invalidos), polling mediante `GET /v1/tasks/{id}` cada 8 segundos, reembolso del 100 % en tareas fallidas o moderadas, y URLs de video disponibles al menos 72 horas. Ambas variantes comparten contrato de peticion y se diferencian por fidelidad y precio; `happywan-prime` anade mejor continuidad de camara, lip-sync de dialogo y fisicas complejas.

## Capacidades

- Texto a video: generacion de clips de 4 a 45 segundos en 480p, 720p y 1080p.
- Imagen a video: condicionamiento con imagenes de referencia para consistencia multi-plano.
- Video a video: edicion y extension de metraje existente (operaciones `edit` y `extend`).
- Acondicionamiento multimodal: imagenes, videos y pistas de audio de referencia adicionales.
- Audio nativo sincronizado: dialogo, paisajes sonoros ambientales y efectos de sonido en una sola pasada, sin recargo adicional.
- Generacion multi-plano con coherencia narrativa (multi-shot storytelling).
- Integracion con agentes y herramientas: servidor MCP remoto (`https://beatapi.io/mcp`) y contratos OpenAPI para tool calling.
- Soporte linguistico en en, zh, ja y ko segun las etiquetas del modelo.

## Casos de uso

- Publicidad final a 1080p: `happywan-prime` ofrece lip-sync y continuidad de camara mas estricta, adecuado para anuncios con dialogo y fisicas complejas; coste de referencia de 1,6944 USD por clip de 8 s a 1080p.
- Iteracion rapida de storyboards: `happywan` en 480p a 0,0353 USD/s permite prototipar planos y guiones antes de promocionar a resolucion final.
- Contenido para redes sociales: clips cortos de 4 a 45 s con audio ambiental y musical generado en la misma pasada, sin pipeline de posproduccion adicional.
- Extension de metraje existente: encadenar operaciones `extend` sobre grabaciones para ampliar duracion sin regenerar el plano original.
- Edicion de video asistida por prompt: corregir o reemplazar elementos de un clip con operacion `edit`, manteniendo consistencia gracias a las referencias multimodales.
- Pipelines de agentes generativos: orquestar generacion de video desde un agente mediante el servidor MCP remoto o llamadas REST asincronas con idempotencia.
- Creacion de contenido multilingue para mercados asiaticos: generacion con dialogo en chino, japones o coreano dentro de las marcas de idioma declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

No aplica inferencia local: el modelo es de pesos cerrados y solo se sirve via API gestionada. No hay pesos que desplegar con vLLM, llama.cpp, Ollama o TGI.

- VRAM estimada: no disponible (no existe ejecucion local).
- GPU recomendadas: no aplica; el computo ocurre en la infraestructura de BeatAPI/Alibaba.
- Ejecucion en consumer GPU: no es posible.
- Despliegue: cliente REST (`POST https://api.beatapi.io/v1/videos/tasks`) o cliente MCP remoto (`https://beatapi.io/mcp`).
- Latencia y throughput: no disponibles; la generacion es asincrona y requiere polling cada 8 segundos segun la documentacion.

## Comparativa con modelos similares

Todos los modelos comparados son de pesos cerrados, accesibles solo via API, con condiciones y metricas de calidad no verificables publicamente.

| Modelo | Duracion maxima | Resolucion maxima | Audio nativo | Precio de referencia (8 s, 720p) | Licencia |
|---|---|---|---|---|---|
| HappyWan (Standard) | 45 s | 1080p | Si, sin recargo | 0,5648 USD (0,0706 USD/s) | MIT (repo); modelo comercial |
| HappyWan Prime | 45 s | 1080p | Si, sin recargo | 0,8472 USD (0,1059 USD/s) | MIT (repo); modelo comercial |
| Muse Video 2 (`muse-video-2`) | No disponible | 720p (minimo de coste) | No disponible | 0,08 USD (0,01 USD/s) | No disponible |
| Seedance 2.6 (`seedance-2.6`) | No disponible | 4K nativo | No disponible | No disponible | No disponible |
| Kling 4.5 Preview (`kling-v4.5-preview`) | No disponible | 1080p (desde draft 480p) | No disponible | No disponible | No disponible |
| PixVerse V7 (`pixverse-v7`) | 60 s | 2K | No disponible | No disponible | No disponible |

Criterio de seleccion segun la documentacion del autor: Muse Video 2 para minimizar coste en borradores 720p (7x mas barato), Seedance 2.6 para masterizacion 4K nativa, Kling 4.5 Preview para flujo draft 480p a 1080p con movimiento bloqueado, y PixVerse V7 para clips de 60 s con marcas temporales de 0,1 s.

## Limitaciones y advertencias

- Pesos cerrados: no se puede inspeccionar, fine-tunear ni autoalojar el modelo; depende al 100 % del proveedor.
- Repositorio engañoso en cuanto a su naturaleza: no contiene modelo alguno, solo material de integracion. Cualquier uso requiere cuenta y clave en BeatAPI.
- Topologia de precios: los importes son tarifas verificadas segun el autor a fecha de diciembre de 2026; pueden cambiar sin aviso.
- Cobertura idiomatica limitada a en, zh, ja y ko; espanol no aparece entre los idiomas declarados.
- Riesgo de alucinacion no medible: no hay benchmarks ni evaluaciones publicadas sobre fidelidad visual, sincronizacion de audio o adherencia al prompt.
- Filtrado y moderacion: las tareas moderadas se reembolsan, pero las politicas de contenido no estan detalladas.
- Retencion: las URLs de video caducan a las 72 horas como minimo, por lo que en produccion es obligatorio descargar y almacenar los resultados.
- Licencia MIT confusa: aplica al contenido del repositorio, no a un derecho de uso sobre los modelos Wan 4.0 subyacentes.
- No existe garantia de disponibilidad ni SLA publicado en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/HappyWan-API
- HappyWan API: https://beatapi.io/happywan-api
- Prompts de HappyWan: https://beatapi.io/happywan-prompts
- Referencia de la API: https://beatapi.io/docs/api-reference/video-api/happywan
- Guia y ejemplos: https://happywanapi.app/
- Demo MCP Studio: https://huggingface.co/spaces/beatapi/HappyWan-API-MCP-Studio
- Servidor MCP: https://huggingface.co/spaces/beatapi/HappyWan-MCP-Server
- Dataset de prompts: https://huggingface.co/datasets/beatapi/happywan-prompts
- Muse Video 2 API: https://beatapi.io/muse-video-2-api
- Seedance 2.6 API: https://beatapi.io/seedance-2.6-api
- Kling 4.5 Preview API: https://beatapi.io/kling-4.5-api
- PixVerse V7 API: https://beatapi.io/pixverse-v7-api
