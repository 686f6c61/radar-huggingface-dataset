# Lakshyajha777/food-vit-classifier

## Resumen

food-vit-classifier es un modelo de clasificación de imágenes obtenido mediante fine-tuning de google/vit-base-patch16-224, un Vision Transformer (ViT) de 86 millones de parámetros con parches de 16x16 y resolución de entrada de 224x224 píxeles. Lo publica el usuario Lakshyajha777 en Hugging Face y está pensado, por su nombre y por su modelo base, para la clasificación de imágenes de alimentos dentro de un pipeline estándar de transformers.

El modelo se generó automáticamente con la clase Trainer de la librería transformers (tag generated_from_trainer), lo que implica que la model card es un esqueleto sin completar: el autor no documenta el conjunto de datos de entrenamiento, las clases de salida ni el uso previsto. El único dato de rendimiento publicado es una pérdida de validación de 0,0195 tras tres épocas, sin métricas de exactitud ni comparación con alternativas.

Su relevancia práctica es limitada y muy acotada: sirve como ejemplo de fine-tuning de ViT para una tarea concreta de clasificación de comida, con licencia Apache 2.0 y pesos en safetensors, pero carece de la documentación mínima (dataset, etiquetas, evaluación) que se exige para llevarlo a producción sin una validación propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), parches 16x16, resolución 224x224 (google/vit-base-patch16-224) |
| Parametros totales | 85.876.325 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de una imagen de 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Modelo base | google/vit-base-patch16-224 |
| Tamaño del repositorio | 1,0 GB |
| Descargas / likes | 35 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de un ViT base estándar: la imagen se divide en parches de 16x16 píxeles, cada parche se proyecta linealmente a un embedding, se añaden embeddings de posición y la secuencia resultante pasa por una pila de bloques transformer con atención multi-cabeza. La cabeza de clasificación se ha reemplazado y reentrenada para el número de clases de alimentos del dataset del autor, que no se especifica. No hay innovaciones arquitectónicas propias: es un fine-tuning directo del checkpoint de Google.

El entrenamiento se realizó con Trainer de transformers durante 3 épocas, con learning rate 5e-5, batch de entrenamiento 16, batch de evaluación 8, semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-8) y scheduler lineal. La pérdida de validación bajó de 0,0258 en la época 1 a 0,0190 en la época 2 y subió ligeramente a 0,0195 en la época 3, lo que sugiere un posible inicio de sobreajuste en la última época. No se documenta el número de tokens de entrenamiento (no aplica en visión), la composición del dataset, si hubo aumento de datos ni si se aplicó alguna técnica de regularización adicional. Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de imágenes de alimentos en un conjunto cerrado de clases definido por el autor (el número y nombre de clases no está documentado).
- Extracción de features visuales mediante el encoder ViT subyacente, reutilizable para tareas de visión por computador como recuperación de imágenes o clustering.
- Inferencia por imagen individual a través del pipeline image-classification de transformers.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad multimodal más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación automática de fotos de comida en una aplicación de dietas: el modelo etiqueta la imagen con la categoría de alimento aprendida y la app registra la ingesta; requiere validar antes qué clases cubre realmente el modelo.
- Etiquetado asistido en un catálogo de recetas o restaurantes: se usa como primer filtro para preasignar categorías a imágenes subidas por usuarios, con revisión humana posterior dado que no hay métricas de exactitud publicadas.
- Moderación o filtrado de contenido en plataformas de recetas: descartar o enrutar imágenes que no correspondan a comida antes de pasarlas a un pipeline de visión más costoso.
- Prototipo académico de fine-tuning de ViT: sirve como referencia de hiperparámetros (lr 5e-5, 3 épocas, AdamW fused) para experimentos de clasificación de imágenes con datasets pequeños.
- Extracción de embeddings visuales para búsqueda por similitud: usar la salida del encoder ViT (capa pooler) como vector de características en un índice vectorial para recuperar imágenes visualmente parecidas.
- Base para un clasificador más amplio: continuar el fine-tuning con un dataset propio de alimentos y más clases, partiendo de este checkpoint en lugar de google/vit-base-patch16-224.
- Preetiquetado en pipelines de anotación: generar etiquetas iniciales sobre lotes de imágenes para que anotadores humanos las corrijan, reduciendo el coste de etiquetado manual.

## Benchmarks y rendimiento

El model-index del autor está vacío (results: []), por lo que no se han publicado resultados de benchmarks (exactitud, F1, top-5) en la información disponible. El único dato de evaluación es la pérdida de validación registrada durante el entrenamiento:

| Epoca | Paso | Pérdida de validación |
|---|---|---|
| 1 | 100 | 0,0258 |
| 2 | 200 | 0,0190 |
| 3 | 300 | 0,0195 |

No se dispone de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 350 MB para los pesos (86 M de parámetros × 4 bytes) más activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM en fp16/bf16: en torno a 175 MB para los pesos, más el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, A100 o H100 aportan throughput, pero no son necesarias.
- Cabe en GPU consumer y también en CPU para inferencia de una sola imagen, con latencia mayor.
- Opciones de despliegue: pipeline de transformers con PyTorch, ONNX Runtime u Optimum para exportación, TorchScript, o servicios de inferencia compatibles con endpoints (el tag endpoints_compatible lo indica). No hay pesos GGUF publicados, por lo que llama.cpp/Ollama no son aplicables directamente sin conversión.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| food-vit-classifier | 85,9 M | imagen 224x224 | Clasificación de alimentos (clases no documentadas) | Apache 2.0 | Hugging Face, 35 descargas |
| google/vit-base-patch16-224 | 85,8 M | imagen 224x224 | Clasificación ImageNet-1k (1000 clases) | Apache 2.0 | Hugging Face, ampliamente usado |
| google/vit-base-patch16-224-in21k | 85,8 M | imagen 224x224 | Modelo preentrenado en ImageNet-21k, base para fine-tuning | Apache 2.0 | Hugging Face |
| openai/clip-vit-base-patch32 | ~151 M | imagen + texto | Clasificación zero-shot y alineación imagen-texto | MIT | Hugging Face |

La comparación es cualitativa: no hay datos de exactitud del modelo evaluado que permitan contrastar su rendimiento frente a estas alternativas. Frente a google/vit-base-patch16-224, la diferencia es la especialización en alimentos a costa de perder las 1000 clases de ImageNet; frente a CLIP, este modelo no permite clasificación zero-shot con prompts de texto.

## Limitaciones y advertencias

- La model card está generada automáticamente y sin completar: no se documenta el dataset, el número de clases, los nombres de las etiquetas ni el uso previsto.
- No hay métricas de exactitud, F1 ni matriz de confusión; la pérdida de validación de 0,0195 no permite inferir el rendimiento real, especialmente si el dataset es pequeño o desbalanceado.
- Riesgo alto de sobreajuste: la pérdida de validación empeora en la época 3 y no se indica tamaño del dataset ni técnicas de aumento de datos.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza: al ser un clasificador softmax, siempre asignará una de sus clases aunque la imagen no sea comida o pertenezca a una categoría no vista.
- Sesgos desconocidos: sin información sobre la procedencia de las imágenes de entrenamiento, no se puede evaluar el sesgo por cocina regional, iluminación, calidad de cámara o composición.
- Sin capacidades multilingües ni de texto: no es adecuado para tareas de generación, razonamiento o diálogo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; la responsabilidad de validar el modelo en producción recae en el integrador.
- El tag endpoints_compatible indica compatibilidad con la infraestructura de inferencia de Hugging Face, pero no implica que el modelo esté desplegado ni mantenido.
- El repositorio ocupa 1,0 GB, más de lo esperado para 86 M de parámetros en safetensors, lo que sugiere que puede contener checkpoints intermedios u otros artefactos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lakshyajha777/food-vit-classifier
- Modelo base: https://huggingface.co/google/vit-base-patch16-224
- Paper de ViT (An Image is Worth 16x16 Words): https://arxiv.org/abs/2010.11929
- Documentación de ViT en transformers: https://huggingface.co/docs/transformers/model_doc/vit
- Documentación del pipeline image-classification: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.ImageClassificationPipeline
