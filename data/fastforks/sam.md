# fastforks/sam

## Resumen

Segment Anything (SAM) es un modelo de segmentación de imágenes guiado por indicaciones (promptable segmentation) publicado originalmente por Meta AI (Kirillov et al., 2023). Dado un mapa de píxeles y una indicación —un punto, una caja delimitadora o una máscara de baja resolución— devuelve máscaras de segmentación con puntuaciones de calidad (IoU estimado). El repositorio `fastforks/sam` no contiene pesos: es una ficha de modelo que documenta cómo el runtime `fastforks` descarga los checkpoints originales de Meta y los verifica mediante SHA-256, ofreciendo dos backends de ejecución (`portable` y `kernels`).

La arquitectura es un transformer de visión (ViT) con atención ventaneada y global más posiciones relativas, un codificador de indicaciones ligero y un decodificador de máscaras. Existe en tres variantes según el tamaño del codificador de imagen: ViT-B, ViT-L y ViT-H. La entrada se redimensiona internamente a 1024x1024.

La relevancia actual del repositorio es de ingeniería más que de modelado: documenta optimizaciones de rendimiento (backend `kernels`, `torch.compile`, TensorRT) con mediciones concretas en una RTX 5060 Ti de 16 GB, y ofrece una vía reproducible para ejecutar SAM con licencia Apache-2.0 sobre los checkpoints originales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (encoder de imagen con atención ventaneada + global y posiciones relativas) + prompt encoder + mask decoder |
| Parametros totales | no disponible (tres variantes: ViT-B, ViT-L, ViT-H; recuento exacto no publicado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada redimensionada a 1024x1024 |
| Tipos de cuantizacion | fp32 y fp16 documentados; no se mencionan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código y checkpoints); dataset SA-1B bajo licencia de investigación |
| Formato de pesos | `.pth` (PyTorch) descargados de enlaces del autor; no se alojan en el repo |

## Arquitectura y entrenamiento

SAM combina un codificador de imagen ViT que procesa la imagen completa (redimensionada a 1024x1024) con un codificador de indicaciones ligero y un decodificador de máscaras que genera tres máscaras candidatas con sus puntuaciones IoU. Las indicaciones pueden ser puntos, cajas delimitadoras o máscaras de baja resolución. El módulo `module()` portable corresponde únicamente al codificador de imagen.

Según la model card, el entrenamiento se realizó sobre SA-1B: 11 millones de imágenes con licencia y 1100 millones de máscaras generadas automáticamente. El dataset SA-1B está sujeto a una licencia de investigación propia, distinta de la Apache-2.0 aplicada al código y a los checkpoints. La información proporcionada no detalla el número exacto de tokens de cómputo, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de segmentación).

## Capacidades

- Segmentación guiada por indicaciones: genera máscaras a partir de puntos, cajas delimitadoras o máscaras de entrada.
- Generación automática de máscaras: produce múltiples máscaras con puntuaciones de calidad (`pred_masks`, `iou_scores`).
- Tres tamaños de modelo: `sam-vit-b`, `sam-vit-l` y `sam-vit-h`, con distintos compromisos de velocidad y memoria.
- Resolución de entrada flexible: acepta cualquier H x W >= 1, redimensionada internamente a 1024x1024.
- Backends de ejecución: `portable` y `kernels`, con aceleración adicional vía `torch.compile` y TensorRT.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje; no es un modelo multimodal generativo.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic en un punto o dibuja una caja y el modelo devuelve la máscara del objeto en decenas de milisegundos (35,5 ms con `sam-vit-b` y backend `kernels` a 1024x1024), lo que permite edición en tiempo real.
- Anotación automática de datasets: generar máscaras de instancias para construir datasets de segmentación sin anotación manual, usando la generación automática de máscaras y filtrando por las puntuaciones IoU.
- Segmentación en pipelines de visión industrial: aislar piezas u objetos en imágenes de inspección; con `sam-vit-h` a 1080x1920 el pico de memoria es de 1,5 GiB, lo que permite procesar imágenes de alta resolución en GPUs de consumo.
- Preprocesado para modelos posteriores: obtener máscaras de regiones de interés antes de clasificación, detección o análisis; la resolución de entrada flexible (hasta 1080x1920 probado) evita recortes agresivos.
- Investigación en segmentación guiada por indicaciones: comparar el rendimiento de los backends `portable`, `kernels`, `torch.compile` y TensorRT con las métricas documentadas.
- Despliegue en GPUs de consumo: con `sam-vit-b` en fp16 el pico de memoria es de 365 MiB, por lo que cabe en GPUs modestas y permite servir segmentación a bajo coste.
- Integración en aplicaciones médicas o de teledetección: segmentar regiones de interés con indicaciones de puntos o cajas, siempre que se respete la licencia Apache-2.0 de los checkpoints.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad y memoria, no de precisión (la tabla de accuracy está truncada en la información disponible).

Segmentación guiada por indicaciones, sintética, 1024x1024 (tiempo en ms):

| Modelo | Original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Aceleración kernels vs portable |
|---|---|---|---|---|---|---|
| `sam-vit-b` | 168 | 98,2 | 46,6 | 35,5 | 2,8x | 1,3x |
| `sam-vit-h` | 734 | 306 | 211 | 140 | 2,2x | 1,5x |
| `sam-vit-l` | 406 | 197 | 113 | 79,0 | 2,5x | 1,4x |

Pico de memoria (MiB, asignada / reservada):

| Modelo | Original | Portable | Kernels |
|---|---|---|---|
| `sam-vit-b` | 1769 / 1802 | 365 / 400 | 365 / 400 |
| `sam-vit-h` | 5295 / 5404 | 1472 / 1504 | 1467 / 1484 |
| `sam-vit-l` | 3411 / 3464 | 821 / 882 | 818 / 862 |

`torch.compile` y TensorRT (1024x1024):

| Modelo | Portable | Compile | TensorRT (fp16, solo encoder) | Kernels | Preparación compile (primera llamada en frío) | Construcción ONNX + engine |
|---|---|---|---|---|---|---|
| `sam-vit-b` | 46,6 ms | 40,9 ms | 27,3 ms | 35,5 ms | 14,5 s | 36,4 s |
| `sam-vit-h` | 211 ms | 188 ms | 124 ms | 140 ms | 42,6 s | 69,7 s |
| `sam-vit-l` | 113 ms | 97,2 ms | 67,5 ms | 79,0 ms | 32,9 s | 53,4 s |

Tiempos de carga y primera llamada (segundos):

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `sam-vit-b` | 0,75 | 0,32 | 0,33 | 0,18 | 0,56 | 0,54 |
| `sam-vit-h` | 4,61 | 1,38 | 1,27 | 0,38 | 0,53 | 0,44 |
| `sam-vit-l` | 1,80 | 0,81 | 0,68 | 0,27 | 0,42 | 0,41 |

Velocidad y memoria a tamaños fijos (tiempo ms / asignada / reservada MiB):

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 |
|---|---|---|---|---|
| `sam-vit-b` | portable | 48,6 / 367 / 482 | 48,6 / 374 / 482 | 49,0 / 387 / 484 |
| `sam-vit-b` | kernels | 37,3 / 364 / 424 | 37,4 / 370 / 404 | 38,1 / 384 / 432 |
| `sam-vit-h` | portable | 216,1 / 1490 / 1882 | 215,4 / 1496 / 1902 | 215,7 / 1510 / 1916 |
| `sam-vit-h` | kernels | 143,6 / 1459 / 1712 | 144,4 / 1466 / 1704 | 145,1 / 1479 / 1714 |
| `sam-vit-l` | portable | 117,2 / 814 / 1052 | 116,5 / 820 / 1060 | 117,5 / 834 / 1048 |
| `sam-vit-l` | kernels | 82,0 / 812 / 930 | 81,6 / 818 / 946 | 83,2 / 833 / 922 |

No se han publicado resultados de benchmarks de precisión (mIoU, etc.) completos en la información disponible; la tabla de accuracy de la model card está truncada.

## Requisitos de hardware

- VRAM estimada (fp16, pico asignado): `sam-vit-b` 365 MiB; `sam-vit-l` 821 MiB; `sam-vit-h` 1472 MiB.
- GPU recomendadas: cualquier GPU con al menos 2 GiB de VRAM para `sam-vit-b`; 2-3 GiB para `sam-vit-l`; 3-4 GiB para `sam-vit-h` (margen sobre el pico medido).
- Cabe en GPUs de consumo: sí, todas las variantes; las mediciones se realizaron en una RTX 5060 Ti de 16 GB (sm_120).
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels` (kernels propios), `torch.compile` y TensorRT (solo encoder de imagen, fp16).
- Latencia: 35,5-140 ms por indicación a 1024x1024 según variante y backend; TensorRT reduce a 27,3-124 ms (solo encoder).
- Throughput: no disponible de forma explícita; puede estimarse a partir de las latencias (aproximadamente 7-28 indicaciones por segundo con `sam-vit-b` según backend).
- Tiempo de arranque: carga de 0,32-1,38 s en backends portable/kernels; la compilación con `torch.compile` añade 14,5-42,6 s en la primera llamada.
- Memoria con TensorRT: aumenta el pico (por ejemplo, `sam-vit-h` pasa a 2744 / 2784 MiB) por el motor y el runtime de PyTorch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAM (este repo, ViT-B/L/H) | no disponible | imagen redimensionada a 1024x1024 | Apache-2.0 (checkpoints) | pesos en dl.fbaipublicfiles.com, verificación SHA-256 |
| SAM 2 | no disponible | no disponible | no disponible | no disponible |
| MobileSAM | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos de segmentación comparables (SAM 2, MobileSAM, FastSAM, etc.), por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El repositorio no aloja pesos: depende de la disponibilidad de los enlaces de Meta (dl.fbaipublicfiles.com) y de la verificación SHA-256.
- La tabla de precisión de la model card está truncada en la información disponible; no se pueden confirmar métricas de calidad (mIoU) frente al código original.
- El dataset de entrenamiento SA-1B está bajo licencia de investigación, distinta de la Apache-2.0 de código y checkpoints; conviene revisar los términos antes de usos distintos de la investigación.
- La model card advierte que las cadenas de licencia del código original se registran tal cual y deben comprobarse antes de cualquier otro uso.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- La resolución de entrada se fuerza a 1024x1024 internamente, lo que puede perder detalle en imágenes muy grandes (no se documentan resultados a 12 MP; las celdas aparecen vacías).
- El backend TensorRT solo cubre el encoder de imagen, no el pipeline completo.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica al no ser generativo), pero la segmentación puede fallar en objetos ambiguos, oclusiones o dominios muy distintos de SA-1B.
- El rendimiento medido corresponde a una única GPU (RTX 5060 Ti, sm_120); los tiempos pueden variar en otro hardware.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de SAM: https://github.com/facebookresearch/segment-anything (commit `dca509f`)
- Pesos `sam_vit_b_01ec64.pth`: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_b_01ec64.pth
- Pesos `sam_vit_h_4b8939.pth`: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth
- Pesos `sam_vit_l_0b3195.pth`: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_l_0b3195.pth
- Ficha de metadatos (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/sam/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Evidencia de licencia: https://github.com/facebookresearch/segment-anything/blob/main/README.md
