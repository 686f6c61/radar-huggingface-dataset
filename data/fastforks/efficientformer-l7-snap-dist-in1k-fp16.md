# fastforks/efficientformer-l7-snap-dist-in1k-fp16

## Resumen

EfficientFormer L7 es un modelo de visión por computador para clasificación de imágenes, originalmente publicado por Snap Research y reempaquetado por timm en el checkpoint `timm/efficientformer_l7.snap_dist_in1k`. Esta ficha describe la conversión a float16 realizada por el proyecto fastforks, que redistribuye los pesos originales en precisión reducida sin reentrenamiento. El modelo base sigue una arquitectura híbrida de transformer con atención lineal y bloques convolucionales, diseñada para obtener latencias propias de redes convolucionales manteniendo la capacidad de representación de los transformers.

El checkpoint está entrenado sobre ImageNet-1k (1000 clases) y emplea destilación desde un profesor (snap distillation), de ahí el sufijo `snap_dist_in1k`. La variante L7 es la de mayor tamaño de la familia EfficientFormer, con una profundidad y ancho superiores al resto de la gama. El resultado es un clasificador de imágenes de propósito general, no un modelo generativo: no produce texto ni mantiene conversaciones.

La relevancia de esta conversión es práctica: reduce el peso del fichero de 329,5 MB a 250,9 MB y permite cargar los pesos en float16 sobre CUDA, lo que disminuye el uso de memoria y puede acelerar la inferencia en GPUs con soporte para operaciones de media precisión. La conversión es determinista y verificada tensor a tensor contra el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormer (transformer con atención lineal y bloques convolucionales), variante L7 |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | float16 (esta conversión); el original está en float32 |
| Idiomas soportados | no aplica (clasificación de imágenes ImageNet-1k) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`efficientformer-l7-snap-dist-in1k-fp16.safetensors`, 250,9 MB) |

## Arquitectura y entrenamiento

EfficientFormer combina bloques de atención con token mixing lineal y etapas convolucionales en una jerarquía de cuatro stages, con un stem inicial y operaciones de downsample entre etapas. La variante L7 es la más profunda y ancha de la familia. El checkpoint original fue entrenado sobre ImageNet-1k con destilación desde un profesor (snap distillation), técnica que mejora la precisión de modelos pequeños al imitar las salidas de un modelo mayor.

La conversión de fastforks no modifica la topología: mantiene nombres de claves, formas y tensores enteros. De los 576 tensores en coma flotante, 18 permanecen en float32 por motivos de estabilidad numérica: estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices que float16 alteraría de forma apreciable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3) y todos los tensores bajo `stem.`, `stages.0.` a `stages.2.`, los token mixers de `stages.3.blocks.1` a `stages.3.blocks.8` y `stages.3.downsample.`. El runner de fastforks calcula esas partes en float32 (plegando en convolución y reempaquetando para el kernel), de modo que la carga en float16 sobre CUDA reproduce byte a byte el comportamiento del original.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales a partir de los mapas intermedios del backbone.
- Inferencia en float16 sobre CUDA con resultados idénticos al modelo original en float32.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción: el modelo etiqueta imágenes en una de las 1000 clases de ImageNet con un coste computacional bajo, adecuado para pipelines de moderación o etiquetado automático.
- Filtrado previo en sistemas de visión: como extractor de características rápido para descartar imágenes irrelevantes antes de modelos más pesados.
- Prototipado de aplicaciones de visión: al ser un checkpoint timm estándar en float16, se integra directamente en flujos de trabajo con PyTorch y timm.
- Despliegue en GPUs de consumo: el tamaño reducido del fichero (250,9 MB) permite cargarlo en tarjetas con poca VRAM para tareas de clasificación.
- Benchmarking de infraestructura: útil para medir el rendimiento de conversiones float16 y comparar latencias frente al original float32.
- Investigación en eficiencia de modelos: sirve como referencia para estudiar el impacto de la media precisión en arquitecturas híbridas transformer-convolución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la verificación numérica de la conversión: en modo portable, el error medio y máximo de los logits frente a la referencia almacenada es de 0,001518 y 0,005157 (límites 0,0046 y 0,019); en modo kernels, 0,002407 y 0,008597. En ambos casos la salida de este fichero es idéntica a la del original y la prueba pasa (PASS).

| Modo | Error medio / máximo (este fichero) | Error medio / máximo (original) | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | 0,001518 / 0,005157 | 0,001518 / 0,005157 | idéntica | PASS |
| kernels | 0,002407 / 0,008597 | 0,002407 / 0,008597 | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 250,9 MB; en inferencia con batch pequeño cabe holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y operaciones float16; la verificación se realizó en una GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: el runner de fastforks (modos portable y kernels); también puede cargarse como safetensors estándar con `load_state_dict`, que convierte los tensores float16 al dtype del modelo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otras variantes de EfficientFormer (L1, L3) ni con arquitecturas alternativas de clasificación de imágenes.

## Limitaciones y advertencias

- El modelo clasifica únicamente en las 1000 clases de ImageNet-1k; no reconoce categorías fuera de ese vocabulario.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- La conversión a float16 mantiene 18 tensores en float32 por estabilidad numérica; cargar el fichero fuera del runner de fastforks con `load_state_dict` puede cambiar el dtype de esos tensores y alterar ligeramente los resultados.
- No se documentan sesgos específicos, pero al estar entrenado sobre ImageNet-1k hereda los sesgos de ese conjunto de datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imágenes fuera de distribución.
- Licencia Apache-2.0: permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión es de los mantenedores de fastforks.
- fastforks no está afiliado a los autores del modelo original.
- El repositorio no registra descargas ni likes, y la fecha de creación indicada (2026-12-07) es posterior a la de esta ficha; conviene verificar la vigencia del checkpoint antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientformer-l7-snap-dist-in1k-fp16
- Modelo base: https://huggingface.co/timm/efficientformer_l7.snap_dist_in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `ab4505eba`)
- Referencia de licencia del re-host de timm: https://huggingface.co/timm/efficientformer_l1.snap_dist_in1k
