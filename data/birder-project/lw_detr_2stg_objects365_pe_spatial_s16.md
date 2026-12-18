# birder-project/lw_detr_2stg_objects365_pe_spatial_s16

## Resumen

`lw_detr_2stg_objects365_pe_spatial_s16` es un detector de objetos de dos etapas de la familia LW-DETR, desarrollado por el proyecto birder. Combina un backbone Perception Encoder (PE-Spatial S/16) con un decodificador transformer de dos etapas, y se ha entrenado sobre Objects365-2020 (365 clases) con un calendario compacto de 40 epocas y entradas multirresolucion de 512 a 672 px.

El modelo esta pensado como checkpoint base para fine-tuning, no como detector final de proposito general: el autor lo describe explicitamente como "fine-tuning-oriented checkpoint", con una tasa de aprendizaje constante, decaimiento fuerte por capas en el backbone para preservar la representacion del PE-Spatial y aumentos agresivos de deteccion (incluido mosaic). Con 33,2 M de parametros y 0,3 GB de repositorio, es un modelo ligero orientado a deteccion en tiempo real.

Su relevancia practica radica en que ofrece un backbone de ultima generacion (Perception Encoder, 2025) dentro de un detector rapido y con licencia Apache 2.0, lo que permite reutilizarlo como inicializacion para dominios especificos (deteccion industrial, medica, de trafico, etc.) sin partir de pesos aleatorios ni de un backbone generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LW-DETR de dos etapas (transformer detector) con backbone Perception Encoder PE-Spatial S/16 |
| Parametros totales | 33,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; tamano de entrada 640x640, entrenado de 512 a 672 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de deteccion de objetos, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria `birder`, repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue el diseno LW-DETR de dos etapas: un backbone visual PE-Spatial S/16 extrae caracteristicas multi-escala y un decodificador transformer con atencion deformable produce las cajas y etiquetas. El codigo incluye kernels personalizados optimizados para las operaciones de Deformable Attention; si la compilacion falla o se prefiere una implementacion pura de PyTorch, puede definirse la variable de entorno `DISABLE_CUSTOM_KERNELS=1` antes de cargar el modelo.

El entrenamiento se realizo sobre Objects365-2020 con 365 clases, con un calendario corto de 40 epocas, tasa de aprendizaje constante, decaimiento fuerte por capas en el backbone (para no degradar la representacion preentrenada del PE-Spatial) y aumentos intensivos de deteccion, incluido mosaic. Las imagenes de entrada se muestrearon en un rango multirresolucion de 512 a 672 px, lo que explica que el modelo admita inferencia a 608, 640 y 672 px con rendimiento creciente. No se documenta en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables en un detector).

## Capacidades

- Deteccion de objetos en imagenes RGB con 365 clases de Objects365-2020.
- Salida estructurada con cajas en formato `[x1, y1, x2, y2]`, etiquetas de clase y puntuaciones de confianza.
- Inferencia a resolucion variable: 608x608, 640x640 y 672x672 px, con precision creciente a mayor resolucion.
- Backbone PE-Spatial S/16 reutilizable para otras tareas de vision (clasificacion, segmentacion, reidentificacion) tras fine-tuning.
- Punto de partida para fine-tuning en dominios con pocas clases o datos limitados.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Fine-tuning para deteccion en dominio especifico: partir de este checkpoint y reentrenar con un dataset propio (por ejemplo, defectos en linea de produccion o cultivos) aprovechando que el backbone PE-Spatial ya esta preentrenado y que el modelo solo tiene 33,2 M de parametros, lo que permite iterar rapido incluso con una sola GPU.
- Deteccion en tiempo real en edge: con 33,2 M de parametros y entrada 640x640, el modelo cabe en GPUs de consumo y en dispositivos embebidos con aceleracion, adecuado para videovigilancia, conteo de peatones o control de aforo.
- Preprocesado de pipelines de vision: usar las detecciones como paso previo para recorte y clasificacion (por ejemplo, localizar vehiculos antes de leer matricula o localizar productos antes de inspeccionarlos).
- Anotacion asistida: generar cajas candidatas sobre imagenes nuevas para acelerar el etiquetado humano en la construccion de datasets propios, con las 365 clases de Objects365 como vocabulario inicial.
- Analisis de escenas en retail: inventario visual y deteccion de huecos en estanterias, reentrenando las clases relevantes sobre el checkpoint base.
- Investigacion en detectores transformer: servir como referencia reproducible para comparar variantes de backbone o de decodificador dentro del ecosistema birder, con metricas publicadas a tres resoluciones.

## Benchmarks y rendimiento

Metricas publicadas en la model card (mAP sobre Objects365-2020):

| Resolucion de entrada | mAP |
|---|---|
| 608x608 px | 32,55 |
| 640x640 px | 33,83 |
| 672x672 px | 34,51 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (COCO, LVIS u otros) ni latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,2 M de parametros en fp32 los pesos ocupan aproximadamente 133 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 4 GB o mas, incluidas GTX 1650 o RTX 3050.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento y fine-tuning se recomienda RTX 3090/4090 o superior (A100/H100 si se entrena a resoluciones mayores o con lotes grandes).
- Cabe en GPU de consumo: si, con margen amplio, gracias al tamano reducido del modelo.
- Opciones de despliegue: libreria `birder` (PyTorch) con `birder.load_pretrained_model` e `infer_image`; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplicables a un detector).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lw_detr_2stg_objects365_pe_spatial_s16 | 33,2 M | 512-672 px (640 por defecto) | mAP 32,55-34,51 en Objects365 | Apache 2.0 | Hugging Face (birder) |
| LW-DETR original (Chen et al., 2024) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | arXiv 2406.03459 |
| Perception Encoder (Bolya et al., 2025) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | arXiv 2504.13181 |

No se dispone en la informacion proporcionada de datos numericos de alternativas comparables de la misma categoria (por ejemplo, detectores YOLO o DETR de tamano similar), por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Es un checkpoint orientado a fine-tuning: su rendimiento zero-shot sobre dominios distintos de Objects365 puede ser limitado y no se han publicado evaluaciones fuera de ese dataset.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre Objects365, hereda la distribucion y los sesgos de ese dataset (predominio de escenas cotidianas, posibles desequilibrios entre clases).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y cajas espurias, especialmente con umbrales de confianza bajos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto y su "contexto" es la resolucion de imagen, entrenada entre 512 y 672 px. Resoluciones muy fuera de ese rango pueden degradar la precision.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: los kernels personalizados de Deformable Attention pueden fallar al compilarse en algunos entornos; en ese caso debe definirse `DISABLE_CUSTOM_KERNELS=1`, con posible impacto en rendimiento. No se documentan versiones cuantizadas ni exportaciones a formatos de despliegue movil, por lo que habria que generarlas.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/lw_detr_2stg_objects365_pe_spatial_s16
- Paper LW-DETR: https://arxiv.org/abs/2406.03459
- Paper Perception Encoder: https://arxiv.org/abs/2504.13181
