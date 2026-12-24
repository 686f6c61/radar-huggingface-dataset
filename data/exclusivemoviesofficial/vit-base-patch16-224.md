# ExclusiveMoviesOfficial/vit-base-patch16-224

## Resumen
`ExclusiveMoviesOfficial/vit-base-patch16-224` es una réplica byte a byte de los pesos de `google/vit-base-patch16-224`, el Vision Transformer (ViT) de tamaño base publicado por Google Research y convertido a PyTorch por Ross Wightman desde el repositorio `timm`. El modelo aplica un encoder de tipo BERT sobre una secuencia de parches de imagen de 16x16 píxeles a resolución 224x224, más un token [CLS] y embeddings posicionales absolutos, y devuelve logits sobre las 1.000 clases de ImageNet-1k.

El autor de este repositorio concreto, ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD.), no ha entrenado, ajustado, evaluado ni modificado el modelo: se limita a republicar los ficheros originales, verificados por sha256 el 9 de diciembre de 2026 (6 ficheros comparados, ninguno diferente). La licencia declarada, Apache 2.0, es la del modelo fuente.

Es relevante como referencia histórica y como backbone de visión ligero y bien soportado en `transformers`, útil para extracción de características, clasificación de imágenes y fine-tuning con una capa lineal sobre el token [CLS]. Con 86.567.656 parámetros y 1,4 GB de repositorio, es un modelo pequeño que cabe en cualquier GPU de consumo y se despliega con las herramientas estándar del ecosistema Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), encoder de tipo BERT sobre parches de 16x16 píxeles |
| Parametros totales | 86.567.656 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de 224x224 píxeles; 196 parches de 16x16 más token [CLS], según la descripción de la arquitectura) |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos en safetensors, PyTorch, TensorFlow y JAX) |
| Idiomas soportados | no disponible (la model card no declara idiomas; la salida son etiquetas de clase de ImageNet-1k) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (también pytorch, tf y jax según los tags del repositorio) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura ViT descrita en el artículo "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale" (Dosovitskiy et al., arXiv:2010.11929). La imagen se divide en parches fijos de 16x16 píxeles que se embeben linealmente y se tratan como tokens de una secuencia; se añade un token [CLS] al inicio y embeddings posicionales absolutos antes de pasar la secuencia por las capas del encoder Transformer. Para clasificación se utiliza la representación final del token [CLS], y para tareas posteriores basta con colocar una capa lineal sobre él.

El preentrenamiento se realizó de forma supervisada sobre ImageNet-21k (14 millones de imágenes, 21.843 clases) a 224x224, seguido de un ajuste fino sobre ImageNet 2012 / ILSVRC2012 (1 millón de imágenes, 1.000 clases) también a 224x224. El entrenamiento original usó TPUv3 (8 núcleos), tamaño de lote de 4096, calentamiento de tasa de aprendizaje de 10.000 pasos y recorte de gradiente por norma global 1 para ImageNet. El preprocesado redimensiona a 224x224 y normaliza los canales RGB con media (0,5, 0,5, 0,5) y desviación estándar (0,5, 0,5, 0,5). Los pesos de este repositorio proceden de la conversión JAX a PyTorch publicada en `timm`, no de un reentrenamiento.

## Capacidades
- Clasificación de imágenes en las 1.000 clases de ImageNet-1k mediante la cabeza de clasificación incluida.
- Extracción de características visuales: la última capa oculta del token [CLS] sirve como representación global de la imagen para entrenar clasificadores lineales o cabezas específicas.
- Ajuste fino supervisado sobre conjuntos etiquetados propios, sustituyendo o ampliando la cabeza de clasificación.
- Procesamiento de imágenes a resolución 224x224 con parches de 16x16; la model card indica que el ajuste fino con resolución mayor (384x384) mejora los resultados.
- Soporte en la librería `transformers` mediante `ViTImageProcessor` y `ViTForImageClassification`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa ni audio: es un modelo exclusivamente discriminativo de visión.

## Casos de uso
- Moderación y etiquetado automático de imágenes: clasificar entradas de un catálogo o de contenido subido por usuarios en las 1.000 categorías de ImageNet como paso previo de filtrado, aprovechando que el modelo cabe en una GPU de consumo y la inferencia es de milisegundos por imagen.
- Búsqueda visual por similitud: extraer el vector del token [CLS] de cada imagen de una base de datos y usar la distancia coseno para recuperar imágenes parecidas, sin necesidad de entrenar un modelo nuevo.
- Fine-tuning para clasificación de dominio específico: sustituir la cabeza de 1.000 clases por una capa lineal adaptada a un conjunto etiquetado propio (por ejemplo, defectos en una línea de producción o especies vegetales) aprovechando que el backbone ya está preentrenado en ImageNet-21k.
- Clasificación de documentos escaneados y formularios: distinguir tipos de página o de formulario en un pipeline de digitalización, usando el modelo como clasificador de bajo coste antes de aplicar OCR.
- Etiquetado asistido para curación de datasets: preetiquetar grandes lotes de imágenes para que anotadores humanos solo revisen o corrijan las predicciones, acelerando la construcción de conjuntos propios.
- Prototipado docente y de investigación: servir como referencia canónica de ViT para comparar arquitecturas convolucionales frente a transformers de visión con un coste computacional muy bajo.
- Servicio de inferencia ligero en el borde: desplegar el modelo con cuantización o exportación ONNX en dispositivos con recursos limitados para clasificación en tiempo casi real, dado el tamaño reducido de la red (86,6 millones de parámetros).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card remite a las tablas 2 y 5 del artículo original (arXiv:2010.11929) para las métricas de clasificación de imágenes, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos (86,6 millones de parámetros x 4 bytes), más activaciones para un lote pequeño; en la práctica, menos de 1 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 0,17 GB para los pesos, alrededor de 0,5-1 GB contando activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria; el modelo se entrenó en TPUv3 (8 núcleos), y para inferencia funciona en A100, H100, L4, T4, RTX 3090, RTX 4090 y similares.
- Cabe sin problema en GPU de consumo: GTX 1060 6 GB, RTX 2060, RTX 3050, RTX 4060 y modelos superiores pueden ejecutar inferencia y fine-tuning en fp16 con lotes moderados.
- Opciones de despliegue: `transformers` (PyTorch, TensorFlow y JAX según los formatos del repositorio), exportación a ONNX Runtime, TorchScript y `timm`. La model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no son herramientas pensadas para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/vit-base-patch16-224 (este) | 86.567.656 | 224x224, parches 16x16 | apache-2.0 | Hub, réplica de google/vit-base-patch16-224 | Clasificación en 1.000 clases de ImageNet; sin cambios respecto al original |
| google/vit-base-patch16-224 | 86.567.656 | 224x224, parches 16x16 | apache-2.0 | Hub (repositorio fuente) | Mismo modelo, mismo SHA256 por fichero; la model card original es la referencia |
| google/vit-large-patch16-224 | no disponible en la información proporcionada | 224x224, parches 16x16 | no disponible en la información proporcionada | Hub | La model card menciona que aumentar el tamaño del modelo mejora el rendimiento |
| Modelos convolucionales tipo ResNet-50 | no disponible en la información proporcionada | no disponible | no disponible | ampliamente disponibles | Alternativa habitual en clasificación de imágenes; la comparación cuantitativa no está en la información proporcionada |

## Limitaciones y advertencias
- Este repositorio no ha sido evaluado ni modificado por su autor: todas las afirmaciones sobre entrenamiento y rendimiento son del repositorio fuente `google/vit-base-patch16-224` y deben verificarse allí.
- La salida está restringida a las 1.000 clases de ImageNet-1k; fuera de ese vocabulario de etiquetas el modelo no responde de forma útil sin ajuste fino.
- Riesgo de alucinación en sentido clasificatorio: siempre asigna una etiqueta con una confianza, incluso a imágenes fuera de dominio; conviene calibrar umbrales y validar con datos propios.
- Sesgos de los datos: preentrenado y ajustado con ImageNet, cuyas anotaciones y distribución de clases contienen sesgos históricos; el rendimiento puede degradarse en dominios alejados de las fotografías de ImageNet.
- La model card no declara idiomas soportados ni licencias por uso; la única indicación de licencia es Apache 2.0.
- No incluye mecanismos de generación, razonamiento ni herramientas; cualquier caso de uso conversacional o multimodal generativo queda fuera del alcance del modelo.
- La documentación del modelo original no fue escrita por el equipo que lo creó, sino por el equipo de Hugging Face, según indica la propia model card.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224
- Repositorio fuente: https://huggingface.co/google/vit-base-patch16-224
- Registro de procedencia fichero a fichero: https://huggingface.co/ExclusiveMoviesOfficial/vit-base-patch16-224/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Artículo original (arXiv:2010.11929): https://arxiv.org/abs/2010.11929
- Artículo citado en tags (arXiv:2006.03677): https://arxiv.org/abs/2006.03677
- Repositorio oficial de Google Research: https://github.com/google-research/vision_transformer
- Repositorio `timm`: https://github.com/rwightman/pytorch-image-models
- Documentación de ViT en `transformers`: https://huggingface.co/transformers/model_doc/vit.html
- Conjunto de datos ImageNet-21k: http://www.image-net.org/
- Conjunto de datos ImageNet / ILSVRC2012: http://www.image-net.org/challenges/LSVRC/2012/
