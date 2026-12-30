# gikyapi-ai/ai-lip-sync-api

## Resumen

`gikyapi-ai/ai-lip-sync-api` no es un modelo de pesos abiertos, sino un repositorio de integración y documentación para un servicio REST de pago por uso llamado `ai-lip-sync`, accesible a través de la plataforma Giky API. El servicio resuelve la tarea de sincronización labial y generación de vídeo de avatar parlante (image-to-video / video-to-video), exponiendo un contrato unificado `POST /v1/tasks` compartido con otras 54 referencias de la plataforma.

El repositorio publica tarifas en vivo (0,0429 USD/s y 0,1929 USD/s en el tier `default`), créditos gratuitos iniciales (20), y clientes oficiales para CLI, JavaScript/TypeScript, Python, nodo de ComfyUI, nodo de n8n y servidor MCP alojado para Claude y Cursor. Es relevante para desarrolladores que necesitan integrar lip-sync en pipelines de vídeo generativo sin gestionar GPU ni pesos, aunque no existe información sobre la arquitectura interna del modelo subyacente.

No se dispone de datos sobre arquitectura, parámetros, longitud de contexto, cuantizaciones ni idiomas del modelo que ejecuta el servicio. Toda la información disponible describe la capa de API, precios e integraciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (servicio API; no se publican pesos ni arquitectura) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia del repositorio de integración) |
| Formato de pesos | No disponible (no se distribuyen pesos; acceso vía REST API) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo subyacente: ni tipo de red (difusión, transformer, híbrido), ni número de parámetros, ni volumen o composición de los datos de entrenamiento, ni si se emplearon técnicas de alineación como RLHF o DPO.

La única información técnica disponible es de nivel de integración: el servicio se invoca mediante una única llamada HTTP `POST https://gikyapi.com/v1/tasks` con un campo `model` igual a `ai-lip-sync` y un objeto `input` que incluye, en el ejemplo proporcionado, un campo `prompt`. La tarea declarada en los metadatos es `image-to-video`, y las operaciones facturables listadas son `video-to-video` en dos niveles tarifarios distintos.

## Capacidades

- Sincronización labial (lip-sync) sobre vídeo o imagen, orientada a avatares parlantes.
- Generación de vídeo a partir de imagen (pipeline `image-to-video`).
- Operación `video-to-video` documentada en la tabla de tarifas.
- Integración con ComfyUI mediante el nodo oficial `comfyui-gikyapi`.
- Integración con n8n mediante el paquete `n8n-nodes-gikyapi`.
- Servidor MCP alojado compatible con Claude y Cursor.
- Clientes oficiales en CLI (`npx giky-cli`), JavaScript/TypeScript (`npm install gikyapi`) y Python (`pip install gikyapi`).
- Contrato de API unificado con otras 54 referencias de la plataforma (vídeo, imagen, 3D y música).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de avatares parlantes para marketing: a partir de una imagen y un audio o prompt, el servicio produce un vídeo con movimiento labial sincronizado, lo que evita contratar rodaje y permite iterar creatividades a coste variable medido por segundo de vídeo.
- Doblaje y localización de vídeo: la operación `video-to-video` permite re-sincronizar el movimiento de labios de un vídeo original con una nueva pista de audio, útil para doblar contenido a otros idiomas manteniendo la coherencia visual.
- Automatización de publicación en redes sociales: mediante el paquete `n8n-nodes-gikyapi` se puede encadenar un flujo de trabajo que reciba texto, genere audio y lo convierta en vídeo de avatar sin intervención manual.
- Producción de contenido en ComfyUI: el nodo `comfyui-gikyapi` permite insertar la tarea de lip-sync en grafos de nodos más amplios que combinen generación de imagen, audio y postprocesado.
- Asistentes de vídeo para agentes LLM: el servidor MCP alojado deja invocar la generación de avatar desde Claude o Cursor como una herramienta adicional dentro de un flujo agentico.
- Prototipado con coste inicial cero: con 20 créditos de bienvenida se puede validar la calidad del servicio en las operaciones disponibles antes de comprometer presupuesto de producción.
- Enrutado de peticiones multi-modelo: al compartir el contrato `POST /v1/tasks` con 55 modelos, un backend puede alternar entre lip-sync y otros generadores de vídeo, imagen o música sin cambiar de capa de cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas objetivas de calidad (FID, LSE-C, LSE-D u otras habituales en lip-sync), ni latencias, ni comparaciones cuantitativas con modelos alternativos.

La única referencia numérica publicada son las tarifas: 0,0429 USD por segundo y 0,1929 USD por segundo en el tier `default` para la operación `video-to-video`. No se especifica qué diferencia a ambos niveles ni a qué operación corresponde cada uno en términos de calidad o resolución.

## Requisitos de hardware

- VRAM para inferencia: no aplica en cliente; el cómputo se ejecuta en la infraestructura de Giky API.
- GPU recomendadas: no disponible por parte del proveedor; el usuario no necesita GPU.
- Ejecución en GPU de consumo: innecesaria, ya que el servicio es remoto.
- Despliegue: no es un modelo desplegable localmente. La integración se realiza por REST (`POST /v1/tasks`), CLI, SDK de JavaScript/TypeScript, SDK de Python, ComfyUI, n8n o MCP. No se dispone de pesos en GGUF, safetensors ni otros formatos para ejecución local con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Requisito mínimo del cliente: conexión a internet, una clave de API (`GIKY_API_KEY`) y crédito disponible en la cuenta.

## Comparativa con modelos similares

No se dispone de información sobre el modelo concreto que ejecuta el servicio, por lo que no es posible comparar parámetros, contexto, calidad ni licencia del modelo subyacente frente a alternativas como Wav2Lip, SadTalker, LivePortrait o MuseTalk. La comparación útil se limita al modo de consumo:

| Criterio | gikyapi-ai/ai-lip-sync-api | Modelos open weights de lip-sync (p. ej. Wav2Lip, LivePortrait) |
|---|---|---|
| Distribución | API REST de pago por segundo | Pesos descargables |
| Licencia | MIT para el repositorio de integración; términos del servicio para el API | Variable según proyecto (MIT, Apache-2.0, licencias de investigación) |
| Cómputo | En servidor del proveedor | En GPU propia |
| Coste | 0,0429 USD/s y 0,1929 USD/s según nivel | Coste de GPU y mantenimiento |
| Arquitectura | No disponible | Publicada en cada proyecto |
| Integraciones listas | ComfyUI, n8n, MCP, SDK JS/Python, CLI | Depende del proyecto |

## Limitaciones y advertencias

- No se publica la identidad ni la arquitectura del modelo subyacente, lo que impide auditar su origen, sus datos de entrenamiento y sus posibles sesgos.
- No hay información sobre sesgos demográficos, de género o étnicos en la generación de avatares; en lip-sync estos sesgos suelen aparecer en la fidelidad de la reconstrucción facial según el tipo de rostro.
- Riesgo de artefactos y alucinación visual: el servicio no reporta métricas de calidad ni límites de longitud de audio o vídeo, por lo que la fidelidad de la sincronización a distintos ritmos de habla debe validarse empíricamente.
- Idiomas soportados: no disponibles, así que debe comprobarse el comportamiento con fonemas no latinos.
- Restricciones de uso: la licencia MIT del repositorio cubre los archivos de integración, no los términos de servicio del API, que no se detallan en la información disponible.
- Uso comercial sujeto al contrato de Giky API; no se especifica política de uso aceptable.
- La facturación es por segundo de vídeo generado, por lo que vídeos largos tienen coste proporcional (0,1929 USD/s implica unos 11,6 USD por minuto en el nivel superior).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gikyapi-ai/ai-lip-sync-api
- Página del modelo y playground: https://gikyapi.com/models/ai-lip-sync/
- Catálogo completo de modelos: https://gikyapi.com/models/
- Nodo oficial de ComfyUI: https://registry.comfy.org/nodes/comfyui-gikyapi
- Nodo de n8n: https://www.npmjs.com/package/n8n-nodes-gikyapi
- Documentación del servidor MCP: https://gikyapi.com/docs/mcp/
- Workspace público de Postman: https://www.postman.com/ningmeng8517-7869712/workspace/giky-api-unified-ai-image-video-music-api/overview
