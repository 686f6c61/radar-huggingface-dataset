# Intel/crowd-analysis

## Resumen

Crowd Analysis es un pipeline de analisis de multitudes publicado por Intel en Hugging Face, orientado a la deteccion de personas y la estimacion de densidad y patrones de movimiento en flujos de video. No es un modelo de lenguaje, sino un caso de uso de Metro Analytics construido sobre detectores de objetos: YOLO26 de Ultralytics (variante por defecto) o DETR de Facebook como alternativa, ambos exportados a OpenVINO IR y filtrados en tiempo de ejecucion a la clase `person` (clase 0 de COCO).

El sistema detecta personas fotograma a fotograma, informa de un recuento por fotograma con un nivel de densidad simple (`LOW`/`MEDIUM`/`HIGH`) y hace seguimiento de cada persona entre fotogramas para estimar la direccion dominante del flujo de la multitud. Esta pensado para despliegues en CPU, GPU y NPU mediante OpenVINO y DLStreamer, lo que lo hace relevante para entornos de borde (edge) en estaciones de metro, aeropuertos y recintos publicos.

El repositorio ocupa aproximadamente 0,1 GB, soporta precisiones FP32, FP16 e INT8 (cuantizacion mixta con NNCF) y esta publicado bajo licencia MIT. Las variantes disponibles de YOLO26 son `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`, con recomendacion de las mas pequenas para despliegue de alto FPS en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (Ultralytics, por defecto) o DETR con backbone ResNet-50 (alternativa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion mixta con NNCF) |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | MIT (repositorio); los modelos base tienen licencias propias: YOLO26 AGPL-3.0, DETR Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`), exportado desde PyTorch |
| Tamano de entrada | 640 x 640 (YOLO26); 800 x 800 (DETR) |
| Formato de salida | `[1, 300, 6]` (YOLO26); `[1, 100, 6]` (DETR) |
| Clase detectada | `person` (clase 0 de COCO) |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU |
| Libreria | openvino |
| Pipeline | object-detection |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El componente de deteccion es un detector de objetos de una etapa (YOLO26) o un detector transformer sin NMS (DETR con backbone ResNet-50). YOLO26 esta entrenado sobre el conjunto de datos COCO; DETR tambien esta entrenado sobre COCO y se publica bajo licencia Apache-2.0. El script de exportacion incrusta en el IR de OpenVINO la normalizacion de DETR, la decodificacion de cajas y el remapeo de clases, de modo que DETR produce el mismo diseno de salida y los mismos identificadores de clase que YOLO26.

Sobre la deteccion se anade una capa de analitica que calcula el recuento por fotograma, asigna un nivel de densidad segun dos umbrales configurables (por defecto: `LOW` con menos de 10 personas, `MEDIUM` entre 10 y 25, `HIGH` con mas de 25) y realiza seguimiento entre fotogramas para estimar la direccion dominante del flujo. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si se aplico RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Deteccion de personas fotograma a fotograma en flujos de video (clase `person` de COCO).
- Recuento de personas por fotograma con nivel de densidad `LOW`/`MEDIUM`/`HIGH` configurable mediante umbrales.
- Seguimiento de personas entre fotogramas para estimar la direccion dominante del flujo de la multitud.
- Ejecucion en CPU, GPU y NPU mediante OpenVINO, con soporte de precisiones FP32, FP16 e INT8.
- Integracion con DLStreamer para pipelines de video en el borde.
- Seleccion entre YOLO26 (mayor rendimiento) y DETR (detector transformer con licencia permisiva).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes: es un modelo de vision por computador.

## Casos de uso

- Densidad en andenes y vestibulos de metro: el sistema procesa el video de camaras fijas, cuenta personas por fotograma y marca niveles `LOW`/`MEDIUM`/`HIGH` para alertar de acumulaciones antes de que se vuelvan inseguras.
- Analisis de flujo peatonal: el seguimiento entre fotogramas estima la direccion dominante de la multitud en pasillos, tornos y cruces, util para optimizar la senalizacion y la gestion de accesos.
- Ocupacion de recintos publicos: monitorizacion de densidad en estadios, intercambiadores de transporte y entradas de eventos, con umbrales ajustados al campo de vision de cada camara.
- Conciencia situacional para operadores: combinacion de nivel de densidad y direccion de flujo para apoyar decisiones operativas en instalaciones publicas y hubs de transporte.
- Despliegue en borde de alto FPS: las variantes `yolo26n` y `yolo26s` en FP16 o INT8 permiten procesar video en tiempo real sobre CPU, GPU o NPU con OpenVINO.
- Deteccion en multitudes densas con mayor exhaustividad: las variantes `yolo26m` y `yolo26l` mejoran el recall en escenas con muchas personas, a costa de menor tasa de fotogramas.
- Sustitucion por licencia permisiva: cuando se requiere un detector transformer con licencia Apache-2.0, DETR ofrece el mismo diseno de salida y los mismos identificadores de clase que YOLO26 dentro de los mismos ejemplos de OpenVINO y DLStreamer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB y el modelo se ejecuta en CPU, GPU o NPU mediante OpenVINO.
- GPU recomendadas: no se especifican modelos concretos; el soporte declarado es CPU, GPU y NPU.
- Cabe en GPU de consumo: no disponible. El modelo esta disenado para ejecucion en el borde con OpenVINO, pero no se detallan requisitos de VRAM ni modelos de GPU de consumo compatibles.
- Opciones de despliegue: OpenVINO (motor de inferencia declarado) y DLStreamer para pipelines de video; el script de exportacion usa `ultralytics`/`transformers`/`torch` para la exportacion y `nncf` para la cuantizacion INT8.
- Latencia y throughput estimados: no disponible. La model card recomienda las variantes `yolo26n` y `yolo26s` para despliegue de alto FPS en el borde y senala que DETR es mas pesado y funciona a una tasa de fotogramas menor.

## Comparativa con modelos similares

| Modelo | Variantes | Tamano de entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Maximo rendimiento en dispositivos de borde |
| DETR | `detr-resnet-50` | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Detector transformer sin NMS; mas pesado y menor tasa de fotogramas |

La model card indica que YOLO26 es la opcion por defecto para maximo throughput en el borde y que DETR se elige cuando se prefiere un detector transformer con licencia permisiva. No se proporcionan datos de benchmarks comparativos entre ambos en la informacion disponible.

## Limitaciones y advertencias

- Licencias del modelo base: aunque el repositorio se publica bajo MIT, YOLO26 se distribuye bajo AGPL-3.0, lo que puede restringir el uso comercial y la redistribucion; DETR es Apache-2.0 y evita esa restriccion.
- Los niveles de densidad dependen de dos umbrales por defecto (menos de 10 personas para `LOW`, 10-25 para `MEDIUM`, mas de 25 para `HIGH`) que deben ajustarse al campo de vision y a la ocupacion esperada de cada emplazamiento.
- Solo se detecta la clase `person` (clase 0 de COCO); no se cubren otros objetos ni categorias.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento ni tool calling.
- El idioma declarado del repositorio es `en`; no se documenta soporte multilingue.
- DETR es mas pesado y funciona a una tasa de fotogramas menor que YOLO26, segun la model card.
- La validacion previa se realizo con el stack de desarrollo RC1; conviene verificar la compatibilidad de versiones de OpenVINO y DLStreamer en produccion.
- No se dispone de datos sobre sesgos, tasas de alucinacion (no aplica) ni metricas de precision publicadas en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/crowd-analysis
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Video de ejemplo (Pexels): https://www.pexels.com/video/pedestrians-crossing-the-street-27700659/
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
