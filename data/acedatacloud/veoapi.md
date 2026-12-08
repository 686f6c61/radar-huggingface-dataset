# acedatacloud/VeoAPI

## Resumen

VeoAPI es un repositorio de Hugging Face mantenido por acedatacloud que no contiene pesos de modelo, sino la documentación y los ejemplos de llamada de una API alojada de generación de vídeo a partir de texto. El servicio subyacente es Veo, un modelo de text-to-video accesible a través de los endpoints `api.acedata.cloud/veo/videos` y `api.acedata.cloud/veo/tasks`, con gestión asíncrona de tareas mediante `task_id`. El repositorio actúa, por tanto, como punto de entrada y guía de integración, no como distribución de un modelo abierto.

La API permite generar clips en formato panorámico a partir de un prompt, así como conectar un fotograma inicial y otro final mediante un movimiento de cámara, además de flujos con imágenes de referencia ("ingredients") y upscaling de vídeos ya generados. El identificador de modelo que aparece en los ejemplos es `veo31-fast`, lo que sugiere una variante optimizada en latencia de la familia Veo versión 3.1.

Es relevante para desarrolladores que necesitan capacidades de generación de vídeo sin infraestructura propia: toda la inferencia se ejecuta en los servidores del proveedor y el acceso se factura por uso mediante claves de API. La ficha refleja únicamente lo que la model card expone; los detalles de arquitectura, entrenamiento y pesos no están publicados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; no se distribuyen pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos ni artefactos de entrenamiento) |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura interna de Veo en este repositorio. La model card indica explícitamente que el Hub aloja únicamente ejemplos de llamada y que "contains no model weights or training artifacts". La inferencia se ejecuta en `api.acedata.cloud`, gestionada por Ace Data Cloud como integración de terceros sobre el modelo Veo.

Tampoco se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO). Lo único observable desde la documentación son los modos de operación expuestos por la API: `text2video` para clips a partir de prompt, flujos de primer fotograma, de primer y último fotograma, de "ingredients" con conjuntos de referencia distintos, y upscaling sobre un vídeo ya generado. El identificador `veo31-fast` sugiere una variante de baja latencia dentro de la familia Veo 3.1, pero no se aportan especificaciones técnicas que lo confirmen.

## Capacidades

- Generación de vídeo a partir de texto (`text2video`) con relación de aspecto configurable, por ejemplo `16:9` panorámico.
- Generación condicionada por primer fotograma: se parte de una imagen inicial y el modelo anima la escena.
- Generación con primer y último fotograma: conecta dos imágenes mediante un movimiento de cámara especificado en el prompt.
- Flujos con "ingredients": aceptan conjuntos de imágenes de referencia distintos según el flujo elegido.
- Upscaling de vídeo: se parte del vídeo devuelto por una generación completada para aumentar su resolución.
- Ejecución asíncrona: la petición devuelve un `task_id` que se consulta repetidamente en `/veo/tasks` hasta obtener `response.data[].video_url`.
- Control de acceso mediante clave de API con permisos restringibles a `/veo/videos` y `/veo/tasks`.
- No se documentan capacidades de audio, tool calling, agentes ni multilingüismo en la información disponible.

## Casos de uso

- Prototipado rápido de vídeo publicitario: enviar un prompt descriptivo a `text2video` con `aspect_ratio: "16:9"` y recuperar el clip vía `task_id` para incrustarlo en una landing o en una campaña, sin necesidad de GPU propia.
- Animación de storyboards: usar el flujo de primer fotograma para convertir un frame clave de un guion gráfico en un clip animado que muestre el movimiento previsto de la escena.
- Transiciones controladas entre planos: emplear el flujo de primer y último fotograma para generar un movimiento de cámara que una dos imágenes concretas, útil en montajes y presentaciones de producto.
- Composición con referencias visuales: utilizar los flujos de "ingredients" para mantener la coherencia de un personaje u objeto a partir de varias imágenes de referencia.
- Mejora de resolución de material generado: encadenar una generación completada con el paso de upscaling para obtener una versión de mayor calidad antes de publicarla.
- Integración en pipelines automatizados: orquestar las llamadas asíncronas desde un backend que cree la tarea, sondee `/veo/tasks` y almacene la URL final, con gestión de errores y reintentos a partir del `task_id` conservado.
- Generación de material de demostración para documentación técnica o cursos, a partir de prompts que describan planos de establecimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere hardware local: la inferencia se ejecuta en `api.acedata.cloud`.
- No aplican estimaciones de VRAM, GPU recomendadas ni compatibilidad con GPU de consumo, al no distribuirse pesos.
- El despliegue se realiza mediante llamadas HTTP a los endpoints `/veo/videos` y `/veo/tasks` con autenticación `Bearer`.
- No se documentan latencia ni throughput del servicio; el patrón es asíncrono con sondeo del `task_id`, y la model card advierte de que no debe reenviarse la generación para comprobar el progreso.
- El coste se rige por las tarifas publicadas en la página de precios del proveedor, que la model card recomienda consultar antes de enviar peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeoAPI (acedatacloud) | no disponible | no disponible | no disponible | no disponible | API alojada vía Ace Data Cloud |
| Alternativas de text-to-video de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa técnica con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de entrenamiento: no es posible ejecutar el modelo en local ni auditarlo.
- No se publica licencia, lo que impide determinar las condiciones de uso comercial del servicio y de los vídeos generados; debe consultarse al proveedor.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas del modelo subyacente.
- La generación es asíncrona y puede fallar: un error en la respuesta final indica fallo de generación, y la model card recomienda conservar el `task_id` para reanudar o reportar.
- Las claves de API restringidas deben incluir permisos para `/veo/videos` y `/veo/tasks`; una configuración incorrecta provoca errores de autorización.
- El ejemplo de la model card advierte de que la misma petición puede producir resultados distintos, por lo que la reproducibilidad exacta no está garantizada.
- El coste es variable según las tarifas del proveedor y debe verificarse antes de enviar peticiones; no hay precios fijados en el repositorio.
- Dependencia de un proveedor externo: la disponibilidad, latencia y límites de uso quedan sujetos a Ace Data Cloud y al servicio Veo subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/VeoAPI
- Guía de integración de la API (inglés y chino): https://platform.acedata.cloud/documents/veo-videos-integration
- Consola de aplicaciones y claves de API: https://platform.acedata.cloud/console/applications
- Tarifas actuales de Veo: https://platform.acedata.cloud/services/73cd74ba-a1bd-4a12-8df6-11d64c38df14?tab=pricing
- Flujos adicionales (repositorio Skills): https://github.com/AceDataCloud/Skills/blob/main/skills/veo-video/SKILL.md
- Ejemplo de vídeo grabado: https://cdn.acedata.cloud/assets/examples/veo/f5389ec0-2eb5-4212-b4a8-04b513b0129a-0b0c3113d691.mp4
- Endpoint de generación: https://api.acedata.cloud/veo/videos
- Endpoint de consulta de tareas: https://api.acedata.cloud/veo/tasks
