# Intel/perimeter-breach-detection

## Resumen

Perimeter Breach Detection es un caso de uso de analítica de vídeo para entornos metro publicados por Intel en Hugging Face. No es un modelo de lenguaje, sino un pipeline de detección de objetos, seguimiento multiobjeto y análisis de zonas construido sobre OpenVINO y DLStreamer, pensado para señalar a personas que cruzan un perímetro restringido marcado con cinta de seguridad amarilla y negra. La detección de personas se delega en YOLO26 (variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`, clase `person` de COCO) o, como alternativa, en DETR (`detr-resnet-50` de Facebook). Un tracker asigna identificadores persistentes entre fotogramas y el centro de cada persona se compara con un polígono que traza la zona de exclusión; si cae dentro, se emite una alerta de intrusión.

El paquete se distribuye como receta de exportación y cuantización: un script descarga los pesos PyTorch, los convierte a OpenVINO IR en FP32 o FP16 y, opcionalmente, aplica cuantización INT8 con NNCF. La inferencia funciona en CPU, GPU y NPU, lo que permite desplegarlo en hardware de borde Intel. Es relevante ahora porque demuestra un patrón reproducible de analítica de zonas con modelos de detección de última generación y licencias permisivas, con variantes ligeras capaces de mantener altas tasas de fotogramas por segundo en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26 (por defecto) o DETR (`detr-resnet-50` como alternativa), con tracker multiobjeto y analítica de zonas GstAnalytics |
| Parametros totales | No disponible (varía según la variante YOLO26 o DETR seleccionada) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje); entrada de imagen 640x640 en YOLO26 y 800x800 en DETR |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantización mixta con NNCF) |
| Idiomas soportados | Inglés (etiqueta de idioma `en`); el modelo no procesa texto |
| Licencia | MIT para el paquete; YOLO26 bajo AGPL-3.0 y DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`), exportado desde pesos PyTorch |
| Entrada | Imagen 640x640 (YOLO26) u 800x800 (DETR) |
| Salida | Tensor `[1, 300, 6]` en YOLO26 y `[1, 100, 6]` en DETR |
| Clase detectada | `person` (clase 0 de COCO) |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU y NPU |
| Librería | `openvino` |

## Arquitectura y entrenamiento

El componente de detección es un detector de objetos de una etapa basado en YOLO26 en su versión por defecto, o un transformer DETR libre de NMS como alternativa. El script de exportación incrusta en el IR de OpenVINO la normalización, la decodificación de cajas y el remapeo de clases de DETR, de modo que ambos modelos producen el mismo diseño de salida y los mismos identificadores de clase, y las mismas muestras de OpenVINO y DLStreamer funcionan con cualquiera de los dos. Sobre la detección se añade un tracker multiobjeto que mantiene identificadores persistentes entre fotogramas y una capa de analítica de zonas (GstAnalytics) que define un polígono de exclusión.

No se han publicado en la información disponible detalles sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo ajuste fino o refuerzo. YOLO26 se entrena sobre COCO según la documentación de Ultralytics, y DETR se entrenó sobre COCO y se distribuye bajo Apache-2.0. La cuantización INT8 se realiza con cuantización post-entrenamiento de NNCF usando fotogramas del vídeo de muestra incluido (`worker-zone-detection.mp4`), por lo que la calibración está sesgada a ese escenario y conviene recalibrar con datos de producción.

## Capacidades

- Detección de personas (clase `person` de COCO) en vídeo o imágenes.
- Seguimiento multiobjeto con identificadores persistentes entre fotogramas.
- Analítica de zonas: definición de un polígono de exclusión y alerta cuando el centro de una persona cae dentro.
- Detección de intrusiones en perímetros marcados con cinta de seguridad amarilla y negra.
- Inferencia en CPU, GPU y NPU mediante OpenVINO, con precisión configurable (FP32, FP16, INT8).
- Integración con DLStreamer y GstAnalytics para pipelines de vídeo en GStreamer.
- Variantes de distinto tamaño (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`) para equilibrar precisión y rendimiento en borde.
- Alternativa con detector transformer (DETR) para entornos que prefieran una licencia permisiva Apache-2.0.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general más allá de la detección de personas, tool calling ni capacidades de agente.

## Casos de uso

- Protección de líneas de vallado: el pipeline detecta personas que cruzan una valla o barrera alrededor de depósitos, patios o subestaciones y emite una alerta cuando el centro de la persona entra en el polígono definido, gracias al tracker que evita alertas duplicadas por fotograma.
- Instalaciones de transporte vigiladas: permite monitorizar muelles de carga, andenes y bahías de mantenimiento precintados con cinta, usando la variante `yolo26n` o `yolo26s` en hardware de borde para mantener altas tasas de fotogramas.
- Seguridad en zonas de obra: avisa cuando un trabajador o transeúnte entra en una zona de peligro marcada con cinta cerca de equipos o vías, con la zona configurable como polígono sobre la imagen de la cámara.
- Aplicación de áreas restringidas: genera alertas cuando alguien cruza una línea de seguridad marcada con cinta, integrándose en un sistema de gestión de eventos mediante DLStreamer y GstAnalytics.
- Despliegue en dispositivos de borde Intel: al soportar CPU, GPU y NPU con OpenVINO, puede ejecutarse en equipos sin GPU dedicada, con cuantización INT8 para reducir latencia y consumo.
- Integración en pipelines de vídeo GStreamer: las muestras de DLStreamer permiten conectar la detección, el tracking y la analítica de zonas con fuentes de cámara y sumideros de eventos existentes.
- Evaluación comparativa de detectores: el mismo script permite exportar YOLO26 o DETR con la misma interfaz de salida, útil para medir precisión y rendimiento antes de elegir un detector en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la variante elegida (`yolo26n` a `yolo26l` o `detr-resnet-50`) y de la precisión (FP32, FP16 o INT8).
- GPU recomendadas: no se especifican modelos concretos; el paquete declara soporte para CPU, GPU y NPU mediante OpenVINO.
- Compatibilidad de precisión por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Cabe en GPU de consumo: no disponible; al ser un detector de objetos de tamaño moderado y con variantes ligeras, es plausible en GPU de consumo, pero no hay datos confirmados en la información.
- Opciones de despliegue: OpenVINO (IR), DLStreamer y GStreamer con GstAnalytics; el script de exportación usa `ultralytics` para YOLO26 y `transformers`/`torch` para DETR, más `nncf` para INT8.
- Latencia y throughput estimados: no disponible; la model card indica únicamente que las variantes pequeñas (`yolo26n`, `yolo26s`) corren a altas FPS en hardware de borde y que DETR es más pesado y funciona a menor tasa de fotogramas.
- Requisitos de software: Python 3.11 o superior, entorno virtual con `--system-site-packages` para acceder a OpenVINO y DLStreamer instalados en el sistema.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | Detector de una etapa | 640x640 | `[1, 300, 6]` | AGPL-3.0 | Máximo rendimiento en borde; variantes `n`, `s`, `m`, `l` |
| DETR (`detr-resnet-50`) | Detector transformer sin NMS | 800x800 | `[1, 100, 6]` | Apache-2.0 | Más pesado y menor tasa de fotogramas; licencia permisiva |
| Perimeter Breach Detection (paquete) | Pipeline de detección + tracking + zonas | Según detector | Eventos de intrusión | MIT (paquete) | Añade tracker y polígono de exclusión sobre el detector |

No se dispone de datos de benchmarks que permitan comparar precisión o rendimiento numérico entre estas opciones.

## Limitaciones y advertencias

- Solo detecta la clase `person` (clase 0 de COCO); no reconoce otros objetos ni actividades.
- La zona restringida es un polígono fijo definido sobre la imagen; cambios de perspectiva o de cámara requieren redefinir la zona.
- La cuantización INT8 se calibra con fotogramas del vídeo de muestra incluido; en producción conviene recalibrar con datos propios para evitar pérdida de precisión.
- La licencia MIT del paquete no cubre los pesos de YOLO26, que están bajo AGPL-3.0; para uso comercial con detector permisivo debe elegirse DETR (Apache-2.0).
- DETR es más pesado y funciona a menor tasa de fotogramas que YOLO26.
- El modelo no procesa texto ni tiene capacidades de razonamiento, generación o agentes; las etiquetas de idioma (`en`) se refieren a la documentación y al paquete, no a procesamiento de lenguaje.
- No hay datos publicados de benchmarks, latencia ni throughput en la información disponible, por lo que las estimaciones de rendimiento en producción deben medirse directamente.
- Riesgo de falsos positivos y negativos inherente a la detección de personas en condiciones de oclusión, iluminación adversa o resoluciones bajas; no se documentan métricas de precisión.
- El script de exportación descarga pesos y dependencias de terceros (`ultralytics`, `transformers`, `torch`), lo que introduce dependencias externas a revisar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/perimeter-breach-detection
- Documentación de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Artículo DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
