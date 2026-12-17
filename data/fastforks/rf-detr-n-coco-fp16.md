# fastforks/rf-detr-n-coco-fp16

## Resumen

`fastforks/rf-detr-n-coco-fp16` es una conversión a FP16 de los pesos del modelo RF-DETR-N (variante nano) entrenado sobre COCO, un detector de objetos basado en la arquitectura RF-DETR desarrollada por Roboflow. El modelo original se publica bajo licencia Apache 2.0 dentro del repositorio de Roboflow, y esta copia la ha generado el proyecto FastForks extrayendo los 465 tensores del checkpoint original `checkpoint_best_regular.pth` y convirtiendo selectivamente los pesos a FP16, sin reentrenamiento alguno.

El objetivo de esta ficha es reducir el tamaño del artefacto de inferencia: el checkpoint original ocupa 366,29 MB, el modelo plano extraído 121,93 MB y esta versión convertida 61,64 MB, aproximadamente la mitad. Algunos valores permanecen en FP32 para preservar los resultados de inferencia. Es relevante porque permite desplegar un detector de objetos en entornos con VRAM limitada o en pipelines CUDA FP16 sin perder fidelidad numérica respecto al modelo original, según la validación publicada por el autor.

No se trata de un modelo de lenguaje: es un detector de objetos de visión por computador, por lo que las secciones de arquitectura, capacidades y benchmarks se adaptan a esa categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-N (detector de objetos, familia RF-DETR de Roboflow) |
| Parametros totales | no disponible (el repo pesa 0,1 GB; el modelo plano ocupa 121,93 MB en el checkpoint original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (con algunos tensores mantenidos en FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin idioma asociado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo plano `rf-detr-n-coco-fp16.safetensors`) |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de la familia DETR (Detection Transformer) desarrollado por Roboflow. La variante N corresponde al tamaño nano del catálogo de RF-DETR. Esta ficha no dispone de detalles adicionales sobre el número de capas, dimensión de embeddings, mecanismo de atención o cabeza de detección, ya que la model card proporcionada no los incluye.

El entrenamiento corresponde al checkpoint `nano_coco` de Roboflow, entrenado sobre el conjunto COCO. Esta copia de FastForks no ha sido reentrenada: se ha limitado a extraer los 465 tensores del checkpoint original y convertir selectivamente los pesos a FP16. La conversión se realizó el 17 de diciembre de 2026 mediante los scripts `flatten_checkpoint.py` y `convert_fp16.py` del repositorio FastForks, con verificación previa del SHA-256 del checkpoint original. El SHA-256 esperado del archivo convertido es `d39d158cb16df75b1de68e10b42d75846f0818d4c0bf5731009e70a54e6f0988`.

## Capacidades

- Detección de objetos sobre imágenes (clases COCO).
- Inferencia en modo CUDA FP16 con dos modos de ejecución documentados: `portable` (469 tensores, 1 llamada de referencia) y `kernels` (421 tensores, 1 llamada de referencia).
- Compatibilidad con el runtime FastForks; una descarga CUDA FP16 selecciona automáticamente esta copia.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.
- No se documentan capacidades de segmentación, visión multimodal ni audio.

## Casos de uso

- Detección de objetos en producción con presupuesto de VRAM reducido: al ocupar 61,64 MB en FP16, el modelo cabe en GPUs de gama de entrada y en entornos embebidos donde el checkpoint original de 366,29 MB resultaría excesivo.
- Pipelines de visión en tiempo real sobre CUDA FP16: el modo `kernels` reduce el número de tensores materializados (421 frente a 469) y está pensado para ejecución acelerada en GPU.
- Validación de modelos derivados: el SHA-256 publicado permite verificar la integridad del artefacto antes de desplegarlo en un pipeline de CI/CD.
- Reproducción de resultados: los scripts de conversión y el checkpoint original están enlazados, lo que permite regenerar la conversión y comparar salidas frente al modelo en precisión completa.
- Prototipado de aplicaciones de visión (detección de personas, vehículos u objetos COCO) en cuadernos o entornos de desarrollo con recursos limitados.
- Evaluación comparativa de cuantizaciones: sirve como referencia FP16 frente al checkpoint original FP32 para medir el impacto de la conversión en la precisión de detección.
- Integración en sistemas de vigilancia o análisis de imagen donde se requiera un detector compacto y con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente documenta una validación de equivalencia numérica en una NVIDIA RTX 5060 Ti: cada modo CUDA FP16 produjo tensores materializados idénticos y salidas de referencia equivalentes usando los archivos original y convertido.

| Modo | Tensores | Llamadas de referencia |
|---|---:|---:|
| portable | 469 | 1 |
| kernels | 421 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo convertido ocupa 61,64 MB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la validación se realizó en una NVIDIA RTX 5060 Ti; no se documentan otras GPU.
- Cabe en GPU consumer: sí, dado el tamaño reducido del artefacto (61,64 MB en FP16).
- Opciones de despliegue: runtime FastForks (librería `fastforks`); no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rf-detr-n-coco-fp16 (este) | no disponible | no aplica | validación de equivalencia FP16 en RTX 5060 Ti | Apache 2.0 | Hugging Face (fastforks) |
| RF-DETR-N original (Roboflow) | no disponible | no aplica | checkpoint de referencia en COCO | Apache 2.0 | repo.roboflow.com |
| Otras variantes RF-DETR de Roboflow | no disponible | no aplica | no disponible | términos propios por modelo | Roboflow |

No se dispone de datos suficientes para comparar con detectores alternativos (por ejemplo, familias YOLO o DETR) más allá de la indicación de la model card de que otros modelos de Roboflow pueden tener términos de licencia distintos.

## Limitaciones y advertencias

- Es un modelo de visión (detector de objetos), no un modelo de lenguaje: no genera texto ni razona.
- La conversión a FP16 puede introducir pequeñas diferencias numéricas; la model card indica que algunos valores permanecen en FP32 para preservar los resultados de inferencia, pero no cuantifica el impacto en métricas de detección (mAP) frente al checkpoint original.
- Solo se ha validado en una NVIDIA RTX 5060 Ti; no hay datos de comportamiento en otras GPU ni en CPU.
- La licencia Apache 2.0 aplica a este archivo derivado; la model card advierte de que otros modelos de Roboflow pueden tener términos distintos.
- El modelo está entrenado sobre COCO, por lo que su vocabulario de clases se limita a las clases de ese conjunto.
- No se documentan sesgos ni riesgos de alucinación específicos, al no ser un modelo generativo.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.
- La fecha de creación indicada (2026-12-17) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad del artefacto con el SHA-256 publicado.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/rf-detr-n-coco-fp16
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Lista de modelos RF-DETR (licencias): https://github.com/roboflow/rf-detr/blob/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/README.md#license
- Índice de pesos de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/src/rfdetr/assets/model_weights.py
- Licencia original de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/2549a022d5f4eb60388379d60a5e425c309678d4/LICENSE
- Checkpoint original: https://repo.roboflow.com/rfdetr/nano_coco/checkpoint_best_regular.pth
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
