# acedatacloud/HappyHorseAPI

## Resumen

HappyHorse es un servicio de generación de vídeo a partir de texto, imagen o imágenes de referencia, distribuido por acedatacloud a través de una API alojada en `api.acedata.cloud`. No se trata de un modelo con pesos publicados: el repositorio de Hugging Face actúa únicamente como punto de entrada con ejemplos de llamada, y la inferencia se ejecuta en la infraestructura del proveedor. El modelo identificado en los ejemplos es `happyhorse-1.1-t2v` para texto a vídeo, con variantes `image_to_video` (i2v) y `reference_to_video` (r2v) para anclar el movimiento a una primera imagen o a varias imágenes de referencia.

El servicio está orientado a la creación de clips cortos con movimiento de cámara controlado mediante el prompt: el ejemplo de la model card describe un plano de un caballo blanco al amanecer con un lento push-in. La API permite fijar resolución (720P en el ejemplo), duración (3 segundos en el ejemplo) y relación de aspecto (16:9), y funciona de forma asíncrona mediante un identificador de tarea que se consulta repetidamente hasta obtener la URL del vídeo final.

La relevancia de esta ficha es acotada: no hay información pública sobre arquitectura, parámetros, datos de entrenamiento ni benchmarks, y la licencia no está declarada. Cualquier evaluación técnica debe hacerse, por tanto, contra la API en producción y bajo las condiciones de uso del proveedor, no contra artefactos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio API; no se publican detalles del modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el prompt de texto es la única entrada textual; sin límite documentado) |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponibles (los ejemplos de prompt están en inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos ni artefactos de entrenamiento) |

Parámetros operativos documentados en la API:

| Parametro | Valor |
|---|---|
| Identificador de modelo | `happyhorse-1.1-t2v` (texto a vídeo) |
| Modos | `generate` (t2v), `image_to_video` (i2v), `reference_to_video` (r2v) |
| Resolución | 720P en el ejemplo (no se documentan otras) |
| Duración | 3 segundos en el ejemplo (no se documenta el rango) |
| Relación de aspecto | 16:9 en el ejemplo |
| Ejecución | asíncrona (`async: true`) con `task_id` y endpoint `/happyhorse/tasks` |
| Endpoints | `/happyhorse/videos`, `/happyhorse/tasks` |
| Autenticación | bearer token (`ACEDATACLOUD_API_TOKEN`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo subyacente. La model card no describe si se trata de un transformer de difusión sobre latentes de vídeo, un modelo autorregresivo de tokens de vídeo ni una arquitectura híbrida; tampoco indica el número de parámetros, la resolución nativa de entrenamiento ni la composición del dataset. El repositorio de Hugging Face declara explícitamente que «contains no model weights or training artifacts», por lo que no es posible inspeccionar el modelo.

Tampoco hay datos sobre el proceso de entrenamiento (número de tokens o de clips, uso de RLHF/DPO, filtrado de datos) ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La única información funcional es la expuesta por la interfaz: control de movimiento de cámara mediante prompt, condicionamiento por primera imagen en el modo i2v y condicionamiento por múltiples imágenes de referencia en el modo r2v.

## Capacidades

- Generación de vídeo corto a partir de texto (t2v) con el modelo `happyhorse-1.1-t2v`.
- Generación de vídeo anclada a una primera imagen (i2v) mediante el parámetro `image_url`.
- Generación de vídeo condicionada por varias imágenes de referencia (r2v).
- Control de movimiento de cámara descrito en lenguaje natural dentro del prompt (por ejemplo, «slow camera push-in»).
- Configuración de resolución, duración y relación de aspecto por llamada.
- Ejecución asíncrona con consulta de estado repetible mediante `task_id`, adecuada para integraciones de larga duración.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, audio ni modo thinking.
- Capacidades multilingües: no disponibles; los ejemplos publicados usan inglés.

## Casos de uso

- Prototipado rápido de storyboards: enviar una descripción textual de un plano y obtener un clip de 3 segundos a 720P para validar la composición y el movimiento de cámara antes de producir con un pipeline propio. La latencia asíncrona permite encolar varias variaciones en paralelo.
- Animación de ilustraciones o fotografías de producto: usar el modo i2v con `image_url` para añadir un movimiento de cámara sutil (push-in, paneo) a una imagen fija, útil en catálogos y fichas de e-commerce.
- Coherencia de personaje entre planos: emplear el modo r2v con varias imágenes de referencia para mantener la apariencia de un personaje o un objeto en distintos clips generados.
- Generación de material para redes sociales: clips verticales u horizontales de corta duración ajustando `ratio` y `duration`, con el prompt como única guía creativa.
- Pruebas A/B de creatividades publicitarias: generar múltiples variantes de un mismo concepto cambiando el prompt y comparar rendimiento, apoyándose en la gestión de tareas por `task_id`.
- Integración en herramientas internas de previsualización: envolver los endpoints `/happyhorse/videos` y `/happyhorse/tasks` en un servicio propio que muestre el progreso y la URL final del vídeo al usuario.
- Evaluación comparativa de proveedores de vídeo generativo: usar la API como uno más de varios backends y medir calidad, latencia y coste por clip con prompts de referencia fijos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas automáticas (FVD, CLIP score, VBench u otras) ni comparaciones cuantitativas con modelos alternativos.

## Requisitos de hardware

- No aplica hardware local: la inferencia se ejecuta en `api.acedata.cloud` y el repositorio no contiene pesos.
- No es posible ejecutar el modelo con vLLM, llama.cpp, Ollama o TGI, ya que no se distribuyen artefactos.
- No se dispone de estimaciones de VRAM, GPU recomendadas ni latencia o throughput por clip.
- El único requisito técnico documentado es una clave de API de Ace Data Cloud con permisos sobre `/happyhorse/videos` y `/happyhorse/tasks`, y conectividad HTTPS hacia `api.acedata.cloud`.
- El consumo se factura según las tarifas publicadas por el proveedor; conviene consultarlas antes de enviar lotes grandes.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de arquitectura, parámetros, contexto ni rendimiento que permitan una comparación rigurosa con otros modelos de texto a vídeo. Cualquier comparación con alternativas de la misma categoría requeriría ejecutar evaluaciones propias contra la API.

## Limitaciones y advertencias

- Ausencia total de transparencia técnica: sin arquitectura, parámetros, datos de entrenamiento ni evaluación publicada, lo que impide auditar sesgos o calidad más allá de la observación empírica.
- Licencia no declarada: no se puede asumir permiso para uso comercial; es imprescindible revisar los términos del proveedor antes de integrar en producción.
- Dependencia de un servicio propietario: cambios de modelo, precios o disponibilidad pueden alterar el comportamiento sin aviso y sin versionado público.
- Duración y resolución limitadas a lo documentado en los ejemplos (3 segundos, 720P); no se especifica el rango real admitido.
- Riesgo de artefactos visuales, incoherencias temporales y deriva de identidad en clips generados, habitual en modelos de vídeo; requiere revisión humana.
- Idiomas no declarados: prompts en idiomas distintos del inglés pueden degradar el resultado.
- La gestión asíncrona exige persistir el `task_id`; la documentación advierte de no reenviar la generación para consultar el progreso.
- Sin garantías de reproducibilidad: la propia model card indica que la misma petición puede producir un resultado distinto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/HappyHorseAPI
- Ejemplo de vídeo grabado: https://cdn.acedata.cloud/assets/examples/happyhorse/27837f92-d1c1-4db4-ad9a-4e6e81d9f6c1-2c108ce23554.mp4
- Guía de integración de la API: https://platform.acedata.cloud/documents/happyhorse-videos-integration
- Consola de aplicaciones y claves de API: https://platform.acedata.cloud/console/applications
- Tarifas del servicio: https://platform.acedata.cloud/services/9cd79226-f638-4979-9573-212328a65a31?tab=pricing
- Flujos de trabajo adicionales (repositorio GitHub): https://github.com/AceDataCloud/Skills/blob/main/skills/happyhorse-video/SKILL.md
