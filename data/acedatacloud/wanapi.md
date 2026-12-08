# acedatacloud/WanAPI

## Resumen

WanAPI es un repositorio de Hugging Face mantenido por acedatacloud que no contiene pesos de modelo, sino la documentación y los ejemplos de integración para acceder vía API al modelo de generación de vídeo Wan 3, servido en `api.acedata.cloud`. El repositorio actúa como punto de entrada para desarrolladores que quieren generar clips cortos a partir de texto o coreografiar transiciones entre dos fotogramas de referencia sin desplegar infraestructura propia.

El modelo subyacente, Wan 3, acepta prompts textuales y produce secuencias de vídeo de entre 2 y 30 segundos (o duración automática con el valor `-1`), con resolución configurable (por ejemplo 720P), relación de aspecto ajustable y audio opcional. También admite composición guiada por referencias, incluyendo entradas de tipo `first_frame` y `last_frame` para transiciones.

La relevancia de este repositorio es operativa: no es un modelo descargable, sino una capa de acceso gestionada. Cualquier evaluación técnica del modelo debe hacerse contra la API, ya que el Hub no aloja artefactos de entrenamiento ni pesos. La licencia, los idiomas y las especificaciones internas del modelo no están publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (inferencia gestionada en la nube) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de Wan 3 en la documentación disponible. El repositorio de Hugging Face es explícitamente una integración de API: el propio README indica que «contains no model weights or training artifacts», por lo que no hay detalles sobre tipo de transformer, mecanismo de atención, componentes de difusión o arquitectura híbrida.

Tampoco hay datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información técnica operativa es la interfaz de inferencia: parámetros `prompt`, `duration`, `resolution`, `ratio`, `audio`, `async` y `model` (con el identificador `wan3.0-video`), además del soporte de entradas `media` con tipos `first_frame`, `last_frame` y tipos de referencia para composición guiada.

## Capacidades

- Generación de vídeo texto-a-vídeo a partir de un prompt descriptivo.
- Transiciones entre dos fotogramas: se envían dos entradas `media` con tipos `first_frame` y `last_frame`.
- Composición guiada por referencias mediante tipos de media de referencia en una petición separada.
- Control de duración entre 2 y 30 segundos, o duración automática con `-1`.
- Selección de resolución (por ejemplo `720P`) y relación de aspecto (por ejemplo `16:9`).
- Generación de audio opcional en el clip (`audio: true`).
- Ejecución asíncrona con `task_id` y consulta de estado mediante el endpoint `/wan/tasks`.
- Integración vía API HTTP con autenticación por bearer token.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Prototipado rápido de vídeo generativo: un equipo puede validar ideas de clips de 5 segundos con `duration: 5` y `resolution: 720P` sin montar GPUs, usando solo una clave de API y una petición `curl`.
- Generación de transiciones en postproducción: enviando dos fotogramas como `first_frame` y `last_frame`, se obtiene una interpolación coreografiada útil para animar storyboards o secuencias entre planos fijos.
- Creación de contenido para redes sociales: clips cortos con relación de aspecto `16:9` o vertical y audio opcional, generados por lotes mediante llamadas asíncronas y recuperación de la URL CDN del resultado.
- Automatización de pipelines de marketing: integración del endpoint `/wan/videos` en un orquestador que lanza tareas asíncronas y sondea `/wan/tasks` hasta obtener el vídeo, permitiendo generar variantes de un anuncio a partir de distintos prompts.
- Generación de material de previsualización en estudios de animación: uso de referencias visuales para mantener coherencia entre fotogramas clave antes de pasar a producción manual.
- Pruebas de concepto en investigación de vídeo generativo: comparación de resultados entre prompts, duraciones y resoluciones para evaluar la calidad del modelo subyacente sin infraestructura propia.
- Integración en aplicaciones de terceros: cualquier producto que necesite generación de vídeo bajo demanda puede delegar en la API y gestionar el ciclo de vida de la tarea con el `task_id` devuelto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en local; la inferencia se ejecuta en `api.acedata.cloud`.
- GPU recomendadas: no disponible (infraestructura gestionada por el proveedor).
- Viabilidad en GPU de consumo: no aplica, al no distribuirse pesos.
- Opciones de despliegue: no hay despliegue local posible con este repositorio; el acceso es exclusivamente vía API HTTP con bearer token.
- Latencia y throughput: no disponibles; el flujo es asíncrono, con envío de tarea y sondeo posterior mediante `task_id`. No se especifican tiempos de espera ni límites de concurrencia.
- Almacenamiento: los resultados se entregan como URL de CDN, por lo que no se requiere almacenamiento local para los pesos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento, parámetros ni licencia de Wan 3 que permitan una comparación rigurosa con alternativas de generación de vídeo. Tampoco se identifican en la documentación modelos comparables concretos.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de entrenamiento; no es posible ejecutar el modelo en local ni auditar su funcionamiento interno.
- La licencia no está publicada, por lo que se desconoce si el uso comercial está permitido o restringido.
- No se documentan los idiomas soportados por los prompts; el README incluye una guía en chino además de la inglesa, pero no se confirma el multilingüismo del modelo.
- No hay información sobre sesgos, tasas de alucinación visual ni fidelidad prompt-vídeo.
- El coste depende de la duración y, según el README, puede variar con la longitud del vídeo de referencia; es necesario consultar las tarifas vigentes antes de enviar peticiones.
- Las claves de API restringidas deben habilitar los permisos `/wan/videos` y `/wan/tasks`; una configuración incorrecta provoca fallos de autorización.
- El flujo es asíncrono: no debe reenviarse la generación para comprobar el progreso, sino consultar `/wan/tasks` con el mismo `task_id`.
- No se especifican límites de tasa, cuotas ni política de retención de resultados en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/WanAPI
- Guía de integración de la API (inglés y chino): https://platform.acedata.cloud/documents/wan-videos-integration
- Consola de aplicaciones y claves de API: https://platform.acedata.cloud/console/applications
- Tarifas de Wan: https://platform.acedata.cloud/services/f35a16da-726b-425f-96ba-bec7436cfc23?tab=pricing
- Flujos de trabajo adicionales (repositorio GitHub): https://github.com/AceDataCloud/Skills/blob/main/skills/wan-video/SKILL.md
- Fotograma de apertura de ejemplo: https://cdn.acedata.cloud/assets/examples/qwen-image/40d5c76b-2f84-4b04-9ea0-b706417ae622-bac6a9e9de22.png
- Fotograma de cierre de ejemplo: https://cdn.acedata.cloud/assets/examples/qwen-image/7a5a490c-1d60-4498-a362-a9334148f460-a2a2c1afbf39.png
