# guarin/vit-base-patch16-224-image-classification-eurosat-rgb-subset

## Resumen
El modelo `guarin/vit-base-patch16-224-image-classification-eurosat-rgb-subset` es un ajuste fino (fine-tuning) del Vision Transformer base de Google (`google/vit-base-patch16-224`) para clasificación de imágenes, presumiblemente orientado al conjunto de datos EuroSAT en su variante RGB (el nombre lo sugiere, aunque la model card no lo confirma). Lo desarrolla el usuario de Hugging Face `guarin` y se distribuye bajo licencia Apache 2.0. Con 85,8 millones de parámetros, es un modelo compacto pensado para tareas de clasificación de imágenes de resolución 224x224.

El problema que resuelve es la clasificación automática de imágenes en categorías predefinidas, un caso de uso clásico en visión por computador. Su relevancia radica en que ofrece un punto de partida ya entrenado y con métricas declaradas de accuracy del 98,05% sobre el conjunto de evaluación, lo que puede ser útil para tareas de teledetección o clasificación de uso del suelo si el dataset es efectivamente EuroSAT. No obstante, la información publicada es muy escasa: la model card está generada automáticamente y no detalla el dataset, las clases ni los idiomas.

La arquitectura es un transformer de visión (ViT) con parches de 16x16 y resolución de entrada de 224x224, heredada del modelo base. El contexto no aplica en el sentido de modelos de lenguaje, ya que se trata de un clasificador de imágenes. El modelo se entrenó con Hugging Face Jobs en hardware `a10g-small` durante 500 pasos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) base, patch size 16, resolución 224x224 |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un ViT base con parches de 16x16 y resolución de entrada de 224x224, la arquitectura estándar de `google/vit-base-patch16-224`. Consta de 12 capas transformer, un tamaño oculto de 768 y 12 cabezas de atención, lo que suma 85,8 millones de parámetros. La cabeza de clasificación se ha reemplazado y ajustado para el número de clases del dataset de destino, que no se especifica en la model card.

El entrenamiento se realizó con Hugging Face Jobs en una instancia `a10g-small`, con un learning rate de 5e-5, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-8, scheduler coseno con un 10% de warmup, batch size de 64 y 500 pasos totales (aproximadamente 4,5 épocas según la tabla de resultados). No se menciona el número de tokens ni la composición del dataset, ni si hubo RLHF/DPO (no aplica a un clasificador de imágenes). La única innovación técnica destacable es el uso de `hf_jobs` para el entrenamiento, pero no hay detalles sobre aumentación de datos ni técnicas adicionales.

## Capacidades
- Clasificación de imágenes en categorías predefinidas (el número exacto de clases no se indica en la información disponible).
- Entrada de imágenes RGB de 224x224 píxeles.
- Generación de logits por clase y predicción de la clase más probable.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de pensamiento (thinking), visión más allá de la clasificación, audio ni otras modalidades.
- Específicamente orientado a imágenes de satélite si el dataset es EuroSAT, aunque esto no se confirma en la model card.

## Casos de uso
- Clasificación de uso del suelo en imágenes satelitales: si el modelo se entrenó con EuroSAT, puede clasificar parcelas en categorías como bosque, agua, urbano o agrícola, útil para teledetección y monitorización medioambiental.
- Etiquetado automático de imágenes en pipelines de datos: se puede integrar en un flujo de preprocesamiento para asignar etiquetas a grandes volúmenes de imágenes de 224x224 y filtrar o enrutar según la clase predicha.
- Detección de cambios en series temporales de imágenes: al ser un clasificador rápido y ligero, se puede aplicar frame a frame para identificar variaciones en la cobertura del suelo.
- Clasificación de imágenes médicas o industriales: aunque no se especifica el dominio, el modelo puede reentrenarse o usarse como extractor de características para dominios similares.
- Prototipado rápido en investigación: su tamaño compacto (85,8M parámetros) y licencia Apache 2.0 permiten usarlo como baseline en experimentos de visión por computador.
- Despliegue en dispositivos con recursos limitados: al ser un ViT base, puede ejecutarse en GPUs de consumo medio o incluso en CPU para inferencia por lotes pequeños, aunque no se han publicado latencias.

## Benchmarks y rendimiento
Los resultados declarados por el autor en la model card son los siguientes (conjunto de evaluación no especificado):

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,0686 |
| Accuracy | 0,9805 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de clasificación de imágenes. Tampoco se comparan con modelos similares en la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un ViT base de 85,8M parámetros, en FP32 requiere aproximadamente 343 MB solo para pesos, más activaciones y memoria de entrada. En FP16, unos 172 MB. En la práctica, con batch size pequeño, cabe en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM, como NVIDIA GTX 1650, RTX 3050, RTX 4090, A100, H100. Para entrenamiento, se usó una A10G small.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer con 4 GB o más.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TorchScript, posible conversión a TensorRT. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. Se podría comparar con otros fine-tunes de ViT para EuroSAT, pero no se han encontrado datos en la búsqueda web. Por tanto, se indica "no disponible".

## Limitaciones y advertencias
- La model card está generada automáticamente y no especifica el dataset de entrenamiento ni las clases, lo que impide conocer su dominio exacto de aplicación.
- El nombre sugiere EuroSAT RGB, pero no se confirma; un uso fuera de ese dominio puede dar resultados pobres.
- Riesgo de alucinación no aplica (no genera texto), pero sí puede producir clasificaciones erróneas en imágenes fuera de distribución.
- No se han documentado sesgos conocidos, pero al ser un modelo de visión, puede heredar sesgos del dataset de entrenamiento (no especificado).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento por posibles restricciones adicionales.
- No hay información sobre el número de idiomas (no aplica) ni sobre el contexto (no aplica).
- Para producción, es crucial validar el modelo con datos propios y confirmar el número de clases y su significado, ya que no se documentan.

## Enlaces
- Hugging Face: https://huggingface.co/guarin/vit-base-patch16-224-image-classification-eurosat-rgb-subset
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo (los resultados de búsqueda corresponden a Fredy Guarín, futbolista, y no guardan relación).
