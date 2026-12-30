# gikyapi-ai/minimax-h3-api

## Resumen

`gikyapi-ai/minimax-h3-api` no es un repositorio de pesos de un modelo, sino una ficha de integracion en Hugging Face que documenta el acceso mediante API REST de pago al modelo de generacion de video MiniMax H3 (tambien comercializado como Hailuo). Lo publica el usuario `gikyapi-ai` el 30 de diciembre de 2026, con pipeline declarado `text-to-video`, licencia MIT y cero descargas y cero likes en el momento de la consulta.

El documento describe el contrato unificado `POST /v1/tasks` del proveedor Giky API, que agrupa 55 modelos de video, imagen, 3D y musica bajo una misma interfaz. Para `minimax-h3` solo se documenta una operacion: `text-to-video` en tier `768p`, tarifada a 0,0620 USD por segundo de video generado, con 20 creditos gratuitos de inicio.

Su relevancia es de tipo operativo mas que tecnico: ofrece a desarrolladores una via de consumo del modelo sin infraestructura propia, con SDK para JavaScript/TypeScript y Python, nodos para ComfyUI y n8n, CLI y un servidor MCP alojado para herramientas tipo Claude o Cursor. No se publica informacion sobre arquitectura, parametros ni pesos del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio documenta una API, no la arquitectura del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (segun metadatos del repositorio) |
| Formato de pesos | no disponible; la distribucion es mediante API REST, no hay ficheros de pesos |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura de MiniMax H3 en la documentacion disponible: no hay datos sobre si emplea un transformer de difusion, un modelo de video jerarquico u otra topologia, ni sobre el numero de parametros o la resolucion nativa del espacio latente. El unico dato tecnico explotable es el nivel de salida ofrecido en la API, `768p`.

Tampoco hay informacion sobre el corpus de entrenamiento, el numero de tokens o clips empleados, la presencia de tecnicas de ajuste por preferencias o las innovaciones tecnicas del modelo. El repositorio se limita a describir el envoltorio de acceso: un endpoint unico `POST /v1/tasks` con autenticacion `Bearer`, un campo `model` con valor `minimax-h3` y un objeto `input` con al menos el campo `prompt`.

## Capacidades

- Generacion de video a partir de texto (`text-to-video`) en resolucion 768p, con un prompt textual como unica entrada documentada.
- Acceso al modelo como servicio gestionado mediante API REST con autenticacion por token.
- Integracion con ComfyUI mediante el nodo `comfyui-gikyapi`, publicado en el registro oficial de nodos de ComfyUI.
- Integracion con n8n mediante el paquete `n8n-nodes-gikyapi`, orientado a automatizaciones de flujo de trabajo.
- Acceso desde linea de comandos con `npx giky-cli generate --model minimax-h3 --prompt "..."`.
- SDK para JavaScript/TypeScript (`npm install gikyapi`) y para Python (`pip install gikyapi`).
- Servidor MCP alojado para uso desde clientes compatibles como Claude o Cursor.
- Contrato de tarea unico compartido entre 55 modelos de la plataforma, lo que facilita cambiar de modelo sin reescribir el cliente.
- Capacidades adicionales como imagen a video, control de camara, audio, edicion o generacion multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de piezas de video publicitario: con un unico `POST /v1/tasks` y un prompt en el campo `input`, se obtiene un clip 768p sin aprovisionar GPU; el coste por segundo (0,0620 USD/s) permite estimar el presupuesto antes de escalar.
- Generacion de clips de apoyo en un pipeline de contenidos: el SDK de Python se puede llamar desde un script que recorra una lista de prompts y guarde los resultados, evaluando coste por iteracion sin infraestructura persistente.
- Automatizacion en n8n: el nodo `n8n-nodes-gikyapi` permite disparar generaciones cuando entra un nuevo registro en una base de datos, un formulario o un evento de CRM, y encadenar el resultado con pasos de publicacion.
- Flujos de trabajo con ComfyUI: el nodo oficial encaja en grafos donde la salida de video se combina con pasos de upscaling, interpolacion o composicion previos y posteriores.
- Asistentes con herramientas via MCP: un cliente compatible con MCP puede invocar generacion de video como una tool mas, util para asistentes internos de marketing que producen storyboards o clips de prueba bajo demanda.
- Pruebas de concepto con presupuesto acotado: los 20 creditos gratuitos de inicio permiten validar la calidad 768p antes de comprometer una tarifa de 0,0620 USD por segundo.
- Seleccion de proveedor en una arquitectura multi-modelo: al compartir el mismo contrato de tareas que los otros 54 modelos de la plataforma, el campo `model` se puede conmutar para comparar resultados sin tocar el resto del codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia local: no aplica; el modelo se consume como API gestionada y no se distribuyen pesos.
- GPU recomendadas: no se indica hardware del lado del cliente ni del servidor.
- Compatibilidad con GPU de consumo: no relevante, al no haber inferencia local.
- Opciones de despliegue: cliente HTTP contra `https://gikyapi.com/v1/tasks`, SDK de JavaScript/TypeScript y Python, `giky-cli` via `npx`, nodo de ComfyUI, nodo de n8n y servidor MCP alojado.
- Latencia y throughput: no disponibles; no se publican tiempos de generacion ni limites de concurrencia en la informacion proporcionada.
- Coste de explotacion: 0,0620 USD por segundo de video en tier 768p, con 20 creditos de inicio.

## Comparativa con modelos similares

| Modelo / servicio | Tipo de acceso | Resolucion documentada | Precio | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| MiniMax H3 via Giky API | API REST de pago | 768p | 0,0620 USD/s | MIT (repositorio) | No |
| Otros modelos de Giky API (54 restantes) | API REST de pago | no disponible | no disponible | no disponible | No |
| Otros sistemas text-to-video open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a senalar la posicion del servicio dentro del catalogo de la propia plataforma. Conviene advertir de que la licencia MIT declarada en el repositorio cubre la documentacion y los ejemplos, no los derechos sobre el modelo ni sobre los videos generados, que no se detallan.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia: es documentacion de una API comercial. No permite ejecucion local, ajuste fino ni auditoria del modelo.
- El repositorio no tiene descargas ni likes y se publico el 30 de diciembre de 2026; no hay historial ni evidencia de uso independiente.
- Sesgos: no disponible; no se publica ninguna evaluacion de sesgos demograficos, culturales o esteticos del modelo.
- Riesgo de alucinacion: no documentado; en modelos text-to-video se manifiesta tipicamente como incoherencias fisicas o temporales, pero no hay datos especificos de MiniMax H3.
- Idioma: el campo de idiomas no esta disponible; no hay confirmacion de que los prompts en castellano se comporten igual que en ingles.
- Licencia: el MIT del repositorio no cubre claramente el uso comercial de las salidas ni los terminos del servicio de Giky API; es necesario revisar las condiciones del proveedor antes de un despliegue en produccion.
- Dependencia de terceros: la disponibilidad, el precio de 0,0620 USD/s y el limite de 768p dependen de Giky API y pueden cambiar sin aviso; conviene abstraer el cliente en produccion.
- Solo se documenta `text-to-video` en 768p; el resto de operaciones y tiers no aparecen en la informacion disponible.
- No hay datos de latencia, tasa de exito ni limites de concurrencia, lo que impide dimensionar un servicio con SLA.

## Enlaces

- Hugging Face: https://huggingface.co/gikyapi-ai/minimax-h3-api
- Playground, esquema y precios: https://gikyapi.com/models/minimax-h3/
- Catalogo de los 55 modelos: https://gikyapi.com/models/
- Nodo oficial de ComfyUI: https://registry.comfy.org/nodes/comfyui-gikyapi
- Nodo comunitario de n8n: https://www.npmjs.com/package/n8n-nodes-gikyapi
- Servidor MCP alojado (Claude, Cursor): https://gikyapi.com/docs/mcp/
- Workspace publico de Postman: https://www.postman.com/ningmeng8517-7869712/workspace/giky-api-unified-ai-image-video-music-api/overview
