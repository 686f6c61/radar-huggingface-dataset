# AAyano/dinov3-vitl16-lvd1689m

## Resumen

DINOv3 ViT-L/16 (LVD-1689M) es un modelo de extracción de características visuales desarrollado originalmente por Meta AI, basado en la arquitectura Vision Transformer (ViT) de tipo large con parches de 16x16 píxeles. Este repositorio concreto, alojado por el usuario AAyano, contiene una copia sin modificar de los pesos y la configuración en formato Transformers del modelo original de Meta, redistribuido bajo la licencia DINOv3. El modelo se ha preentrenado sobre el conjunto de datos LVD-1689M (un corpus de aproximadamente 1.689 millones de imágenes) mediante el método de auto-supervisión DINOv3.

El modelo resuelve el problema de obtener representaciones visuales densas y de alta calidad sin necesidad de etiquetas, lo que lo hace útil como extractor de características para tareas downstream como clasificación de imágenes, segmentación semántica, detección de objetos o recuperación por similitud. Con 303 millones de parámetros, se sitúa en un punto intermedio entre los modelos ViT-B y ViT-H, ofreciendo un equilibrio entre calidad de representación y coste computacional.

Su relevancia actual radica en que DINOv3 representa el estado del arte en aprendizaje auto-supervisado visual, y este repositorio facilita su uso directo con la librería Transformers sin necesidad de gestionar los formatos originales de Meta. Es importante señalar que se trata de un modelo de extracción de características, no de generación de texto ni multimodal generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), DINOv3 |
| Parámetros totales | 303.129.600 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | DINOv3 License (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Vision Transformer de tipo large con parches de 16x16 píxeles (ViT-L/16), con 303 millones de parámetros. El preentrenamiento se realizó mediante el método DINOv3, una evolución del aprendizaje auto-supervisado por destilación de auto-conocimiento (self-distillation with no labels) que incorpora mejoras como el escalado del número de tokens, el uso de múltiples cabezas de destilación y técnicas de regularización para producir representaciones densas de alta calidad. El conjunto de datos LVD-1689M contiene aproximadamente 1.689 millones de imágenes sin etiquetas, curadas para diversidad visual.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset más allá del nombre LVD-1689M, ni sobre si se aplicaron fases de ajuste fino supervisado o RLHF (no aplicable en un modelo de visión auto-supervisado). La innovación técnica principal es la producción de características visuales densas que funcionan bien tanto en tareas de clasificación global como en tareas densas (segmentación, profundidad), sin necesidad de ajuste fino en muchos casos.

## Capacidades

- Extracción de características visuales densas a partir de imágenes, adecuadas para clasificación, segmentación y detección.
- Generación de embeddings globales de imagen para tareas de recuperación por similitud y búsqueda visual.
- Representaciones por parche (patch-level) útiles para segmentación semántica y estimación de profundidad.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso textual.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.
- Uso como backbone congelado o ajustable en pipelines de visión por computador.

## Casos de uso

- Clasificación de imágenes con backbone congelado: se extraen embeddings globales y se entrena un clasificador lineal ligero encima, aprovechando la calidad de las representaciones auto-supervisadas.
- Segmentación semántica densa: se usan las características por parche para alimentar cabezas de segmentación, útil en imágenes médicas o satelitales.
- Búsqueda visual y recuperación por similitud: los embeddings globales permiten indexar grandes bases de imágenes y recuperar las más similares a una consulta.
- Detección de objetos como backbone: se integra en arquitecturas tipo DETR o Faster R-CNN para proporcionar características visuales ricas.
- Control de calidad industrial: se comparan embeddings de productos para detectar anomalías o defectos visuales frente a una referencia.
- Estimación de profundidad monocular: las representaciones densas del modelo sirven como entrada a cabezas de profundidad en robótica o conducción autónoma.
- Preentrenamiento para dominios específicos: se parte de los pesos DINOv3 y se ajusta fino en datasets reducidos de un dominio concreto (por ejemplo, radiología).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (fp32): aproximadamente 1,2 GB de pesos más memoria de activaciones; en fp16/bf16 se reduce a unos 0,6 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16; A100, H100 o RTX 4090 para procesamiento por lotes de alta resolución.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4090, entre otras, para inferencia por lotes moderados.
- Opciones de despliegue: Transformers (AutoModel), con posibilidad de exportación a ONNX o TorchScript; no se mencionan integraciones específicas con vLLM, llama.cpp u Ollama (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DINOv3 ViT-L/16 (este repo) | 303 M | no aplica | DINOv3 License | Hugging Face |
| DINOv3 ViT-B/16 (Meta) | ~86 M | no aplica | DINOv3 License | Hugging Face (facebook/dinov3-vitb16...) |
| DINOv3 ViT-H/16 (Meta) | ~840 M | no aplica | DINOv3 License | Hugging Face (facebook/dinov3-vith16...) |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 77 tokens texto | MIT (pesos abiertos) | Hugging Face |

La comparación con CLIP es aproximada, ya que CLIP es multimodal texto-imagen mientras que DINOv3 es puramente visual; se incluye por ser un extractor visual ampliamente usado. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni genera lenguaje, por lo que no es adecuado para tareas de NLP.
- Riesgo de sesgos en las representaciones: al entrenarse sobre LVD-1689M, puede heredar sesgos presentes en el corpus de imágenes (demográficos, culturales, geográficos).
- No es un modelo generativo: no produce imágenes ni texto, solo características.
- Licencia DINOv3: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegarlo en producción.
- Repositorio de terceros: este repositorio es una copia no oficial de los pesos de Meta; para producción se recomienda usar el repositorio oficial de Meta (facebook/dinov3-vitl16-pretrain-lvd1689m) para garantizar integridad y soporte.
- Sin datos de benchmarks publicados en este repositorio, por lo que el rendimiento debe validarse empíricamente en la tarea concreta.
- No se especifican limitaciones de resolución de imagen ni de tamaño de lote en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AAyano/dinov3-vitl16-lvd1689m
- Modelo original de Meta: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Mirror de referencia: https://huggingface.co/samttran/dinov3-vitl16-pretrain-lvd1689m
- Repositorio oficial DINOv3: https://github.com/facebookresearch/dinov3
- Licencia: LICENSE.md (incluido en el repositorio)
