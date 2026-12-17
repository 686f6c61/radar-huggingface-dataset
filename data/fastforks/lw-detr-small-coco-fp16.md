# fastforks/lw-detr-small-coco-fp16

## Resumen

`fastforks/lw-detr-small-coco-fp16` es una conversión a FP16 del checkpoint `AnnaZhang/lwdetr_small_60e_coco`, una implementación de LW-DETR (Lightweight Detection Transformer) publicada por Chen et al. (Atten4Vis) y adaptada a la librería Transformers por AnnaZhang. LW-DETR es un detector de objetos de la familia DETR que combina un backbone ligero con un encoder transformer y un decoder de queries, orientado a detección en tiempo real con un coste computacional reducido.

El modelo original se entrenó sobre COCO y Objects365 y está pensado para tareas de detección de objetos genérica (las 80 clases de COCO). Esta variante concreta no ha sido reentrenada: FastForks convirtió los pesos del checkpoint fuente a FP16 el 17 de diciembre de 2026, manteniendo en FP32 los vectores y ciertos tensores sensibles a la precisión, con el objetivo de reducir el tamaño de descarga y almacenamiento de 58,30 MB a 31,88 MB.

Es relevante para desarrolladores que necesiten un detector de objetos ligero, desplegable en GPU consumer, con pesos en formato safetensors y licencia Apache-2.0, y que quieran ahorrar ancho de banda y espacio en disco sin cambiar la arquitectura ni el comportamiento numérico en inferencia CUDA FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LW-DETR (Lightweight Detection Transformer): backbone ligero + encoder transformer + decoder de queries |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos convertidos); tensores sensibles y vectores en FP32 |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de COCO en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (31,88 MB en esta versión FP16; 58,30 MB en el checkpoint original) |

## Arquitectura y entrenamiento

LW-DETR es un detector de objetos de la familia DETR (Detection Transformer). Emplea un backbone convolucional ligero para extraer características de la imagen, un encoder transformer que modela las relaciones globales entre tokens visuales y un decoder basado en queries que predice cajas y clases sin necesidad de post-procesado tipo NMS. La variante `small` corresponde a la configuración pequeña de la familia LW-DETR publicada por Atten4Vis.

El entrenamiento original (realizado por los autores de LW-DETR, no por FastForks) utilizó los datasets COCO y Objects365. La model card no detalla el número de tokens, épocas ni si hubo etapas de ajuste fino específicas más allá del nombre del checkpoint (`60e_coco`, que sugiere 60 épocas sobre COCO). La conversión de FastForks no implica reentrenamiento: únicamente transforma la precisión de los pesos y conserva en FP32 los tensores sensibles a la precisión (incluido el prefijo `model.backbone.projector.`). La validación reportada en una NVIDIA RTX 5060 Ti indica que los tensores materializados y las salidas de referencia son idénticos entre el checkpoint fuente y el convertido, tanto en modo `portable` (444 tensores, 1 llamada de referencia) como en modo `kernels` (444 tensores, 2 llamadas de referencia).

## Capacidades

- Detección de objetos sobre imágenes en las 80 clases de COCO (persona, vehículo, animal, mobiliario, etc.).
- Predicción de cajas delimitadoras y etiquetas de clase en una sola pasada, sin NMS.
- Inferencia en FP16 sobre CUDA con resultados numéricamente equivalentes al checkpoint original en FP32 según la validación del autor de la conversión.
- Compatible con el ecosistema FastForks, que descarga automáticamente esta copia FP16 en una descarga CUDA FP16 nueva y obtiene los ficheros complementarios por separado.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión para detección.
- No incluye capacidad de segmentación, captioning ni visión-lenguaje.

## Casos de uso

- Detección de objetos en tiempo real en aplicaciones de videovigilancia o análisis de vídeo: el modelo procesa fotogramas individuales con un coste bajo gracias a su backbone ligero y a los 31,88 MB de pesos en FP16, lo que permite mantener una tasa de fotogramas razonable en GPU consumer.
- Sistemas de conteo y control de aforo: se usa como detector base para contar personas o vehículos en imágenes o secuencias, aprovechando las clases de COCO (person, car, bus, truck) y la salida directa de cajas.
- Automatización de inventario y logística: detección de productos, cajas o vehículos en imágenes de almacén o cámaras industriales, con despliegue en un servidor con GPU de gama media.
- Preprocesado para pipelines de visión: como primer estadio para localizar regiones de interés antes de aplicar un clasificador o un OCR, reduciendo el coste computacional del resto del pipeline.
- Prototipado rápido en investigación: al estar disponible en safetensors y con licencia Apache-2.0, sirve para reproducir experimentos de detección con LW-DETR sin descargar el checkpoint completo de 58,30 MB.
- Despliegue en dispositivos con almacenamiento limitado: la reducción de 58,30 MB a 31,88 MB facilita empaquetar el modelo en contenedores, imágenes Docker o entornos edge con cuotas de disco ajustadas.
- Integración en aplicaciones móviles o embebidas con GPU: la variante `small` y la precisión FP16 permiten ejecutar inferencia en tarjetas como la RTX 5060 Ti empleada en la validación, o en GPUs de portátil con VRAM moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validación de equivalencia numérica entre el checkpoint fuente y el convertido (tensores materializados y salidas de referencia idénticos en RTX 5060 Ti, en modos `portable` y `kernels`), sin métricas de precisión (AP, mAP) ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 31,88 MB de pesos en FP16 y un backbone `small`, el consumo es bajo (del orden de unos cientos de MB a 1-2 GB incluyendo activaciones y overhead del runtime, estimación orientativa no confirmada por el autor).
- GPU recomendadas: la model card cita una NVIDIA RTX 5060 Ti como plataforma de validación; por tamaño, el modelo es apto para GPUs consumer de gama media y alta (RTX 3060, RTX 4060, RTX 4070, RTX 4090) y para GPUs de datacenter (A100, H100) si se integra en un servicio mayor.
- Cabe en GPU consumer: sí, con alta probabilidad en cualquier GPU con al menos 4 GB de VRAM; no se especifica el mínimo exacto.
- Opciones de despliegue: el modelo se distribuye para la librería FastForks (descarga CUDA FP16 automática). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos. Para el checkpoint original en Transformers puede usarse la implementación de AnnaZhang.
- Latencia y throughput estimados: no disponibles. La validación menciona 444 tensores y 1-2 llamadas de referencia, pero no publica tiempos por imagen ni FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/lw-detr-small-coco-fp16 | no disponible | no aplica (visión) | validación de equivalencia FP16, sin métricas AP | Apache-2.0 | Hugging Face (FastForks) |
| AnnaZhang/lwdetr_small_60e_coco | no disponible | no aplica (visión) | checkpoint fuente en FP32 | Apache-2.0 | Hugging Face |
| xbsu/LW-DETR (pesos originales Atten4Vis) | no disponible | no aplica (visión) | pesos originales publicados por los autores | no disponible en la información | Hugging Face / GitHub Atten4Vis |

No se dispone de datos de benchmarks ni de parámetros para comparar con otros detectores (por ejemplo, variantes de DETR, YOLO o RT-DETR) dentro de la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de detección de objetos: no genera texto, no admite tool calling, no soporta agentes ni razonamiento multi-paso.
- El vocabulario de clases está fijado a las 80 clases de COCO; no detecta categorías fuera de ese conjunto sin reentrenamiento.
- La licencia Apache-2.0 cubre los pesos, pero no otorga derechos sobre los datasets COCO ni Objects365 empleados en el entrenamiento; la model card advierte explícitamente de esta restricción.
- No se incluyen imágenes ni anotaciones de entrenamiento en el repositorio.
- La conversión a FP16 mantiene en FP32 los vectores y tensores sensibles a la precisión; para precisión completa debe usarse el checkpoint original.
- La validación de equivalencia se realizó únicamente en una RTX 5060 Ti con inferencia CUDA FP16; no se garantiza el mismo comportamiento en otras GPU, backends o precisiones.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repo aparece como 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los ficheros no están completamente indexados o que el repositorio es muy reciente.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos propios de cualquier detector entrenado en COCO.
- No se especifican sesgos conocidos del modelo ni su comportamiento en dominios distintos de COCO/Objects365.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/lw-detr-small-coco-fp16
- Modelo base: https://huggingface.co/AnnaZhang/lwdetr_small_60e_coco
- Checkpoint fuente (safetensors): https://huggingface.co/AnnaZhang/lwdetr_small_60e_coco/resolve/deebf67dc6e174fe3f4c83d7d5f9ea7eaa651197/model.safetensors
- README del modelo base: https://huggingface.co/AnnaZhang/lwdetr_small_60e_coco/blob/deebf67dc6e174fe3f4c83d7d5f9ea7eaa651197/README.md
- Pesos originales LW-DETR (Atten4Vis): https://huggingface.co/xbsu/LW-DETR/tree/449a4679fefcc3d8321fa4e4695cf8970c81cb18
- Repositorio LW-DETR en GitHub: https://github.com/Atten4Vis/LW-DETR/tree/d5e6e6c4add2d24dafb965ced8b50163c50b9788
- Conversor FastForks (convert_fp16.py): https://github.com/kleinicke/fastforks/blob/687875142dbe1084af60cbc97b5eaf37354d4d9f/tools/convert_fp16.py
- Licencia Apache-2.0 del modelo: https://huggingface.co/fastforks/lw-detr-small-coco-fp16/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/fastforks/lw-detr-small-coco-fp16/blob/main/NOTICE
- Licencia de la conversión: https://huggingface.co/fastforks/lw-detr-small-coco-fp16/blob/main/LICENSE-conversion
