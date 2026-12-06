# Intel/face-matching

## Resumen

Face Matching es un caso de uso de analítica para Metro (entornos de transporte/metro) publicado por Intel en Hugging Face bajo el paraguas de OpenVINO. No se trata de un modelo de lenguaje ni de una red neuronal única, sino de un pipeline de dos etapas para verificación facial uno-a-uno: dada una imagen de referencia, localiza a esa persona dentro de una escena con varias personas y resalta únicamente el rostro que coincide. Está construido sobre dos modelos del Open Model Zoo de Intel: face-detection-adas-0001 para la detección de rostros y face-reidentification-retail-0095 para el cálculo de embeddings faciales de 256 dimensiones.

La verificación se realiza comparando el embedding de cada rostro detectado con el de la referencia mediante similitud coseno, aplicando un umbral de coincidencia configurable. A diferencia de un sistema de reconocimiento facial completo, no mantiene una galería de identidades: solo verifica una identidad de referencia concreta, lo que reduce la superficie de datos biométricos almacenados.

El modelo es relevante para despliegues de borde (edge AI) en hardware Intel, ya que se ejecuta con el motor de inferencia OpenVINO sobre CPU, GPU integrada o NPU, con precisiones FP32 y FP16, y está pensado para integrarse en pipelines de DLStreamer. Su licencia MIT facilita la integración comercial, aunque el tratamiento de datos biométricos exige cumplimiento normativo (RGPD, BIPA y similares).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de rostros (face-detection-adas-0001) + extractor de embeddings (face-reidentification-retail-0095) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP32, FP16 |
| Idiomas soportados | en (etiqueta de la model card; el pipeline es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (.xml + .bin); modelos base originales en Caffe/PyTorch del Open Model Zoo |

## Arquitectura y entrenamiento

El pipeline combina dos redes convolucionales del Open Model Zoo de Intel. La primera, face-detection-adas-0001, es un detector de rostros basado en arquitectura de detección tipo SSD (Single Shot Detector) orientado a conducción autónoma (ADAS), que devuelve cajas delimitadoras con una puntuación de confianza para cada rostro. La segunda, face-reidentification-retail-0095, es una red de reidentificación que produce un vector de embedding de 256 dimensiones por cada recorte facial; la comparación entre vectores se hace por similitud coseno tras normalización L2.

No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional. Los modelos base provienen del Open Model Zoo y fueron entrenados originalmente en Caffe y PyTorch; el artefacto publicado en Hugging Face es la conversión a formato OpenVINO IR en FP16, junto con scripts de exportación, cuantización y un ejemplo de inferencia en Python.

La innovación principal no está en la arquitectura de las redes, sino en el empaquetado: un pipeline listo para ejecutarse en CPU, GPU o NPU de Intel mediante OpenVINO, con un script que descarga los modelos, captura una imagen de referencia de un vídeo de ejemplo y demuestra la verificación de identidad en una escena con varias personas.

## Capacidades

- Detección de rostros en imágenes y fotogramas de vídeo con umbral de confianza configurable.
- Extracción de embeddings faciales de 256 dimensiones por rostro detectado.
- Verificación de identidad uno-a-uno mediante similitud coseno con umbral de coincidencia ajustable.
- Resaltado visual del rostro coincidente en la escena (caja verde en el ejemplo de referencia).
- Ejecución en CPU, GPU integrada y NPU mediante OpenVINO, con selección de dispositivo por cadena de configuración.
- Integración con DLStreamer para pipelines de vídeo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de visión para clasificación/verificación.
- Capacidades multilingües no aplican; la etiqueta de idioma es "en" pero el pipeline no procesa texto.

## Casos de uso

- Verificación de credenciales en tornos de acceso: comparar el rostro en vivo de un empleado con la foto de su tarjeta en la entrada, usando la detección para localizar el rostro y la similitud coseno para aceptar o rechazar el acceso.
- Verificación documental en mostradores: cotejar la foto de un pasaporte o documento de identidad con el titular presente, con umbral configurable para derivar casos dudosos a revisión manual.
- Detección de duplicados en registros: comprobar si dos registros con imágenes faciales corresponden a la misma persona comparando sus embeddings de 256 dimensiones.
- Confirmación de reidentificación: validar que una persona señalada por el sistema de búsqueda es efectivamente la misma que la referencia, antes de actuar sobre la alerta.
- Control de aforo y seguridad en estaciones: localizar a una persona concreta en una escena con varias personas y resaltar solo su rostro, sin mantener una base de datos de identidades.
- Despliegue en dispositivos de borde sin conectividad: ejecutar el pipeline en CPU o NPU de equipos Intel en la propia estación, reduciendo la latencia y el envío de datos biométricos a la nube.
- Prototipado rápido de sistemas de verificación: usar el script de exportación y el ejemplo en Python como base para validar un caso de uso antes de invertir en un sistema completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en FP16 sobre OpenVINO, el consumo de memoria es reducido y cabe en los recursos compartidos de CPU, GPU integrada o NPU.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para CPU, GPU y NPU mediante OpenVINO.
- Cabe en GPU de consumo: sí, al ejecutarse en hardware Intel integrado (GPU integrada o NPU); no se detallan requisitos para GPU dedicadas.
- Opciones de despliegue: OpenVINO Runtime (CPU, GPU, NPU), DLStreamer para pipelines de vídeo, y scripts de exportación y cuantización incluidos en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Intel face-matching | Pipeline de detección + reidentificación facial | Imagen/vídeo; embeddings de 256 dimensiones | MIT | Hugging Face (OpenVINO) |
| Intel facial-recognition | Pipeline de reconocimiento facial completo con galería | Imagen/vídeo; embeddings de 256 dimensiones | no disponible | Hugging Face (OpenVINO) |
| face-detection-adas-0001 (Open Model Zoo) | Detector de rostros | Imagen | no disponible | Open Model Zoo |
| face-reidentification-retail-0095 (Open Model Zoo) | Extractor de embeddings faciales | Recorte facial | no disponible | Open Model Zoo |

## Limitaciones y advertencias

- El modelo maneja datos biométricos; su despliegue debe cumplir el RGPD, la BIPA y normativa equivalente, con mecanismos de consentimiento adecuados.
- No mantiene una galería de identidades: solo verifica una referencia concreta, por lo que no sirve para búsqueda uno-a-muchos.
- El umbral de coincidencia (0,5 en el ejemplo) es un parámetro de sensibilidad; un valor mal ajustado produce falsos positivos o falsos negativos.
- La precisión depende de la calidad de la imagen de referencia y de las condiciones de la escena (iluminación, ángulo, oclusión).
- No se han publicado métricas de sesgo por demografía, edad o género en la información disponible.
- Riesgo de alucinación no aplica al no ser un modelo generativo, pero sí existe riesgo de falsa coincidencia por similitud coseno.
- La licencia MIT permite uso comercial, pero no exime del cumplimiento de la normativa de protección de datos.
- La etiqueta de idioma es "en"; el pipeline no procesa texto, por lo que esta limitación es nominal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/face-matching
- face-detection-adas-0001 (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_face_detection_adas_0001.html
- face-reidentification-retail-0095 (Open Model Zoo): https://docs.openvino.ai/2024/omz_models_model_face_reidentification_retail_0095.html
- Caso de uso relacionado facial-recognition: https://huggingface.co/Intel/facial-recognition
- OpenVINO: https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- DLStreamer: https://github.com/open-edge-platform/dlstreamer
