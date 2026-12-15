# Intel/vehicle-detection

## Resumen

Intel/vehicle-detection es un caso de uso de detección de vehículos publicado por Intel dentro de su familia de modelos optimizados para OpenVINO, orientado a analítica de movilidad urbana ("Metro Analytics"). No es un modelo entrenado desde cero por Intel: es una exportación y cuantización de detectores de objetos de terceros ya entrenados sobre COCO, concretamente YOLO26 de Ultralytics (variante por defecto) o DETR-ResNet-50 de Facebook como alternativa, con un filtrado en tiempo de ejecución que restringe las salidas a cuatro clases vehiculares: `car`, `motorcycle`, `bus` y `truck`.

El artefacto distribuido en el repositorio no contiene pesos en formato PyTorch, sino un script (`export_and_quantize.sh`) que descarga los pesos originales, los exporta a OpenVINO IR en FP32/FP16 y, opcionalmente, los cuantiza a INT8 mediante NNCF. El objetivo es el despliegue en CPU, GPU y NPU de Intel con DLStreamer, priorizando throughput en el borde sobre la flexibilidad del modelo base.

Su relevancia radica en que ofrece una tubería reproducible y con licencia MIT para poner en producción un detector de vehículos en hardware Intel, algo poco habitual en el ecosistema de detección de objetos, donde las licencias de los detectores de alto rendimiento (AGPL-3.0 en el caso de YOLO26) suelen ser un obstáculo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (Ultralytics, por defecto) o DETR-ResNet-50 (Facebook, alternativa). Ambos exportados a OpenVINO IR |
| Parametros totales | No disponible (depende de la variante: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` o `detr-resnet-50`; no se publican cifras) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantización mixta con NNCF) |
| Idiomas soportados | No aplica; el tag de idioma del repositorio es `en` |
| Licencia | MIT (repositorio). Los modelos base tienen licencias propias: YOLO26 AGPL-3.0, DETR Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`) generado por el script de exportación; los pesos originales son PyTorch y se descargan durante la exportación |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. El detector por defecto es YOLO26 de Ultralytics, un detector en tiempo real entrenado sobre COCO, disponible en cuatro variantes de tamaño (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`) con entrada de 640 x 640 y salida de forma `[1, 300, 6]`. Según la model card, YOLO26 es end-to-end y libre de NMS, de modo que no requiere supresión de no máximos manual. La alternativa es DETR-ResNet-50, un detector basado en transformer, también entrenado sobre COCO, con entrada de 800 x 800 y salida `[1, 100, 6]`; el script de exportación incrusta la normalización, la decodificación de cajas y el remapeo de clases dentro del IR de OpenVINO para que ambos modelos produzcan el mismo diseño de salida y los mismos identificadores de clase.

La cuantización INT8 se realiza con cuantización post-entrenamiento de NNCF y utiliza como calibración una única imagen de muestra incluida en el repositorio (`test.jpg`). La model card advierte explícitamente de que, para precisión de producción, esa imagen debe sustituirse por un conjunto representativo de fotogramas del sitio de despliegue. No se documentan detalles de dataset de entrenamiento, número de tokens, ni etapas de RLHF/DPO, porque el modelo no se entrena en este repositorio.

## Capacidades

- Detección de objetos en imágenes y flujos de vídeo, restringida en tiempo de ejecución a las clases `car` (id 2), `motorcycle` (id 3), `bus` (id 5) y `truck` (id 7).
- Localización de vehículos mediante cajas delimitadoras, con recuento de vehículos por fotograma en el ejemplo de OpenVINO.
- Inferencia acelerada en CPU, GPU y NPU de Intel mediante OpenVINO.
- Ejecución con DLStreamer para tuberías de vídeo.
- Variantes de precisión seleccionables: FP32, FP16 e INT8.
- Variantes de tamaño seleccionables: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`, o `detr-resnet-50`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión por computador.

## Casos de uso

- Monitorización de tráfico: contar vehículos en carreteras, intersecciones y rampas de autopista procesando fotogramas con OpenVINO en CPU o NPU; el filtrado a clases vehiculares evita post-procesado adicional.
- Ocupación de aparcamientos: detectar plazas libres en estructuras de estacionamiento a partir de imágenes fijas o vídeo, usando las variantes pequeñas (`yolo26n`, `yolo26s`) para despliegue de alto FPS en el borde.
- Analítica de peajes: clasificar el tipo de vehículo (`car`, `motorcycle`, `bus`, `truck`) en puntos de cobro, aprovechando los identificadores de clase fijos del modelo.
- Seguimiento de flotas: monitorizar movimientos de autobuses y camiones en depósitos y terminales mediante DLStreamer sobre flujos de vídeo continuos.
- Detección de incidentes: marcar vehículos detenidos o circulando en sentido contrario en carreteras; las variantes grandes (`yolo26m`, `yolo26l`) mejoran el recall en vehículos lejanos o parcialmente ocluidos.
- Despliegue en hardware Intel sin GPU dedicada: ejecutar la inferencia en CPU o NPU con el IR INT8 cuantizado por NNCF, reduciendo el coste energético en dispositivos de borde.
- Elección de detector según licencia: usar DETR-ResNet-50 (Apache-2.0) en lugar de YOLO26 (AGPL-3.0) cuando se requiera un detector transformer con licencia permisiva, aceptando un frame rate menor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la model card; depende de la variante elegida (`yolo26n` a `yolo26l` o `detr-resnet-50`) y de la precisión. El repositorio ocupa 0.0 GB porque no incluye pesos: se descargan durante la exportación.
- GPU recomendadas: no se especifican modelos concretos; la model card indica compatibilidad con CPU, GPU y NPU de Intel a través de OpenVINO.
- Compatibilidad por precisión: FP32 solo en CPU y GPU; FP16 e INT8 en CPU, GPU y NPU.
- Cabe en hardware de consumo: sí, al tratarse de detectores de tamaño pequeño/medio y ejecutarse en CPU y NPU de Intel; no se detallan GPUs de consumo concretas.
- Opciones de despliegue: OpenVINO (runtime), DLStreamer para tuberías de vídeo, y exportación desde PyTorch con `ultralytics` (YOLO26) o `transformers` + `torch` (DETR). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput: no se publican cifras; la model card solo señala cualitativamente que las variantes pequeñas son recomendadas para despliegue de alto FPS en el borde y que DETR es más pesado y funciona a menor frame rate.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia | Motor |
|---|---|---|---|---|---|
| YOLO26 (por defecto en este repo) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | OpenVINO |
| DETR-ResNet-50 (alternativa en este repo) | `detr-resnet-50` | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | OpenVINO |
| Intel/vehicle-detection (contenedor) | Envuelve a los dos anteriores | Según base | Según base | MIT (repositorio) | OpenVINO |

La model card recomienda YOLO26 para máximo throughput en dispositivos de borde y DETR cuando se prefiere un detector transformer con licencia permisiva, a costa de un frame rate menor. No se proporcionan comparativas de precisión (mAP) ni de latencia frente a otros detectores.

## Limitaciones y advertencias

- Licencia: el repositorio es MIT, pero el modelo base por defecto (YOLO26) es AGPL-3.0, lo que impone obligaciones de copyleft en uso comercial; para evitarlo debe elegirse DETR (Apache-2.0).
- La cuantización INT8 se calibra con una única imagen de muestra (`test.jpg`); la model card advierte de que debe sustituirse por fotogramas representativos del sitio de despliegue para mantener la precisión en producción.
- El filtrado a cuatro clases (`car`, `motorcycle`, `bus`, `truck`) descarta cualquier otro objeto detectado por el modelo base; no es un detector de propósito general.
- No hay datos publicados de precisión (mAP), recall ni latencia, por lo que no es posible evaluar el impacto de la cuantización sin medirlo en el propio despliegue.
- Las variantes grandes (`yolo26m`, `yolo26l`) mejoran el recall en vehículos lejanos u ocluidos, pero reducen el throughput; las pequeñas priorizan FPS sobre recall.
- DETR es más pesado y funciona a menor frame rate que YOLO26.
- Requiere Python 3.11+, OpenVINO y DLStreamer; el entorno virtual debe crearse con `--system-site-packages` para acceder a los paquetes del sistema.
- La validación previa se realizó con un stack de desarrollo RC1, según la model card.
- No se documentan sesgos ni riesgos de alucinación porque no es un modelo generativo; el riesgo principal es el de falsos negativos en vehículos ocluidos o lejanos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/vehicle-detection
- Script de exportación y cuantización: https://huggingface.co/Intel/vehicle-detection/resolve/main/export_and_quantize.sh
- Ejemplo de OpenVINO: https://huggingface.co/Intel/vehicle-detection/blob/main/openvino_sample.py
- Documentación de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR-ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
