# fastforks/rfdetr

## Resumen

RF-DETR es una familia de modelos de detección de objetos e instancia en tiempo real desarrollada por Roboflow en 2025. Se trata de un detector end-to-end que elimina la necesidad de supresión de no máximos (NMS) en el postprocesado, combinando un backbone DINOv2-small con atención por ventanas, un proyector de una sola escala y un decodificador de atención deformable sobre 100 a 300 consultas. El resultado son cajas, puntuaciones y clases COCO directamente a la resolución de entrada, más máscaras de instancia en las variantes Seg.

La familia cubre diez variantes: cuatro de detección (N, S, M, L) y seis de segmentación de instancias (N, S, M, L, XL, 2XL). La imagen se redimensiona a un cuadrado de entre 384 y 768 píxeles según la variante, aunque el modelo acepta entradas de cualquier tamaño H x W mayor o igual a 32, con relleno hasta múltiplo de 32. La relevancia actual radica en su licencia Apache-2.0 para pesos y código, su naturaleza end-to-end sin NMS y su rendimiento en GPUs de consumo.

Este repositorio concreto (`fastforks/rfdetr`) es únicamente una model card: no aloja pesos. El proyecto fastforks descarga los pesos de los autores desde los enlaces oficiales de Roboflow y los verifica contra hashes SHA-256. Se trata de un paquete de investigación, marcado como experimental, con backends `portable` y `kernels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer end-to-end con backbone DINOv2-small, atención por ventanas, proyector de una escala y decodificador de atención deformable |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp16 para inferencia portable (fp32 en el original); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `.pth` (PyTorch); no se distribuyen pesos en este repositorio |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Tarea | Detección de objetos y segmentación de instancias |
| Variantes | Detección: N, S, M, L. Segmentación: N, S, M, L, XL, 2XL |
| Resolución de entrada | Cuadrada de 384 a 768 px según variante; acepta cualquier H x W >= 32 (múltiplo de 32) |
| Consultas | 100 a 300 según variante |
| Salidas | `boxes`, `scores`, `labels`, `masks` |
| Backends | `portable`, `kernels` |
| Clases | COCO (80 clases) |
| Librería | `fastforks` |

## Arquitectura y entrenamiento

RF-DETR emplea un backbone DINOv2-small preentrenado sobre LVD-142M (el conjunto de imágenes web curado por DINOv2, no publicado). Sobre ese backbone se aplica atención por ventanas y un proyector de una sola escala que alimenta un decodificador de atención deformable. El decodificador opera sobre entre 100 y 300 consultas y produce directamente cajas normalizadas, logits de clase y, en las variantes Seg, logits de máscara, sin necesidad de NMS. El módulo `module()` del paquete portable devuelve la red completa.

En cuanto a datos de entrenamiento, la detección se entrena sobre COCO 2017 (anotaciones de instancia) y se preentrena en Objects365 (anotaciones de caja). El backbone DINOv2-small proviene del preentrenamiento sobre LVD-142M. La procedencia intermedia completa del entrenamiento no está detallada en la información disponible. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo de visión. La innovación técnica principal es la eliminación del NMS gracias al enfoque end-to-end con consultas, junto con la atención deformable y el proyector de una sola escala, que reducen el coste computacional frente a arquitecturas multi-escala.

## Capacidades

- Detección de objetos en tiempo real con cajas, puntuaciones y etiquetas de las 80 clases COCO.
- Segmentación de instancias con máscaras por objeto en las variantes Seg (N a 2XL).
- Inferencia end-to-end sin NMS, lo que simplifica el postprocesado y reduce la latencia.
- Entrada de resolución flexible: cualquier imagen RGB de tamaño H x W mayor o igual a 32, con relleno a múltiplo de 32.
- Dos backends de ejecución: `portable` (compatible con PyTorch estándar) y `kernels` (kernels optimizados, con aceleraciones de hasta 4,4x).
- Verificación de integridad de pesos mediante SHA-256 en la descarga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Videovigilancia y análisis de aforo: el modelo detecta personas y objetos en flujos de vídeo con latencias de 2,4 a 26 ms por fotograma según variante y backend, lo que permite procesar múltiples cámaras en una sola GPU.
- Automatización industrial y control de calidad: las variantes Seg permiten delimitar con precisión máscaras de piezas defectuosas sobre líneas de producción, con memoria pico inferior a 500 MiB incluso a 3000x4000.
- Conteo y seguimiento en retail: la detección end-to-end sin NMS simplifica el pipeline de seguimiento multi-objeto, ya que las cajas salen directamente listas para asociar entre fotogramas.
- Análisis de imágenes médicas o satelitales de alta resolución: la entrada flexible hasta 3000x4000 con solo 0,5 GiB de memoria pico permite procesar imágenes grandes sin trocear en exceso.
- Robótica y vehículos autónomos: la variante N con backend `kernels` ofrece 2,39 ms por inferencia a 800x1344, adecuada para bucles de control en tiempo real.
- Anotación asistida y preetiquetado de datasets: las variantes Seg generan máscaras de instancia que pueden servir como propuestas iniciales para revisión humana.
- Aplicaciones de realidad aumentada: la segmentación de instancias en tiempo real permite recortar objetos del fondo para superponer capas virtuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, AP50, etc.) en la información disponible. Sí se documentan métricas de velocidad y memoria sobre entradas sintéticas de 800x1344:

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB asignada/reservada) |
|---|---|---|---|---|---|
| rf-detr-n-coco | 10,5 | 9,39 | 2,39 | 4,4x | 117 / 140 |
| rf-detr-s-coco | 11,2 | 10,0 | 3,33 | 3,3x | 128 / 148 |
| rf-detr-m-coco | 11,8 | 10,6 | 3,86 | 3,0x | 136 / 156 |
| rf-detr-l-coco | 11,8 | 10,6 | 5,30 | 2,2x | 149 / 184 |
| rf-detr-seg-n-coco | 13,0 | 11,7 | 3,68 | 3,5x | 125 / 148 |
| rf-detr-seg-s-coco | 13,0 | 12,0 | 4,28 | 3,0x | 132 / 154 |
| rf-detr-seg-m-coco | 14,4 | 13,3 | 5,31 | 2,7x | 141 / 180 |
| rf-detr-seg-l-coco | 15,3 | 14,1 | 6,60 | 2,3x | 150 / 168 |
| rf-detr-seg-xl-coco | 18,7 | 18,1 | 10,4 | 1,8x | 177 / 206 |
| rf-detr-seg-2xl-coco | 25,6 | 26,0 | 16,0 | 1,6x | 207 / 228 |

## Requisitos de hardware

- VRAM estimada: entre 117 y 207 MiB de memoria pico asignada en backend portable para entradas de 800x1344, según variante. A 3000x4000 la memoria pico es de 0,5 GiB (asignada y reservada) para todas las variantes.
- GPU recomendadas: cualquier GPU con soporte CUDA. Los datos de referencia se obtuvieron en una RTX 5060 Ti de 16 GB. Para producción de alto rendimiento se recomiendan A100, H100 o L40S.
- Cabe holgadamente en GPUs de consumo: sí, todas las variantes caben en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: paquete `fastforks` con backends `portable` (PyTorch) y `kernels` (optimizado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: entre 2,39 ms (N, kernels) y 26,0 ms (Seg 2XL, portable) por imagen a 800x1344. El backend `kernels` ofrece aceleraciones de 1,6x a 4,4x frente al original.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión para comparar directamente con alternativas como DETR, Deformable DETR, YOLOv8/YOLOv11 o RT-DETR. La información proporcionada no incluye métricas de mAP ni comparaciones con otros detectores. Se indica "no disponible" para los campos de rendimiento comparado.

| Modelo | Tipo | Licencia | End-to-end sin NMS | Pesos disponibles |
|---|---|---|---|---|
| RF-DETR (N a 2XL) | Detección + segmentación | Apache-2.0 | Sí | Sí (externos, vía Roboflow) |
| DETR / Deformable DETR | Detección | Apache-2.0 | Sí | Sí |
| YOLOv8 / YOLOv11 | Detección | AGPL-3.0 (Ultralytics) | No | Sí |
| RT-DETR | Detección | Apache-2.0 | Sí | Sí |

## Limitaciones y advertencias

- El repositorio no aloja pesos: la descarga depende de enlaces externos de Roboflow y de la verificación SHA-256; si los enlaces cambian o caen, el modelo no se puede obtener.
- Marcado como "experimental" y como paquete de investigación: no se garantiza estabilidad de API ni soporte para producción.
- Solo detecta las 80 clases COCO; no hay clases personalizadas sin reentrenamiento.
- No se documentan sesgos específicos, pero al entrenarse sobre COCO 2017 y Objects365 hereda los sesgos de representación de esos datasets.
- Riesgo de alucinación: como detector, puede producir falsos positivos en escenas ambiguas u objetos parcialmente ocluidos; no se documentan umbrales de confianza calibrados.
- La procedencia intermedia completa del entrenamiento no está detallada, lo que dificulta auditorías de datos.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte que se revise la licencia antes de cualquier uso distinto de la investigación.
- El backbone DINOv2-small se preentrenó sobre LVD-142M, un conjunto no publicado, lo que limita la trazabilidad completa de los datos.
- No soporta entrada por lotes documentada ni otros formatos de imagen que RGB.
- La resolución de entrada se redimensiona a cuadrado según variante, lo que puede distorsionar la relación de aspecto si no se gestiona externamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/rfdetr
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Roboflow: https://github.com/roboflow/rf-detr (commit `5b22dfc09406`)
- Paper de RF-DETR: https://arxiv.org/abs/2511.09554
- Fichero `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/rfdetr/card.toml
- Evidencia de licencia: https://github.com/roboflow/rf-detr/blob/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/README.md#license
- Pesos de detección: https://repo.roboflow.com/rfdetr/rf-detr-large-2026.pth, https://repo.roboflow.com/rfdetr/medium_coco/checkpoint_best_regular.pth, https://repo.roboflow.com/rfdetr/nano_coco/checkpoint_best_regular.pth, https://repo.roboflow.com/rfdetr/small_coco/checkpoint_best_regular.pth
- Pesos de segmentación: https://repo.roboflow.com/rfdetr/rf-detr-seg-2xl-ft.pth, https://repo.roboflow.com/rfdetr/rf-detr-seg-xl-ft.pth, https://repo.roboflow.com/rfdetr/rf-detr-seg-l-ft.pth, https://repo.roboflow.com/rfdetr/rf-detr-seg-m-ft.pth, https://repo.roboflow.com/rfdetr/rf-detr-seg-s-ft.pth, https://repo.roboflow.com/rfdetr/rf-detr-seg-n-ft.pth
