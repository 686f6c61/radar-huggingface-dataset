# acedatacloud/NanoBananaAPI

## Resumen

NanoBananaAPI es un repositorio de Hugging Face publicado por acedatacloud que documenta una integración de API para generación y edición de imágenes de texto a imagen. No se trata de un modelo con pesos publicados, sino de una guía de llamadas HTTP contra el servicio alojado en `api.acedata.cloud`, que expone endpoints para crear tareas de generación (`/nano-banana/images`) y consultar su estado (`/nano-banana/tasks`).

El repositorio está etiquetado como `text-to-image` con `inference: false`, lo que confirma que la inferencia no se ejecuta en Hugging Face sino en la infraestructura del proveedor. La model card describe casos de uso orientados a estudios de producto cuadrados y edición de un mismo objeto en varias escenas, con parámetros como `aspect_ratio`, `resolution` (1K), `count` y `action` (`generate` o `edit`).

La relevancia de esta ficha es limitada para evaluación técnica de modelos: no hay información sobre arquitectura, parámetros, datos de entrenamiento ni benchmarks. Lo que se documenta es una interfaz de API propietaria y de pago, con un modelo identificado como `nano-banana-2-lite` en el ejemplo de llamada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos ni artefactos de entrenamiento) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo subyacente. El repositorio es una integración de API: la model card indica explícitamente que "contains no model weights or training artifacts" y que la inferencia se ejecuta en `api.acedata.cloud`. Por tanto, no hay datos sobre tipo de red (difusión, transformer, híbrida), número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

La única información técnica operativa es la del contrato de la API: parámetros `model` (por ejemplo, `nano-banana-2-lite`), `aspect_ratio` (`1:1` en el ejemplo), `resolution` (`1K`), `count`, `action` (`generate` o `edit`), `prompt`, `image_urls` para edición y `async` para ejecución asíncrona con `task_id`.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image).
- Edición de imágenes existentes mediante `action: "edit"` y envío de la fuente en `image_urls`.
- Conservación de objetos, colores o texto indicados explícitamente en el prompt durante la edición.
- Generación por lotes controlada con el parámetro `count`.
- Control de relación de aspecto (`aspect_ratio`) y resolución (`resolution`, valor de ejemplo `1K`).
- Ejecución asíncrona con seguimiento de tareas mediante `task_id` y endpoint de recuperación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada más allá de la imagen a editar, audio ni modo thinking.

## Casos de uso

- Estudios de producto: generar una imagen cuadrada de un objeto (por ejemplo, una tetera esmaltada) sobre fondo de estudio con iluminación lateral, usando `aspect_ratio: "1:1"` y un prompt descriptivo. Adecuado para catálogos de e-commerce que necesitan imágenes consistentes.
- Edición de escenas de producto: mantener un mismo objeto y variar el entorno mediante `action: "edit"` con la imagen original en `image_urls`, indicando qué colores o textos deben permanecer sin cambios.
- Variaciones controladas para pruebas A/B: usar `count` para solicitar varias imágenes de comparación antes de fijar un conjunto definitivo, tal como recomienda la model card.
- Integración en pipelines asíncronos: encolar generaciones con `async: true`, guardar el `task_id` y consultar el estado con `/nano-banana/tasks` sin reenviar la generación, útil para backends que no pueden bloquear la petición.
- Automatización de contenido editorial: generar imágenes cuadradas para publicaciones o fichas de producto a partir de descripciones textuales, con control de resolución.
- Prototipado rápido de conceptos visuales: iterar sobre prompts y relaciones de aspecto antes de encargar producción fotográfica, usando el endpoint de generación con `count: 1` para comparaciones individuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la inferencia no se ejecuta localmente; corre en `api.acedata.cloud`).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no aplicable, al no distribuirse pesos.
- Opciones de despliegue: únicamente mediante la API HTTP del proveedor (`https://api.acedata.cloud/nano-banana/images` y `/nano-banana/tasks`), con autenticación por token Bearer (`ACEDATACLOUD_API_TOKEN`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El flujo es asíncrono: se crea una tarea y se consulta su estado repetidamente hasta obtener `response.data[].image_url`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, parámetros ni rendimiento que permitan una comparación técnica con otros modelos de generación de imágenes.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de entrenamiento; no es posible ejecutar el modelo localmente ni auditarlo.
- La licencia no está disponible, lo que impide evaluar restricciones de uso comercial.
- El servicio es de pago: la model card remite a la página de tarifas y advierte de consultar las tarifas actuales antes de enviar peticiones.
- Se requiere una clave de API de Ace Data Cloud; una clave restringida necesita permisos sobre `/nano-banana/images` y `/nano-banana/tasks`.
- El resultado puede diferir del ejemplo mostrado en la model card.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones de idioma.
- El identificador del modelo en el ejemplo es `nano-banana-2-lite`, pero no se detallan sus versiones ni diferencias respecto a otras variantes.
- La fecha de creación del repositorio (2026-12-08) y su nula tracción (0 descargas, 0 likes) no permiten validar su madurez ni soporte a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/NanoBananaAPI
- Guía de integración de la API: https://platform.acedata.cloud/documents/nano-banana-images-integration
- Consola de aplicaciones y claves: https://platform.acedata.cloud/console/applications
- Tarifas del servicio: https://platform.acedata.cloud/services/44fa6ed2-1ad1-4c7e-a8bd-30002728c0d1?tab=pricing
- Flujos adicionales (repositorio GitHub): https://github.com/AceDataCloud/Skills/blob/main/skills/nano-banana-image/SKILL.md
- Imagen de ejemplo: https://cdn.acedata.cloud/assets/examples/nanobanana/1d0160b4-93f9-4229-8926-ea9ef0bed336-34b3dc2195e8.png
