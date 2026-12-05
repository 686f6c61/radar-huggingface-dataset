# Cool2009/nsfw-image-detector-onnx

## Resumen

El modelo `Cool2009/nsfw-image-detector-onnx` es una exportación a formato ONNX del detector de contenido NSFW desarrollado originalmente por Freepik (`Freepik/nsfw_image_detector`). Se trata de un clasificador de imágenes basado en la arquitectura EVA-02 Base que asigna a cada imagen una de cuatro categorías de explicitud: `neutral`, `low`, `medium` o `high`. El autor de esta exportación (Cool2009) mantiene los pesos originales sin modificar y solo cambia el formato de serialización para facilitar su despliegue en entornos de inferencia que no disponen de PyTorch.

La relevancia de esta versión concreta reside en su formato ONNX (opset 17, FP32), que permite ejecutar el modelo con ONNX Runtime en CPU o GPU sin dependencias de Python pesadas, lo que simplifica su integración en servicios de moderación de contenido, filtros de tiendas de aplicaciones o pipelines de revisión automatizada. El repositorio ocupa 0,4 GB y la licencia es MIT, heredada del modelo base.

No se dispone de información sobre el proceso de entrenamiento, el conjunto de datos utilizado ni los resultados de benchmarks en la documentación proporcionada. La model card se limita a describir la interfaz de entrada y salida del grafo ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EVA-02 Base (Vision Transformer) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | FP32 (el autor probó int8 dinámico y lo descartó por desviaciones de hasta 0,65 en las puntuaciones) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo subyacente es EVA-02 Base, un Vision Transformer desarrollado por BAAI y adaptado por Freepik para la tarea de clasificación de contenido NSFW. La exportación a ONNX se realizó con `timm` 1.0 (con la atención fusionada desactivada) y `torch.onnx.export`. La entrada es un tensor `pixel_values` de tipo float32 con forma `[1, 3, 448, 448]`, correspondiente a una imagen RGB redimensionada a 448 × 448 píxeles mediante interpolación bicúbica y normalizada con media `(0.48145466, 0.4578275, 0.40821073)` y desviación típica `(0.26862954, 0.26130258, 0.27577711)`.

La salida es un tensor `logits` de forma `[1, 4]` que corresponde a las clases `neutral`, `low`, `medium` y `high`. La puntuación de "low o peor" que utiliza Freepik se calcula como `1 - softmax(logits)[0]`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales (RLHF, DPO u otras). El autor indica explícitamente que los pesos son los de Freepik sin cambios.

## Capacidades

- Clasificación de imágenes en cuatro niveles de explicitud: `neutral`, `low`, `medium` y `high`.
- Detección de contenido NSFW para moderación automatizada.
- Inferencia en formato ONNX, ejecutable con ONNX Runtime en CPU y GPU.
- Entrada de imagen RGB de 448 × 448 píxeles con normalización específica documentada.
- Salida de logits interpretables mediante softmax para obtener probabilidades por clase.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un clasificador de imágenes).
- No soporta generación de texto ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión generativa ni audio.

## Casos de uso

- Moderación de contenido en plataformas de imágenes: el modelo clasifica cada imagen subida en uno de los cuatro niveles de explicitud, permitiendo aplicar políticas automáticas de bloqueo, revisión manual o publicación directa según el umbral configurado.
- Filtro adulto en tiendas de aplicaciones: tal como indica el autor, Screen+ lo utiliza para su filtro de contenido adulto en la Store, descartando capturas o recursos visuales que superen el umbral de "low o peor".
- Revisión previa en pipelines de generación de imágenes: integrado como paso de validación después de un modelo de difusión, permite descartar automáticamente las salidas que el clasificador marque como `medium` o `high` antes de mostrarlas al usuario.
- Moderación de comentarios con imágenes adjuntas: en foros o redes sociales, el modelo puede procesar en lote las imágenes adjuntas a publicaciones y derivar a revisión humana solo aquellas con puntuación superior a un umbral configurable.
- Cumplimiento normativo en servicios de almacenamiento: permite etiquetar automáticamente imágenes almacenadas para cumplir requisitos de detección de material sensible, generando informes de auditoría basados en las cuatro categorías.
- Filtrado en motores de búsqueda internos: al indexar imágenes de una organización, el clasificador puede excluir del índice de búsqueda aquellas que superen el nivel `low`, evitando que aparezcan en resultados no deseados.
- Preprocesamiento en datasets de entrenamiento: permite limpiar grandes colecciones de imágenes antes de usarlas para entrenar otros modelos, descartando las que contengan contenido explícito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero al tratarse de un Vision Transformer Base en FP32 con entrada de 448 × 448, se estima un consumo moderado (por debajo de 4 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con soporte para ONNX Runtime, incluyendo NVIDIA T4, RTX 3060, RTX 4090, A100 o H100; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque el dato exacto no está disponible.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), así como cualquier runtime compatible con ONNX (por ejemplo, TensorRT mediante conversión adicional). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cool2009/nsfw-image-detector-onnx | EVA-02 Base (ONNX) | no disponible | no aplica | MIT | ONNX | Hugging Face |
| Freepik/nsfw_image_detector | EVA-02 Base | no disponible | no aplica | MIT | PyTorch (safetensors) | Hugging Face |
| Modelos NSFW genéricos (p. ej. Falconsai/nsfw_image_detector) | ViT / CNN | no disponible | no aplica | variable | PyTorch | Hugging Face |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. El modelo base de Freepik es la referencia más directa, del cual esta versión es una exportación ONNX con los mismos pesos.

## Limitaciones y advertencias

- El modelo es una exportación ONNX de otro modelo; no se han validado de forma independiente las diferencias numéricas respecto al original más allá de la decisión de descartar la cuantización int8 por desviaciones de hasta 0,65 en las puntuaciones.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en distintos grupos demográficos o tipos de contenido.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador de contenido; se recomienda calibrar el umbral de decisión según el caso de uso.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre su idoneidad para fines concretos.
- El modelo solo procesa imágenes; no admite texto, audio ni vídeo.
- No se han publicado métricas de rendimiento (precisión, recall, F1) en la información disponible, por lo que no es posible evaluar su calidad objetiva frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-05) es futura respecto a la fecha actual, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- [Cool2009/nsfw-image-detector-onnx en Hugging Face](https://huggingface.co/Cool2009/nsfw-image-detector-onnx)
- [Freepik/nsfw_image_detector (modelo base)](https://huggingface.co/Freepik/nsfw_image_detector)
