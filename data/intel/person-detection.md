# Intel/person-detection

## Resumen

Intel/person-detection es un modelo de detección de objetos especializado en la clase `person` (clase 0 de COCO), publicado por Intel en Hugging Face bajo el pipeline `object-detection`. No es un modelo entrenado desde cero, sino un pipeline de exportación y cuantización que convierte detectores preentrenados (YOLO26 de Ultralytics por defecto, o DETR ResNet-50 de Facebook como alternativa) a formato OpenVINO IR, con soporte para FP32, FP16 e INT8 mediante cuantización post-entrenamiento con NNCF. El resultado se ejecuta en CPU, GPU y NPU de Intel a través de OpenVINO y se integra con DLStreamer para casos de uso de analítica de transporte metropolitano.

El modelo está orientado a despliegue en el borde (edge): conteo de ocupación en andenes, análisis de flujo peatonal, control de accesos y seguridad en instalaciones de transporte. La variante por defecto, `yolo26n`, prioriza throughput en dispositivos de borde; las variantes mayores (`yolo26s`, `yolo26m`, `yolo26l`) mejoran el recall en escenas densas. El repositorio tiene un tamaño de 0.0 GB porque los pesos se descargan y exportan mediante un script incluido, no se almacenan directamente en el repositorio.

La relevancia actual radica en que ofrece un flujo reproducible de cuantización INT8 con OpenVINO para hardware Intel (CPU/GPU/NPU), algo poco común en modelos de detección publicados en Hugging Face, y en que permite elegir entre una licencia AGPL-3.0 (YOLO26) y una Apache-2.0 (DETR) según las necesidades del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics, por defecto) o DETR ResNet-50 (Facebook, alternativa); ambos exportados a OpenVINO IR |
| Parametros totales | No disponible (depende de la variante: yolo26n, yolo26s, yolo26m, yolo26l, o detr-resnet-50) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision, vía NNCF post-training quantization) |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | MIT (repositorio); los modelos base tienen licencias propias: YOLO26 AGPL-3.0, DETR Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`); pesos fuente en PyTorch descargados por script |
| Tamaño de entrada | 640 x 640 (YOLO26); 800 x 800 (DETR) |
| Formato de salida | `[1, 300, 6]` (YOLO26); `[1, 100, 6]` (DETR) |
| Clase detectada | `person` (COCO class 0) |
| Hardware soportado | CPU, GPU, NPU (Intel) |
| Motor de inferencia | OpenVINO |
| Libreria | openvino |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: empaqueta un flujo de exportación y cuantización. La arquitectura subyacente es la del detector seleccionado. Por defecto se usa YOLO26, un detector de objetos en tiempo real de Ultralytics entrenado sobre COCO, con salida end-to-end libre de NMS (no requiere supresión de no-máximos manual). Como alternativa se ofrece DETR ResNet-50, un detector basado en transformer, también libre de NMS y entrenado sobre COCO, cuya normalización, decodificación de cajas y remapeo de clases se incrustan en el IR de OpenVINO para que produzca el mismo layout de salida y los mismos IDs de clase que YOLO26.

El script `export_and_quantize.sh` descarga los pesos PyTorch, exporta a OpenVINO IR en FP16 por defecto (o FP32/INT8 según se indique) y, en el caso INT8, aplica cuantización post-entrenamiento con NNCF. La calibración INT8 incluida usa una única imagen de muestra (`test.jpg`); la propia model card advierte que, para precisión en producción, debe sustituirse por un conjunto representativo de fotogramas del sitio de despliegue. No se proporcionan datos sobre número de tokens, composición del dataset de entrenamiento ni si hubo RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Detección y localización de personas en imágenes y flujos de vídeo.
- Filtrado en tiempo de ejecución a la clase `person` (COCO class 0).
- Inferencia end-to-end libre de NMS tanto en YOLO26 como en DETR.
- Ejecución en CPU, GPU y NPU de Intel mediante OpenVINO.
- Cuantización a INT8 con NNCF para maximizar throughput en hardware Intel.
- Integración con DLStreamer para pipelines de vídeo.
- Selección de variante según compromiso precisión/velocidad: `yolo26n` y `yolo26s` para alto FPS en borde; `yolo26m` y `yolo26l` para mayor recall en escenas densas.
- Alternativa con licencia permisiva (DETR, Apache-2.0) frente a YOLO26 (AGPL-3.0).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un detector de visión, no un modelo de lenguaje).

## Casos de uso

- Conteo de ocupación en andenes y vestíbulos: el modelo detecta personas en cada fotograma y el pipeline cuenta detecciones para estimar ocupación en tiempo real; la variante `yolo26n` en INT8 permite alto FPS en CPU/NPU de borde.
- Análisis de flujo peatonal en tornos y corredores: combinando detecciones por fotograma con seguimiento (fuera del modelo) se miden direcciones de tráfico; la salida end-to-end sin NMS simplifica el postprocesado.
- Control de accesos en zonas restringidas: se ejecuta el detector sobre cámaras de zona restringida y se dispara una alerta cuando aparece la clase `person`; la cuantización INT8 reduce el coste de cómputo en dispositivos empotrados.
- Seguridad en hubs de transporte: el modelo alimenta sistemas de concienciación situacional en estaciones; DETR (Apache-2.0) es la opción cuando se requiere una licencia permisiva para el detector.
- Analítica de vídeo con DLStreamer: el IR de OpenVINO se integra directamente en pipelines de DLStreamer para procesar múltiples cámaras en hardware Intel.
- Despliegue en borde con NPU: la compatibilidad FP16/INT8 con NPU permite ejecutar la detección en aceleradores Intel de bajo consumo sin GPU dedicada.
- Prototipado rápido de detección de personas: el script de exportación descarga pesos, exporta y cuantiza en un solo paso, lo que facilita evaluar variantes (`yolo26n` a `yolo26l`, o DETR) antes de fijar una arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión (mAP), latencia ni throughput numéricos para ninguna variante ni precisión.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma numérica; depende de la variante (`yolo26n` a `yolo26l` o `detr-resnet-50`) y de la precisión (FP32, FP16, INT8).
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta CPU, GPU y NPU de Intel vía OpenVINO.
- Compatibilidad por precisión: FP32 solo en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Cabe en hardware de borde: sí, por diseño (casos de uso de metro/edge); las variantes `yolo26n` y `yolo26s` se recomiendan para despliegue de alto FPS en borde.
- Opciones de despliegue: OpenVINO (motor principal), DLStreamer para pipelines de vídeo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: no disponibles; la model card solo indica cualitativamente que la variante INT8 ofrece "alto throughput" en CPU, GPU y NPU de Intel, y que DETR es más pesado y corre a menor tasa de fotogramas que YOLO26.
- Requisitos de software: Python 3.11+, OpenVINO GenAI, DLStreamer (guía de instalación en Ubuntu), `ultralytics` (YOLO26) o `transformers` + `torch` (DETR), y `nncf` para INT8.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| Intel/person-detection (YOLO26, por defecto) | YOLO26, end-to-end sin NMS | 640 x 640 | `[1, 300, 6]` | Repositorio MIT; base AGPL-3.0 | Máximo throughput en borde; variantes n/s/m/l |
| Intel/person-detection (DETR) | DETR ResNet-50, transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Repositorio MIT; base Apache-2.0 | Más pesado, menor FPS; licencia permisiva |
| facebook/detr-resnet-50 | DETR ResNet-50 | 800 x 800 | No disponible en la información | Apache-2.0 | Modelo base original de Facebook; sin exportación OpenVINO ni filtrado a clase person |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estas opciones; la comparación se limita a arquitectura, entrada/salida, licencia y notas cualitativas de la model card.

## Limitaciones y advertencias

- Solo detecta la clase `person` (COCO class 0); no es un detector de propósito general.
- La calibración INT8 incluida usa una única imagen de muestra; para precisión en producción debe reemplazarse por un conjunto representativo de fotogramas del sitio de despliegue.
- Licencia del repositorio MIT, pero los modelos base tienen licencias distintas: YOLO26 es AGPL-3.0 (copyleft, con implicaciones para uso comercial y distribución) y DETR es Apache-2.0. Debe revisarse la licencia del modelo base elegido antes de uso comercial.
- DETR es más pesado y corre a menor tasa de fotogramas que YOLO26; no es adecuado si se prioriza throughput.
- FP32 no es compatible con NPU; solo FP16 e INT8 lo son.
- El repositorio no almacena pesos (tamaño 0.0 GB); requiere ejecutar el script de descarga y exportación, con acceso a red y dependencias (OpenVINO, ultralytics/transformers, torch, nncf).
- No se han publicado métricas de precisión (mAP), latencia ni throughput; no es posible evaluar el rendimiento numérico sin ejecutar pruebas propias.
- Idioma del repositorio etiquetado como `en`; no aplica multilingüismo al ser un detector de visión.
- La validación previa se realizó con el stack de desarrollo RC1; pueden existir diferencias con versiones estables.
- No se documentan sesgos específicos del detector más allá de los inherentes al entrenamiento sobre COCO.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/person-detection
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Paper DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Script de exportación y cuantización: https://huggingface.co/Intel/person-detection/resolve/main/export_and_quantize.sh
- Ejemplo OpenVINO: openvino_sample.py (incluido en el repositorio de Hugging Face)
