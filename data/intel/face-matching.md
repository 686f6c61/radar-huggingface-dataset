# Intel/face-matching

## Resumen

Intel/face-matching es un paquete de inferencia publicado por Intel en Hugging Face que implementa un caso de uso de verificación facial uno a uno sobre OpenVINO. No es un modelo de lenguaje ni una red neuronal única: es una pipeline de dos etapas que combina `face-detection-adas-0001` (detección de rostros) y `face-reidentification-retail-0095` (generación de embeddings faciales de 256 dimensiones), ambos procedentes del Open Model Zoo. Dada una imagen de referencia de una persona, el sistema localiza esa identidad dentro de una escena con varias personas y resalta únicamente el rostro coincidente mediante similitud coseno entre embeddings.

Su relevancia radica en que está orientado a despliegues de borde (edge AI) sobre hardware Intel (CPU, GPU integrada y NPU) usando el runtime OpenVINO, con soporte para FP32 y FP16 y una licencia MIT permisiva. El repositorio incluye scripts de descarga y cuantización, un vídeo de muestra y código Python de ejemplo. La documentación lo enmarca en analítica tipo "Metro" (verificación de credenciales, documentos, duplicados y reidentificación), con una advertencia explícita sobre el tratamiento de datos biométricos y el cumplimiento de normativas como GDPR o BIPA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de rostros (face-detection-adas-0001) + extractor de embeddings (face-reidentification-retail-0095) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP32, FP16 |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (.xml + .bin); framework de origen Caffe / PyTorch (Open Model Zoo) |
| Tarea (pipeline_tag) | image-classification |
| Libreria | openvino |
| Hardware soportado | CPU, GPU, NPU |
| Salida | Rostros detectados (bounding boxes) + embedding facial de 256 dimensiones por rostro |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La solución no entrena una red propia: reutiliza dos modelos del Open Model Zoo encadenados. La primera etapa, `face-detection-adas-0001`, es un detector de rostros orientado a conducción asistida que produce cajas delimitadoras con puntuación de confianza; el código de ejemplo aplica un umbral de confianza de 0,5 y recorta cada región detectada. La segunda etapa, `face-reidentification-retail-0095`, recibe cada recorte redimensionado y devuelve un vector de 256 dimensiones que actúa como descriptor de identidad.

La verificación se realiza calculando la similitud coseno entre el embedding de la imagen de referencia y el de cada rostro detectado en la escena; se marca el rostro con mayor similitud siempre que supere un umbral (0,5 en el ejemplo). No se mantiene una galería de identidades, lo que diferencia este flujo de un sistema de reconocimiento facial completo. No se dispone de información sobre el conjunto de datos de entrenamiento, número de tokens (no aplica), ni sobre técnicas de ajuste como RLHF o DPO. La innovación práctica es la integración con OpenVINO para ejecución optimizada en CPU, GPU y NPU, junto con scripts de exportación y cuantización a FP16.

## Capacidades

- Detección de rostros en imágenes y fotogramas de vídeo con cajas delimitadoras y puntuación de confianza.
- Extracción de embeddings faciales de 256 dimensiones para comparación de identidad.
- Verificación uno a uno: comprobar si un rostro de la escena coincide con una imagen de referencia.
- Resaltado visual del rostro coincidente (dibujo de caja verde en el ejemplo) cuando la similitud supera el umbral configurable.
- Ejecución en hardware Intel mediante OpenVINO: CPU, GPU integrada y NPU, seleccionable con el parámetro `device`.
- Integración con DLStreamer para pipelines de analítica de vídeo en el borde.
- Soporte de precisión FP32 y FP16.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni procesamiento de audio.

## Casos de uso

- Verificación de credenciales en tornos de acceso: comparar el rostro en directo capturado por una cámara con la foto de la tarjeta de identificación del empleado, marcando coincidencia si la similitud coseno supera el umbral configurado; adecuado por su baja latencia en CPU/NPU y su despliegue en el borde.
- Verificación documental: confrontar la foto de un pasaporte o DNI con el titular presente ante la cámara, usando el detector para localizar el rostro y el extractor de embeddings para la comparación uno a uno.
- Detección de duplicados en registros: comprobar si dos fichas con fotografías distintas corresponden a la misma persona comparando sus embeddings de 256 dimensiones, sin necesidad de una base de galería completa.
- Confirmación de reidentificación: validar que una persona señalada por un sistema de búsqueda previo coincide con una referencia conocida antes de emitir una alerta, reduciendo falsos positivos.
- Analítica de vídeo en el borde con DLStreamer: integrar la pipeline en flujos de vídeo multi-cámara sobre equipos Intel para resaltar la presencia de una persona concreta en una escena con varias personas.
- Control de aforo o seguimiento de una persona de interés en entornos controlados: localizar y resaltar a un sujeto concreto en fotogramas sucesivos mediante la comparación con una imagen de referencia, aprovechando la ejecución en NPU/GPU integrada.
- Prototipado de aplicaciones biométricas con OpenVINO: usar los scripts de descarga, cuantización y el ejemplo en Python como base para validar latencia y precisión en hardware Intel antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de dos modelos ligeros de detección y reidentificación en FP16, el consumo de memoria es reducido y compatible con memoria compartida de CPU/GPU integrada.
- GPU recomendadas: no se especifican modelos concretos; la documentación indica soporte para CPU, GPU y NPU de Intel a través de OpenVINO.
- Cabe en hardware de consumo: sí, en equipos con CPU Intel y en plataformas con GPU integrada o NPU Intel; no se proporcionan cifras de VRAM para GPUs dedicadas.
- Opciones de despliegue: runtime OpenVINO (Python), DLStreamer para pipelines de vídeo, y scripts de exportación/cuantización incluidos en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Intel/face-matching | Pipeline detección + reidentificación facial (OpenVINO) | no disponible | no aplica | MIT | Verificación uno a uno con embeddings de 256 dimensiones; CPU/GPU/NPU Intel |
| Intel/facial-recognition | Pipeline de reconocimiento facial (OpenVINO) | no disponible | no aplica | no disponible en la informacion | Misma base de dos etapas, pero con galería de identidades |
| face-detection-adas-0001 (Open Model Zoo) | Detector de rostros | no disponible | no aplica | no disponible en la informacion | Componente de detección usado por este paquete |
| face-reidentification-retail-0095 (Open Model Zoo) | Extractor de embeddings faciales | no disponible | no aplica | no disponible en la informacion | Componente de reidentificación usado por este paquete |

## Limitaciones y advertencias

- Datos biométricos: el propio autor advierte de que el uso implica información biométrica y exige cumplir normativas aplicables (GDPR, BIPA, etc.) y contar con mecanismos de consentimiento adecuados.
- Sin galería: el flujo verifica una única identidad de referencia; no está pensado para búsqueda uno a muchos ni para mantener una base de identidades.
- Umbrales sensibles: la precisión depende de los umbrales de confianza de detección (0,5 en el ejemplo) y de similitud (0,5 en el ejemplo); no se documentan curvas ROC ni tasas de falsos positivos/negativos.
- Sin datos de entrenamiento ni de evaluación: no se dispone de información sobre el dataset, sesgos demográficos, condiciones de iluminación, pose u oclusión.
- Dependencia de hardware y software: requiere OpenVINO y, para el flujo completo, DLStreamer y controladores de Intel; el entorno validado usó un stack RC1 de desarrollo.
- Idioma: la etiqueta de idioma es "en", aunque el modelo no procesa texto; no hay implicaciones multilingües.
- Licencia MIT: permisiva para uso comercial, pero la responsabilidad sobre el cumplimiento normativo del tratamiento biométrico recae en el despliegue.
- Tamaño del repositorio: 0.0 GB, lo que indica que los pesos se descargan aparte mediante el script `export_and_quantize.sh` desde el Open Model Zoo.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/face-matching
- Modelo base de detección (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_face_detection_adas_0001.html
- Modelo base de reidentificación (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_face_reidentification_retail_0095.html
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Pipeline relacionada (facial-recognition): https://huggingface.co/Intel/facial-recognition
