# fastforks/rf-detr-l-coco-fp16

## Resumen

`fastforks/rf-detr-l-coco-fp16` es una conversión a FP16 del checkpoint RF-DETR-L (variante large) de Roboflow, un detector de objetos basado en transformers (DETR, Detection Transformer) entrenado sobre el conjunto COCO. El modelo original lo desarrolla Roboflow y este repositorio lo publica el usuario `fastforks` como una copia optimizada en precisión reducida para el runtime FastForks.

No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para detección de objetos. Su relevancia radica en que reduce el peso del checkpoint de 135,95 MB a 69,65 MB manteniendo, según la validación del autor, resultados idénticos en inferencia CUDA FP16 respecto al original, lo que facilita su despliegue en GPUs de consumo.

El repositorio no incluye información sobre arquitectura detallada, número de parámetros ni longitud de contexto, ya que no aplica a un detector de objetos. La conversión se realizó el 17 de diciembre de 2026 sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (Detection Transformer), variante RF-DETR-L de Roboflow |
| Parametros totales | no disponible (el checkpoint contiene 509 tensores; tamaño en disco 135,95 MB en el original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (con algunos valores retenidos en FP32 para preservar resultados) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint aplanado) y .pth original |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en la familia DETR (Detection Transformer), que emplea un backbone de visión y un decoder transformer para predecir cajas delimitadoras y clases directamente, sin necesidad de anclas ni supresión no máxima (NMS) en el postprocesado. La variante "L" corresponde al tamaño large de la familia RF-DETR de Roboflow. El modelo está entrenado sobre el conjunto de datos COCO, según indica el nombre del repositorio (`rf-detr-l-coco`).

Esta copia concreta no ha sido reentrenada: `fastforks` extrajo los 509 tensores del checkpoint original (`rf-detr-large-2026.pth`) y convirtió los pesos seleccionados a FP16 el 17 de diciembre de 2026. Algunos valores permanecen en FP32 para preservar los resultados de inferencia. El autor valida que, en una NVIDIA RTX 5060 Ti, los modos CUDA FP16 (portable con 513 tensores y kernels con 465 tensores) producen tensores y salidas de referencia idénticos entre el archivo original y el convertido. No se dispone de información sobre datos de entrenamiento, número de tokens de imagen, composición del dataset ni procesos de ajuste (RLHF/DPO no aplican a este tipo de modelo).

## Capacidades

- Detección de objetos en imágenes sobre las clases del conjunto COCO.
- Predicción de cajas delimitadoras y etiquetas de clase mediante un decoder transformer (DETR).
- Inferencia en precisión FP16 en GPU CUDA, con selección automática de esta copia en una descarga CUDA FP16 nueva de FastForks.
- Compatibilidad con los modos "portable" y "kernels" del runtime FastForks.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.
- No se documentan capacidades de segmentación, visión-lenguaje ni audio.

## Casos de uso

- Detección de objetos en imágenes de producción: el modelo puede integrarse en pipelines de visión por computador para localizar y clasificar objetos COCO en imágenes, con la ventaja de un checkpoint de 69,65 MB en FP16 que reduce el uso de memoria y el tiempo de carga.
- Despliegue en GPUs de consumo: gracias a la conversión FP16, el modelo cabe cómodamente en GPUs como la RTX 5060 Ti empleada en la validación, lo que permite ejecutar detección en estaciones de trabajo o equipos de borde con recursos limitados.
- Sistemas de videovigilancia o análisis de escenas: la arquitectura DETR evita el postprocesado NMS, lo que simplifica el pipeline de inferencia en aplicaciones de detección en tiempo real sobre flujos de vídeo.
- Automatización de inventario o conteo de objetos: el detector puede usarse para contar y localizar productos o elementos en imágenes de almacén, aprovechando las clases de COCO cuando coincidan con los objetos de interés.
- Prototipado rápido con FastForks: el runtime selecciona automáticamente esta copia en descargas CUDA FP16, lo que facilita pruebas de concepto sin gestionar manualmente la conversión de pesos.
- Reproducibilidad de resultados: el repositorio incluye scripts de conversión y hashes SHA-256 verificables, útil para equipos que necesitan auditar el proceso de cuantización y confirmar que el modelo produce salidas idénticas al original.
- Investigación en visión por computador: sirve como base para experimentos de detección de objetos con un checkpoint ligero y de licencia Apache 2.0, sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una validación de equivalencia numérica: en una NVIDIA RTX 5060 Ti, los modos CUDA FP16 "portable" (513 tensores, 1 llamada de referencia) y "kernels" (465 tensores, 1 llamada de referencia) produjeron tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido. No se proporcionan métricas como mAP, precisión o recall.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 69,65 MB en FP16, por lo que el uso de memoria es reducido y apto para GPUs de consumo.
- GPU recomendadas: el autor valida en una NVIDIA RTX 5060 Ti; por el tamaño del modelo, es compatible con GPUs consumer como la serie RTX 40/50 y con GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, confirmado en RTX 5060 Ti.
- Opciones de despliegue: runtime FastForks (modos "portable" y "kernels"); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/rf-detr-l-coco-fp16 | no disponible (135,95 MB original) | no aplica | equivalencia FP16 validada, sin mAP publicado | Apache 2.0 | Hugging Face |
| rf-detr-large-2026 (original Roboflow) | no disponible (135,95 MB) | no aplica | referencia de precisión completa | Apache 2.0 (según designación del autor) | repo.roboflow.com |
| Otras variantes RF-DETR (S, M) | no disponible | no aplica | no disponible | términos propios de Roboflow | Roboflow |

No se dispone de información suficiente para comparar con otros detectores DETR de terceros (como DETR original o Deformable DETR) en parámetros, contexto o rendimiento, ya que no se han proporcionado datos de benchmarks.

## Limitaciones y advertencias

- El modelo está entrenado sobre COCO, por lo que solo detecta las clases de ese conjunto; no cubre categorías fuera de él.
- La conversión a FP16 retiene algunos valores en FP32; usar el checkpoint original si se requiere precisión completa.
- La validación de equivalencia se realizó en una única GPU (RTX 5060 Ti) y con una sola llamada de referencia por modo; no se garantiza equivalencia en otras configuraciones de hardware o versiones del runtime.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (17 de diciembre de 2026), por lo que no hay evidencia de uso en producción ni de mantenimiento continuado.
- La licencia Apache 2.0 se aplica a esta conversión, pero el autor advierte que otros modelos de Roboflow pueden tener términos distintos; conviene revisar el LICENSE y NOTICE incluidos.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque no aplican a un detector de objetos, pero sí existe el riesgo habitual de falsos positivos y negativos en detección según la escena y la calidad de la imagen.
- Requiere el runtime FastForks en una versión que liste este archivo en la model card; no es un checkpoint utilizable directamente con frameworks estándar sin adaptación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/rf-detr-l-coco-fp16
- Checkpoint original de Roboflow: https://repo.roboflow.com/rfdetr/rf-detr-large-2026.pth
- Repositorio RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
- Lista de modelos y licencias de Roboflow: https://github.com/roboflow/rf-detr/blob/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/README.md#license
- Índice de assets de pesos: https://raw.githubusercontent.com/roboflow/rf-detr/5b22dfc0940697ce1abdfa681a5f7392b3eddbfb/src/rfdetr/assets/model_weights.py
- Licencia original de RF-DETR: https://raw.githubusercontent.com/roboflow/rf-detr/2549a022d5f4eb60388379d60a5e425c309678d4/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversión fijado: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
