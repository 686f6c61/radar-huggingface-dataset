# acedatacloud/FluxAPI

## Resumen

FluxAPI no es un modelo de pesos abiertos, sino un repositorio de Hugging Face que documenta la integración con una API alojada de generación de imágenes basada en la familia Flux. El autor del repositorio es acedatacloud, y la inferencia real se ejecuta en `api.acedata.cloud`; el repositorio del Hub solo contiene ejemplos de llamada y no incluye pesos ni artefactos de entrenamiento. Está etiquetado con el pipeline `text-to-image` y los tags `image-generation`, `api` y `text-to-image`.

El propósito del repositorio es servir de punto de entrada para desarrolladores que quieran generar imágenes mediante peticiones HTTP a la API de Ace Data Cloud, usando modelos de la familia Flux (el ejemplo de la model card emplea `flux-dev`). El flujo es asíncrono: se envía una petición de generación, se recibe un `task_id` y se consulta el estado de la tarea hasta obtener la URL de la imagen resultante.

La relevancia de esta ficha es acotada: al no publicarse pesos, arquitectura, datos de entrenamiento ni benchmarks, la mayor parte de las especificaciones técnicas de la familia Flux no están disponibles en la información proporcionada. Lo que sí se documenta es la interfaz de acceso, los parámetros de la petición y el flujo de trabajo asíncrono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; la inferencia se realiza vía API) |

Parámetros adicionales de la interfaz documentada:

| Parametro de API | Valor |
|---|---|
| Endpoint de generación | `https://api.acedata.cloud/flux/images` |
| Endpoint de consulta | `https://api.acedata.cloud/flux/tasks` |
| Modelo de ejemplo | `flux-dev` |
| Tamaño de salida | `size` (ejemplo: `1024x1024`) |
| Número de resultados | `count` |
| Modo asíncrono | `async: true` |
| Autenticación | `Authorization: Bearer <ACEDATACLOUD_API_TOKEN>` |
| Permisos de clave restringida | `/flux/images` y `/flux/tasks` |
| Campo de salida | `response.data[].image_url` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo subyacente en la información disponible. La model card menciona únicamente el modelo `flux-dev` como ejemplo de uso, sin detallar si se trata de un transformer de difusión, un modelo de flujo o una variante híbrida, ni el número de parámetros, la composición del dataset de entrenamiento o si se aplicaron técnicas de alineación como RLHF o DPO.

Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal u otras optimizaciones. El repositorio se limita a describir la capa de integración HTTP: envío de la petición de generación, gestión de tareas asíncronas mediante `task_id` y recuperación del resultado. Cualquier detalle sobre el entrenamiento o la arquitectura interna de Flux debe consultarse en las fuentes oficiales del modelo, que no se incluyen en la información proporcionada.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante peticiones HTTP a la API.
- Control de las dimensiones de salida mediante el parámetro `size` (el ejemplo usa `1024x1024`).
- Generación de múltiples resultados por petición mediante el parámetro `count`.
- Ejecución asíncrona: la petición devuelve un `task_id` y el resultado se consulta posteriormente.
- Consulta repetible del estado de una tarea con el mismo `task_id`, sin necesidad de reenviar la generación.
- La model card menciona que la edición de imágenes y la generación de vídeo usan sus propios modelos y campos, aunque no se detallan en este repositorio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni procesamiento de audio.

## Casos de uso

- Generación de imágenes de producto: el ejemplo de la model card ("A carved wooden pear on a charcoal plinth, single warm rim light, close-up product photography") ilustra el uso para crear fotografías de producto con iluminación controlada, variando una frase de iluminación cada vez para comparar resultados.
- Estudios de iluminación: la model card propone explícitamente generar un estudio de iluminación sobre un lienzo cuadrado fijo y cambiar una frase de iluminación por iteración, lo que resulta útil para explorar variaciones visuales de forma sistemática.
- Prototipado rápido de assets gráficos: integración en pipelines de desarrollo mediante llamadas `curl` o HTTP para generar imágenes de prueba sin gestionar infraestructura de GPU propia.
- Automatización de flujos creativos: el patrón asíncrono (envío, sondeo de `task_id`, recuperación de `image_url`) permite encolar generaciones por lotes en un backend sin bloquear la petición del cliente.
- Integración en aplicaciones de terceros: cualquier aplicación que necesite generación de imágenes puede delegar en la API usando una clave restringida a los endpoints `/flux/images` y `/flux/tasks`.
- Generación por lotes con múltiples variantes: el parámetro `count` permite solicitar varias imágenes por petición, útil para selección creativa o pruebas A/B de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score u otras), ni datos de latencia o throughput de la API.

## Requisitos de hardware

- No se requiere hardware local para la inferencia: la ejecución se realiza en `api.acedata.cloud`.
- No se dispone de estimaciones de VRAM, GPU recomendadas ni requisitos de memoria, ya que no se publican pesos ni detalles de despliegue.
- No aplican opciones de despliegue local como vLLM, llama.cpp, Ollama o TGI, al tratarse de un servicio API y no de un modelo con pesos distribuidos.
- No se documentan latencias ni throughput de la API en la información proporcionada. El flujo es asíncrono, por lo que el tiempo total depende de la cola y del procesamiento del servicio.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto, rendimiento ni licencia de este servicio, y no se identifican alternativas comparables dentro de la documentación facilitada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de entrenamiento: es únicamente una guía de integración con una API externa.
- La licencia no está disponible, por lo que no puede confirmarse si el uso comercial está permitido; debe verificarse con el proveedor antes de usarlo en producción.
- El servicio depende de la disponibilidad y de las políticas de Ace Data Cloud; no es un modelo autohospedado ni reproducible localmente.
- Se requiere una clave de API y el consumo está sujeto a las tarifas vigentes del proveedor, que la model card recomienda consultar antes de enviar peticiones.
- El flujo asíncrono exige conservar el `task_id` para consultar el progreso; la model card advierte de no reenviar la generación para comprobar el estado.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones de idioma del modelo subyacente.
- Un error en la respuesta final indica que la generación ha fallado; conviene conservar el `task_id` para reanudar o reportar el fallo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/FluxAPI
- Guía de integración de Flux (inglés y chino): https://platform.acedata.cloud/documents/flux-images-integration
- Consola de aplicaciones de Ace Data Cloud: https://platform.acedata.cloud/console/applications
- Tarifas de Flux: https://platform.acedata.cloud/services/e8ebe055-429a-48e9-9d34-5089eae5fd89?tab=pricing
- Flujos de trabajo adicionales (repositorio de skills): https://github.com/AceDataCloud/Skills/blob/main/skills/flux-image/SKILL.md
- Imagen de ejemplo de la model card: https://cdn.acedata.cloud/assets/examples/flux/5456c749-3bbb-4f10-9eb8-cfbcac297500-d0ef60485f73.jpg
