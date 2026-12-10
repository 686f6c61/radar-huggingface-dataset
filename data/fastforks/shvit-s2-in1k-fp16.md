# fastforks/shvit-s2-in1k-fp16

## Resumen

shvit-s2-in1k-fp16 es una conversión a float16 del checkpoint `timm/shvit_s2.in1k`, un modelo de clasificación de imágenes basado en la arquitectura SHViT (Shifted Vision Transformer) preentrenado en ImageNet-1k. Lo publica el proyecto fastforks, que no tiene relación con los autores originales del modelo, y se distribuye como un fichero safetensors de 24,4 MB con licencia MIT. No es un modelo nuevo: es una reempaquetación del original de timm (46,2 MB en float32) con las capas BatchNorm plegadas en las convoluciones y lineales precedentes y con parte de los tensores convertidos a float16.

El interés de esta ficha es práctico: se trata de un artefacto de despliegue optimizado para inferencia en CUDA con el runner de fastforks, que reduce a la mitad el peso en disco sin recalcular ni reentrenar nada. La conversión es determinista y verificada byte a byte contra el original, lo que la hace adecuada para pipelines de clasificación de imágenes que necesitan cargar el modelo en float16 sin sorpresas numéricas.

Por su naturaleza (modelo de visión de 24 MB, sin capacidades generativas ni de lenguaje), esta ficha se aparta del perfil habitual de modelos de lenguaje: no hay contexto de tokens, ni tool calling, ni benchmarks de razonamiento. La información disponible se limita a los metadatos de conversión y verificación publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SHViT (Shifted Vision Transformer), transformer de visión con etapas convolucionales y mecanismos de atención con desplazamiento |
| Parametros totales | no disponible (el fichero pesa 24,4 MB en float16; el original float32, 46,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | float16 (mezcla: 56 de 178 tensores en float16, resto en float32) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (fichero único `shvit-s2-in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es SHViT-S2, una variante de la familia SHViT (Shifted Vision Transformer) que combina bloques convolucionales en las primeras etapas con atención con desplazamiento en las etapas profundas, orientada a clasificación de imágenes eficiente. El checkpoint `timm/shvit_s2.in1k` está preentrenado en ImageNet-1k y se distribuye a través de la librería timm; los detalles de composición del dataset y número de tokens de entrenamiento no están disponibles en la información proporcionada.

Esta conversión no reentrena ni modifica la arquitectura. El proceso aplica dos transformaciones: primero pliega 73 capas BatchNorm en la convolución o capa lineal inmediatamente anterior, en float32, con la fórmula `w' = w * gamma / sqrt(var + eps)` y `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, eliminando los tensores BatchNorm del fichero; después convierte a float16 solo los tensores que no degradan la salida, manteniendo en float32 las estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, y las capas bajo prefijos concretos (`head.`, varias `stages.*.conv.`, `downsample`, `se.fc1`) que el runner de fastforks computa en float32. La verificación compara la salida del fichero convertido con la del original en modo portable y kernels: los logits son idénticos en ambos casos y la prueba golden pasa con error medio 0,00326 y máximo 0,011 en modo portable (límite 0,006 / 0,023).

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales mediante el backbone SHViT.
- Inferencia en float16 en CUDA con el runner de fastforks, con resultados numéricamente idénticos al original en float32.
- Carga como safetensors estándar con `load_state_dict` fuera de fastforks (los tensores float16 se convierten al dtype del modelo).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Clasificación de imágenes a gran escala en producción: el modelo ocupa 24,4 MB en float16 y puede cargarse en GPU con el runner de fastforks para etiquetar lotes de imágenes en 1000 categorías de ImageNet, con la ventaja de que la conversión no altera los logits respecto al original.
- Filtrado y moderación de contenido visual: usar la salida de 1000 clases como señal rápida para descartar o priorizar imágenes antes de un modelo más costoso, aprovechando el bajo coste de memoria del checkpoint.
- Preprocesamiento en pipelines de visión: extraer el backbone SHViT como extractor de características para tareas posteriores (detección, segmentación, búsqueda por similitud) cuando se necesita un modelo pequeño y con licencia MIT.
- Despliegue en entornos con VRAM limitada: al pesar 24,4 MB en float16, cabe holgadamente en GPU de consumo y en entornos edge, lo que permite servir clasificación de imágenes en dispositivos con pocos recursos.
- Evaluación y benchmarking de frameworks: servir como caso de prueba reproducible para validar runners de inferencia (fastforks en modo portable y kernels) gracias a la verificación byte a byte publicada por el autor.
- Integración en aplicaciones de etiquetado automático: clasificar imágenes de catálogos, inventarios o datasets de investigación con un modelo de licencia permisiva que no requiere atribución adicional más allá del aviso MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificación numérica de la conversión frente al original:

| Modo | Error medio / máximo (logits) | Salida frente al original | Resultado |
|---|---|---|---|
| portable | 0,00326 / 0,011 (límite 0,006 / 0,023) | idéntica | PASS |
| kernels | 0,002834 / 0,009373 (límite 0,006 / 0,023) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero pesa 24,4 MB en float16 y el modelo completo en memoria ronda unas decenas de MB, por lo que cabe en cualquier GPU con al menos 1 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, en cualquier modelo consumer actual (RTX 3060, RTX 4060, RTX 5060 Ti, etc.) e incluso en GPUs de gama baja.
- Opciones de despliegue: runner de fastforks (modo portable y modo kernels); fuera de fastforks, carga como safetensors estándar con `load_state_dict` tras sustituir las BatchNorm plegadas por `torch.nn.Identity()`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shvit-s2-in1k-fp16 (este) | no disponible (24,4 MB fp16) | no aplica | verificación de conversión PASS; sin benchmarks publicados | MIT | Hugging Face (fastforks) |
| timm/shvit_s2.in1k (original) | no disponible (46,2 MB fp32) | no aplica | referencia del anterior | MIT | Hugging Face (timm) |
| Otras variantes SHViT (S1, S3, S4) | no disponible | no aplica | no disponible | MIT | Hugging Face (timm) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes, no un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- La conversión a float16 solo es válida para el runner de fastforks; fuera de él, es necesario sustituir las BatchNorm plegadas por `torch.nn.Identity()` antes de `load_state_dict`, ya que una BatchNorm inicializada por defecto no es la identidad.
- El fichero no incluye los tensores BatchNorm originales; sus nombres quedan registrados en los metadatos `fastforks_folded_bn`.
- Riesgo de sesgos y alucinaciones: al ser un clasificador de ImageNet-1k, hereda los sesgos de las 1000 clases del dataset y puede asignar etiquetas incorrectas con alta confianza en imágenes fuera de distribución; no hay información sobre evaluación de sesgos en la model card.
- Licencia MIT permisiva para uso comercial, con copyright de los autores originales; la conversión es de los mantenedores de fastforks.
- El proyecto fastforks no está afiliado a los autores de SHViT; la verificación se realizó en una única GPU y versión de torch, por lo que conviene reproducirla en el entorno de producción.
- No hay datos publicados sobre latencia, throughput ni precisión en ImageNet de esta conversión más allá de la equivalencia numérica con el original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/shvit-s2-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/shvit_s2.in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Repositorio SHViT: https://github.com/ysj9909/SHViT
- Licencia upstream: https://github.com/ysj9909/SHViT/blob/HEAD/LICENSE
