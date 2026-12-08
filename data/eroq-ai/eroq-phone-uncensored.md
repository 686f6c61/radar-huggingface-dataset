# eroq-ai/eroq-phone-uncensored

## Resumen

Eroq Phone Uncensored es un modelo de generación de imágenes texto-a-imagen desarrollado por eroq-ai, orientado a producir fotografías con estética de foto amateur tomada con teléfono móvil: luz de flash directo, habitaciones cotidianas, selfies frente al espejo y piel sin retoque de estudio. El modelo se posiciona como una alternativa "sin censura" dentro de la política de uso aceptable del proveedor, y está etiquetado como no apto para todas las audiencias.

El repositorio de Hugging Face no contiene pesos: es únicamente una model card que documenta el acceso al modelo, que se ejecuta exclusivamente en la infraestructura de eroq a través de su estudio web o de su API. Por tanto, no es posible descargar, inspeccionar ni ejecutar el modelo localmente, y no se publican detalles de arquitectura, parámetros ni datos de entrenamiento.

La relevancia del modelo es limitada desde el punto de vista técnico-científico, ya que no hay artefactos reproducibles ni información de arquitectura. Su interés práctico reside en la API asíncrona de generación de imágenes y en las garantías de privacidad declaradas por el proveedor (modo privado sin retención de datos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible |
| Licencia | eroq-terms (licencia propia, enlace a https://eroq.ai/legal/terms) |
| Formato de pesos | no disponible (no se publican pesos; inferencia solo en la nube de eroq) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. La model card no especifica si se trata de un transformer de difusión (tipo U-Net o DiT), un modelo de flujo, o cualquier otra familia. Tampoco se detallan el número de parámetros, la resolución nativa de generación ni el esquema de atención.

Respecto al entrenamiento, la documentación indica únicamente que el modelo fue "entrenado hacia" la estética de foto amateur de teléfono móvil, con luz de flash, interiores cotidianos y piel realista. No se aportan cifras de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas. El sistema incluye una capa de reescritura de prompt que transforma el texto del usuario en una descripción de foto de teléfono antes de la generación.

## Capacidades

- Generación de imágenes texto-a-imagen con estética de fotografía amateur de móvil.
- Reescritura automática del prompt: el modelo interpreta la descripción del usuario y la reformula como una foto de teléfono, sin necesidad de vocabulario fotográfico.
- Formatos de imagen soportados: 1:1, 3:4, 4:3, 9:16 y 16:9.
- Generación de hasta 4 variantes ("takes") por ejecución, con un tiempo aproximado de 20 segundos por variante.
- Generación asíncrona mediante API: la llamada devuelve HTTP 202 con un job por variante y se consulta el estado por polling.
- Modo privado: con el parámetro `private: true` la imagen se devuelve una sola vez en línea, sin almacenamiento en eroq.
- Integración con agentes mediante servidor MCP remoto (compatible con Claude, Cursor y otros).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de audio o vídeo.

## Casos de uso

- Generación de contenido para redes sociales con estética auténtica: el modelo produce imágenes que simulan selfies, fotos de fiesta con flash o instantáneas de cafetería, útiles para marcas o creadores que buscan un look no publicitario.
- Pruebas de concepto en aplicaciones de mensajería o simulación de perfiles: la estética de foto de móvil permite generar imágenes de contexto realista para prototipos de producto.
- Creación de material editorial de ficción: ilustraciones para relatos o guiones que requieran escenas cotidianas con iluminación natural o de flash.
- Integración en pipelines automatizados mediante la API asíncrona: el esquema de jobs con polling y enlaces firmados permite encadenar generaciones en flujos backend sin bloqueo.
- Automatización dentro de agentes conversacionales: el servidor MCP remoto permite que asistentes como Claude o Cursor soliciten imágenes directamente durante una conversación.
- Generación con garantías de privacidad: el modo privado sin retención es adecuado para casos en los que el prompt o la imagen no deben almacenarse en servidores de terceros.
- Exploración creativa en el estudio web: la reescritura automática de prompt reduce la curva de aprendizaje para usuarios sin conocimientos de prompting fotográfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas como FID, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni se permite ejecución local).
- GPU recomendadas: no aplica; la inferencia se realiza exclusivamente en la infraestructura de eroq.
- Compatibilidad con GPU de consumo: no aplica, al no existir distribución de pesos.
- Opciones de despliegue: únicamente API REST de eroq (https://eroq.ai/v1/images/generations) y servidor MCP remoto. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 20 segundos por imagen, hasta 4 imágenes por ejecución, según la documentación del proveedor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de generación de imágenes, y las características del modelo (acceso solo en la nube, sin pesos públicos, sin datos de arquitectura) dificultan una comparación técnica rigurosa con alternativas de código abierto o con API pública.

## Limitaciones y advertencias

- No se publican pesos ni arquitectura: imposible auditar el modelo, reproducir resultados o desplegarlo en infraestructura propia.
- Contenido no apto para todas las audiencias: el modelo está etiquetado como "not-for-all-audiences" y genera contenido sin censura dentro de la política de uso aceptable del proveedor.
- Restricciones de licencia: la licencia eroq-terms es propia y no equivale a una licencia de código abierto; el uso comercial está sujeto a los términos de eroq.ai.
- Política de contenido: solo ficción; prohibido contenido con menores, personas reales identificables sin consentimiento o material ilegal. Las solicitudes que incumplen la política se rechazan antes de facturar.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir anatomías, manos o texturas inconsistentes; no se documentan métricas de fidelidad.
- Idiomas soportados no especificados: se desconoce si la reescritura de prompt funciona correctamente en castellano u otros idiomas distintos del inglés.
- Dependencia de proveedor: el acceso está ligado a la disponibilidad y a los términos cambiantes de la plataforma eroq.
- Fecha de creación del repositorio (2026-12-08) y ausencia de descargas o likes: no hay evidencia de adopción ni de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eroq-ai/eroq-phone-uncensored
- Estudio web: https://eroq.ai/studio/image
- Página del modelo: https://eroq.ai/models/eroq-phone-uncensored
- Documentación de la API: https://eroq.ai/docs
- Referencia de la API de imágenes: https://eroq.ai/docs/images
- Servidor MCP remoto: https://eroq.ai/mcp
- Términos de licencia: https://eroq.ai/legal/terms
- Política de uso aceptable: https://eroq.ai/legal/aup
- Panel de desarrolladores (API key): https://eroq.ai/dashboard/developers
