# leeyunjai/easydetect

## Resumen

easydetect es una familia de modelos de detección de objetos en tiempo real desarrollada por leeyunjai (themakerrobot) y publicada bajo licencia Apache-2.0. El modelo se distribuye como una colección de detectores con backbone HGNetv2 y decodificador D-FINE, con variantes que van desde 4M hasta 62M de parámetros. Su propuesta principal es ofrecer detección de objetos precisa y ligera que se puede ejecutar sin GPU, usando OpenVINO o ONNX Runtime sobre CPU, NPU o incluso una Raspberry Pi, sin necesidad de PyTorch en inferencia.

El modelo ed-s, el más destacado en la model card, alcanza 0.485 COCO mAP50-95 con solo 10M de parámetros y predicción de cajas end-to-end sin NMS. La familia incluye además capacidades de segmentación (mediante MobileSAM), detección de keypoints corporales (17 puntos) y clasificación de imágenes sobre el mismo backbone. El paquete `easydetect` se instala con `pip install easydetect` y descarga automáticamente los pesos en formato OpenVINO IR, ONNX o PyTorch según la tarea.

La relevancia actual del modelo radica en su enfoque de despliegue en hardware modesto: 26 ms por imagen a 640 px en una CPU Intel Core Ultra 5, 38 ms en NPU, y 318 ms en una Raspberry Pi 4B con cuantización de 8 bits a 320 px. Esto lo posiciona como una opción práctica para aplicaciones de visión artificial en el borde (edge computing) donde no hay GPU disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector DETR-like con backbone HGNetv2 y decodificador D-FINE (3-6 capas) |
| Parámetros totales | 4M (ed-n), 10M (ed-s), 19M (ed-m), 31M (ed-l), 62M (ed-x) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantización | 8 bits (mencionado para Raspberry Pi); no se detallan más tipos |
| Idiomas soportados | No disponible (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin), ONNX (.onnx), PyTorch (.pt) |

## Arquitectura y entrenamiento

easydetect emplea una arquitectura de detección de objetos tipo DETR con backbone HGNetv2 (variantes B0, B2, B4 y B5 según el tamaño del modelo) y un decodificador D-FINE de 3 a 6 capas. La predicción de cajas es end-to-end, lo que elimina la necesidad de ajustar NMS (Non-Maximum Suppression). El modelo se entrena sobre el dataset COCO (80 clases) y se evalúa en COCO val2017 a 640 px, siguiendo la metodología reportada por los autores de D-FINE.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset más allá de COCO, ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de visión). Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La innovación principal declarada es la eficiencia computacional: el pipeline completo (resize, decodificación, dibujo) se ejecuta en 26 ms en CPU Intel y 38 ms en NPU, con la CPU libre en este último caso.

## Capacidades

- Detección de objetos en tiempo real con 80 clases COCO (ed-n, ed-s, ed-m, ed-l, ed-x).
- Predicción de cajas end-to-end sin NMS, lo que simplifica el post-procesado.
- Segmentación de instancias mediante MobileSAM (tarea `segment`).
- Detección de keypoints corporales con 17 puntos (tarea `pose`).
- Clasificación de imágenes sobre el mismo backbone (modelos `ed-s-224-cls` en easydetect hub).
- Ejecución en CPU, GPU (vía OpenCL) y NPU (Intel) con OpenVINO, y en ONNX Runtime para entornos ligeros como Raspberry Pi.
- Soporte de entrenamiento y exportación desde el paquete (`model.train(...)`).
- Modelos preentrenados para más de 200 datasets públicos en easydetect hub (peces, cartas, trigo, residuos, células sanguíneas, placas de circuito, etc.).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo (no aplicables a un modelo de visión).

## Casos de uso

- **Vigilancia y seguridad en el borde**: el modelo ed-s puede ejecutarse en una Raspberry Pi 4B a 318 ms por frame (320 px, 8 bits) para detectar personas u objetos en cámaras IP, sin necesidad de servidor GPU.
- **Control de calidad industrial**: con modelos de easydetect hub entrenados en datasets como gwhd (espigas de trigo) o placas de circuito, se puede inspeccionar producción en cadenas de montaje usando una NPU Intel que deja la CPU libre para otras tareas.
- **Análisis de imágenes médicas o biológicas**: los modelos preentrenados en datasets de células sanguíneas permiten contar y clasificar células en microscopía, con inferencia en CPU a 26 ms por imagen.
- **Clasificación y segmentación en aplicaciones de retail**: el clasificador `ed-s-224-cls` (por ejemplo, fashion-mnist) permite identificar productos o prendas en imágenes, integrándose en pipelines de e-commerce.
- **Detección de poses en tiempo real**: la tarea `pose` con 17 keypoints se puede usar en aplicaciones de fitness o análisis deportivo, ejecutándose en webcam con `model.predict(0, stream=True, show=True)`.
- **Automatización de laboratorios docentes**: easydetect lab permite etiquetar, entrenar y probar modelos en el navegador sin código, ideal para aulas y entornos offline.
- **Procesamiento de imágenes satelitales o de drones**: con modelos del hub entrenados en datasets específicos (por ejemplo, rf100-aquarium), se puede detectar fauna o cultivos en imágenes aéreas con hardware de bajo consumo.

## Benchmarks y rendimiento

| Modelo | Backbone | Decodificador | Parámetros | COCO mAP50-95 |
|---|---|---|---|---|
| ed-n | HGNetv2-B0 | 3 capas | 4M | 0.428 |
| ed-s | HGNetv2-B0 | 3 capas | 10M | 0.485 |
| ed-m | HGNetv2-B2 | 4 capas | 19M | 0.523 |
| ed-l | HGNetv2-B4 | 6 capas | 31M | 0.540 |
| ed-x | HGNetv2-B5 | 6 capas | 62M | 0.558 |

Resultados en COCO val2017 a 640 px, según reportan los autores de D-FINE. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- **VRAM estimada**: no aplica para inferencia en CPU/NPU; para GPU se desconoce el consumo exacto, pero al ser modelos de 4M-62M de parámetros, la memoria necesaria es mínima (inferior a 1 GB en FP32 para el modelo más grande).
- **GPU recomendadas**: RTX 5090 (probada vía OpenCL, 14 ms para ed-s y 40 ms para ed-l a 640 px). No se especifican otras GPU, pero cualquier GPU con soporte OpenCL o CUDA (a través de ONNX Runtime) podría funcionar.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer moderna; incluso en CPU integrada.
- **Opciones de despliegue**: OpenVINO (CPU, GPU, NPU), ONNX Runtime (CPU, Raspberry Pi), PyTorch (solo para entrenamiento). El paquete `easydetect` gestiona la descarga y ejecución.
- **Latencia y throughput**:
  - ed-s a 640 px: 26 ms en CPU (Intel Core Ultra 5 250K Plus), 38 ms en NPU, 14 ms en GPU (RTX 5090 vía OpenCL).
  - ed-l a 640 px: 76 ms en CPU, 74 ms en NPU, 40 ms en GPU.
  - ed-s a 320 px en 8 bits: 318 ms en Raspberry Pi 4B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/imagen | COCO mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| easydetect ed-s | 10M | 640 px | 0.485 | Apache-2.0 | Hugging Face, PyPI |
| YOLOv8n | ~3.2M | 640 px | ~0.37 (COCO) | AGPL-3.0 | Ultralytics |
| YOLOv8s | ~11.2M | 640 px | ~0.44 (COCO) | AGPL-3.0 | Ultralytics |
| D-FINE-S | ~10M | 640 px | ~0.48 (COCO) | Apache-2.0 | GitHub |

No se dispone de datos comparativos oficiales en la información proporcionada para otros modelos; los valores de YOLOv8 y D-FINE son aproximados y deben verificarse en sus respectivas documentaciones. La principal ventaja de easydetect frente a YOLO es su licencia Apache-2.0 (YOLO usa AGPL-3.0) y su enfoque sin NMS.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos, pero al entrenarse en COCO (80 clases genéricas), puede tener un rendimiento inferior en dominios muy especializados sin fine-tuning.
- **Riesgo de alucinación**: no aplica en el sentido de generación de texto, pero puede producir detecciones falsas positivas en imágenes con objetos ambiguos o de clases no representadas.
- **Limitaciones de contexto o idioma**: no aplica (modelo de visión); no se especifican limitaciones de resolución más allá de las probadas (320 px, 640 px).
- **Restricciones de licencia**: Apache-2.0 permite uso comercial sin restricciones, pero los modelos de easydetect hub pueden tener licencias derivadas de sus datasets originales; se debe verificar cada modelo.
- **Caveats para producción**: la model card indica `inference: false` en los metadatos, lo que puede referirse a que no se ejecuta directamente con la librería `transformers`; es necesario usar el paquete `easydetect`. El tamaño del repo es de 18.4 GB, lo que implica una descarga considerable. La cuantización a 8 bits solo se menciona para Raspberry Pi, sin detalles sobre precisión tras cuantización.

## Enlaces

- [Hugging Face: leeyunjai/easydetect](https://huggingface.co/leeyunjai/easydetect)
- [Sitio web oficial](https://themakerrobot.github.io/easydetect/)
- [GitHub: themakerrobot/easydetect](https://github.com/themakerrobot/easydetect)
- [PyPI: easydetect](https://pypi.org/project/easydetect/)
- [easydetect hub (200+ datasets)](https://huggingface.co/leeyunjai/easydetect-hub)
- [Space de demostración](https://huggingface.co/spaces/leeyunjai/easydetect)
- [easydetect lab (entrenamiento sin código)](https://themakerrobot.github.io/easydetect-lab/)
- [Paper D-FINE (arXiv:2410.13842)](https://arxiv.org/abs/2410.13842)
- [Documentación de rendimiento](https://github.com/themakerrobot/easydetect/blob/main/docs/performance.md)
