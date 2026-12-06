# adcw447/nf_ecaresnet50.anfr_in1k

## Resumen

ANFR-50 (ECA) es un backbone de clasificación de imágenes basado en ResNet-50, desarrollado por Vasilis Siomos, Jonathan Passerat-Palmbach y Giacomo Tarroni en el marco del paper "An Architecture Built for Federated Learning: Addressing Data Heterogeneity through Adaptive Normalization-Free Feature Recalibration" (TMLR, 2025). El modelo elimina las capas de normalización por activación (BatchNorm) y las sustituye por weight standardization escalado, lo que lo hace robusto frente a la heterogeneidad de datos típica del aprendizaje federado. Incorpora además atención de canal ECA (Efficient Channel Attention) en cada bloque residual.

El repositorio publicado por el usuario adcw447 en Hugging Face contiene los pesos preentrenados en ImageNet-1k que hasta ahora no estaban disponibles en timm, la librería que ya implementaba la arquitectura. Con 25,56 millones de parámetros y un top-1 del 80,61 % en ImageNet-1k, es un checkpoint de referencia para reproducir los experimentos federados del paper y para inicializar modelos en entornos donde el entrenamiento centralizado no es viable.

Su relevancia actual radica en que ofrece una alternativa sin normalización por lotes para despliegues federados y para escenarios con lotes pequeños o distribuciones no i.i.d., donde BatchNorm degrada el rendimiento. La licencia MIT y el formato safetensors facilitan su integración en pipelines de investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nf_ecaresnet50 (ResNet-50 sin normalización por activación, con weight standardization escalado y atención ECA en cada bloque) |
| Parametros totales | 25.557.118 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes ImageNet-1k) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura `nf_ecaresnet50` es una variante de ResNet-50 que sustituye las capas de normalización por activación por weight standardization escalado, eliminando por completo BatchNorm. Sobre cada bloque residual se aplica atención de canal ECA (Efficient Channel Attention), que recalibra las respuestas de los canales con un coste computacional mínimo. Esta combinación está diseñada específicamente para el aprendizaje federado, donde los lotes locales son pequeños y las distribuciones de datos entre clientes son heterogéneas, condiciones en las que BatchNorm produce estadísticas inestables.

El entrenamiento se realizó con el script de timm sobre ImageNet-1k, usando RMSProp (variante TensorFlow), learning rate 0,09 con batch size 1.024, step decay, weight decay 7e-6, RandAugment (`rand-m8-n2-mstd1`), mixup 0,2, drop path 0,1 y precisión mixta. Los pesos publicados corresponden a la media móvil exponencial (EMA) del entrenamiento con decay 0,9999, que es la que cargaron los experimentos del paper. No se documenta el número exacto de tokens ni épocas en la información disponible.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales para tareas de transferencia (detección, segmentación, clasificación de dominios específicos).
- Robustez frente a lotes pequeños y distribuciones no i.i.d., gracias a la ausencia de BatchNorm.
- Inicialización para experimentos de aprendizaje federado con heterogeneidad de datos.
- Compatible con el ecosistema timm (`timm.create_model`), lo que permite usar sus utilidades de data augmentation, fine-tuning y exportación.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio: es un modelo exclusivamente de visión.

## Casos de uso

- Aprendizaje federado en sanidad: usar los pesos como inicialización en entrenamientos federados entre hospitales con distribuciones de imágenes dispares, donde la ausencia de BatchNorm evita la degradación por estadísticas locales no representativas.
- Clasificación de imágenes en el borde (edge): desplegar el modelo en dispositivos con lotes de inferencia pequeños o variables, escenario en el que las arquitecturas con BatchNorm pierden precisión.
- Transferencia a dominios específicos: hacer fine-tuning sobre datasets propios (por ejemplo, inspección industrial o imagen médica) partiendo de un top-1 del 80,61 % en ImageNet-1k.
- Extracción de features para pipelines de visión: usar el backbone congelado como extractor en tareas de recuperación de imágenes o clustering visual.
- Investigación en normalización: servir como baseline para estudiar el efecto de eliminar BatchNorm en arquitecturas convolucionales.
- Reproducción de experimentos: cargar estos pesos para replicar los resultados federados del paper ANFR (TMLR 2025) con el código en GitHub.
- Prototipado rápido con timm: integrar el modelo en un script existente de timm cambiando únicamente el identificador del modelo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Fuente |
|---|---|---|
| ImageNet-1k top-1 | 80,61 | Tabla 10 del paper (según la model card) |

No se han publicado en la información disponible resultados adicionales de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,1 GB para los pesos (25,56 M de parámetros) más activaciones; en la práctica, menos de 1 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: timm (nativo), PyTorch, ONNX Runtime tras exportación, TorchScript y contenedores de inferencia estándar. No se documenta soporte específico de vLLM, llama.cpp u Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nf_ecaresnet50.anfr_in1k | 25,56 M | 224 x 224 | 80,61 | MIT | Hugging Face (timm) |
| ResNet-50 estándar (timm) | ~25,6 M | 224 x 224 | ~76-80 (según checkpoint) | Apache 2.0 / BSD | timm |
| ECA-ResNet-50 (timm) | ~25,6 M | 224 x 224 | no disponible en la información | Apache 2.0 | timm |
| ConvNeXt-Tiny | ~28 M | 224 x 224 | ~82 | MIT | timm / Hugging Face |

Los datos de los modelos comparables no provienen de la información proporcionada en esta ficha y deben verificarse en sus respectivas model cards. La ventaja diferencial de ANFR-50 no es el top-1 absoluto, sino su comportamiento en entornos federados y con lotes pequeños.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, audio ni secuencias; no admite tool calling ni razonamiento multi-paso.
- Entrenado únicamente en ImageNet-1k: puede presentar sesgos de las clases y la distribución de ese dataset, con menor rendimiento en dominios alejados (imagen médica, satelital, industrial).
- Riesgo de clasificación errónea en clases poco representadas o imágenes fuera de distribución; no hay calibración documentada de confianza.
- La ausencia de normalización por activación puede requerir ajustes en el preprocesado (medias y desviaciones de ImageNet, interpolación bicúbica) para reproducir el rendimiento reportado.
- No se documentan resultados de robustez frente a perturbaciones adversariales ni de calibración.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el paper original según la model card.
- El repositorio tiene pocas descargas (70) y ningún like en el momento de la consulta; es un checkpoint de investigación, no un modelo con validación extensa en producción.
- No se dispone de información sobre cuantización, por lo que el despliegue en formatos de baja precisión requeriría conversión y validación propias.

## Enlaces

- Hugging Face: https://huggingface.co/adcw447/nf_ecaresnet50.anfr_in1k
- Paper (OpenReview): https://openreview.net/forum?id=GtdYFLsblb
- arXiv: https://arxiv.org/abs/2410.02006
- Código: https://github.com/siomvas/ANFR
- timm: https://github.com/huggingface/pytorch-image-models
