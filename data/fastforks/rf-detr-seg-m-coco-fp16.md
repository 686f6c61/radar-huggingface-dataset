# fastforks/rf-detr-seg-m-coco-fp16

## Resumen

`fastforks/rf-detr-seg-m-coco-fp16` es una conversión a FP16 del modelo RF-DETR-Seg-M de Roboflow, un detector de objetos con segmentación de instancias basado en arquitectura DETR (Detection Transformer) y entrenado sobre el conjunto COCO. El modelo original ha sido extraído del checkpoint oficial de Roboflow (`rf-detr-seg-m-ft.pth`) y convertido por el proyecto FastForks, que ha aplanado los 572 tensores del checkpoint en un único archivo safetensors y ha reducido la precisión de parte de los pesos a FP16 sin reentrenamiento.

El resultado es un artefacto de 72,71 MB (frente a los 142,85 MB del modelo aplanado original) pensado para inferencia en GPU con CUDA en modo FP16. Algunos tensores permanecen en FP32 para preservar la equivalencia numérica con el modelo original. No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para detección y segmentación, por lo que muchas de las categorías habituales de una ficha de LLM (contexto, idiomas, tool calling) no aplican.

Su relevancia es práctica: permite desplegar RF-DETR-Seg-M con menor huella de memoria y ancho de banda en GPUs consumer, manteniendo —según la validación del autor— salidas idénticas a las del checkpoint original en los modos CUDA FP16 probados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (Detection Transformer) con cabeza de segmentación; RF-DETR-Seg-M de Roboflow |
| Parametros totales | no disponible (572 tensores en el checkpoint original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con algunos tensores retenidos en FP32); checkpoint original en precisión completa |
| Idiomas soportados | no disponible (modelo de visión; las clases de COCO están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único aplanado); checkpoint original en `.pth` |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer (familia DETR) desarrollado por Roboflow. La variante `rf-detr-seg-m` añade una cabeza de segmentación de instancias y está entrenada sobre COCO, por lo que predice cajas delimitadoras, máscaras de segmentación y clases para las 80 categorías estándar de COCO. El sufijo `m` indica el tamaño medio dentro de la familia RF-DETR.

Esta ficha concreta no incluye entrenamiento: FastForks extrajo los 572 tensores del checkpoint `rf-detr-seg-m-ft.pth` (143,02 MB) y convirtió selectivamente pesos a FP16, dejando otros en FP32 para no degradar la inferencia. El archivo resultante ocupa 72,71 MB. La conversión se realizó el 17 de diciembre de 2026 y está documentada con scripts reproducibles (extracción, conversión y verificación SHA-256). No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento ni técnicas de ajuste (RLHF/DPO no aplican a un modelo de visión).

## Capacidades

- Detección de objetos en imágenes para las 80 clases de COCO (cajas delimitadoras con clase y confianza).
- Segmentación de instancias: genera máscaras por objeto además de las cajas.
- Inferencia en GPU CUDA en modo FP16 con equivalencia numérica verificada frente al checkpoint original.
- Ejecución en dos modos de runner de FastForks: `portable` (576 tensores) y `kernels` (533 tensores).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión sobre lenguaje natural ni entrada de audio.

## Casos de uso

- Detección y segmentación en pipelines de visión industrial: el modelo puede localizar y segmentar piezas o defectos en imágenes de cámara, aprovechando la reducción a FP16 para ejecutarse en GPUs consumer dentro de la línea de producción.
- Análisis de imágenes en aplicaciones de robótica: integrado en un runner CUDA, proporciona cajas y máscaras por objeto para planificación de agarre o navegación, con menor consumo de VRAM que el checkpoint original.
- Etiquetado asistido de datasets: el modelo genera máscaras y cajas preliminares sobre imágenes nuevas que luego se revisan manualmente, acelerando la anotación para entrenar modelos propios.
- Moderación y análisis de contenido visual: detección de objetos y personas en imágenes subidas por usuarios, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Sistemas de conteo y seguimiento en vídeo: al procesar fotogramas individuales con un detector rápido y ligero, se pueden contar objetos (vehículos, personas, productos) en secuencias, combinándolo con un tracker externo.
- Despliegue en dispositivos con recursos limitados: el archivo de 72,71 MB en FP16 facilita cargar el modelo en GPUs de gama media (por ejemplo, RTX 5060 Ti, donde el autor validó la conversión) o en entornos con presupuesto de memoria ajustado.
- Prototipado rápido de aplicaciones de visión: al ser un safetensors único y aplanado, simplifica la carga en runners de FastForks sin depender del formato `.pth` original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada por el autor es de equivalencia numérica: en una NVIDIA RTX 5060 Ti, cada modo CUDA FP16 (`portable` y `kernels`) produjo tensores materializados idénticos y las mismas salidas de referencia usando el archivo original y el convertido.

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 576 | 1 |
| kernels | 533 | 1 |

No se proporcionan métricas de precisión (mAP, AP de máscara) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 72,71 MB en FP16, por lo que la huella de pesos es reducida y el consumo dominante será el de activaciones y memoria del runner.
- GPU recomendadas: el autor validó la conversión en una NVIDIA RTX 5060 Ti; al ser un modelo de tamaño medio en FP16, debería caber en GPUs consumer con CUDA (gama RTX 30/40/50) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, según la validación en RTX 5060 Ti.
- Opciones de despliegue: runners de FastForks (modos `portable` y `kernels` con CUDA FP16); el proyecto FastForks se distribuye como checkout de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/rf-detr-seg-m-coco-fp16 | Detector/segmentador DETR (FP16) | no disponible (572 tensores) | no aplica | Apache 2.0 | Hugging Face (FastForks) |
| rf-detr-seg-m-ft (Roboflow, original) | Detector/segmentador DETR (precisión completa) | no disponible (572 tensores) | no aplica | Apache 2.0 (según el autor) | repo.roboflow.com |
| Otros modelos de la familia RF-DETR de Roboflow | Detectores/segmentadores DETR | no disponible | no aplica | términos variables según modelo | GitHub de Roboflow |

La comparativa se limita al propio modelo original y a otras variantes de RF-DETR, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión, no de lenguaje: no admite prompts textuales, generación de texto ni razonamiento; cualquier uso debe ser de detección/segmentación sobre imágenes.
- Clases limitadas: entrenado sobre COCO (80 categorías); los objetos fuera de ese vocabulario no se detectarán de forma fiable.
- Riesgo de falsos positivos y negativos inherente a los detectores DETR; no se han publicado métricas de precisión en esta ficha para acotar el riesgo.
- La conversión a FP16 retiene algunos tensores en FP32; usar el checkpoint original si se requiere precisión completa.
- Dependencia de FastForks: el autor indica que se debe usar una versión de FastForks que liste este archivo en la model card; una descarga CUDA FP16 nueva selecciona esta copia automáticamente.
- Licencia: Apache 2.0 según la model card, pero el aviso del autor remite a la licencia original de Roboflow y advierte de que otros modelos de Roboflow pueden tener términos distintos; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Sin datos de benchmarks ni de latencia: no se puede garantizar rendimiento en producción sin medirlo en el hardware objetivo.
- Fecha de creación y conversión inusual (2026-12-17): verificar la integridad del artefacto con el SHA-256 esperado (`63c1ba541f08e53abb9d50be1b5a2c58621953ec07af3b424b8ce7f283d08a80`).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rf-detr-seg-m-coco-fp16
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Lista de modelos RF-DETR (referencia de licencia): https://github.com/roboflow/rf-detr/blob/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/README.md#license
- Índice de pesos de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/src/rfdetr/assets/model_weights.py
- Licencia original de Roboflow: https://raw.githubusercontent.com/roboflow/rf-detr/2549a022d5f4eb60388379d60a5e425c309678d4/LICENSE
- Checkpoint original: https://repo.roboflow.com/rfdetr/rf-detr-seg-m-ft.pth
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Conversor fijado (commit): https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
