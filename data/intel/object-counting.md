# Intel/object-counting

## Resumen

Intel/object-counting es un caso de uso de analítica urbana ("Metro Analytics") publicado por Intel que combina detección de objetos y conteo por clase sobre las 80 categorías del dataset COCO. No es un modelo entrenado desde cero: es un paquete de exportación y cuantización que convierte detectores de referencia (YOLO26 de Ultralytics como opción por defecto, o DETR ResNet-50 de Facebook como alternativa) a formato OpenVINO IR y añade una capa fina de agregación para reportar cuántos objetos de cada clase aparecen en una imagen o por fotograma de vídeo.

El repositorio incluye scripts (`export_and_quantize.sh`) que descargan los pesos originales en PyTorch, los exportan a OpenVINO IR en FP32 o FP16 y, opcionalmente, los cuantizan a INT8 mediante NNCF post-training quantization. El objetivo es el despliegue en hardware Intel (CPU, GPU y NPU) con DLStreamer para pipelines de vídeo en tiempo real, con variantes de YOLO26 (`n`, `s`, `m`, `l`) que permiten ajustar el compromiso entre tasa de fotogramas y recall en objetos pequeños o lejanos.

Su relevancia radica en que ofrece un flujo reproducible y listo para producción de conteo de personas, vehículos e inventario en escenarios de movilidad y logística, con licencia MIT para el envoltorio y opciones de detector con licencias distintas (AGPL-3.0 para YOLO26, Apache-2.0 para DETR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos CNN (YOLO26, familia Ultralytics) o transformer (DETR ResNet-50); capa de agregación de conteo por clase |
| Parametros totales | no disponible (depende de la variante: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` o `detr-resnet-50`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision mediante NNCF) |
| Idiomas soportados | en (etiquetas de clase COCO en inglés) |
| Licencia | MIT para el repositorio; el detector base tiene su propia licencia (YOLO26: AGPL-3.0; DETR: Apache-2.0) |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`); pesos originales en PyTorch |
| Entrada | 640 x 640 (YOLO26) u 800 x 800 (DETR) |
| Salida | `[1, 300, 6]` (YOLO26) o `[1, 100, 6]` (DETR) |
| Clases detectadas | 80 clases COCO, contadas por clase |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU y NPU (FP32 no soportado en NPU) |
| Libreria | openvino |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: reutiliza detectores preentrenados en COCO. La opción por defecto es YOLO26 de Ultralytics, un detector CNN en tiempo real disponible en cuatro escalas (`n`, `s`, `m`, `l`); la alternativa es DETR ResNet-50 de Facebook, un detector basado en transformer y libre de NMS. El script de exportación incrusta en el IR de OpenVINO la normalización, la decodificación de cajas y el remapeo de clases de DETR, de modo que ambos modelos producen el mismo layout de salida y los mismos identificadores de clase, permitiendo intercambiarlos sin cambiar el código de la aplicación.

El conteo se implementa como una capa de agregación sobre las detecciones: se agrupan las cajas por clase y se reporta el número de instancias por imagen o por fotograma. La cuantización INT8 se realiza con NNCF post-training quantization usando la imagen de muestra incluida en el repositorio como conjunto de calibración. No se documentan en la información disponible detalles sobre el número de tokens, composición del dataset de entrenamiento ni fases de RLHF/DPO, ya que son modelos de visión preentrenados por terceros.

## Capacidades

- Detección de objetos sobre las 80 clases del dataset COCO.
- Conteo agregado por clase en imágenes individuales y por fotograma en vídeo.
- Procesamiento de vídeo en tiempo real mediante DLStreamer.
- Ejecución en CPU, GPU y NPU de Intel con OpenVINO (FP16 e INT8 en los tres; FP32 solo en CPU y GPU).
- Cuantización INT8 con NNCF para reducir huella de memoria y latencia.
- Intercambio de detector (YOLO26 o DETR) manteniendo el mismo contrato de entrada/salida.
- Selección de variante de YOLO26 para equilibrar tasa de fotogramas y recall.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües más allá de las etiquetas de clase en inglés.

## Casos de uso

- Ocupación en estaciones y plataformas: contar personas en una zona de espera por fotograma con `yolo26n` o `yolo26s` en CPU/NPU, agregando los conteos en series temporales para métricas de afluencia.
- Conteo de vehículos en intersecciones: detectar coches, autobuses y camiones con `yolo26m` o `yolo26l` para mejorar el recall en objetos lejanos, integrado en un pipeline de DLStreamer sobre vídeo de tráfico.
- Inventario en zona controlada: contar bolsas, botellas u otros ítems COCO dentro de una región de interés, usando la capa de agregación por clase sobre las detecciones del detector.
- Métricas de throughput: acumular conteos por fotograma en ventanas de tiempo para calcular tasas de paso y detectar picos, aprovechando la inferencia INT8 de baja latencia.
- Despliegue en edge con NPU: ejecutar `yolo26n` en FP16 o INT8 sobre NPU Intel para cámaras con restricciones de consumo y alta tasa de fotogramas.
- Análisis retrospectivo de vídeo: procesar grabaciones con DETR ResNet-50 cuando se prefiera un detector transformer con licencia Apache-2.0, aceptando una tasa de fotogramas menor.
- Validación de pipelines de visión: usar el repositorio como base reproducible para comparar precisión y rendimiento entre YOLO26 y DETR en el mismo hardware antes de fijar un detector en producción.
- Conteo direccional complementario: combinarlo con el caso de uso `vehicle-entry-exit-logging` de Intel para obtener entradas y salidas por línea de cruce además del conteo absoluto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la información proporcionada; depende de la variante (`yolo26n` a `yolo26l` o `detr-resnet-50`) y de la precisión (FP32, FP16, INT8).
- GPU recomendadas: no se especifican modelos concretos; el repositorio declara soporte para CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad por precisión: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Ejecución en GPU de consumo: no disponible; el foco del repositorio es hardware Intel con OpenVINO, no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: OpenVINO (IR `.xml`/`.bin`), DLStreamer para pipelines de vídeo, scripts de exportación y cuantización incluidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput: no disponibles; el material indica únicamente que `yolo26n` y `yolo26s` se recomiendan para despliegue edge de alto FPS y que DETR es más pesado y corre a menor tasa de fotogramas.
- Requisitos de entorno: Python 3.11+, OpenVINO GenAI y DLStreamer (guía de instalación en Ubuntu), con el entorno virtual creado con `--system-site-packages`.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (`n`/`s`/`m`/`l`) | Detector CNN en tiempo real | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Opción por defecto; máxima tasa de fotogramas en edge |
| DETR ResNet-50 | Detector transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Alternativa con licencia permisiva; más pesado y menor FPS |
| Intel/object-counting (este repo) | Envoltorio OpenVINO + conteo | Heredada del detector | Heredada del detector | MIT (envoltorio) | Añade exportación a IR, cuantización INT8 y agregación de conteo |

No se dispone de datos de benchmarks ni de comparativas de precisión frente a otros detectores en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no entrena modelos: la precisión final depende íntegramente del detector base elegido (YOLO26 o DETR) y de su entrenamiento original en COCO.
- Solo detecta las 80 clases de COCO; objetos fuera de ese conjunto no se contabilizan.
- La calibración INT8 usa una única imagen de muestra incluida en el repositorio, lo que puede degradar la precisión en dominios visuales distintos al de calibración.
- La licencia MIT del repositorio no cubre los pesos del detector: YOLO26 es AGPL-3.0, con implicaciones para uso comercial y distribución; DETR es Apache-2.0 y evita ese problema a costa de rendimiento.
- FP32 no está soportado en NPU; en NPU hay que usar FP16 o INT8.
- El conteo es una agregación simple por clase y fotograma; no resuelve identidad, seguimiento entre fotogramas ni conteo direccional (para eso se remite a `vehicle-entry-exit-logging`).
- No se documentan sesgos específicos ni tasas de alucinación (no aplica a un detector), pero sí el riesgo habitual de falsos positivos y falsos negativos en escenas con oclusiones o baja iluminación.
- El material indica que la validación previa se realizó con un stack de desarrollo RC1, por lo que pueden existir diferencias de comportamiento con versiones estables de OpenVINO y DLStreamer.
- No se proporcionan datos de latencia, throughput ni huella de memoria, lo que impide dimensionar hardware sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/object-counting
- Documentación de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Caso de uso relacionado (vehicle-entry-exit-logging): https://huggingface.co/Intel/vehicle-entry-exit-logging
- Guía de instalación de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Vídeo de muestra `person-bicycle-car-detection.mp4`: https://github.com/intel-iot-devkit/sample-videos/blob/master/person-bicycle-car-detection.mp4
- Script de exportación y cuantización: https://huggingface.co/Intel/object-counting/resolve/main/export_and_quantize.sh
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
