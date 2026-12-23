# Lucasgitguy-co/ClassyImg

## Resumen
ClassyImg es un modelo de clasificación de imágenes zero-shot desarrollado por Lucasgitguy-co, construido sobre el backbone congelado SigLIP 2 Base (google/siglip2-base-patch16-224). En lugar de reentrenar el codificador visual o textual, el checkpoint incorpora 768 ganancias de características aprendidas que reescalan las dimensiones del embedding antes de calcular la similitud con las etiquetas candidatas. El modelo permite clasificar una imagen contra cualquier conjunto de etiquetas proporcionado en tiempo de inferencia, devolviendo una distribución softmax sobre esas etiquetas.

La relevancia de ClassyImg radica en su enfoque de adaptación ligera: con solo 768 parámetros ajustados sobre un backbone congelado, mejora la precisión top-1 del SigLIP 2 preentrenado en CIFAR-100 (90,16 % frente a 89,22 %) manteniendo la flexibilidad zero-shot. El modelo se publica con licencia MIT y dispone de variantes en formato GGUF y MLX, además de scripts de entrenamiento y evaluación en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language dual encoder) con adaptación de ganancias por dimensión |
| Parametros totales | No disponible (backbone SigLIP 2 Base congelado + 768 ganancias aprendidas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto generativo) |
| Tipos de cuantizacion | GGUF y MLX disponibles en repositorios derivados |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint JSON propio (weights/classyimg.json); variantes GGUF y MLX |

## Arquitectura y entrenamiento
ClassyImg utiliza el backbone SigLIP 2 Base patch16-224 de Google, que combina un codificador visual y un codificador textual entrenados de forma conjunta con pérdida sigmoidea. Sobre ese backbone congelado, ClassyImg aprende 768 ganancias (una por dimensión del embedding) que se aplican como reescalado de características antes de calcular la similitud entre la imagen y las etiquetas candidatas. El entrenamiento minimiza la entropía cruzada frente a los embeddings de texto, ajustando únicamente esas ganancias acotadas.

El conjunto de entrenamiento se construye a partir de CIFAR-100 con una partición sembrada de 80 clases para entrenamiento y 20 clases completamente reservadas para evaluación. Por defecto se usan 2.560 imágenes de entrenamiento y 640 imágenes del split de test oficial, rankeando las 20 candidatas no vistas para cada imagen de evaluación. El checkpoint incluido se entrenó localmente en CPU con la misma partición y conteos que el job de Modal por defecto (una GPU L4 con timeout de 30 minutos).

## Capacidades
- Clasificación de imágenes zero-shot contra etiquetas arbitrarias proporcionadas en tiempo de inferencia.
- Puntuación softmax sobre el conjunto de etiquetas candidatas, recalculada cuando cambia dicho conjunto.
- Modo documento: integra IBM Granite Docling v2 2B para transcribir páginas (hasta 2.048 tokens nuevos de DocLang), elimina el marcado y duplica las probabilidades relativas de las etiquetas cuyo texto completo aparece en el contenido extraído.
- Ejecución en CPU, CUDA y Metal (Apple silicon mediante `--device mps`).
- Selección de checkpoint alternativo (`--checkpoint PATH`) o uso del baseline preentrenado (`--base`).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües declaradas.

## Casos de uso
- Clasificación de imágenes en catálogos: el modelo permite etiquetar productos contra un conjunto de categorías definido en tiempo de ejecución, sin reentrenar, gracias a su naturaleza zero-shot.
- Moderación de contenido visual: se pueden definir etiquetas candidatas como "contenido seguro", "violencia" o "desnudez" y obtener una distribución de probabilidad sobre ellas para cada imagen.
- Organización de archivos fotográficos: clasificación automática de imágenes contra etiquetas como "paisaje", "retrato" o "documento", aprovechando la flexibilidad de cambiar el conjunto de etiquetas entre imágenes.
- Procesamiento de documentos escaneados: el modo documento con Granite Docling permite extraer texto de facturas, recibos o menús y reforzar la clasificación cuando el nombre de la categoría aparece impreso en la página.
- Investigación en adaptación ligera: el checkpoint y los scripts de entrenamiento sirven como referencia para experimentar con ajustes de bajo número de parámetros sobre backbones congelados.
- Evaluación comparativa de modelos de visión: la partición de 20 clases reservadas de CIFAR-100 y las métricas top-1/top-5 permiten reproducir la comparación frente al baseline SigLIP 2.
- Despliegue en dispositivos con recursos limitados: las variantes GGUF y MLX facilitan la ejecución en entornos con restricciones de memoria o en hardware Apple.

## Benchmarks y rendimiento

| Modelo | Top-1 | Top-5 |
|---|---:|---:|
| Pretrained SigLIP 2 | 89,22 % | 99,38 % |
| ClassyImg | 90,16 % | 98,91 % |

Datos declarados por el autor en el model-index (no verificados), evaluados sobre CIFAR-100 con 640 imágenes y 20 clases reservadas. ClassyImg mejora la precisión top-1 en 0,94 puntos porcentuales respecto al baseline, mientras que la top-5 desciende 0,47 puntos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de SigLIP 2 Base (backbone de tamaño base) el consumo es moderado y compatible con GPU de consumo.
- GPU recomendadas: el entrenamiento por defecto usa una NVIDIA L4 en Modal; la inferencia funciona en CUDA, CPU y Metal (Apple silicon).
- Cabe en GPU de consumo: sí, el backbone es de tamaño base y el checkpoint adicional son 768 ganancias.
- Opciones de despliegue: script Python propio (`python -m classyimg`), variantes GGUF y MLX publicadas en repositorios derivados.
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el modo documento descarga un archivo de pesos de Granite de 5,37 GB, que supera el límite de FAT32; se recomienda caché en APFS o exFAT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClassyImg | Backbone SigLIP 2 Base + 768 ganancias | No aplica | Top-1 90,16 % en CIFAR-100 (20 clases) | MIT | Hugging Face (original, GGUF, MLX) |
| SigLIP 2 Base (google/siglip2-base-patch16-224) | Backbone base | No aplica | Top-1 89,22 % en la misma evaluación | No disponible en la información | Hugging Face |
| IBM Granite Docling v2 2B | 2B | No disponible | No disponible | No disponible en la información | Hugging Face (usado en modo documento) |

La comparativa directa con otros modelos de clasificación zero-shot (como CLIP o SigLIP en otras variantes) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- La evaluación se limita a CIFAR-100 con 20 clases reservadas y 640 imágenes, lo que restringe la generalización de las métricas a otros dominios.
- El modo documento depende de una regla fija de coincidencia de texto: las paráfrasis o errores de OCR pueden impedir que se refuerce la etiqueta correcta.
- Las puntuaciones softmax dependen del conjunto de etiquetas candidatas y cambian cuando este cambia, por lo que no son comparables entre conjuntos distintos.
- No se declaran idiomas soportados ni capacidades multilingües.
- La partición de clases reservadas se aplica solo a la etapa de adaptación de ClassyImg; SigLIP 2 tiene sus propios datos de preentrenamiento.
- El archivo de pesos de Granite para el modo documento (5,37 GB) no cabe en volúmenes FAT32.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las licencias de los componentes base (SigLIP 2 y Granite Docling), no detalladas en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/ClassyImg
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/ClassyImg-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/ClassyImg-MLX
- Repositorio de código, entrenamiento y evaluación: https://github.com/Gitguy268/classyimg
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Modelo base SigLIP 2: https://huggingface.co/google/siglip2-base-patch16-224
- Modelo Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Dataset CIFAR-100: https://huggingface.co/datasets/uoft-cs/cifar100
