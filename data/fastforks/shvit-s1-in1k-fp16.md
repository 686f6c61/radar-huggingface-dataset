# fastforks/shvit-s1-in1k-fp16

## Resumen

shvit-s1-in1k-fp16 es una conversión a float16 del modelo de clasificación de imágenes timm/shvit_s1.in1k, publicada por el proyecto fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo checkpoint original de SHViT (Scalable Hybrid Vision Transformer) al que se le han plegado las capas BatchNorm en las capas convolucionales o lineales precedentes y se ha convertido parcialmente a float16, reduciendo el peso del fichero de 25,5 MB a 14,0 MB.

El modelo base SHViT es una arquitectura de visión híbrida orientada a eficiencia, preentrenada en ImageNet-1k (de ahí el sufijo in1k) y reempaquetada por timm. Está pensado para clasificación de imágenes en entornos con recursos limitados, donde el coste de inferencia y el tamaño del artefacto importan.

La relevancia de esta ficha es acotada: es un artefacto de despliegue, no un modelo con capacidades generativas. No procesa lenguaje natural ni texto; su única tarea es la clasificación de imágenes en las 1000 clases de ImageNet. La conversión preserva la equivalencia numérica con el original, según verifica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SHViT (Scalable Hybrid Vision Transformer), modelo base timm/shvit_s1.in1k |
| Parametros totales | no disponible (fichero de 14,0 MB en fp16 mixto; el original float32 pesa 25,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | float16 mixto (55 de 178 tensores en float16; el resto en float32) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es SHViT, una arquitectura de visión que combina bloques convolucionales con mecanismos de atención para reducir el coste computacional frente a ViT convencionales. La variante s1 corresponde al escalado pequeño de la familia. El checkpoint original fue entrenado sobre ImageNet-1k para clasificación en 1000 clases; no se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset más allá de ImageNet-1k, ni uso de RLHF/DPO (no aplicable en clasificación).

La conversión realizada por fastforks aplica dos transformaciones sin reentrenamiento. Primero, pliega 73 capas BatchNorm en la convolución o capa lineal previa en float32, usando la fórmula w' = w * gamma / sqrt(var + eps) y b' = (b - mean) * gamma / sqrt(var + eps) + beta, y elimina los tensores BatchNorm del fichero, registrándolos en los metadatos `fastforks_folded_bn`. Segundo, convierte a float16 solo los tensores que no degradan la salida: se mantienen en float32 las estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) y todos los tensores bajo prefijos concretos (`head.`, diversas convoluciones y downsamples de `stages.0` a `stages.2`) que el runner de fastforks computa en float32. El resultado son 55 de 178 tensores en float16.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales a través de las etapas del backbone (uso como feature extractor).
- Inferencia en float16 sobre CUDA con el runner de fastforks, o carga estándar con `load_state_dict` en otros entornos.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en producción con presupuesto de memoria ajustado: el fichero de 14,0 MB permite empaquetar el modelo en contenedores pequeños y desplegarlo en dispositivos con poca VRAM, manteniendo la equivalencia numérica con el original float32.
- Etiquetado automático de datasets de imágenes: usar el modelo como clasificador de 1000 clases para preetiquetar lotes de imágenes antes de una revisión humana, aprovechando su bajo coste de inferencia.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías de ImageNet para descartar o enrutar contenido antes de un análisis más profundo.
- Extracción de características para búsqueda visual: usar las activaciones del backbone como embeddings para indexar imágenes y recuperarlas por similitud.
- Componente en pipelines de visión por computador: servir como etapa inicial de clasificación gruesa que dirija imágenes a modelos especializados posteriores.
- Despliegue en entornos de borde (edge): el tamaño reducido y la inferencia fp16 lo hacen adecuado para dispositivos con recursos limitados donde un ViT completo no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la verificación de equivalencia numérica frente al original en la prueba golden del proyecto fastforks:

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida este fichero vs original | Resultado |
|---|---|---|---|---|
| portable | logits: 0,005339 / 0,0216 (cota 0,006 / 0,023) | logits: 0,005339 / 0,0216 (cota 0,006 / 0,023) | idéntica | PASS |
| kernels | logits: 0,005048 / 0,01814 (cota 0,006 / 0,023) | logits: 0,005048 / 0,01814 (cota 0,006 / 0,023) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero pesa 14,0 MB y el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU para lotes pequeños.
- Opciones de despliegue: runner de fastforks (modo portable o kernels, con carga fp16 en CUDA); fuera de fastforks, safetensors estándar con `load_state_dict`, previa sustitución de las BatchNorm listadas en `fastforks_folded_bn` por `torch.nn.Identity()`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shvit-s1-in1k-fp16 (este) | no disponible (14,0 MB fp16 mixto) | no aplica | Clasificación ImageNet-1k | MIT | Hugging Face |
| timm/shvit_s1.in1k | no disponible (25,5 MB float32) | no aplica | Clasificación ImageNet-1k | MIT | Hugging Face |
| Otras variantes SHViT (s2, s3, s4) | no disponible | no aplica | Clasificación ImageNet-1k | MIT | Hugging Face (timm) |

No se dispone de datos de rendimiento comparativo (exactitud top-1/top-5) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Solo clasifica en las 1000 clases de ImageNet-1k; cualquier uso fuera de ese vocabulario requiere reentrenamiento de la cabeza.
- La conversión a float16 es mixta y depende del runner de fastforks para cargarse correctamente; sin fastforks es necesario sustituir las BatchNorm plegadas por `torch.nn.Identity()` antes de `load_state_dict`, ya que una BatchNorm por defecto no es la identidad.
- Riesgo de sesgos heredados del dataset ImageNet-1k (categorías desequilibradas, sesgos culturales y de representación visual).
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en imágenes fuera de distribución.
- La licencia MIT permite uso comercial, pero la autoría del modelo base permanece en los autores originales de SHViT; la conversión es de los mantenedores de fastforks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/shvit-s1-in1k-fp16
- Modelo base en timm: https://huggingface.co/timm/shvit_s1.in1k/tree/d5c0c27b0d05c630284a3946882590e4054f1108
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
- Licencia upstream SHViT: https://github.com/ysj9909/SHViT/blob/HEAD/LICENSE
