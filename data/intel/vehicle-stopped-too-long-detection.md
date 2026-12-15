# Intel/vehicle-stopped-too-long-detection

## Resumen

Vehicle Stopped-Too-Long Detection es un caso de uso de analítica de vídeo publicado por Intel dentro de su catálogo de modelos optimizados para OpenVINO. El paquete combina un detector de vehículos (YOLO26 de Ultralytics por defecto, con DETR de Facebook como alternativa) con un tracker multiobjeto y el elemento `gvaanalytics` de DLStreamer, que define una zona poligonal de vigilancia y adjunta metadatos `GstAnalyticsZoneMtd` a cada vehículo rastreado cuyo centro cae dentro de ella. Una sonda en Python acumula el tiempo de permanencia por vehículo y emite un evento cuando se supera un umbral configurable.

El modelo no es un modelo generativo ni un LLM: es un pipeline de detección y analítica de zonas orientado a despliegues de vigilancia urbana ("Metro Analytics"). Detecta las clases COCO `car` (2), `motorcycle` (3), `bus` (5) y `truck` (7), y se distribuye como modelo convertido a OpenVINO IR con soporte de precisión FP32, FP16 e INT8 (cuantización mixta con NNCF). El repositorio ocupa 0,0 GB y la model card no publica número de parámetros ni longitud de contexto, ya que no aplican a este tipo de modelo.

Su relevancia radica en que ofrece una plantilla reproducible y lista para producción de un caso de uso real de ciudades inteligentes (control de zonas de no estacionamiento, carriles de emergencia, zonas de carga), con exportación automatizada a OpenVINO y ejecución en CPU, GPU y NPU, lo que permite desplegarlo en hardware Intel de borde sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26 (Ultralytics, por defecto) o DETR ResNet-50 (alternativa) + tracker multiobjeto + analítica de zonas (GstAnalytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantización mixta con NNCF) |
| Idiomas soportados | en |
| Licencia | MIT (repositorio); YOLO26 bajo AGPL-3.0, DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (directorio `*_openvino_model/` y ficheros `.xml`/`.bin` para INT8) |
| Variantes | yolo26n, yolo26s, yolo26m, yolo26l; detr-resnet-50 |
| Tamaño de entrada | 640 x 640 (YOLO26); 800 x 800 (DETR) |
| Formato de salida | `[1, 300, 6]` (YOLO26); `[1, 100, 6]` (DETR) |
| Clases detectadas | car (2), motorcycle (3), bus (5), truck (7) |
| Hardware soportado | CPU, GPU, NPU |
| Motor de inferencia | OpenVINO |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El pipeline se compone de tres capas. La primera es el detector: YOLO26 en sus variantes n, s, m y l (por defecto `yolo26n`), o bien DETR ResNet-50 como alternativa libre de NMS y basada en transformer. El script de exportación incrusta en el IR de OpenVINO la normalización, la decodificación de cajas y el remapeo de clases de DETR, de modo que ambos detectores producen el mismo layout de salida y los mismos identificadores de clase. La segunda capa es un tracker multiobjeto que asigna IDs persistentes entre fotogramas. La tercera es el elemento `gvaanalytics` de DLStreamer, que define la zona de vigilancia como un polígono y adjunta metadatos `GstAnalyticsZoneMtd` a cada vehículo cuyo centro cae dentro.

Una sonda en Python lee esos metadatos, acumula el tiempo de permanencia por ID de vehículo y dispara el evento de "parada excesiva" cuando se supera el umbral configurado. No se publican datos sobre el conjunto de entrenamiento original de YOLO26 ni de DETR en la model card; ambos son detectores preentrenados en COCO y reutilizados aquí sin fine-tuning específico documentado. La cuantización INT8 se realiza con NNCF en modo post-training y usa fotogramas del vídeo de muestra incluido (`ParkingVideo.mp4`) como conjunto de calibración.

## Capacidades

- Detección de vehículos en cuatro clases COCO: coche, motocicleta, autobús y camión.
- Seguimiento multiobjeto con IDs persistentes entre fotogramas.
- Analítica de zonas: definición de polígonos de vigilancia y cálculo de tiempo de permanencia por vehículo.
- Generación de eventos de "parada excesiva" cuando se supera un umbral de dwell time configurable.
- Ejecución en CPU, GPU y NPU mediante OpenVINO, con precisión FP32, FP16 o INT8.
- Integración con DLStreamer y GStreamer para pipelines de vídeo en tiempo real.
- Selección intercambiable entre YOLO26 (mayor throughput) y DETR (detector transformer con licencia permisiva).
- No dispone de capacidades de generación de texto, razonamiento, código, visión general ni tool calling: es un modelo de detección de objetos.

## Casos de uso

- Control de zonas de no estacionamiento: el pipeline define un polígono sobre carriles de autobús, vías rojas o clearways y emite una alerta cuando un vehículo permanece dentro más tiempo del permitido, usando los IDs persistentes del tracker para medir el dwell time por vehículo.
- Vigilancia de carriles de emergencia y accesos de bomberos: se configura una zona sobre el carril y se dispara el evento si un vehículo se detiene, lo que permite avisar a los servicios de emergencia o a la policía municipal.
- Control de sobreestancia en zonas de carga: se fija un umbral de permanencia para vehículos de reparto y se generan eventos cuando se excede, útil para gestión de muelles y logística urbana.
- Gestión de zonas de bajada en estaciones (kiss-and-ride) y paradas de taxi: el modelo detecta vehículos que permanecen demasiado tiempo en la zona de bajada y permite rotar el espacio o sancionar.
- Analítica de tráfico en tiempo real en edge: con `yolo26n` o `yolo26s` en FP16 o INT8 sobre CPU o NPU Intel se puede procesar vídeo a alta tasa de fotogramas sin GPU dedicada, adecuado para cámaras urbanas con presupuesto de cómputo limitado.
- Detección de vehículos a distancia: las variantes más grandes (`yolo26m`, `yolo26l`) mejoran el recall para vehículos lejanos, útiles en cámaras elevadas o de gran angular.
- Integración en pipelines GStreamer/DLStreamer existentes: al estar empaquetado como modelo OpenVINO IR con salida `[1, 300, 6]`, se puede enchufar en aplicaciones de vídeo-analítica ya desplegadas sin cambiar el código de post-procesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (mAP), latencia ni throughput para ninguna de las variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Al ser un detector pequeño (variantes n y s de YOLO26), el consumo de memoria es bajo y cabe holgadamente en GPUs de consumo, pero no se publican cifras concretas.
- GPU recomendadas: no se especifican modelos concretos. El modelo está pensado para CPU, GPU y NPU Intel con OpenVINO; funciona en cualquier GPU compatible con OpenVINO.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna, dado el tamaño reducido de las variantes n y s; no se publican requisitos mínimos.
- Opciones de despliegue: OpenVINO (runtime principal), DLStreamer con GStreamer, y exportación desde PyTorch vía Ultralytics o Hugging Face Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles. La model card recomienda `yolo26n` y `yolo26s` para despliegue de alto FPS en edge, y señala que DETR es más pesado y funciona a menor tasa de fotogramas.
- Compatibilidad de precisión por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Requisitos de software: Python 3.11+, OpenVINO GenAI y DLStreamer para Ubuntu, con el flag `--system-site-packages` en el entorno virtual para acceder a los paquetes del sistema.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | Detector YOLO, variantes n/s/m/l | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Máximo throughput en edge |
| DETR ResNet-50 | Transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Más pesado, menor FPS, licencia permisiva |
| Este paquete (Intel) | Detector + tracker + analítica de zonas | 640 x 640 o 800 x 800 | Igual que el detector elegido | MIT (repo) | Añade dwell time y eventos de zona |

No se dispone de comparativas con otros pipelines de analítica de zonas (por ejemplo, soluciones propietarias de vídeo-analítica) en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta cuatro clases de vehículos (car, motorcycle, bus, truck); no detecta personas, bicicletas ni otros objetos.
- No se publican métricas de precisión ni de rendimiento, por lo que el rendimiento real en producción debe validarse con datos propios.
- La cuantización INT8 usa fotogramas del vídeo de muestra incluido como calibración; la model card advierte que para producción conviene recalibrar con datos representativos del despliegue.
- La licencia del repositorio es MIT, pero YOLO26 se distribuye bajo AGPL-3.0, lo que puede afectar al uso comercial del pipeline si se elige esa variante; DETR (Apache-2.0) es la alternativa permisiva.
- El modelo está etiquetado solo para inglés (`en`), aunque al ser un detector de objetos el idioma no afecta a la inferencia.
- Depende de DLStreamer y GStreamer para la analítica de zonas; no es un modelo autónomo y requiere el stack de software de Intel.
- No hay información sobre sesgos del detector base ni sobre su comportamiento en condiciones de baja iluminación, oclusión o cámaras no convencionales.
- La validación previa se realizó con un stack de desarrollo RC1, según la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/vehicle-stopped-too-long-detection
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de exportación y cuantización: https://huggingface.co/Intel/vehicle-stopped-too-long-detection/resolve/main/export_and_quantize.sh
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
