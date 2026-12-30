# gikyapi-ai/happy-wan-api

## Resumen

Happy Wan, publicado en Hugging Face bajo el identificador `gikyapi-ai/happy-wan-api`, no es un modelo de pesos abiertos, sino un punto de entrada (repositorio de metadatos) a un servicio de generación de vídeo a partir de texto e imagen ofrecido como API de pago por uso por Giky API. El repositorio actúa como documentación para desarrolladores: expone el contrato unificado `POST /v1/tasks`, que comparten 55 modelos de vídeo, imagen, 3D y música de la misma plataforma.

La tarea declarada en el pipeline es `text-to-video` y la única operación con tarifa pública documentada es `image-to-video` en calidad 1080p a 0,3806 USD por segundo generado. La relevancia del proyecto es de integración: ofrece conectores oficiales para ComfyUI, n8n, Claude/Cursor (servidor MCP alojado), CLI y SDK de Python y JavaScript, de modo que el modelo se consume como servicio gestionado en lugar de desplegarse localmente.

No se publican arquitectura, número de parámetros, longitud de contexto ni datos de entrenamiento del modelo subyacente ("Happy Wan"). El repositorio se distribuye con licencia MIT y fue creado el 30 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (servicio API propietario; no se publican pesos) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (no se ofrecen pesos cuantizables) |
| Idiomas soportados | No disponible (los prompts se envían como texto libre) |
| Licencia | MIT (según la etiqueta del repositorio) |
| Formato de pesos | No disponible; el acceso es vía REST API (`POST /v1/tasks`), no mediante archivos safetensors o GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo subyacente (transformer de difusión, DiT, híbrido u otra), el volumen de datos de entrenamiento, su composición ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card no incluye ningún detalle técnico del modelo en sí.

Lo que sí describe el repositorio es la capa de servicio: un contrato HTTP único `POST /v1/tasks` con autenticación mediante `Authorization: Bearer $GIKY_API_KEY` y un cuerpo JSON con los campos `model` e `input.prompt`. Se ofrecen 20 créditos gratuitos iniciales. Las integraciones documentadas son: CLI (`npx giky-cli generate --model happy-wan --prompt "..."`), SDK de JavaScript/TypeScript (`npm install gikyapi`), SDK de Python (`pip install gikyapi`), nodo oficial de ComfyUI (`comfyui-gikyapi`, distribuido vía ComfyUI Manager/Registry), nodo comunitario de n8n (`n8n-nodes-gikyapi`) y un servidor MCP alojado para Claude y Cursor.

## Capacidades

- Generación de vídeo a partir de texto (`text-to-video`), según la etiqueta de pipeline del repositorio.
- Generación de vídeo a partir de imagen (`image-to-video`) en resolución 1080p, única operación con tarifa publicada.
- Consumo como servicio gestionado por API REST con contrato único compartido con otros 54 modelos de la plataforma.
- Integración en flujos de trabajo nodo a nodo mediante ComfyUI y n8n.
- Integración en asistentes y entornos de desarrollo vía servidor MCP alojado (Claude, Cursor).
- Uso programático desde Python y JavaScript/TypeScript mediante SDK oficiales.
- No disponible: soporte de tool calling, capacidades de agente, razonamiento multi-paso, salida de audio, modo de razonamiento explícito o cualquier capacidad multimodal distinta de la generación de vídeo.

## Casos de uso

- Generación de anuncios cortos de producto: se envía un prompt descriptivo o una imagen del producto a la operación `image-to-video` en 1080p y se obtiene un plano comercial; el coste es predecible (0,3806 USD por segundo), lo que permite presupuestar campañas por pieza generada.
- Creación de material para redes sociales a escala: el endpoint unificado permite generar clips desde un pipeline de contenido y automatizar la cola de trabajos con n8n, sin gestionar GPU propia.
- Prototipado rápido de vídeo en ComfyUI: artistas y diseñadores pueden encadenar el nodo `comfyui-gikyapi` con otros nodos de imagen y audio dentro de un grafo existente.
- Generación asistida desde el editor: el servidor MCP alojado permite lanzar generaciones de vídeo desde Claude o Cursor como parte de una conversación de desarrollo, útil para producir clips de demostración de una aplicación.
- Automatización de marketing en flujos low-code: con el nodo de n8n se puede disparar la generación de vídeo a partir de eventos (por ejemplo, la publicación de un nuevo artículo o el alta de un producto) y almacenar el resultado.
- Evaluación comparativa de modelos de vídeo: al compartir el mismo contrato `POST /v1/tasks` con 55 modelos, un equipo puede cambiar el campo `model` y comparar resultados entre proveedores sin reescribir la integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere GPU local: el modelo se consume únicamente como API gestionada, por lo que el hardware mínimo es cualquier máquina con conectividad HTTPS (el cliente ejecuta una petición `POST /v1/tasks`).
- VRAM estimada para inferencia: no disponible; la inferencia ocurre en la infraestructura del proveedor.
- GPU recomendadas: no aplica para el usuario final.
- Compatibilidad con GPU de consumo: no aplica; no hay pesos publicados para ejecución local.
- Opciones de despliegue: cliente REST propio, CLI `giky-cli`, SDK de Python (`pip install gikyapi`), SDK de JavaScript (`npm install gikyapi`), nodo de ComfyUI (`comfyui-gikyapi`), nodo de n8n (`n8n-nodes-gikyapi`) y servidor MCP alojado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos.
- Latencia y throughput: no disponibles en la información proporcionada. El consumo de créditos se factura por segundo de vídeo generado en 1080p (0,3806 USD/segundo).

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resolución/tarifa | Licencia | Datos técnicos públicos |
|---|---|---|---|---|
| Happy Wan (`gikyapi-ai/happy-wan-api`) | API de pago por uso | 1080p, 0,3806 USD/s en image-to-video | MIT (repositorio de integración) | No disponibles |
| Otros modelos de la plataforma Giky API (55 en total) | API de pago por uso, mismo contrato `POST /v1/tasks` | Tarifas por modelo en el catálogo | No especificada por modelo | No disponibles en el repositorio |
| Modelos abiertos de text-to-video (p. ej. familias open source de vídeo) | Descarga de pesos y despliegue propio | Depende del modelo | Variable según modelo | Parámetros y contexto publicados |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Happy Wan con alternativas de la misma categoría (text-to-video e image-to-video).

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código del modelo: es una ficha de integración comercial. La etiqueta de licencia MIT se aplica al contenido del repositorio, no necesariamente al modelo subyacente ni a las salidas, cuyas condiciones de uso dependen del acuerdo de servicio de Giky API.
- No hay información pública sobre sesgos, calidad de generación, fidelidad al prompt ni tasa de artefactos; no es posible evaluar riesgos de alucinación visual sin pruebas propias.
- La única operación con tarifa documentada es `image-to-video` en 1080p; la operación `text-to-video`, pese a ser el `pipeline_tag`, no tiene precio publicado en la model card.
- Al ser una API de pago por uso facturada por segundo de vídeo, el coste escala linealmente con la duración generada y con el número de iteraciones de prueba y error; conviene fijar presupuesto y límites de uso.
- Los créditos de inicio (20) son limitados y no hay información sobre cuotas de concurrencia, límites de tamaño de prompt ni plazos de entrega de cada tarea.
- Como servicio de terceros, los prompts e imágenes enviados salen de la infraestructura del cliente; no se detallan políticas de retención de datos.
- No hay información sobre idiomas soportados explícitamente, ni sobre restricciones geográficas de acceso.

## Enlaces

- Hugging Face: https://huggingface.co/gikyapi-ai/happy-wan-api
- Página del modelo, playground y precios: https://gikyapi.com/models/happy-wan/
- Catálogo completo de modelos: https://gikyapi.com/models/
- Nodo oficial de ComfyUI: https://registry.comfy.org/nodes/comfyui-gikyapi
- Nodo de n8n: https://www.npmjs.com/package/n8n-nodes-gikyapi
- Servidor MCP alojado (Claude / Cursor): https://gikyapi.com/docs/mcp/
- Workspace público de Postman: https://www.postman.com/ningmeng8517-7869712/workspace/giky-api-unified-ai-image-video-music-api/overview
