# 1aurent/vit_base_patch16_224.endofm

## Resumen

Endo-FM es un modelo fundacional de visión (Vision Transformer ViT-B/16) especializado en el análisis de vídeo de endoscopia, desarrollado por el grupo Med-AIR de la Universidad China de Hong Kong (CUHK) y publicado en MICCAI 2023. El modelo se preentrenó de forma auto-supervisada sobre más de 33.000 clips de vídeo quirúrgico (hasta 5 millones de fotogramas) procedentes de nueve conjuntos de datos de endoscopia, lo que le permite aprender representaciones específicas del dominio clínico que un ViT genérico preentrenado en ImageNet no captura.

Este repositorio concreto es un port a `timm` del backbone espacial ViT-B/16 del transformer de vídeo original (TimeSformer). El autor del port, `1aurent`, extrae únicamente el encoder del profesor (teacher) del esquema de autodestilación DINO y lo expone como extractor de características de imagen o fotograma, con `num_classes=0`. Es relevante porque permite reutilizar un modelo fundacional médico sin necesidad de reconstruir el pipeline de vídeo original, integrándolo directamente en `timm` para tareas de extracción de embeddings, clasificación o segmentación con fine-tuning.

El modelo tiene 85,8 millones de parámetros, opera sobre imágenes de 224x224x3 con parches de 16x16x3 y se distribuye bajo licencia Apache-2.0. No es un modelo generativo: su función es producir representaciones vectoriales densas a partir de fotogramas endoscópicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), encoder-only, derivado de un TimeSformer preentrenado con autodestilación DINO |
| Parametros totales | 85.798.656 (85,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224x3, parche 16x16x3) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite las cuantizaciones estándar de timm/PyTorch, no documentadas en la model card) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cargable vía timm con `hf-hub:1aurent/vit_base_patch16_224.endofm`) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de tamaño base (ViT-B) con parches de 16x16 y resolución de entrada 224x224. El modelo original es un transformer de espacio-tiempo dividido (TimeSformer) que procesa 8 fotogramas a 224x224; el repositorio portado extrae el backbone espacial del profesor resultante del preentrenamiento, de modo que funciona como encoder de imagen única. El preentrenamiento siguió un esquema auto-supervisado tipo DINO con destilación de vistas globales y locales, sin etiquetas, sobre más de 33.000 clips de vídeo endoscópico (6 conjuntos públicos y 1 privado, hasta 5 millones de fotogramas).

El objetivo del preentrenamiento es aprender representaciones invariantes a las variaciones de iluminación, textura y movimiento típicas de la endoscopia quirúrgica. No se documenta en la model card el uso de RLHF, DPO ni ajuste con instrucciones, algo esperable en un modelo puramente de representación visual. La innovación principal es el uso de un corpus masivo y específico de dominio junto con autodestilación para obtener un backbone transferible a tareas clínicas con pocos datos etiquetados.

## Capacidades

- Extracción de características (embeddings) de imágenes y fotogramas endoscópicos: salida de un vector de 768 dimensiones por imagen (ViT-B, `num_classes=0`).
- Base para fine-tuning en tareas de clasificación de imágenes médicas (por ejemplo, detección de pólipos o clasificación de fases quirúrgicas).
- Soporte como backbone para segmentación y detección tras añadir cabezas específicas.
- Procesamiento de fotogramas individuales de vídeo endoscópico (el pipeline de vídeo original no se incluye en este port).
- Integración nativa con `timm`: transformaciones de normalización y redimensionado resueltas con `timm.data.resolve_model_data_config`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni generación de texto.

## Casos de uso

- Detección y clasificación de pólipos en colonoscopia: usar los embeddings del modelo como entrada a un clasificador ligero entrenado con pocas muestras etiquetadas, aprovechando que el backbone ya ha visto patrones de mucosa y lesiones.
- Reconocimiento de fases quirúrgicas: extraer características de fotogramas de vídeo laparoscópico y alimentar un modelo temporal (LSTM o transformer) para segmentar las fases de una intervención.
- Recuperación de imágenes médicas por similitud: indexar los embeddings de un archivo de fotogramas endoscópicos y realizar búsqueda por vecino más cercano para localizar casos visualmente similares.
- Preetiquetado y aprendizaje activo: generar representaciones para agrupar fotogramas no etiquetados y seleccionar los más informativos para anotación humana, reduciendo el coste de etiquetado en entornos clínicos.
- Control de calidad de vídeo endoscópico: detectar fotogramas borrosos, con sangre o con instrumentos que obstruyen la visión comparando la distribución de embeddings frente a un conjunto de referencia limpio.
- Base para modelos multimodales médico-visuales: congelar el encoder y entrenar una cabeza de alineación con texto clínico (informes) para tareas de recuperación o captioning médico.
- Investigación en transferencia de dominio: evaluar cuánto mejora un backbone específico de endoscopia frente a un ViT preentrenado en ImageNet en conjuntos pequeños de imágenes médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del port no incluye métricas numéricas; el paper original (arXiv:2306.16741) reporta evaluaciones en tareas de endoscopia, pero no se dispone de esos valores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos (85,8 M de parámetros), más activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16/bf16: alrededor de 0,17 GB de pesos.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomiendan A100, H100 o RTX 4090. Para inferencia por fotograma, una GTX 1650 o superior es suficiente.
- Cabe en GPU de consumo: sí, en todas las GPU consumer con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `timm` + PyTorch (vía `timm.create_model`), exportación a ONNX o TorchScript, y servicio con FastAPI o TorchServe. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Endo-FM (este repo) | 85,8 M | Imagen 224x224x3 | Endoscopia (preentrenamiento específico) | Apache-2.0 | Hugging Face (timm) |
| ViT-B/16 (ImageNet, timm) | 86 M | Imagen 224x224x3 | Visión general | Apache-2.0 | Hugging Face (timm) |
| EndoViT (referencia del paper) | no disponible en la informacion | Vídeo endoscópico | Endoscopia | no disponible | no disponible |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La diferencia principal frente a un ViT-B/16 estándar es el dominio de preentrenamiento: Endo-FM ha visto exclusivamente imágenes endoscópicas, lo que en teoría mejora la transferencia a tareas clínicas pero puede degradar su rendimiento en imágenes naturales.

## Limitaciones y advertencias

- Modelo de extracción de características, no generativo: no produce texto, respuestas ni razonamiento; no debe presentarse como un modelo de lenguaje.
- El port solo incluye el backbone espacial; las capacidades temporales del TimeSformer original (8 fotogramas) no están disponibles en este repositorio.
- Riesgo de sesgo de dominio: al haberse preentrenado solo con vídeo endoscópico, su rendimiento en imágenes fuera de ese dominio (fotografía natural, radiología, etc.) puede ser deficiente.
- No se documentan evaluaciones de sesgo demográfico ni de robustez ante distintos equipos endoscópicos, lo que limita su uso clínico directo sin validación externa.
- Uso clínico: no es un dispositivo médico; cualquier aplicación en diagnóstico o apoyo a decisiones requiere validación regulatoria y supervisión profesional.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar la licencia del repositorio original de Med-AIR y citar los trabajos correspondientes.
- No hay datos publicados de benchmarks en este repositorio, por lo que su rendimiento real frente a alternativas debe medirse empíricamente en el conjunto de datos de destino.
- El repositorio tiene muy pocas descargas (31) y ningún "like", lo que sugiere escasa validación por parte de la comunidad; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1aurent/vit_base_patch16_224.endofm
- Paper (arXiv): https://arxiv.org/abs/2306.16741
- Repositorio original (GitHub): https://github.com/med-air/Endo-FM
- Licencia original: https://github.com/med-air/Endo-FM/blob/main/LICENSE
- Checkpoint original (Google Drive): https://drive.google.com/file/d/1H7B91Ewm4QkZRsnUk1Bn0IQch5P8C7Xl
- Documentación de timm: https://github.com/huggingface/pytorch-image-models
