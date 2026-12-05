# amartomar683/tiny-vision

## Resumen

tiny-vision v1.0 es un modelo de generación de descripciones de imagen y vídeo (image-to-text) de tan solo 36 millones de parámetros, desarrollado por el usuario independiente amartomar683. Su propósito es convertir imágenes y fotogramas de vídeo en descripciones textuales compactas que un asistente de IA pueda leer, resolviendo el problema de que muchos asistentes conversacionales no pueden abrir ficheros de vídeo directamente. Se integra mediante MCP (Model Context Protocol) en aplicaciones como Claude Desktop, Claude Code, Cursor, VS Code o LM Studio, y también funciona como CLI independiente.

La arquitectura combina un codificador visual DINOv2-small ViT-S/14 de Meta congelado (22M parámetros) con un adaptador MLP y un decodificador transformer prefix-LM de 6 capas y 384 dimensiones (14M parámetros entrenados desde cero). El resultado es un modelo muy ligero (144 MB de pesos, 0,1 GB de repositorio) que cabe en CPU de portátil y se ejecuta a 54 ms por imagen en un Apple M5, con un pico de memoria GPU de 1,2 GB.

Es relevante ahora porque demuestra que es posible obtener aproximadamente el 89 % de la puntuación COCO de Florence-2-base con una sexta parte de los parámetros, siendo 8 veces más rápido en GPU y 75 veces más rápido en CPU. Está pensado para despliegue en el borde (edge), inferencia local sin subida de datos y pipelines de descripción de vídeo por escenas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador ViT congelado (DINOv2-small ViT-S/14) + pooling 2×2 + adaptador MLP + decodificador transformer prefix-LM de 6 capas |
| Parámetros totales | 36.061.824 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens visuales por fotograma (pooling 2×2 sobre 256 parches de 16×16); longitud de secuencia textual no especificada |
| Tipos de cuantización | No disponible (pesos en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | No disponible (entrenado sobre COCO, mayoritariamente inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye pesos del codificador DINOv2 empaquetados para uso offline) |

## Arquitectura y entrenamiento

El modelo procesa cada imagen o fotograma a 224 px, que DINOv2-small ViT-S/14 divide en parches de 16×16 (16×16 = 256 parches). Un pooling promedio 2×2 reduce la secuencia a 64 tokens visuales por fotograma, a los que se añade una codificación temporal seno-coseno por fotograma en el caso de vídeo. Un adaptador MLP de 2 capas (384 → 384) proyecta esos tokens a un decodificador transformer prefix-LM de 6 capas, 384 dimensiones, con RMSNorm, SwiGLU, vocabulario de 8.000 palabras y embeddings atados. El codificador DINOv2 permanece congelado (no es un fine-tune); los 14M parámetros del adaptador y el decodificador se entrenaron desde cero.

El entrenamiento usó el split de entrenamiento COCO Karpathy (113.000 imágenes, 566.747 descripciones), 40.000 pasos con batch 64 (unas 4,5 épocas de descripciones), AdamW con lr 3e-4, warmup de 1.500 pasos, decaimiento coseno hasta 3e-5, weight decay 0,05, autocast bfloat16 y aumento random-resized-crop. Se completó en aproximadamente 3 horas en una GPU de un Apple M5 MacBook Pro, con pérdida de validación final de 2,117. La decodificación por defecto es beam search de tamaño 3 (greedy también disponible). Para vídeo, el pipeline divide en planos (cortes duros y deriva lenta de cámara), describe el inicio, medio y fin de cada plano y agrupa planos consecutivos similares en escenas, condensando a un máximo de 100 escenas.

## Capacidades

- Generación de descripciones de imagen en una frase (captioning) en inglés.
- Descripción de vídeo escena por escena: segmentación en planos, captioning de fotogramas clave y agrupación en escenas.
- Salida de texto compacto con marcas temporales, palabras clave y elementos recurrentes, pensada para que un LLM la resuma.
- Integración mediante MCP con Claude Desktop, Claude Code, Cursor, VS Code, LM Studio y otras aplicaciones compatibles.
- Funcionamiento como CLI (`caption.py clip.mp4 --summary`) y como librería PyTorch.
- Inferencia totalmente local y offline tras la descarga (pesos del codificador incluidos).
- Ejecución en CPU de portátil y en GPU de consumo; no requiere tool calling ni razonamiento multi-paso.
- No soporta audio: describe lo que se ve, no lo que se dice ni el movimiento.

## Casos de uso

- Descripción de vídeo para asistentes conversacionales: conectado por MCP a Claude Desktop o Cursor, el asistente puede "ver" un vídeo local convirtiéndolo en un resumen de escenas con marcas temporales, sin subir el fichero a ningún servidor.
- Indexación y búsqueda de archivos multimedia: generar descripciones y palabras clave por escena para construir un índice textual de una videoteca y permitir búsquedas semánticas sobre ella.
- Accesibilidad: producir descripciones automáticas de imágenes y secuencias de vídeo para lectores de pantalla o subtitulado descriptivo, con latencia de 54 ms por imagen en CPU.
- Moderación y etiquetado de contenido a escala: procesar lotes de imágenes en pipelines de CI/CD o trabajos por lotes en CPU (52 img/s en GPU MPS con batch 16) para clasificar y etiquetar contenido visual.
- Preprocesado para LLM: usar la salida compacta como contexto textual que un modelo mayor (por ejemplo, Qwen2.5-1.5B-Instruct en local) convierte en resumen narrativo, reduciendo el coste de tokens frente a un modelo de visión grande.
- Prototipado en el borde y dispositivos con recursos limitados: desplegar en portátiles, Raspberry Pi o entornos sin GPU gracias a sus 144 MB de pesos y 1,2 GB de pico de memoria.
- Generación de metadatos para conjuntos de datos: anotar automáticamente imágenes de un dataset propio con descripciones cortas y palabras clave para entrenamiento o catalogación.

## Benchmarks y rendimiento

COCO Karpathy test (5.000 imágenes), métricas propias con reimplementación en Python puro de los scorers de coco-caption (tokenización en minúsculas y eliminación de puntuación, no PTB):

| Decodificación | BLEU-4 | CIDEr |
|---|---|---|
| greedy | 0,342 | 1,145 |
| beam 3 (por defecto) | 0,351 | 1,163 |

Comparativa con otros modelos pequeños sobre 1.000 imágenes de test COCO, mismo scorer, Apple M5 (GPU MPS batch 16; CPU una imagen):

| Modelo | Parámetros | CIDEr | BLEU-4 | img/s GPU | Memoria pico GPU | ms/img CPU |
|---|---|---|---|---|---|---|
| tiny-vision v1.0 (greedy) | 36M | 1,196 | 0,339 | 52 | 1,2 GB | 54 |
| tiny-vision v1.0 (beam 3) | 36M | 1,213 | 0,348 | 24 | 1,2 GB | 101 |
| Florence-2-base | 231M | 1,348 | 0,364 | 6,7 | 7,0 GB | 4.063 |
| Florence-2-base (beam 3) | 231M | 1,364 | 0,368 | 5,3 | 7,0 GB | 4.228 |
| SmolVLM-256M-Instruct | 256M | 0,126 | 0,051 | 0,5 | 23 GB | 55.800 |

Progresión entre versiones (greedy):

| Versión | Codificador | Datos | CIDEr COCO | CIDEr Flickr30k |
|---|---|---|---|---|
| v0.1 | desde cero | Flickr8k (6k imágenes) | 0,061 | 0,131 |
| v0.2 (no publicada) | desde cero | Flickr30k (29k) | 0,121 | 0,204 |
| v1.0 | DINOv2-small congelado | COCO (113k) | 1,145 | 0,423 |

Nota del autor: SmolVLM es un modelo de chat que genera descripciones largas, penalizadas por las métricas de captioning, por lo que su calidad no es comparable; sí lo son su velocidad y memoria. Florence-2 es multitarea (detección, OCR, grounding) y hace más que captioning.

## Requisitos de hardware

- Pesos de 144 MB y repositorio de 0,1 GB; inferencia posible en CPU sin GPU.
- Pico de memoria GPU medido: 1,2 GB, por lo que cabe en cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060, RTX 4090, etc.).
- Velocidad medida en Apple M5: 54 ms por imagen en CPU (greedy), 101 ms con beam 3; 52 img/s en GPU MPS con batch 16 (greedy), 24 img/s con beam 3.
- Resumen de vídeo: un vídeo de 17,5 minutos y 338 planos tarda unos 50 s en un Apple M5 y se condensa a 100 escenas.
- Despliegue: PyTorch nativo (librería `pytorch`), CLI incluida (`caption.py`), servidor MCP y notebook de Colab para probar sin instalar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Para el resumen con LLM desde CLI se usa opcionalmente Qwen2.5-1.5B-Instruct en local.

## Comparativa con modelos similares

| Modelo | Parámetros | CIDEr COCO | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| tiny-vision v1.0 | 36M | 1,145 (greedy) / 1,163 (beam 3) | Apache-2.0 | Captioning de imagen y vídeo | Hugging Face, PyTorch, MCP, CLI |
| Florence-2-base | 231M | 1,348 (greedy) / 1,364 (beam 3) | MIT (según model card pública de Microsoft) | Multitarea visión-lenguaje | Hugging Face |
| SmolVLM-256M-Instruct | 256M | 0,126 (no comparable, es modelo de chat) | Apache-2.0 | Chat multimodal | Hugging Face |

tiny-vision ofrece aproximadamente el 89 % de la puntuación CIDEr de Florence-2-base con una sexta parte de los parámetros, siendo 8 veces más rápido en GPU y 75 veces más rápido en CPU, a cambio de no cubrir tareas como detección, OCR o grounding.

## Limitaciones y advertencias

- Entrenado únicamente sobre COCO: el vocabulario de 8.000 palabras y el dominio de las descripciones están sesgados hacia escenas cotidianas; puede fallar en dominios especializados (médico, industrial, texto en imagen).
- No soporta audio ni describe movimiento: los fotogramas se describen de forma independiente y el modelo no sabe lo que se dice ni cómo se mueven los objetos.
- Riesgo de alucinación en detalles finos (colores, números, relaciones espaciales); las métricas CIDEr/BLEU-4 no garantizan corrección factual.
- Idiomas: no se declaran idiomas soportados; el entrenamiento en COCO implica salida predominantemente en inglés.
- Longitud de contexto textual limitada a descripciones cortas; no es un modelo conversacional ni de razonamiento multi-paso.
- Las métricas publicadas usan una tokenización simplificada (minúsculas y eliminación de puntuación) en lugar del tokenizador PTB, por lo que no son idénticas a las de los papers.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; conviene validar el rendimiento en el dominio concreto antes de producción.
- Proyecto de un autor individual con 151 descargas y 3 likes en el momento de la consulta: soporte y mantenimiento limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amartomar683/tiny-vision
- Repositorio GitHub: https://github.com/amar683/tiny-vision
- Notebook de demostración en Colab: https://colab.research.google.com/github/amar683/tiny-vision/blob/main/notebooks/demo.ipynb
- Demostración en GIF: https://raw.githubusercontent.com/amar683/tiny-vision/main/assets/demo.gif
- Modelo base DINOv2-small: https://huggingface.co/facebook/dinov2-small
- Dataset COCO Captions: https://huggingface.co/datasets/jxie/coco_captions
