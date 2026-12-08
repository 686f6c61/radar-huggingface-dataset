# acedatacloud/GrokVideoAPI

## Resumen

GrokVideoAPI es un repositorio de Hugging Face publicado por acedatacloud que no contiene pesos de modelo, sino ejemplos de invocación de un servicio de generación de vídeo por API. El endpoint subyacente (`api.acedata.cloud`) expone los modelos denominados `grok-imagine-video-1.5-fast:reverse` y `grok-imagine-video-1.5:official`, orientados a text-to-video y a animación de una imagen fija manteniendo un primer fotograma reconocible. El repositorio actúa, por tanto, como documentación de integración y no como artefacto de inferencia local: la model card indica explícitamente que no incluye pesos ni material de entrenamiento.

La relevancia del recurso es práctica: muestra el contrato HTTP (creación de tarea asíncrona, sondeo mediante `task_id` y recuperación de la URL del vídeo en `response.data[].video_url`) para integrar generación de vídeo en un pipeline propio. El modelo rápido admite peticiones solo de texto, mientras que la variante `official` exige una `image_url`, lo que delimita dos flujos distintos: síntesis desde descripción y animación de imagen existente.

No se dispone de información sobre arquitectura, número de parámetros, longitud de contexto, datos de entrenamiento ni licencia del modelo subyacente. Toda la documentación disponible se centra en el uso del servicio, los parámetros de la petición (`resolution`, `duration`, `aspect_ratio`, `prompt`) y el flujo de autenticación mediante clave de API.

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
| Formato de pesos | no disponible (el repositorio no contiene pesos; solo ejemplos de llamada a API) |

Parámetros adicionales del servicio, según la model card:

| Parametro de API | Valor |
|---|---|
| Modelos expuestos | `grok-imagine-video-1.5-fast:reverse`, `grok-imagine-video-1.5:official` |
| Modalidad | text-to-video (fast) e image-to-video (official, requiere `image_url`) |
| Resoluciones | 480p (en el ejemplo; no se documentan otras) |
| Duracion | en segundos (ejemplo: 6) |
| Relacion de aspecto | configurable (ejemplo: 16:9) |
| Ejecucion | asincrona (`async: true`), sondeo por `task_id` |
| Endpoints | `/grok/videos` (creacion), `/grok/tasks` (consulta) |
| Inferencia local | no (inference: false) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo subyacente: la model card no describe si se trata de un transformer de difusión, un modelo híbrido o cualquier otra familia, ni detalla número de parámetros, tokens de entrenamiento, composición del dataset o técnicas de alineación como RLHF o DPO. El repositorio de Hugging Face es únicamente una envoltura documental de la API de Ace Data Cloud y no incluye artefactos de entrenamiento ni configuración de inferencia.

La única información técnica operativa es la del contrato de servicio: generación asíncrona con identificador de tarea reutilizable para consultar el progreso, separación entre creación y recuperación del resultado, y dos modos de entrada (texto puro frente a texto más imagen de referencia). La variante `fast` se presenta como la adecuada para el flujo solo de texto, mientras que la variante `official` exige una imagen y está pensada para animar un fotograma existente conservándolo como primer fotograma.

## Capacidades

- Generación de vídeo a partir de una descripción textual compacta de la escena (text-to-video) mediante el modelo `grok-imagine-video-1.5-fast:reverse`.
- Animación de una imagen fija conservando un primer fotograma reconocible (image-to-video) mediante `grok-imagine-video-1.5:official`, que requiere el parámetro `image_url`.
- Control de duración del clip en segundos y de la relación de aspecto para adaptar la composición a una pantalla concreta.
- Selección de resolución en la petición (el ejemplo documenta 480p).
- Ejecución asíncrona con seguimiento de estado mediante `task_id`, apta para trabajos de larga duración.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, audio, ni soporte multilingüe explícito.

## Casos de uso

- Prototipado rápido de clips publicitarios: a partir de una descripción breve de plano (por ejemplo, "una cometa amarilla se eleva sobre una cresta herbosa, plano general estático, luz natural") se obtiene un vídeo de pocos segundos con relación de aspecto 16:9, adecuado para validar un concepto antes de una producción mayor.
- Animación de material gráfico existente: usando la variante `official` con `image_url`, un equipo de marketing puede animar un fotograma clave de una campaña manteniendo la identidad visual del primer fotograma, lo que reduce el trabajo de postproducción.
- Generación de fondos y transiciones para vídeo editorial: clips cortos en 480p que sirven como material de relleno o transición en piezas más largas, con control de duración para encajar en la línea de tiempo.
- Integración en herramientas internas de creación de contenido: el flujo asíncrono con `task_id` permite encolar generaciones desde un panel propio y consultar el resultado sin bloquear la interfaz, recuperando la URL final del vídeo.
- Pruebas A/B de creatividades: generar variantes de un mismo plano cambiando el prompt o la relación de aspecto para comparar respuestas de audiencia con coste bajo por iteración.
- Automatización de contenido para redes sociales: producción de clips verticales u horizontales ajustando `aspect_ratio` y `duration` según el formato de destino, con recuperación programática de la URL del vídeo para su publicación.
- Evaluación de proveedores de vídeo generativo: el repositorio sirve como referencia para comparar latencia, calidad y coste frente a otras APIs antes de comprometerse con un proveedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia local: el repositorio declara `inference: false` y no contiene pesos, por lo que no requiere VRAM ni GPU propia.
- El cómputo se ejecuta en `api.acedata.cloud`; el cliente solo necesita conectividad HTTP y una clave de API de Ace Data Cloud.
- No se documentan GPU recomendadas, latencia ni throughput del servicio.
- El despliegue consiste en llamadas REST a `/grok/videos` y `/grok/tasks`; no se contemplan vLLM, llama.cpp, Ollama ni TGI.
- La clave de API debe tener permisos sobre `/grok/videos` y `/grok/tasks`; las claves restringidas sin esos permisos fallarán.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, parámetros, contexto ni rendimiento que permitan una comparación rigurosa con alternativas de text-to-video.

## Limitaciones y advertencias

- El repositorio no contiene el modelo: es documentación de una API de terceros. Cualquier uso implica depender del servicio de Ace Data Cloud y de sus condiciones.
- La licencia no está disponible, por lo que no puede confirmarse el régimen de uso comercial del servicio ni de los vídeos generados.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas del modelo subyacente.
- El ejemplo documenta únicamente 480p; no se confirma la disponibilidad de resoluciones superiores.
- La variante `official` exige `image_url`; usarla sin imagen provocará un error de petición.
- El flujo es asíncrono: hay que conservar el `task_id` para consultar el estado y no reenviar la generación para comprobar el progreso, según advierte la propia model card.
- Los resultados son no deterministas: la model card indica que la misma petición puede producir un resultado distinto.
- Antes de usar el servicio conviene revisar las tarifas vigentes publicadas por el proveedor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/GrokVideoAPI
- Ejemplo de vídeo grabado: https://cdn.acedata.cloud/c8cbf53aa0.mp4
- Guía de integración de Grok Video: https://platform.acedata.cloud/documents/grok-videos-integration
- Consola de aplicaciones de Ace Data Cloud: https://platform.acedata.cloud/console/applications
- Tarifas de Grok Video: https://platform.acedata.cloud/services/cbfe0ade-0b4e-4c42-83f4-3e2d5b429545?tab=pricing
- Flujos adicionales (repositorio Skills): https://github.com/AceDataCloud/Skills/blob/main/skills/grok-video/SKILL.md
