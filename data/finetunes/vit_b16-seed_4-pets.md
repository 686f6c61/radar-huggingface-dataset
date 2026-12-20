# finetunes/vit_b16-seed_4-pets

## Resumen

`vit_b16-seed_4-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Oxford-IIIT Pet, que contiene 37 razas de mascotas (perros y gatos). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diseñadas específicamente para estudiar el fenómeno de multiplicidad predictiva: cómo modelos entrenados con idéntica configuración pero distinta semilla producen predicciones divergentes en casos ambiguos.

El modelo parte de `google/vit-base-patch16-224-in21k`, un ViT preentrenado en ImageNet-21k con parches de 16x16 y resolución de 224 píxeles, y se ajusta completamente (full fine-tune) con una nueva cabeza de clasificación de 37 clases. El resultado es un clasificador ligero (85,8 millones de parámetros, 0,3 GB en disco) con una precisión del 92,8 % y un macro F1 de 0,9267 en el split de test.

Su relevancia radica en su carácter reproducible y en que incluye los logits de evaluación (`eval_logits.npy`) para cada ejemplo de test, lo que facilita análisis de incertidumbre, calibración y comparación entre semillas. Es un artefacto de investigación más que un modelo de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224x224 |
| Parametros totales | 85.827.109 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes; entrada fija de 224x224 píxeles) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers/PyTorch, pero no se documentan variantes) |
| Idiomas soportados | No aplica (modelo de visión); no disponibles en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estándar: divide la imagen de entrada (224x224) en parches de 16x16 (196 tokens), los proyecta linealmente, añade embeddings posicionales y procesa la secuencia con 12 capas de transformer con atención multi-cabeza. La cabeza de clasificación original de ImageNet-21k se sustituye por una nueva capa lineal de 37 salidas correspondiente a las razas de Oxford-IIIT Pet.

El entrenamiento consistió en un fine-tune completo durante 10 épocas, con batch de 32, optimizador AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. La aumentación de datos en entrenamiento fue RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluación, resize a 256 y center crop. No se realizó selección de modelo: se publica el checkpoint de la última época. El tiempo total de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de fine-tuning fue la 4 (afecta a inicialización de la cabeza, aumentación, dropout y orden de datos). Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo hardware y stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Extracción de características visuales mediante el backbone ViT-B/16 (representaciones de 768 dimensiones del token CLS).
- Inferencia directa con la pipeline `image-classification` de transformers.
- Evaluación reproducible: incluye logits de test en `eval_logits.npy` para análisis de multiplicidad predictiva y calibración.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión general más allá de la clasificación entrenada.
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este modelo (semilla 4) con las de las semillas 0 a 3 sobre el mismo split de test usando los logits incluidos, para identificar ejemplos donde los modelos discrepan y analizar la incertidumbre del clasificador.
- Clasificación automática de razas de mascotas en aplicaciones de refugios o clínicas veterinarias: el modelo distingue 37 razas con un 92,8 % de precisión, suficiente para triaje o etiquetado asistido de imágenes de animales.
- Etiquetado de datasets de imágenes de mascotas: usar el modelo para pre-anotar grandes colecciones de fotos y reducir el trabajo manual, revisando después los casos de baja confianza.
- Análisis de calibración y confianza: los logits de test permiten estudiar la relación entre confianza del modelo y acierto, útil para decidir umbrales de rechazo en un pipeline de producción.
- Benchmark de reproducibilidad en entornos de investigación: el repositorio documenta versiones exactas de paquetes, commit, hardware y semilla, lo que permite reproducir el entrenamiento y verificar la estabilidad de resultados.
- Componente base para transfer learning en dominios relacionados: el backbone ViT-B/16 afinado puede servir como inicialización para tareas de clasificación de animales o vision fine-grained con menos datos.
- Educación y experimentación con Vision Transformers: por su tamaño reducido (0,3 GB) y su entrenamiento rápido (2 minutos), es adecuado para demostrar el flujo completo de fine-tuning de un ViT en un curso o tutorial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9280 |
| Macro F1 | 0,9267 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,7 GB en fp32 (85,8 M de parámetros, unos 343 MB de pesos) más el overhead de activaciones para batch pequeño; en fp16/bf16 baja a unos 0,2-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de transformers, TorchScript/ONNX export, y servidores de inferencia compatibles con transformers (por ejemplo, TGI o endpoints de Hugging Face, ya que el modelo está marcado como `endpoints_compatible`). No se documenta soporte GGUF/llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento completo de 10 épocas tardó 2,0 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_4-pets | 85,8 M | Imagen 224x224 | Accuracy 0,928; macro F1 0,9267 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 86,6 M | Imagen 224x224 | No disponible (modelo base preentrenado en ImageNet-21k, sin cabeza de pets) | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (seeds 0-3) | 85,8 M | Imagen 224x224 | No disponible en esta ficha | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente con Oxford-IIIT Pet (37 razas de perros y gatos); cualquier imagen fuera de ese dominio se clasificará forzosamente en una de las 37 clases, con alta probabilidad de error.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes ambiguas, de baja calidad o con razas no representadas.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está restringida a imágenes de 224x224 píxeles con el preprocesado específico (resize 256 + center crop en evaluación).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base y el dataset tienen sus propias condiciones que deben respetarse.
- Caveats para producción: el modelo se publica sin selección de checkpoint (última época), con una sola semilla; para producción se recomienda validar en datos propios y considerar el ensemble o la comparación con las otras semillas para estimar la incertidumbre. La reproducibilidad bit a bit solo está garantizada en el mismo hardware y stack de software documentados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_4-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
