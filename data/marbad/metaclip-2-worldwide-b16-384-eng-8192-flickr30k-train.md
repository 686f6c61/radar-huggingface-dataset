# MarBad/metaclip-2-worldwide-b16-384-eng-8192-flickr30k-train

## Resumen

MarBad/metaclip-2-worldwide-b16-384-eng-8192-flickr30k-train es un derivado de facebook/metaclip-2-worldwide-b16-384, el modelo de vision-lenguaje de Meta AI basado en la arquitectura MetaCLIP 2 con backbone ViT-B/16 y resolucion de entrada de 384 píxeles. La modificación consiste en un recorte del vocabulario del tokenizador de texto: se conservan 8.192 tokens seleccionados a partir de las frecuencias observadas en el split de entrenamiento de Flickr30k, descartando el resto del vocabulario original. El resto de pesos del modelo se mantiene idéntico a la base.

El objetivo declarado es reducir el coste computacional y de memoria asociado a la capa de embedding de texto y a la proyección de salida, algo relevante cuando el modelo se despliega para tareas de recuperación o clasificación con un vocabulario efectivo mucho menor que el original. Según la model card, los textos cuyos tokens quedan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que permite sustituir uno por otro en esos casos sin recalcular embeddings.

El modelo tiene 128.809.984 parámetros y un repositorio de 0,5 GB en formato safetensors. No se especifican licencia, idiomas soportados ni pipeline en la información disponible. Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a experimentación con vocabularios reducidos sobre MetaCLIP 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (MetaCLIP 2), backbone ViT-B/16, entrada 384x384 |
| Parametros totales | 128.809.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el vocabulario recortado se deriva de Flickr30k en ingles, etiqueta "eng" en el nombre) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2: un codificador de imágenes ViT-B/16 con parches de 16x16 y resolución de 384 píxeles, emparejado con un codificador de texto transformer y entrenado con un objetivo contrastivo de alineación imagen-texto al estilo CLIP. Los pesos de ambos codificadores, salvo la parte afectada por el recorte de vocabulario, son los de facebook/metaclip-2-worldwide-b16-384, entrenado por Meta AI sobre pares imagen-texto a escala web.

La única modificación respecto a la base es la reducción del vocabulario del tokenizador a 8.192 tokens, seleccionados por frecuencia en el conjunto de entrenamiento de Flickr30k. Esto implica recortar las filas correspondientes de la matriz de embedding de tokens y de la proyección de salida del codificador de texto. No se documenta reentrenamiento adicional, ajuste fino ni cambios en el objetivo de entrenamiento; la model card afirma que los textos íntegramente cubiertos por el vocabulario recortado generan exactamente los mismos vectores que la base.

## Capacidades

- Representación conjunta de imágenes y texto en un espacio compartido, apta para búsqueda y recuperación multimodal.
- Clasificación zero-shot de imágenes mediante prompts de texto.
- Similitud imagen-texto para ranking y filtrado.
- Extracción de embeddings de imagen con ViT-B/16 a 384 píxeles.
- Extracción de embeddings de texto limitada al vocabulario recortado de 8.192 tokens; los textos con tokens fuera de ese conjunto no se representan de forma fiel al modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso, generación de texto libre, visión generativa, audio y modo thinking: no disponible (no es un modelo generativo de instrucciones).
- Capacidades multilingües: no disponible; el recorte se deriva de un corpus en inglés y el nombre del modelo incluye la etiqueta "eng".

## Casos de uso

- Búsqueda de imágenes por texto en catálogos acotados: se generan embeddings de imagen con el codificador visual y embeddings de consulta con el de texto; el vocabulario reducido abarata la proyección de texto en consultas cortas y frecuentes.
- Clasificación zero-shot de imágenes en dominios con vocabulario controlado (por ejemplo, etiquetas de producto o categorías predefinidas), donde los prompts caen dentro del vocabulario conservado y se obtienen los mismos vectores que con la base.
- Filtrado y deduplicación de pares imagen-texto en pipelines de curación de datos: el modelo permite puntuar similitud a bajo coste y el recorte de vocabulario reduce el peso de la capa de texto.
- Recuperación multimodal en aplicaciones de moderación de contenido, comparando imágenes con descripciones textuales de políticas.
- Experimentación académica sobre compresión de vocabularios en modelos contrastivos: sirve como punto de comparación frente a la base para medir la pérdida de calidad al recortar el tokenizador.
- Despliegue en entornos con memoria limitada para tareas de similitud imagen-texto, aprovechando el menor tamaño del repositorio (0,5 GB) frente a la base completa.
- Prototipado de sistemas de recomendación visual basados en descripciones textuales breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,5 GB de pesos más activaciones; en fp16/bf16 alrededor de 0,26 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia por lotes pequeños; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, incluidas GTX 1650 y superiores.
- Opciones de despliegue: PyTorch/Hugging Face Transformers con el código de MetaCLIP 2, exportación a ONNX, o servidores de embeddings propios; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (no es un modelo de generación de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-b16-384-eng-8192-flickr30k-train | 128,8 M | no disponible | no disponible | Hugging Face (0 descargas) | Derivado con vocabulario recortado a 8.192 tokens |
| facebook/metaclip-2-worldwide-b16-384 | no disponible en la informacion | no disponible | no disponible | Hugging Face | Modelo base, vocabulario completo |
| CLIP ViT-B/16 (OpenAI) | ~150 M | 77 tokens de texto | MIT (según versión publicada) | Hugging Face, repositorio oficial | Alternativa de referencia para similitud imagen-texto |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada la representación de cualquier texto que contenga tokens fuera de los 8.192 conservados; la equivalencia con la base solo se garantiza para textos íntegramente cubiertos.
- El vocabulario se seleccionó con frecuencias de Flickr30k-train, un corpus pequeño y específico; puede no cubrir bien dominios distintos (texto técnico, otros idiomas, jerga).
- No se documenta licencia, lo que impide confirmar condiciones de uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue en producción.
- No hay información sobre sesgos; al heredar los pesos de MetaCLIP 2, arrastra los sesgos de los datos web de entrenamiento de la base.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos en similitud imagen-texto cuando el texto contiene tokens desconocidos.
- Idiomas soportados no documentados; el sesgo hacia inglés es probable dado el origen del vocabulario.
- Modelo sin tracción (0 descargas, 0 likes) y sin validación externa publicada; trátese como artefacto experimental.
- No es un modelo de generación de texto ni de instrucciones; no debe emplearse para tareas de razonamiento, código o diálogo.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-b16-384-eng-8192-flickr30k-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-b16-384
- Repositorio de MetaCLIP 2 (referencia del modelo base): https://github.com/facebookresearch/MetaCLIP
