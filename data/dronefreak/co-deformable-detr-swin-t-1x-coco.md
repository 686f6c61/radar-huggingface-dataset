# dronefreak/co-deformable-detr-swin-t-1x-coco

## Resumen

Co-Deformable-DETR con backbone Swin-Tiny y calendario de 12 épocas (1x) sobre COCO es un checkpoint de detección de objetos que implementa el esquema de entrenamiento Co-DETR ("DETRs with Collaborative Hybrid Assignments Training"), publicado en ICCV 2023 por Zhuofan Zong, Guanglu Song y Yu Liu (SenseTime X-Lab). No es una arquitectura nueva: Co-DETR añade cabezas auxiliares con asignación de etiquetas uno-a-muchos (una cabeza ATSS y una cabeza RoI al estilo Faster R-CNN) junto al emparejamiento húngaro uno-a-uno del decodificador DETR, y realimenta las propuestas positivas de esas cabezas como consultas adicionales. El resultado es un codificador con características más discriminativas y una convergencia más rápida.

Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak: aloja los mismos pesos que los autores publicaron en Google Drive, junto con el fichero de configuración, para ofrecer descargas versionadas y verificables desde Hugging Face. El modelo reporta 51,7 box AP en COCO 2017 val con solo 12 épocas de entrenamiento, un resultado notable para un detector DETR de tamaño reducido.

La relevancia práctica es doble: por un lado, demuestra que el esquema Co-DETR permite a backbones ligeros (Swin-Tiny, unos 49,3 M de parámetros en inferencia) acercarse al rendimiento de detectores mucho mayores; por otro, ofrece un artefacto accesible para pipelines de detección en producción con MMDetection. El checkpoint no funciona con `transformers` ni con PyTorch plano: requiere el código del proyecto Co-DETR y la pila OpenMMLab 1.x.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Co-DETR (Deformable-DETR con cabezas auxiliares de asignación colaborativa) con backbone Swin-Tiny |
| Parámetros totales | 65.648.615 (safetensors); 49,3 M reportados en inferencia |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada definida por la configuración) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (etiquetas de clase COCO en inglés) |
| Licencia | unknown (los pesos originales no tienen licencia determinada) |
| Formato de pesos | `.pth` (PyTorch), safetensors en el repo; configuración `.py` de MMDetection |
| Tarea | Detección de objetos (object-detection) |
| Framework | MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11 |
| Dataset de entrenamiento | COCO (detection-datasets/coco) |
| Calendario | 12 épocas (1x) |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseño Deformable-DETR: un backbone Swin-Tiny extrae características multiescala, un codificador deformable las refina y un decodificador con atención deformable predice conjuntos de cajas y clases mediante emparejamiento húngaro uno-a-uno. La contribución de Co-DETR se sitúa en el entrenamiento: se conectan cabezas auxiliares (ATSS y RoI estilo Faster R-CNN) que emplean asignación uno-a-muchos, y las propuestas positivas que generan se inyectan como consultas extra en el decodificador. Esto proporciona supervisión densa sobre las características del codificador, que de otro modo reciben gradientes escasos por la asignación uno-a-uno.

Las cabezas auxiliares se usan únicamente durante el entrenamiento; en inferencia solo queda el detector DETR resultante, lo que explica la diferencia entre los 65,6 M de parámetros del checkpoint y los 49,3 M reportados en inferencia. El entrenamiento se realizó sobre COCO con calendario 1x (12 épocas). No se dispone en la información proporcionada de detalles sobre el número exacto de tokens/imágenes vistas, composición del dataset más allá de COCO, ni sobre el uso de RLHF/DPO (no aplicable en detección). El checkpoint se distribuye con la configuración `co_deformable_detr_swin_tiny_1x_coco.py`, idéntica a la del repositorio oficial.

## Capacidades

- Detección de objetos en imágenes con 80 categorías de COCO, incluyendo cajas delimitadoras y puntuaciones de confianza.
- Procesamiento de imágenes individuales, carpetas de imágenes, vídeo y webcam mediante `tools/inference.py` del fork mantenido.
- Salida en formato JSON de detecciones (`--save-json`) para integración en pipelines.
- Backbone Swin-Tiny con atención por ventanas desplazadas, adecuado para imágenes de resolución moderada.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo.
- Capacidades multilingües limitadas a las etiquetas de clase en inglés; no genera texto libre.
- No dispone de modo thinking, visión-lenguaje, audio ni generación de texto.

## Casos de uso

- Detección en vídeo de vigilancia o tráfico: el script de inferencia acepta vídeo y webcam, y el modelo detecta personas, vehículos y señales con 51,7 AP en COCO, suficiente para tareas de conteo y seguimiento preliminar.
- Análisis de imágenes dashcam: la model card incluye una demo con clips de salpicadero, lo que sugiere su uso en detección de peatones, coches y señales en tiempo real sobre hardware moderado.
- Preetiquetado de datasets: generar cajas automáticas sobre imágenes nuevas para revisión humana, acelerando la anotación de datasets propietarios con un detector ya entrenado en COCO.
- Moderación de contenido visual: detectar objetos o personas en imágenes subidas por usuarios antes de un filtro manual, usando las 80 clases de COCO como taxonomía base.
- Automatización de inventario o retail: detectar productos y personas en estanterías o pasillos cuando las categorías coinciden con las clases de COCO, integrando el JSON de salida en un sistema de gestión.
- Investigación en detección: servir como baseline reproducible de Co-DETR con Swin-Tiny para comparar variantes de asignación de etiquetas, gracias al espejo versionado con checksum.
- Integración en pipelines de MMDetection: desplegar el checkpoint dentro de un stack OpenMMLab existente para tareas de detección en producción sin reentrenar desde cero.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| COCO 2017 val (val2017) | box AP | 51,7 |

No se han publicado en la información disponible otros resultados (AP50, AP75, AP small/medium/large, latencia o throughput) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 49,3 M de parámetros en inferencia, el peso en FP32 ronda los 200 MB, por lo que la VRAM vendrá dominada por las activaciones y el tamaño de imagen de entrada.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para imágenes de resolución estándar, aunque no se confirma.
- Cabe en GPU de consumo: previsiblemente sí (gama RTX 30/40 y similares), aunque no hay medición publicada.
- Opciones de despliegue: exclusivamente el stack Co-DETR con MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11; el fork `dronefreak/Co-DETR` incluye `tools/setup_codetr_env.sh` para crear el entorno conda `codetr`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (inferencia) | Contexto / entrada | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-Deformable-DETR Swin-T 1x (este) | 49,3 M | imagen, config MMDetection | 51,7 (reportado) | unknown | Hugging Face (espejo) |
| Deformable-DETR con ResNet-50 | no disponible en la información | imagen | no disponible en la información | no disponible | repositorio oficial |
| Co-DETR con ViT-L | no disponible en la información | imagen | no disponible en la información | no disponible | Hugging Face (oficial) |

No se dispone de datos numéricos de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa queda limitada al valor reportado de este checkpoint.

## Limitaciones y advertencias

- Licencia desconocida: los pesos originales no tienen licencia determinada, lo que impide asumir uso comercial sin consultar a los autores.
- Es un espejo no oficial: el mantenedor no participó en la investigación ni en el entrenamiento y se compromete a retirarlo a petición de los autores.
- El valor de 51,7 box AP está marcado como no verificado (`verified: false`) en el model-index.
- Solo detecta las 80 clases de COCO; cualquier categoría fuera de ese conjunto requerirá reentrenamiento o fine-tuning.
- No es compatible con `transformers` ni PyTorch plano: requiere MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11, lo que limita su integración en stacks modernos.
- Riesgo de falsos positivos y negativos en escenas con oclusión, objetos pequeños o dominios visuales alejados de COCO; no hay métricas desagregadas por tamaño publicadas.
- No procesa texto ni mantiene conversaciones: no debe emplearse en tareas de lenguaje.
- El rendimiento en producción puede degradarse respecto al benchmark si la distribución de imágenes difiere de COCO (iluminación, sensores, ángulos).
- No se han publicado mediciones de latencia ni de consumo de VRAM, por lo que el dimensionamiento de infraestructura debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-deformable-detr-swin-t-1x-coco
- Paper Co-DETR (ICCV 2023): https://arxiv.org/abs/2211.12860
- Paper COCO: https://arxiv.org/abs/1405.0312
- Repositorio oficial: https://github.com/Sense-X/Co-DETR
- Fork mantenido: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Página de la tarea de detección de objetos en Hugging Face: https://huggingface.co/tasks/object-detection
