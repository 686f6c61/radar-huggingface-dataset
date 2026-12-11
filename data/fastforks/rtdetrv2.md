# fastforks/rtdetrv2

## Resumen

RT-DETRv2 es un detector de objetos en tiempo real desarrollado por Baidu (Lv et al., 2024) que combina un backbone ResNet-vd con un encoder híbrido y un decodificador basado en deformable attention. A diferencia de los detectores DETR clásicos, elimina la necesidad de NMS (supresión no máxima) y ofrece detección end-to-end, lo que simplifica el pipeline de inferencia y reduce la latencia. El repositorio `fastforks/rtdetrv2` es una model card de integración: no aloja pesos, sino que documenta cómo descargar los pesos originales de los autores y verificarlos mediante SHA-256.

La relevancia de esta ficha radica en que `fastforks` proporciona una capa de abstracción sobre la implementación original, con backends `portable` y `kernels` optimizados, y benchmarks de velocidad y memoria medidos en una RTX 5060 Ti de 16 GB. Esto facilita la integración del modelo en pipelines de producción sin depender directamente del código original de RT-DETR. El repositorio incluye cinco variantes (S, M, M*, L, X) con distintos backbones ResNet-vd (R18, R34, R50, R101).

El modelo está entrenado sobre COCO 2017 con backbones preentrenados en ImageNet-1k, y soporta entrada de cualquier resolución H×W ≥ 32 (padded a múltiplo de 32). La licencia del código es Apache-2.0, aunque los autores no declaran una licencia separada para los pesos; el repositorio asume Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone ResNet-vd + encoder híbrido (1 capa de atención + CSP-RepVGG FPN) + decodificador con deformable attention sobre 300 queries |
| Parametros totales | No disponible (varía por variante: R18, R34, R50, R101) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada H×W ≥ 32, padded a múltiplo de 32) |
| Tipos de cuantizacion | fp16 (probado); fp32 (original); no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (detección de objetos; clases COCO en inglés) |
| Licencia | Código: Apache-2.0; pesos: no declarada por los autores, asumida Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch); exportable a ONNX y TensorRT |

## Arquitectura y entrenamiento

RT-DETRv2 sigue la estela de RT-DETR pero introduce mejoras en el encoder y el decodificador. El backbone es una ResNet-vd (variante con convoluciones deformables) preentrenada en ImageNet-1k (PaddleClas). El encoder híbrido combina una única capa de atención con una pirámide de características CSP-RepVGG, lo que reduce el coste computacional frente a encoders transformer completos. El decodificador utiliza deformable attention sobre 300 queries seleccionadas, eliminando la necesidad de NMS y permitiendo detección end-to-end.

El entrenamiento se realizó sobre COCO 2017 (train, anotaciones de instancia) durante 72 a 84 épocas según la variante, con los backbones inicializados desde ImageNet-1k. No se documenta en la información proporcionada el uso de RLHF/DPO (no aplica a detección) ni innovaciones adicionales como decodificación especulativa. La innovación principal es la eliminación de NMS y el diseño híbrido del encoder, que permite latencias de 4-15 ms en GPU consumer según variante y backend.

## Capacidades

- Detección de objetos end-to-end: devuelve cajas, puntuaciones y etiquetas de clase COCO sin NMS.
- Segmentación de instancias: la model card menciona `instance-segmentation` en los tags, aunque la descripción principal se centra en detección.
- Entrada de imagen RGB única con resolución arbitraria (H×W ≥ 32, padded a múltiplo de 32); probado hasta 3000×4000.
- Clases COCO (80 categorías) a la resolución de entrada.
- Backends `portable` y `kernels` con optimizaciones de velocidad (hasta 4.6× vs original en `kernels`).
- Exportación a ONNX y TensorRT (fp16) para despliegue en producción.
- No soporta tool calling, agentes, multi-step reasoning ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Vigilancia y análisis de vídeo en tiempo real: el modelo procesa frames a 800×1344 en 4-15 ms según variante y backend, lo que permite pipelines de detección a más de 60 FPS en GPU consumer. Adecuado para sistemas de seguridad con requisitos de baja latencia.
- Detección en imágenes de alta resolución: soporta entradas de hasta 3000×4000 con un pico de memoria de 0.5-0.6 GiB en fp16, lo que lo hace viable para inspección industrial o análisis de imágenes satelitales sin trocear.
- Preprocesado para pipelines de visión artificial: al no requerir NMS, simplifica la integración en sistemas embebidos o servicios donde la latencia del postprocesado es crítica.
- Automatización de inventario y logística: detección de objetos en almacenes o cadenas de montaje con clases COCO (personas, vehículos, productos genéricos) y despliegue en GPU RTX 5060 Ti o superiores.
- Investigación en detección end-to-end: base para experimentos sobre decodificadores DETR sin NMS, con pesos verificados por SHA-256 y código Apache-2.0.
- Despliegue en producción con TensorRT: la exportación a TensorRT fp16 reduce la latencia a 1.81-3.32 ms (según variante), adecuado para servicios de inferencia de alta concurrencia.
- Análisis de imágenes médicas o científicas: la capacidad de procesar resoluciones altas sin pérdida de memoria permite detectar estructuras pequeñas en imágenes de microscopía o radiología (con las limitaciones de las clases COCO).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad y memoria, medidos en una RTX 5060 Ti 16 GB:

| Variante | Entrada | Tiempo portable (ms) | Tiempo kernels (ms) | TensorRT fp16 (ms) | Memoria pico portable (MiB) |
|---|---|---|---|---|---|
| `rtdetrv2-l-coco` | 800×1344 | 12.4 | 6.53 | 3.32 | 180 / 200 |
| `rtdetrv2-m-coco` | 800×1344 | 9.96 | 5.19 | 2.42 | 159 / 190 |
| `rtdetrv2-ms-coco` | 800×1344 | 11.1 | 5.40 | 2.62 | 169 / 202 |
| `rtdetrv2-s-coco` | 800×1344 | 9.60 | 4.10 | 1.81 | 137 / 166 |
| `rtdetrv2-x-coco` | 800×1344 | 14.9 | 9.17 | No disponible | 247 / 278 |

## Requisitos de hardware

- VRAM estimada para inferencia: 137-247 MiB (allocated) en fp16 para entrada 800×1344, según variante; hasta 0.6 GiB para entrada 3000×4000.
- GPU recomendadas: RTX 5060 Ti 16 GB (medido), RTX 4090, A100, H100; cualquier GPU con ≥ 1 GiB de VRAM libre para las variantes pequeñas.
- Cabe en GPU consumer: sí, todas las variantes caben en GPUs con 4 GB o más (RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (optimizado), `torch.compile`, ONNX Runtime, TensorRT (fp16).
- Latencia: 1.81-3.32 ms con TensorRT fp16; 4.10-9.17 ms con backend `kernels`; 9.60-14.9 ms con `portable` (entrada 800×1344).
- Throughput estimado: hasta ~550 FPS con TensorRT fp16 en la variante S (1.81 ms por frame); ~110-240 FPS con backend `kernels`.
- Tiempo de carga: 1.37-2.14 s (portable/kernels); primera llamada: 0.28-0.39 s.
- Preparación de TensorRT: 42-48 s (ONNX + engine build).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RT-DETRv2 (este) | No disponible (R18-R101) | H×W ≥ 32, hasta 3000×4000 | Apache-2.0 (código); pesos asumidos Apache-2.0 | Hugging Face (model card), GitHub |
| RT-DETR (v1) | No disponible | Similar | Apache-2.0 | GitHub, Hugging Face |
| YOLOv8/v9 | No disponible | 640×640 típico | AGPL-3.0 (Ultralytics) | GitHub, Hugging Face |
| DETR | No disponible | 800×1333 típico | Apache-2.0 | GitHub, Hugging Face |

No se dispone de datos de precisión (mAP) para comparar rendimiento entre estos modelos en la información proporcionada. La ventaja principal de RT-DETRv2 frente a YOLO es la eliminación de NMS y la licencia Apache-2.0 (frente a AGPL-3.0 de Ultralytics), lo que facilita el uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado solo en COCO 2017 (80 clases genéricas); puede tener sesgos de representación demográfica y geográfica presentes en COCO.
- Riesgo de alucinación: en detección, se traduce en falsos positivos o cajas mal localizadas, especialmente en clases poco representadas o imágenes fuera de dominio.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; las clases están en inglés y limitadas a COCO. No soporta otros idiomas ni vocabularios personalizados sin reentrenamiento.
- Restricciones de licencia: el código es Apache-2.0, pero los autores no declaran licencia para los pesos; el repositorio asume Apache-2.0 para uso comercial. Verificar antes de uso en producción.
- Caveat importante: este repositorio no aloja pesos; depende de enlaces externos (GitHub de los autores) y verificación SHA-256. Si los enlaces cambian, la integración puede romperse.
- El backend `kernels` requiere el paquete `fastforks/kernels`; el backend `portable` es más lento pero no depende de kernels personalizados.
- No se documentan resultados de mAP ni comparativas de precisión con otros detectores; no se puede evaluar la calidad de detección solo con los datos de velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rtdetrv2
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original RT-DETR: https://github.com/lyuwenyu/RT-DETR (commit `df2a96c8c3a0`)
- Licencia original: https://github.com/lyuwenyu/RT-DETR/blob/df2a96c8c3a098567a1149bf0248da6efe6d495d/LICENSE
- Pesos variante L: https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r50vd_6x_coco_ema.pth
- Pesos variante M: https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r34vd_120e_coco_ema.pth
- Pesos variante M*: https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r50vd_m_7x_coco_ema.pth
- Pesos variante S: https://github.com/lyuwenyu/storage/releases/download/v0.2/rtdetrv2_r18vd_120e_coco_rerun_48.1.pth
- Pesos variante X: https://github.com/lyuwenyu/storage/releases/download/v0.1/rtdetrv2_r101vd_6x_coco_from_paddle.pth
- Card TOML con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/rtdetrv2/card.toml
