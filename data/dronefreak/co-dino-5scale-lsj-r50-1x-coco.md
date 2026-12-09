# dronefreak/co-dino-5scale-lsj-r50-1x-coco

## Resumen

Co-DINO con backbone ResNet-50 es un detector de objetos de la familia DETR publicado por el SenseTime X-Lab, presentado en el artículo "DETRs with Collaborative Hybrid Assignments Training" (ICCV 2023). Este checkpoint concreto, alojado por el usuario dronefreak, no es una publicación oficial: es un espejo del peso original distribuido por los autores en Google Drive, con una model card y el fichero de configuración de MMDetection añadidos. Resuelve la detección de objetos en imágenes en el dataset COCO con un esquema de entrenamiento que acelera la convergencia de los DETR clásicos.

La arquitectura combina el decoder de DINO (una variante mejorada de DETR con consultas desacopladas y coincidencia húngara uno-a-uno) con cabezas auxiliares de asignación uno-a-muchos (ATSS y una cabeza RoI estilo Faster R-CNN) que solo se emplean durante el entrenamiento. El modelo tiene 65,3 millones de parámetros totales en el checkpoint, de los cuales unos 48,9 millones corresponden al grafo de inferencia efectivo. Se entrenó con el calendario "1x" de 12 épocas sobre COCO 2017 y emplea el esquema LSJ (large-scale jittering) con 5 escalas de feature map.

Es relevante para quien necesite un detector DETR con backbone convolucional (no ViT) de referencia, con acceso estable vía Hugging Face en lugar de Google Drive, y con un AP de caja reportado de 52,1 en COCO val2017. No es un modelo de lenguaje: es un detector de objetos puro, sin generación de texto ni capacidades multimodales de otro tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DINO (DETR con decoder DINO y cabezas auxiliares Co-DETR), backbone ResNet-50, 5 escalas |
| Parametros totales | 65.257.119 (checkpoint); 48,9 M en el grafo de inferencia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas de clase COCO en ingles) |
| Licencia | unknown (los autores no han determinado la licencia de los pesos) |
| Formato de pesos | safetensors en el repo; .pth para MMDetection; config .py |

## Arquitectura y entrenamiento

Co-DETR no propone una arquitectura nueva, sino un esquema de entrenamiento. Junto al decoder DETR con asignación uno-a-uno (Hungarian matching) se añaden cabezas auxiliares con asignación uno-a-muchos: una cabeza ATSS y una cabeza RoI al estilo Faster R-CNN. Las propuestas positivas que generan esas cabezas se inyectan en el decoder como consultas adicionales, lo que hace más discriminativas las features del encoder y acelera la convergencia. En este checkpoint la configuración fija `eval_module='detr'`, de modo que en inferencia solo se ejecuta la cabeza de consultas Co-DINO y las cabezas RPN/RoI/ATSS quedan desactivadas.

El backbone es ResNet-50 y el modelo usa 5 escalas de feature map con el esquema LSJ (large-scale jittering) durante el entrenamiento. El calendario es 1x, es decir, 12 épocas sobre COCO 2017. No se dispone de información sobre el número exacto de tokens o imágenes vistas, la composición detallada del dataset más allá de COCO, ni sobre el uso de RLHF/DPO (no aplica en detección). El autor del espejo no aporta detalles adicionales de entrenamiento más allá de los del artículo original.

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras y etiquetas de clase del conjunto COCO (80 categorías).
- Detección multi-escala gracias a los 5 niveles de feature map.
- Inferencia sobre imagen individual, carpeta de imágenes, vídeo y webcam mediante el script `tools/inference.py` del fork mantenido.
- Salida en formato JSON de detecciones (`--save-json`) para integración en pipelines.
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; las clases están en inglés.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la detección visual.

## Casos de uso

- Detección de objetos en vídeo de dashcam: el checkpoint incluye una demo con dos clips de salpicadero, y el script de inferencia acepta vídeo directamente, por lo que sirve para prototipar detección de vehículos, peatones y señales en secuencias.
- Anotación asistida de datasets: generar cajas preanotadas en formato JSON sobre imágenes nuevas y revisarlas manualmente, reduciendo el coste de etiquetado en proyectos de visión.
- Moderación de contenido visual: detectar categorías COCO relevantes (personas, objetos) en imágenes subidas por usuarios como primera etapa de un filtro.
- Analítica de retail: contar personas y objetos en imágenes de tienda usando las 80 clases COCO, con la ventaja de un backbone ResNet-50 más ligero que las variantes ViT-L.
- Baseline de investigación en detección: punto de partida reproducible para comparar variantes de DETR, gracias a la configuración de MMDetection incluida y al acceso estable vía Hub.
- Sistemas de vigilancia y tráfico: procesar frames o vídeo con `tools/inference.py` y exportar detecciones JSON para su consumo por un sistema posterior.
- Integración en pipelines de visión con OpenMMLab: al ser un checkpoint de MMDetection 2.x, encaja en proyectos que ya usan ese stack para entrenamiento o evaluación.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| COCO 2017 val2017 | box AP | 52,1 |

No se han publicado en la información disponible otros resultados de benchmarks (por ejemplo, AP50, AP75, AP small/medium/large) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 48,9 M de parámetros en inferencia y ResNet-50, la huella es moderada y cabe holgadamente en GPUs de consumo, aunque el valor exacto depende de la resolución de entrada y del tamaño de lote.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo, una RTX 3090/4090 o una A100/H100 son suficientes y sobradas para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más, aunque no hay cifra confirmada.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). Requiere el código de Co-DETR y el stack OpenMMLab 1.x: MMDetection 2.25.3, MMCV-full 1.5.0 y PyTorch 1.11. El fork `dronefreak/Co-DETR` incluye `tools/setup_codetr_env.sh` para crear el entorno conda `codetr`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COCO box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-DINO R50 5scale LSJ 1x (este) | 65,3 M (48,9 M inferencia) | no aplica | 52,1 (reportado) | unknown | Hugging Face (espejo) |
| Co-DETR ViT-L (oficial) | no disponible | no aplica | no disponible en esta informacion | no disponible | Hugging Face (oficial) |
| Co-DETR Swin (oficial) | no disponible | no aplica | no disponible en esta informacion | no disponible | no disponible en esta informacion |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica rigurosa con alternativas como Deformable DETR o DINO estándar.

## Limitaciones y advertencias

- La licencia de los pesos es "unknown": no está determinada, lo que impide confirmar si el uso comercial está permitido. Conviene contactar con los autores antes de usarlo en producción.
- No es una publicación oficial: es un espejo no oficial del checkpoint original de SenseTime X-Lab; el crédito del método y los pesos es de Zhuofan Zong, Guanglu Song y Yu Liu.
- Solo detecta las 80 clases de COCO; no hay clases personalizadas sin reentrenamiento.
- Las etiquetas de clase están en inglés; no hay soporte multilingüe.
- Es un detector puro: no genera texto, no razona y no admite tool calling; no debe confundirse con un modelo de lenguaje.
- Riesgo de falsos positivos y negativos inherente a la detección; el AP reportado no está verificado (`verified: false`).
- Requiere un stack antiguo y específico (MMDetection 2.25.3, MMCV-full 1.5.0, PyTorch 1.11), lo que complica la integración en entornos modernos.
- No es compatible con `transformers` ni con herramientas de inferencia estándar de modelos de lenguaje.
- No se redistribuyen datos de entrenamiento ni de evaluación; solo los pesos preentrenados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/co-dino-5scale-lsj-r50-1x-coco
- Paper Co-DETR (arXiv:2211.12860): https://arxiv.org/abs/2211.12860
- Paper ResNet (arXiv:1405.0312): https://arxiv.org/abs/1405.0312
- Repositorio oficial Co-DETR: https://github.com/Sense-X/Co-DETR
- Fork mantenido por el autor del espejo: https://github.com/dronefreak/Co-DETR
- MMDetection 2.x: https://github.com/open-mmlab/mmdetection/tree/2.x
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
- Config del checkpoint: https://huggingface.co/dronefreak/co-dino-5scale-lsj-r50-1x-coco/blob/main/co_dino_5scale_lsj_r50_1x_coco.py
- Demo en vídeo: https://huggingface.co/dronefreak/co-dino-5scale-lsj-r50-1x-coco/resolve/main/assets/demo_banner.mp4
