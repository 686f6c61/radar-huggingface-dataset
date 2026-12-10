# fastforks/shvit-s4-in1k-fp16

## Resumen

`fastforks/shvit-s4-in1k-fp16` es una conversión a float16 del checkpoint `timm/shvit_s4.in1k`, un modelo de clasificación de imágenes basado en la arquitectura SHViT (Spatial Head Vision Transformer). No es un modelo nuevo: es un artefacto derivado que aplica plegado de capas BatchNorm sobre las capas convolucionales y lineales precedentes y convierte selectivamente 69 de los 238 tensores de punto flotante a float16, sin reentrenamiento. Lo publica el proyecto fastforks, no los autores originales de SHViT.

El problema que resuelve es puramente de despliegue: reduce el tamaño del checkpoint de 66,8 MB a 39,1 MB (un 41,4 % menos) manteniendo la equivalencia numérica con el original en float16 sobre CUDA. Según la model card, la salida es idéntica byte a byte a la que produce el original al castearse a float16, tanto en modo portable como en modo kernels.

Es relevante para desarrolladores que necesiten inferencia de clasificación de imágenes de bajo coste en GPU, con un checkpoint compacto y sin dependencia de capas BatchNorm en tiempo de ejecución. El modelo base es un clasificador ImageNet-1k de tamaño pequeño (S4 dentro de la familia SHViT), orientado a eficiencia computacional más que a precisión máxima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SHViT (Spatial Head Vision Transformer), clasificación de imágenes |
| Parámetros totales | no disponible (checkpoint de 39,1 MB en fp16 mixto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | float16 mixto (69 de 238 tensores fp16; resto float32) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors (`shvit-s4-in1k-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `timm/shvit_s4.in1k` implementa SHViT, una familia de vision transformers orientada a eficiencia que combina bloques con atención espacial en la cabeza y etapas predominantemente convolucionales. El checkpoint S4 corresponde a la variante pequeña de la familia, entrenada sobre ImageNet-1k para clasificación de 1000 clases. No se dispone de detalles sobre el número exacto de tokens de entrenamiento, composición del dataset ni si hubo técnicas de aumento o regularización específicas, más allá del entrenamiento estándar sobre ImageNet-1k.

La conversión de fastforks no modifica la arquitectura ni los pesos aprendidos. Aplica dos transformaciones deterministas: primero pliega 99 capas BatchNorm en la convolución o capa lineal precedente en float32 usando la fórmula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, y elimina los tensores BatchNorm del fichero (quedan registrados en los metadatos `fastforks_folded_bn`). Después convierte a float16 solo los tensores que no degradan la salida: mantiene en float32 estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices con riesgo de desbordamiento o error relativo superior a 1e-3, y todos los tensores bajo `head.` y las convoluciones de las etapas 0, 1 y 2. La verificación reportada en la model card confirma que la salida es idéntica al original casteado a float16 en modo portable y kernels.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales a partir de las activaciones intermedias del backbone.
- Inferencia en float16 sobre CUDA con pesos plegados (sin capas BatchNorm en ejecución).
- Compatible con `load_state_dict` estándar de PyTorch: los tensores fp16 se castean al dtype del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje: es un clasificador puro.
- No dispone de modo thinking, audio ni vídeo.

## Casos de uso

- Clasificación de imágenes en producción con requisitos de latencia baja: el checkpoint de 39,1 MB y la ausencia de BatchNorm en ejecución simplifican el grafo y reducen el coste de inferencia en GPU.
- Etiquetado automático de datasets de imágenes: útil para preclasificar grandes volúmenes antes de una revisión humana, con un modelo pequeño que cabe holgadamente en cualquier GPU consumer.
- Filtrado de contenido en pipelines de moderación: clasificación rápida de categorías ImageNet como proxy para detectar contenido no deseado en flujos de imágenes.
- Extracción de embeddings visuales para búsqueda por similitud: usando las activaciones del backbone como features para índices vectoriales.
- Prototipado de sistemas de visión en entornos con recursos limitados: al ser un checkpoint pequeño y con licencia MIT, es adecuado para pruebas de concepto y despliegues en dispositivos con poca VRAM.
- Baseline en investigación de eficiencia de modelos: sirve como referencia para comparar variantes de SHViT o técnicas de cuantización en tareas de clasificación.
- Preentrenamiento o fine-tuning sobre dominios específicos: el backbone puede inicializarse desde estos pesos y ajustarse en datasets propios con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la verificación de equivalencia numérica frente al original en float16:

| Modo | Error medio / máximo en logits (este fichero) | Error medio / máximo en logits (original) | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | 0,003365 / 0,01263 (límite 0,006 / 0,023) | 0,003365 / 0,01263 (límite 0,006 / 0,023) | idéntica | PASS |
| kernels | 0,00369 / 0,01295 (límite 0,006 / 0,023) | 0,00369 / 0,01295 (límite 0,006 / 0,023) | idéntica | PASS |

No se proporcionan métricas de precisión top-1 o top-5 en ImageNet-1k para este checkpoint ni para el base.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16, dado el tamaño del checkpoint (39,1 MB) y las activaciones de un modelo pequeño.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y float16, incluidas GTX 16xx, RTX 20xx, RTX 30xx, RTX 40xx, RTX 50xx, A100, H100. La verificación se realizó en una RTX 5060 Ti.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU con PyTorch, aunque sin las ventajas de float16 en CUDA.
- Opciones de despliegue: el modelo está pensado para el runner de fastforks; sin él, es un safetensors estándar cargable con PyTorch (`load_state_dict`) tras sustituir las capas BatchNorm listadas en `fastforks_folded_bn` por `torch.nn.Identity()`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/shvit-s4-in1k-fp16 | SHViT (visión) | no disponible (39,1 MB fp16 mixto) | no aplica | MIT | Hugging Face |
| timm/shvit_s4.in1k | SHViT (visión) | no disponible (66,8 MB fp32) | no aplica | MIT | Hugging Face (timm) |
| Otros clasificadores pequeños de timm (p. ej. MobileNetV3, EfficientNet-B0) | CNN | no disponible en esta ficha | no aplica | variable según checkpoint | Hugging Face (timm) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación relevante es frente al checkpoint original `timm/shvit_s4.in1k`, del que este fichero es una conversión con equivalencia numérica verificada y un 41,4 % menos de tamaño.

## Limitaciones y advertencias

- Es un artefacto derivado, no un modelo entrenado por los autores de SHViT; fastforks no está afiliado a ellos.
- Solo clasifica en las 1000 clases de ImageNet-1k; no es un modelo generalista de visión ni de lenguaje.
- No se han publicado métricas de precisión (top-1, top-5) para este checkpoint en la información disponible, por lo que no se puede confirmar su rendimiento real en producción.
- La conversión a float16 es selectiva: 169 de los 238 tensores de punto flotante permanecen en float32. No es un modelo completamente fp16.
- Sin el runner de fastforks, es necesario sustituir manualmente las 99 capas BatchNorm plegadas por `torch.nn.Identity()` antes de `load_state_dict`; una BatchNorm inicializada por defecto no equivale a la identidad.
- La verificación de equivalencia se realizó solo en CUDA con una RTX 5060 Ti y torch 2.14.1+cu130; no hay garantías documentadas para otras GPU, versiones de CUDA o plataformas.
- Licencia MIT: permite uso comercial y modificación, pero el copyright permanece con los autores originales de SHViT.
- Riesgo de sesgos heredados del dataset ImageNet-1k y de las clases disponibles; no apto para decisiones sensibles sin validación adicional.
- No hay información sobre latencia, throughput ni comportamiento en CPU.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/shvit-s4-in1k-fp16
- Modelo base: https://huggingface.co/timm/shvit_s4.in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Script `convert_fp16.py`: https://github.com/kleinicke/fastforks (commit `2d336cac4`)
- Repositorio SHViT (autores originales): https://github.com/ysj9909/SHViT
- Licencia SHViT: https://github.com/ysj9909/SHViT/blob/HEAD/LICENSE
