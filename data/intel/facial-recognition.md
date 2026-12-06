# Intel/facial-recognition

## Resumen

Intel/facial-recognition es un caso de uso publicado por Intel dentro del catálogo de referencia para su ecosistema de inferencia en el borde (edge AI). No se trata de un modelo único entrenado de cero, sino de una composición de dos modelos del Open Model Zoo de Intel: `face-detection-adas-0001`, un detector de rostros basado en SSD optimizado para cámaras de automoción y vigilancia, y `face-reidentification-retail-0095`, una CNN compacta que proyecta cada rostro recortado a un vector de 256 dimensiones. El pipeline detecta caras en imagen o vídeo, calcula el embedding de cada una y resuelve la identidad por similitud coseno contra una galería de referencia.

El paquete está pensado para despliegues de analítica urbana y control de accesos sobre hardware Intel, con inferencia a través de OpenVINO Runtime (CPU, GPU integrada o NPU) y orquestación con DLStreamer mediante los elementos `gvadetect` y `gvaclassify`. Los pesos se distribuyen en precisión FP16 y FP32, y el repositorio incluye un script de descarga y un ejemplo en Python que ejecuta detección, extracción de embeddings, enrolamiento incremental y anotación de vídeo.

Su relevancia actual es práctica: ofrece una tubería de reconocimiento facial completa, ligera y ejecutable en equipos sin GPU dedicada, con licencia MIT y pesos listos para OpenVINO. No es un modelo generativo ni un transformer: es un pipeline de visión clásico (SSD + CNN de reidentificación) orientado a latencia baja y consumo contenido en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: SSD (face-detection-adas-0001) + CNN de reidentificación (face-reidentification-retail-0095) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de detección 384x672 píxeles) |
| Tipos de cuantización | FP32, FP16 |
| Idiomas soportados | en (etiqueta declarada; la tarea es visión, no lingüística) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (.xml + .bin); modelos originales de Open Model Zoo en Caffe / PyTorch |
| Motor de inferencia | OpenVINO Runtime |
| Hardware soportado | CPU, GPU, NPU |
| Salida de reidentificación | Embedding de 256 dimensiones |
| Umbral de confianza en detección (ejemplo) | 0,6 |
| Umbral de coincidencia coseno (ejemplo) | 0,5 |
| Tamaño del repositorio | 0,0 GB (solo scripts y documentación; los pesos se descargan aparte) |

## Arquitectura y entrenamiento

La primera etapa, `face-detection-adas-0001`, es un detector SSD con backbone ligero, diseñado originalmente para el dominio de automoción (ADAS) y vigilancia. Trabaja sobre una entrada de 384x672 píxeles y devuelve cajas delimitadoras con puntuación de confianza; en el ejemplo publicado se filtran las detecciones por debajo de 0,6. La segunda etapa, `face-reidentification-retail-0095`, recibe el recorte de cada rostro redimensionado a la resolución de entrada del modelo y produce un vector de 256 dimensiones que se normaliza L2 antes de compararse.

La identificación no se resuelve con un clasificador cerrado, sino con una galería en memoria: cada embedding nuevo se compara por similitud coseno contra los ya almacenados y, si supera el umbral (0,5 en el ejemplo), se reutiliza el identificador existente; en caso contrario se enrola como una identidad nueva con un ID numérico incremental. Este esquema permite añadir personas sin reentrenar, a costa de gestionar la galería y sus umbrales.

No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento, ni si hubo etapas de ajuste con RLHF o DPO; son modelos de visión procedentes del Open Model Zoo y esa información no se detalla en la model card. Tampoco se describe ninguna innovación de decodificación especulativa ni atención lineal, por no aplicar a esta familia de modelos.

## Capacidades

- Detección de rostros en imágenes y vídeo con cajas delimitadoras y puntuación de confianza.
- Extracción de embeddings faciales de 256 dimensiones por rostro detectado.
- Reidentificación por similitud coseno contra una galería de identidades conocidas.
- Enrolamiento incremental: asignación automática de un ID numérico estable a cada persona nueva.
- Ejecución en CPU, GPU integrada y NPU mediante OpenVINO Runtime, con cambio de dispositivo por cadena de configuración.
- Integración en pipelines de vídeo con DLStreamer (`gvadetect` + `gvaclassify`).
- Procesamiento de vídeo frame a frame con anotación de resultados sobre el flujo de salida.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.
- Capacidades multilingües: no aplica; la etiqueta `en` es meramente administrativa.

## Casos de uso

- Control de accesos en instalaciones corporativas: el pipeline detecta el rostro en la cámara de entrada, calcula su embedding y lo compara contra la galería de empleados autorizados; si la similitud coseno supera el umbral, se registra el acceso con el ID existente.
- Identificación de personas VIP en entornos de afluencia: con una galería precargada de individuos de interés, el sistema puede señalar su presencia en el flujo de una cámara sin necesidad de reentrenamiento.
- Búsqueda y forense sobre múltiples cámaras: al mantener un ID estable por persona, es posible reconstruir la trayectoria de un individuo a través de varias fuentes de vídeo procesadas con el mismo esquema de galería.
- Registro de asistencia: el enrolamiento automático permite contabilizar entradas y salidas de personal en un recinto, con marcas temporales asociadas al ID asignado.
- Analítica de aforo y flujos en espacio urbano (caso "Metro Analytics" declarado por el autor): conteo y seguimiento de rostros detectados en estaciones o recintos, ejecutando la inferencia en CPU o NPU para evitar depender de GPU dedicada.
- Despliegue en dispositivos de borde con OpenVINO: cámaras inteligentes o mini-PC con CPU Intel que ejecutan detección y reidentificación en FP16 con latencia baja, sin conexión a la nube.
- Prototipado rápido de sistemas biométricos: el script de descarga y el ejemplo en Python permiten montar una demo funcional en minutos sobre un vídeo de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los modelos son compactos y están pensados para ejecutarse en CPU; el consumo de memoria es reducido, pero no se publican cifras concretas.
- GPU recomendadas: no se especifican modelos concretos. El soporte declarado abarca CPU, GPU integrada Intel y NPU mediante OpenVINO; no se mencionan A100, H100 ni RTX 4090 como plataformas objetivo.
- Cabe en GPU de consumo: sí, en el sentido de que el pipeline está diseñado para hardware de borde y GPU integradas; no se detallan requisitos por modelo de tarjeta.
- Opciones de despliegue: OpenVINO Runtime (Python), DLStreamer con `gvadetect` y `gvaclassify`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisitos de entorno: Python 3.11 o superior, entorno virtual con `--system-site-packages` para acceder a los paquetes de OpenVINO y DLStreamer instalados en el sistema.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Intel/facial-recognition | SSD + CNN de reidentificación | Imagen/vídeo; cajas + embedding 256-d | MIT | OpenVINO (CPU/GPU/NPU) | Pipeline completo con galería y enrolamiento |
| face-detection-adas-0001 (por separado) | SSD detector | Imagen 384x672; cajas | Según Open Model Zoo | OpenVINO | Solo detección, sin identidad |
| face-reidentification-retail-0095 (por separado) | CNN de embedding | Recorte facial; vector 256-d | Según Open Model Zoo | OpenVINO | Solo embedding, requiere detector previo |

No se dispone en la información proporcionada de comparativas con otros pipelines de reconocimiento facial de terceros (por ejemplo, soluciones basadas en ArcFace o similares); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- Se trata de datos biométricos: el propio autor advierte de la necesidad de cumplir el RGPD, la BIPA y normativas equivalentes, y de disponer de mecanismos de consentimiento adecuados.
- La identificación depende de umbrales configurables (0,6 en detección y 0,5 en similitud en el ejemplo); umbrales mal calibrados producen falsos positivos o falsos negativos.
- El rendimiento puede degradarse con rostros de perfil, oclusiones, iluminación adversa o resoluciones bajas, aunque no se publican métricas que cuantifiquen esta degradación.
- La galería se gestiona en memoria en el ejemplo; no se documenta persistencia, escalado ni estrategias de borrado o caducidad de identidades.
- No es un modelo de lenguaje: no admite tool calling, agentes, razonamiento multi-paso ni generación de texto.
- La etiqueta de idioma `en` no implica capacidades lingüísticas; es un pipeline puramente visual.
- El repositorio no incluye los pesos: hay que ejecutar el script de descarga contra el Open Model Zoo, lo que introduce una dependencia externa en el despliegue.
- La validación indicada en la model card se realizó con un stack de desarrollo RC1; conviene verificar la compatibilidad con la versión de runtime que se vaya a usar en producción.
- No se publican benchmarks ni métricas de precisión (FAR/FRR) en la información disponible, lo que dificulta evaluar su idoneidad frente a alternativas comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/facial-recognition
- face-detection-adas-0001 en Open Model Zoo: https://docs.openvino.ai/2024/omz_models_model_face_detection_adas_0001.html
- face-reidentification-retail-0095 en Open Model Zoo: https://docs.openvino.ai/2024/omz_models_model_face_reidentification_retail_0095.html
- Script de descarga y cuantización: https://huggingface.co/Intel/facial-recognition/resolve/main/export_and_quantize.sh
- Ejemplo OpenVINO: https://huggingface.co/Intel/facial-recognition/blob/main/openvino_sample.py
- Intel (sitio corporativo): https://www.intel.com/content/www/us/en/homepage.html
- Centro de descargas de Intel: https://www.intel.com/content/www/us/en/download-center/home.html
