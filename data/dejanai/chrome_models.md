# dejanai/chrome_models

## Resumen

`dejanai/chrome_models` no es un modelo generativo al uso, sino una colección comunitaria de modelos de inferencia en dispositivo (on-device) extraídos del almacén `optimization_guide_model_store` de Google Chrome. El repositorio recopila los artefactos TensorFlow Lite v3 que Chrome descarga para ejecutar tareas locales de optimización y ayuda al usuario: detección de idioma, clasificación de temas de página, segmentación de interfaz, clasificación de formularios de autofill, detección de phishing, embeddings de pasajes, resumen, corrección de texto y un largo etcétera de hasta 70 identificadores de objetivo (`OPTIMIZATION_TARGETS`).

Lo publica el usuario `dejanai` en Hugging Face bajo el identificador `chrome_models`, con un tamaño de repositorio de 19,1 GB, 8542 descargas y 13 likes. La model card es una tabla de seguimiento que indica qué objetivos están presentes (`Downloaded`) y cuáles faltan (`Missing`), e invita a contribuir subiendo carpetas nuevas encontradas en instalaciones de Chrome.

Su relevancia es práctica: permite a desarrolladores e investigadores inspeccionar, auditar y reutilizar los modelos que Google distribuye silenciosamente a los navegadores, algo útil para estudiar la inferencia local en el navegador, evaluar privacidad y reproducir pipelines de IA en dispositivo sin depender de los servidores de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (colección heterogénea de modelos TFLite; se infieren clasificadores, embedders, rankers y segmentadores) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los artefactos son TensorFlow Lite v3; el esquema de cuantización por modelo no se detalla) |
| Idiomas soportados | no disponible (existe un objetivo `LANGUAGE_DETECTION`, pero no se enumeran idiomas) |
| Licencia | no disponible |
| Formato de pesos | TensorFlow Lite v3 (`.tflite`), empaquetados en carpetas por objetivo |
| Tamano del repositorio | 19,1 GB |
| Numero de objetivos listados | 70 (IDs 0 a 69 en la tabla de la model card) |
| Fecha de creacion | 2024-11-07 |
| Ultima actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura, datos de entrenamiento ni proceso de ajuste de ninguno de los modelos. Se trata de un volcado de artefactos: cada carpeta corresponde a un `OptimizationTarget` de Chrome y contiene el modelo TFLite que el navegador carga mediante la Optimization Guide. Por los nombres de los objetivos se deduce que la colección agrupa al menos cuatro familias funcionales: clasificadores de texto y de páginas (`TEXT_CLASSIFIER`, `PAGE_TOPICS`, `PAGE_TOPICS_V2`, `EDU_CLASSIFIER`, `TEXT_SAFETY`, `GENERALIZED_SAFETY`), embedders (`TEXT_EMBEDDER`, `PASSAGE_EMBEDDER`, `EXPERIMENTAL_EMBEDDER`, `CLIENT_SIDE_PHISHING_IMAGE_EMBEDDER`), rankers y predictores de interacción (`OMNIBOX_URL_SCORING`, `OMNIBOX_ON_DEVICE_TAIL_SUGGEST`, `URL_VISIT_RESUMPTION_RANKER`, `NOTIFICATION_PERMISSION_PREDICTIONS`, `PERMISSIONS_AIV4_*`) y segmentadores de interfaz (`SEGMENTATION_NEW_TAB`, `SEGMENTATION_SHARE`, `SEGMENTATION_VOICE`, `SEGMENTATION_BOTTOM_TOOLBAR`, etc.).

No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa. Tampoco se especifica si los modelos son transformers, CNN o MLP; el formato TFLite v3 es compatible con todas esas arquitecturas.

## Capacidades

- Clasificación de texto y de páginas web: detección de temas (`PAGE_TOPICS`, `PAGE_TOPICS_V2`), clasificación educativa (`EDU_CLASSIFIER`), clasificación de seguridad (`TEXT_SAFETY`, `GENERALIZED_SAFETY`).
- Detección de idioma (`LANGUAGE_DETECTION`).
- Embeddings de texto y de pasajes (`TEXT_EMBEDDER`, `PASSAGE_EMBEDDER`, `EXPERIMENTAL_EMBEDDER`) para búsqueda semántica y recuperación.
- Segmentación de interfaz de usuario: nuevos tabs, share, voice, toolbar inferior, promociones, módulos de ranking (`SEGMENTATION_*`).
- Predicción de permisos y notificaciones (`NOTIFICATION_PERMISSION_PREDICTIONS`, `GEOLOCATION_PERMISSION_PREDICTIONS`, `PERMISSIONS_AIV4_*`).
- Scoring de URLs y sugerencias de omnibox (`OMNIBOX_URL_SCORING`, `OMNIBOX_ON_DEVICE_TAIL_SUGGEST`).
- Detección de phishing en cliente (`CLIENT_SIDE_PHISHING`, `CLIENT_SIDE_PHISHING_IMAGE_EMBEDDER`).
- Clasificación de campos de formulario para autofill (`AUTOFILL_FIELD_CLASSIFICATION`, `PASSWORD_MANAGER_FORM_CLASSIFICATION`).
- Funciones de asistencia de escritura: resumen (`MODEL_EXECUTION_FEATURE_SUMMARIZE`), corrección (`MODEL_EXECUTION_FEATURE_PROOFREADER_API`), asistencia de escritura (`MODEL_EXECUTION_FEATURE_WRITING_ASSISTANCE_API`) y detección de estafas (`MODEL_EXECUTION_FEATURE_SCAM_DETECTION`).
- No hay evidencia de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de los embedders de imagen para phishing.

## Casos de uso

- Auditoría de privacidad de Chrome: inspeccionar qué modelos descarga el navegador y qué datos procesa localmente, útil para equipos de seguridad y cumplimiento que necesiten documentar el tratamiento de datos en el cliente.
- Búsqueda semántica en dispositivo: reutilizar `PASSAGE_EMBEDDER` o `TEXT_EMBEDDER` para indexar y recuperar documentos localmente sin enviar texto a la nube.
- Clasificación de contenido web: emplear `PAGE_TOPICS_V2` y `EDU_CLASSIFIER` para etiquetar páginas por temática en un pipeline de curación de contenidos o de filtrado parental.
- Detección de phishing y fraude: integrar `CLIENT_SIDE_PHISHING` y `MODEL_EXECUTION_FEATURE_SCAM_DETECTION` en un cliente o extensión para señalar URLs y mensajes sospechosos antes de que el usuario interactúe.
- Autocompletado de formularios: usar `AUTOFILL_FIELD_CLASSIFICATION` y `PASSWORD_MANAGER_FORM_CLASSIFICATION` para mapear campos de formularios web a tipos de dato en herramientas de automatización o RPA.
- Asistencia de escritura offline: aprovechar `MODEL_EXECUTION_FEATURE_PROOFREADER_API` y `MODEL_EXECUTION_FEATURE_SUMMARIZE` en editores o clientes de correo que requieran corrección y resumen sin conexión.
- Investigación sobre IA en el navegador: estudiar el rendimiento y las técnicas de compresión de modelos TFLite reales desplegados a escala masiva por Google, como referencia para diseñar modelos propios on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible por modelo individual; el repositorio completo ocupa 19,1 GB en disco y cada artefacto TFLite es sustancialmente menor.
- GPU recomendadas: no disponible. Al ser modelos TFLite diseñados para ejecutarse en CPU y aceleradores móviles (NNAPI, GPU delegate), no requieren GPU dedicada.
- Caben en GPU de consumo: sí, previsiblemente, dado que están pensados para ejecutarse en dispositivos móviles y equipos de escritorio sin aceleración dedicada; no se especifican requisitos concretos.
- Opciones de despliegue: TensorFlow Lite Runtime (Python, C++, Android, iOS), LiteRT, y en general cualquier runtime compatible con TFLite v3. No hay indicación de soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (colecciones de modelos on-device de navegador); se trata de un artefacto de naturaleza distinta a un LLM o a un modelo de visión estándar.

## Limitaciones y advertencias

- El repositorio no documenta licencia; el uso comercial de los artefactos queda en un limbo legal que conviene resolver antes de reutilizarlos en producción.
- Los modelos son propiedad de Google y se distribuyen dentro de Chrome; su redistribución por terceros puede entrar en conflicto con los términos de uso del navegador.
- No hay model card técnica por modelo: se desconocen arquitectura, datos de entrenamiento, sesgos y métricas de evaluación.
- La lista de objetivos está incompleta (varios marcados como `Missing`), por lo que la colección no representa necesariamente la totalidad de modelos que Chrome puede descargar.
- Los modelos están diseñados para tareas concretas y cerradas (clasificación, ranking, segmentación); no son modelos generativos de propósito general y no deben usarse como tales.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de clasificaciones erróneas en tareas de seguridad (phishing, safety) si se usan fuera del contexto para el que fueron entrenados.
- La model card incluye rutas de sistema específicas de Windows (`C:\Users\...`) y enlaces a un repositorio distinto (`dejanseo/chrome_models`), lo que sugiere que el contenido puede estar desactualizado o duplicado.
- No se especifican idiomas soportados ni límites de contexto; cualquier uso multilingüe o con entradas largas requiere validación empírica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dejanai/chrome_models
- Enlace de subida citado en la model card (apunta a otro usuario): https://huggingface.co/dejanseo/chrome_models/upload/main
- Documentación de Chrome Optimization Guide (referencia externa no incluida en la información proporcionada): no disponible en la búsqueda.
