# fastforks/rfdetr

## Resumen

RF-DETR es una familia de modelos de deteccion de objetos e instancias en tiempo real desarrollada por Roboflow (2025) y redistribuida en el ecosistema fastforks. Combina un backbone DINOv2-small con atencion por ventanas, un proyector de escala unica y un decoder de atencion deformable sobre entre 100 y 300 queries, lo que permite deteccion end-to-end sin NMS (Non-Maximum Suppression). Los modelos devuelven cajas, puntuaciones, clases COCO y, en las variantes Seg, mascaras de instancia.

La familia cubre diez variantes: cuatro de deteccion (N, S, M, L) y seis de segmentacion (Seg N, S, M, L, XL y 2XL). La entrada es una unica imagen RGB redimensionada a un cuadrado de 384 a 768 px segun la variante. El repositorio de Hugging Face no aloja pesos: fastforks descarga los checkpoints originales de Roboflow y los valida contra un hash SHA-256.

Su relevancia radica en ofrecer deteccion end-to-end sin postprocesado NMS con tiempos de inferencia de 1,51 a 8,53 ms en el backend de kernels (800x1344) y picos de memoria de 105 a 216 MiB en el backend portable, lo que lo hace viable en GPUs de consumo. La licencia Apache-2.0 de los pesos permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (DINOv2-small backbone con atencion por ventanas, proyector de escala unica y decoder de atencion deformable sobre 100-300 queries) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 384 a 768 px segun variante, cualquier H x W >= 32 rellenado a multiplo de 32) |
| Tipos de cuantizacion | fp16 (probado con backend portable); fp32 en el modelo original |
| Idiomas soportados | no aplicable (modelo de vision; clases COCO) |
| Licencia | Apache-2.0 (codigo y pesos; paquete de investigacion segun el autor, revisar antes de otros usos) |
| Formato de pesos | `.pth` (PyTorch), alojados en repositorio de Roboflow, no en Hugging Face |

## Arquitectura y entrenamiento

RF-DETR emplea un backbone DINOv2-small preentrenado en LVD-142M, un conjunto de imagenes web curado por Meta que no se ha publicado. Sobre ese backbone, el modelo aplica atencion por ventanas y un proyector de escala unica que alimenta un decoder de atencion deformable con 100 a 300 queries. La salida comprende cajas normalizadas, logits de clase y, en las variantes Seg, logits de mascara. La arquitectura no requiere NMS, lo que simplifica el pipeline de inferencia.

El entrenamiento usa COCO 2017 (anotaciones de instancia) y Objects365 (anotaciones de cajas) como datos de deteccion; el paper (arXiv:2511.09554) indica que el preentrenamiento de deteccion se realiza sobre Objects365. La procedencia completa del entrenamiento intermedio no se declara. No se especifica si hubo RLHF o DPO (no aplica a un modelo de vision, pero tampoco se detallan tecnicas de ajuste fino). El input se redimensiona a un cuadrado de 384 a 768 px segun la variante, aunque el backend portable acepta cualquier resolucion H x W >= 32 rellenada a multiplo de 32.

## Capacidades

- Deteccion de objetos en tiempo real con cajas delimitadoras, etiquetas de clase COCO y puntuaciones de confianza.
- Segmentacion de instancias en las variantes Seg (mascaras por instancia).
- Inferencia end-to-end sin NMS ni postprocesado de supresion de cajas.
- Dos backends de ejecucion: `portable` (PyTorch, fp16) y `kernels` (acelerado por CUDA, hasta 6,9x mas rapido que el modelo original).
- Entrada de imagen RGB unica con resolucion flexible (>= 32 px, multiplo de 32).
- Capacidades multilingues: no aplicable (modelo de vision sin componente de lenguaje).
- Modos especiales: no disponible (no hay thinking mode ni otras capacidades adicionales documentadas).

## Casos de uso

- Deteccion en video en directo: con tiempos de 1,51 ms (N) a 8,53 ms (2XL) por imagen en 800x1344 en el backend de kernels, el modelo puede procesar flujos de video a 60 fps o mas en GPUs de consumo, adecuado para vigilancia, conteo de personas o analisis de trafico.
- Segmentacion de instancias en imagenes medicas o industriales: las variantes Seg producen mascaras por objeto, utiles para medir areas, contar celulas o inspeccionar defectos en lineas de produccion.
- Pipelines de vision en produccion: la ausencia de NMS elimina un cuello de botella de postprocesado y simplifica la integracion en servicios con baja latencia.
- Analisis de imagenes de gran resolucion: el backend portable soporta entradas de hasta 3000x4000 px con 0,5 GiB de pico de memoria, lo que permite inspeccion aerea, satelital o de documentos a alta resolucion.
- Aplicaciones en dispositivos con poca VRAM: los modelos N y S ocupan 105 y 114 MiB en el backend portable, viables en GPUs de 4-8 GB para aplicaciones embebidas o de escritorio.
- Prototipado e investigacion: los checkpoints originales con hash verificable y licencia Apache-2.0 permiten reproducibilidad en experimentos academicos, con la salvedad de que el paquete se declara de uso de investigacion.
- Automatizacion de inventario y comercio minorista: deteccion de productos en estanterias con salida directa de cajas y clases COCO, integrable en sistemas de gestion de stock.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares; el autor solo reporta tiempos y memoria de inferencia).

Tabla de tiempo y memoria (entrada sintetica 800x1344, backend portable y kernels):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Pico memoria (MiB) kern. |
|---|---|---|---|---|---|
| rf-detr-n-coco | 10,5 | 7,62 | 1,51 | 6,9x | 123 / 174 |
| rf-detr-s-coco | 11,2 | 7,99 | 2,08 | 5,4x | 128 / 178 |
| rf-detr-m-coco | 11,8 | 8,64 | 2,35 | 5,0x | 132 / 182 |
| rf-detr-l-coco | 11,8 | 8,51 | 3,20 | 3,7x | 135 / 180 |
| rf-detr-seg-n-coco | 13,0 | 9,50 | 1,90 | 6,8x | 140 / 200 |
| rf-detr-seg-s-coco | 13,0 | 9,65 | 2,32 | 5,6x | 147 / 204 |
| rf-detr-seg-m-coco | 14,4 | 11,3 | 2,77 | 5,2x | 155 / 208 |
| rf-detr-seg-l-coco | 15,3 | 11,7 | 3,50 | 4,4x | 165 / 222 |
| rf-detr-seg-xl-coco | 18,7 | 14,5 | 5,39 | 3,5x | 187 / 246 |
| rf-detr-seg-2xl-coco | 25,6 | 19,6 | 8,53 | 3,0x | 216 / 268 |

## Requisitos de hardware

- VRAM estimada: 105 a 216 MiB de pico en backend portable (fp16) para entrada 800x1344; el modelo original consume de 118 a 459 MiB segun variante. Para entradas grandes (3000x4000) el pico es de 0,5 GiB en todas las variantes probadas.
- GPU recomendadas: probado en RTX 5060 Ti 16 GB; por su bajo consumo de memoria, cabe en practicamente cualquier GPU con CUDA, desde RTX 3060 (12 GB) o inferiores.
- Cabe en GPU de consumo: si, en todas las variantes, incluidas las Seg XL y 2XL, con margen amplio.
- Opciones de despliegue: backends `portable` (PyTorch) y `kernels` (CUDA acelerado) de fastforks; el modelo original de Roboflow (rf-detr) puede usarse con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje).
- Latencia y throughput: 1,51 a 8,53 ms por imagen en backend kernels (800x1344), equivalente a entre 117 y 662 imagenes por segundo segun variante; el backend portable es 2,3x a 5,1x mas lento que kernels.
- Nota de arranque: el modelo card se corta en la seccion de "Startup" y no aporta datos adicionales.

## Comparativa con modelos similares

No se han publicado datos de comparativa con otros detectores (YOLO, DETR, RT-DETR) en la informacion disponible; solo se ofrecen tiempos relativos frente al modelo original dentro de la propia familia.

| Aspecto | RF-DETR (fastforks) | Alternativas (YOLO, DETR) |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto / resolucion | 384-768 px, soporte hasta 3000x4000 en portable | no disponible |
| Contexto / resolucion | — | — |
| Licencia | Apache-2.0 | no disponible |
| Disponibilidad | pesos en repositorio Roboflow, no en HF | no disponible |
| Rendimiento | 1,5-8,5 ms (kernels) | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face solo contiene la model card; no aloja pesos. Los pesos se descargan desde enlaces de Roboflow y se validan por SHA-256, lo que anade una dependencia externa.
- Licencia: el codigo es Apache-2.0, pero el autor declara el paquete como "research-use", por lo que conviene revisar los ficheros `LICENSE` del proyecto original antes de un uso comercial.
- El conjunto de preentrenamiento LVD-142M no se ha publicado, lo que impide auditar por completo la procedencia de los datos.
- Los modelos estan entrenados en COCO y Objects365; las clases disponibles se limitan a las de COCO (80 clases) y el rendimiento en dominios fuera de distribucion (imagenes medicas, satelitales, etc.) no se ha documentado.
- No se han publicado metricas de precision (mAP) en la informacion disponible; solo tiempos y memoria, por lo que la evaluacion de calidad requiere probar el modelo.
- Riesgo de alucinacion de detecciones no cuantificado: al no usar NMS, las salidas dependen de la calidad de los queries y no hay umbrales documentados de confianza.
- La model card esta incompleta (se corta en la seccion de "Startup and..."); faltan datos de parametros, precision y detalles de entrenamiento.
- Uso en produccion: la ausencia de metricas publicadas y el caracter experimental ("Tier: experimental") desaconsejan su despliegue sin validacion previa en el dominio concreto.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rfdetr
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernel-libs
- Codigo original Roboflow: https://github.com/roboflow/rf-detr (commit 5b22dfc09406)
- Paper: https://arxiv.org/abs/2511.09554
- Pesos (Roboflow): https://repo.roboflow.com/rfdetr/ y variantes enlazadas en la model card (rf-detr-large-2026.pth, rf-detr-medium.pth, etc.)
- card.toml con hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/rfdetr/card.toml
- Licencia original: https://github.com/roboflow/rf-detr/blob/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/README.md#license
