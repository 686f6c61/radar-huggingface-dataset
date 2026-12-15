# alphaedge-ai/siglip2-giant-opt-patch16-384-dan-16384

## Resumen

`siglip2-giant-opt-patch16-384-dan-16384` es una variante "trimmed" (podada en vocabulario) del codificador visión-lenguaje `google/siglip2-giant-opt-patch16-384`, publicada por `alphaedge-ai`. El modelo conserva la arquitectura SigLIP 2 original (ViT con patch de 16x16 a resolución 384) pero reduce el vocabulario del tokenizador de texto de 256.000 a 16.384 tokens, especializándolo para danés. El resultado es un modelo un 14,75% más pequeño en parámetros (1.595.847.794 frente a 1.871.885.426) y con una huella de memoria notablemente menor, manteniendo un comportamiento esperado similar al original en tareas de clasificación de imágenes zero-shot y similitud texto-imagen.

La poda se realizó mediante la técnica de *trimming* documentada por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en danés. Es relevante ahora porque permite desplegar un codificador SigLIP 2 de gama "giant" en entornos con restricciones de memoria y para un único idioma, sin necesidad de recurrir a versiones más pequeñas que sacrificarían calidad de representación. El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors, y es compatible con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT con patch 16x16, resolución 384), codificador visión-lenguaje |
| Parametros totales | 1.595.847.794 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings; no es un LLM generativo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Danés (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6.4 GB |
| Vocabulario | 16.384 tokens (reducción del 93,60% frente a los 256.000 originales) |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Pipeline | zero-shot-image-classification |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un codificador de visión tipo Vision Transformer con parches de 16x16 a resolución 384, emparejado con un codificador de texto, entrenado con la función de pérdida sigmoidea (SigLIP) en lugar de softmax contrastivo. SigLIP 2 introduce mejoras sobre SigLIP original en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

La modificación respecto al base consiste en una reducción del vocabulario del tokenizador de texto de 256.000 a 16.384 tokens, seleccionados mediante minería sobre 200.000 textos en danés del dataset `lbourdois/fineweb-2-trimming`. Esta poda elimina los tokens poco frecuentes en danés y reduce el tamaño total del modelo un 14,75%. No se documenta en la información disponible si hubo reentrenamiento adicional tras la poda, ni detalles sobre el dataset de entrenamiento original de SigLIP 2 (número de tokens, composición, uso de RLHF/DPO), que no están disponibles en la model card proporcionada.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas textuales arbitrarias a imágenes sin entrenamiento específico.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables mediante `sentence-transformers`.
- Recuperación multimodal: búsqueda de imágenes por descripción textual y viceversa.
- Comprensión semántica de imágenes con etiquetas en danés.
- Localización y características densas (heredadas de SigLIP 2).
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo de texto).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: limitadas al danés; el vocabulario podado degrada el rendimiento en otros idiomas.
- Capacidad especial: vocabulario reducido optimizado para eficiencia en danés.

## Casos de uso

- Clasificación automática de imágenes en danés: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en danés para categorizar productos, documentos o contenido visual sin entrenamiento específico, aprovechando la ventana de contexto multimodal del codificador.
- Búsqueda visual en catálogos: generar embeddings de imagen y texto con `sentence-transformers` para implementar búsqueda semántica de productos descritos en danés, con menor huella de memoria que el modelo original.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas en danés (por ejemplo, contenido sensible) mediante zero-shot, sin necesidad de un clasificador entrenado ad hoc.
- Etiquetado automático de datasets: asignar etiquetas textuales en danés a grandes volúmenes de imágenes para construir datasets de entrenamiento o auditoría.
- Accesibilidad y descripción de imágenes: emparejar imágenes con descripciones textuales en danés para sistemas de asistencia visual.
- Filtrado y organización de archivos multimedia: agrupar imágenes por similitud semántica respecto a consultas textuales en danés en sistemas de gestión documental.
- Despliegue en entornos con memoria limitada: al ser un 14,75% más pequeño que el base, es adecuado para servir en GPUs con menos VRAM manteniendo la calidad de representación de la gama giant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6.4 GB en safetensors (pesos en precisión completa o mixta según el checkpoint). En fp16 se estima alrededor de 3,2 GB de pesos; en fp32, unos 6,4 GB. La VRAM real depende del tamaño de lote y de la resolución de imagen (384x384).
- GPU recomendadas: A100, H100 o GPUs de gama alta con al menos 8-16 GB de VRAM para inferencia en fp16 con lotes moderados.
- Cabe en consumer GPU: sí, en GPUs como RTX 3090/4090 (24 GB) con holgura; en GPUs de 8 GB puede requerir lotes pequeños o cuantización no documentada.
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers, y servidores de embeddings compatibles con sentence-transformers. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI (no aplica a un codificador de embeddings).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-dan-16384 | 1.595.847.794 | 16.384 | Danés | Apache 2.0 | Versión podada del base |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | Multilingüe | Apache 2.0 | Modelo base original |
| Otras variantes trimmed de SigLIP 2 | No disponible | Variable | Variable | Apache 2.0 | No disponible en la información |

El modelo comparado principal es su base original `google/siglip2-giant-opt-patch16-384`, del que se diferencia por una reducción del 14,75% en parámetros y del 93,60% en vocabulario, a cambio de especialización en danés. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los posibles sesgos del modelo base SigLIP 2.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede producir etiquetas incorrectas con alta confianza en imágenes ambiguas.
- Limitaciones de idioma: el vocabulario podado elimina tokens no frecuentes en danés, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveats para producción: no se han publicado benchmarks que validen la degradación exacta tras la poda; se recomienda evaluar en el dominio objetivo antes de desplegar. El modelo no es generativo y no soporta tool calling ni razonamiento multi-paso. La cuantización no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-dan-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
