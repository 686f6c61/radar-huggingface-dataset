# kietlaptrinh/faceid-gym-insightface-fastapi-guide

## Resumen

Este repositorio de Hugging Face, publicado por el usuario kietlaptrinh, no contiene un modelo entrenado ni pesos descargables, sino una guía técnica en vietnamita que describe una arquitectura de control de acceso a gimnasios mediante reconocimiento facial (FaceID). La guía documenta un pipeline de visión por computadora que combina detección y alineación facial (RetinaFace o SCRFD), extracción de embeddings de 512 dimensiones con ArcFace (modelos buffalo_l o buffalo_s de InsightFace), verificación de vida anti-spoofing con MiniFASNet y búsqueda de similitud coseno sobre PostgreSQL con pgvector o FAISS.

El contenido se orienta a desarrolladores que necesitan montar un backend FastAPI para inscripción de socios, verificación de check-in y analítica de horas punta, con el objetivo declarado de optimizar la latencia en CPU y GPU de gama media. Por su naturaleza, es material de referencia de arquitectura y no un artefacto listo para inferencia: no se publican pesos, métricas ni parámetros del modelo.

Su relevancia actual es limitada desde el punto de vista de evaluación de modelos, ya que sirve como ejemplo de documentación de sistema extremo a extremo (API REST, almacenamiento de vectores, anti-spoofing) más que como candidato para bancos de pruebas. No obstante, puede resultar útil como plantilla de integración para proyectos de biometría facial en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computadora: detector facial (RetinaFace/SCRFD) + extractor de embeddings ArcFace (InsightFace) + anti-spoofing MiniFASNet; backend FastAPI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no incluye pesos; la guía referencia modelos InsightFace buffalo_l/buffalo_s) |

## Arquitectura y entrenamiento

La guía describe un pipeline de tres etapas. Primero, detección y alineación facial con RetinaFace o SCRFD, que devuelve la caja delimitadora y cinco puntos de referencia (dos ojos, nariz y dos comisuras de la boca); a continuación se aplica una alineación afín a una resolución estándar de 112×112 píxeles para preservar la precisión cuando el usuario inclina la cabeza. Segundo, extracción de características con ArcFace (variantes buffalo_l o buffalo_s de InsightFace), que genera un vector de 512 dimensiones normalizado en L2, almacenado en PostgreSQL con pgvector o en un índice FAISS para búsqueda por similitud coseno con latencia inferior a 10 ms. Tercero, verificación de vida anti-spoofing combinando detección de parpadeo o micro-movimientos con un modelo MiniFASNet para evitar fraudes con fotografías mostradas en pantallas de teléfono.

No se proporcionan datos sobre el entrenamiento de los modelos subyacentes (número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones de optimización), ya que la guía se centra en la orquestación del sistema. El plano de backend propuesto incluye tres endpoints: `POST /api/v1/members/enroll` para registrar a un socio con entre 3 y 5 ángulos faciales y almacenar el embedding promedio; `POST /api/v1/checkin/verify` para recibir un fotograma de la cámara de acceso y devolver `member_id`, `confidence` y el estado de vigencia del abono; y `GET /api/v1/analytics/peak-hours` para estadísticas de horas de mayor afluencia.

## Capacidades

- Detección facial en tiempo real con caja delimitadora y cinco puntos de referencia.
- Alineación afín de rostros a 112×112 píxeles.
- Extracción de embeddings faciales de 512 dimensiones normalizados en L2.
- Búsqueda por similitud coseno sobre miles o millones de vectores (pgvector o FAISS) con latencia declarada inferior a 10 ms.
- Verificación de vida anti-spoofing mediante métodos basados en movimiento ocular y modelo MiniFASNet.
- Registro de socios con varias muestras (3–5 ángulos) y agregación en embedding promedio.
- Exposición de la funcionalidad mediante una API REST con FastAPI (inscripción, check-in y analítica).
- Control de vigencia de abonos y generación de estadísticas de horas punta.
- Capacidad multilingüe del modelo: no disponible; la documentación está redactada en vietnamita únicamente.
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica (no es un modelo de lenguaje).

## Casos de uso

- Control de acceso en gimnasios: un socio se sitúa ante la cámara del torno y el backend ejecuta el pipeline de detección, alineación, embedding y búsqueda coseno; el endpoint `checkin/verify` devuelve el `member_id`, la confianza y la vigencia del abono, habilitando el acceso en una fracción de segundo.
- Alta de nuevos socios: en recepción se capturan 3–5 ángulos faciales mediante `members/enroll`; los vectores se promedian y se persisten en pgvector, reduciendo falsos rechazos por variación de pose.
- Prevención del fraude por presentación de fotos: MiniFASNet y la detección de parpadeo permiten rechazar intentos de acceso con una fotografía impresa o mostrada en la pantalla de un móvil antes de confirmar la identidad.
- Analítica operativa del centro: el endpoint `analytics/peak-hours` agrega las marcas horarias de check-in para generar histogramas de afluencia que informen turnos de personal y planificación de clases.
- Base para sistemas de asistencia y nómina en empresas con control horario: reutilizando el mismo pipeline se sustituye el check-in de gimnasio por marcaje de entrada y salida de empleados con registro por `member_id`.
- Integración con controladoras de acceso físicas: la API REST devuelve un `member_id` y una confianza que un servicio de automatización puede usar para activar relés o tornos mediante MQTT o webhooks.
- Prototipado de investigación en biometría facial: la guía sirve como referencia reproducible para comparar variantes de InsightFace (buffalo_s frente a buffalo_l) y medir latencia y precisión en bases de prueba propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la guía no publica cifras. Los modelos InsightFace buffalo_s y buffalo_l son pequeños en comparación con modelos de lenguaje, pero no se documenta su consumo exacto.
- GPU recomendadas: la guía declara explícitamente optimización para CPU o GPU de gama media, sin enumerar modelos concretos. No se especifican A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la guía propone un backend FastAPI y un almacén de vectores (PostgreSQL con pgvector o FAISS). No menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de sistema.
- Latencia y throughput declarados: búsqueda por similitud coseno inferior a 10 ms con pgvector o FAISS. No hay cifras de FPS ni de latencia extremo a extremo publicadas.

## Comparativa con modelos similares

No se publican datos comparativos de rendimiento (precisión, mAP, tasas de falsos positivos/negativos) en la información disponible, por lo que no es posible construir una comparativa con otras soluciones de reconocimiento facial biométrico. Como referencia estructural, el repositorio puede clasificarse junto a guías de integración de InsightFace o de pipelines similares de detección y reconocimiento facial, pero no se dispone de métricas verificables para confrontarlos.

| Caracteristica | Este repositorio (guía FaceID + FastAPI) | Otras guías de InsightFace | Soluciones comerciales de biometría facial |
|---|---|---|---|
| Tipo | Documentación técnica con plan de arquitectura | Documentación / ejemplos de código | Producto cerrado con SDK y API |
| Pesos incluidos | No | No | No aplica |
| Licencia | MIT | Variable (MIT en InsightFace) | Propietaria |
| Metricas publicadas | No disponible | No disponible | No disponible en esta fuente |
| Idioma de la documentación | Vietnamita | Inglés | Variable |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código ejecutable; se limita a una guía de arquitectura, por lo que no puede evaluarse como modelo de inferencia directa.
- No se providen métricas de precisión, tasas de falsos positivos, falsos negativos ni rendimiento en bases de datos estándar de biometría facial, lo que impide validar su calidad real.
- El anti-spoofing basado en parpadeo y movimiento ocular puede fallar con accesorios (gafas de sol, mascarillas), iluminación deficiente o personas con limitaciones de movimiento facial; la guía no documenta su robustez en esos escenarios.
- El almacenamiento y tratamiento de datos biométricos (embeddings faciales) conlleva obligaciones legales relevantes en materia de protección de datos personales; la guía no menciona medidas de cumplimiento, cifrado ni gestión de consentimiento.
- Los embeddings de 512 dimensiones normalizados en L2 requieren calibración de umbrales de similitud coseno; no se proporciona un umbral recomendado y una elección incorrecta degradaría la tasa de aceptación o de falsos positivos.
- La latencia inferior a 10 ms se refiere exclusivamente a la búsqueda vectorial, no al total del pipeline (captura, detección, alineación, extracción y anti-spoofing), que será sustancialmente mayor.
- La documentación está únicamente en vietnamita, lo que limita su accesibilidad para equipos hispanohablantes.
- La licencia MIT del repositorio cubre la documentación; la licencia y las condiciones de uso de los modelos InsightFace referenciados (buffalo_l, buffalo_s, SCRFD, MiniFASNet) deben verificarse por separado, ya que el autor original de InsightFace publica algunos modelos con fines de investigación no comercial.
- La guía remite a servicios de pago del autor (páginas de precio de entrenamiento y venta de sistemas); no debe confundirse ese material promocional con documentación técnica verificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kietlaptrinh/faceid-gym-insightface-fastapi-guide
- Sistema de gestión de gimnasio con FaceID referenciado por el autor: https://kietlaptrinh.com/san-pham/he-thong-quan-ly-phong-gym-nhan-dien-khuon-mat-faceid/
- Página de precios de entrenamiento de modelos IA del autor: https://kietlaptrinh.com/bang-gia-train-mo-hinh-ai/
- Otros enlaces (papers, repositorios de InsightFace, SCRFD, MiniFASNet, pgvector o FAISS): no disponibles en la información proporcionada.
