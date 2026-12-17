# fastforks/siglip2-b16-256-text-fp16

## Resumen

`siglip2-b16-256-text-fp16` es una conversión de precisión reducida del checkpoint `google/siglip2-base-patch16-256` de Google DeepMind, publicada por el usuario fastforks para su uso con el runner FastForks. No es un modelo nuevo ni ha sido reentrenado: se trata del mismo modelo SigLIP 2 base (vision-language encoder multimodal) con los embeddings de tokens de texto almacenados en FP16 mientras que los vectores y tensores sensibles a la precisión permanecen en FP32.

El objetivo de la conversión es puramente de almacenamiento y descarga: reduce el tamaño del checkpoint de 1500,99 MB a 751,51 MB (aproximadamente la mitad) manteniendo salidas idénticas en inferencia CUDA FP16. Es relevante para desarrolladores que despliegan SigLIP 2 en entornos con ancho de banda o almacenamiento limitados y utilizan el ecosistema FastForks, ya que una descarga CUDA FP16 selecciona automáticamente esta variante.

SigLIP 2 es una familia de modelos de visión-lenguaje que combina un codificador de imágenes y un codificador de texto entrenados con una función de pérdida sigmoide (frente al softmax de CLIP), lo que permite representaciones alineadas imagen-texto útiles para clasificación zero-shot, recuperación multimodal y tareas de grounding. Esta ficha describe la variante convertida; para detalles completos de entrenamiento y evaluación debe consultarse la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 base (codificador dual imagen-texto, patch size 16, resolución 256) |
| Parametros totales | no disponible (repo de 0,8 GB en FP16 parcial) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (embeddings de texto) + FP32 (vectores y tensores sensibles a precisión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (convertido con el script `convert_fp16.py` de FastForks) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/siglip2-base-patch16-256`, un codificador dual de visión y lenguaje de la familia SigLIP 2 de Google DeepMind. Procesa imágenes en parches de 16x16 a resolución 256 y las proyecta junto con texto a un espacio de embeddings compartido mediante una pérdida sigmoide por pares, lo que facilita el entrenamiento con lotes grandes y mejora el rendimiento en tareas de alineación imagen-texto respecto a CLIP.

Esta publicación concreta no incluye entrenamiento adicional: es una conversión de precisión sin reentrenamiento realizada el 2026-12-17. Los embeddings de tokens de texto se almacenan en FP16 porque el runner CUDA de FastForks los castea antes de usarlos; el resto de tensores críticos se mantienen en FP32 para preservar la fidelidad numérica. La validación en una NVIDIA RTX 5060 Ti reporta tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido, tanto en modo portable (410 tensores) como en modo kernels (362 tensores).

## Capacidades

- Representación conjunta de imágenes y texto en un espacio de embeddings alineado (codificador dual).
- Clasificación zero-shot de imágenes mediante prompts de texto.
- Recuperación imagen-texto y texto-imagen (image-text retrieval).
- Similitud semántica entre imágenes y descripciones textuales.
- Base para tareas de grounding y localización visual cuando se combina con cabeceras o decodificadores adicionales.
- No es un modelo generativo de texto: no produce respuestas libres ni mantiene conversaciones.
- Soporte de tool calling / function calling: no disponible (no aplica a un codificador).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda multimodal en catálogos: indexar imágenes de producto con embeddings del codificador de imagen y consultar con texto en lenguaje natural, usando la similitud coseno para recuperar los resultados más relevantes.
- Moderación y etiquetado automático de contenido: clasificación zero-shot de imágenes contra un conjunto de etiquetas textuales definidas por el equipo, sin necesidad de reentrenar el modelo.
- Filtrado inteligente en galerías y DAM (gestión de activos digitales): etiquetar y agrupar automáticamente imágenes por similitud semántica con descripciones textuales.
- Sistemas de recomendación visual: calcular embeddings de imágenes y de descripciones de usuario para emparejar preferencias con contenido.
- Verificación de coherencia imagen-texto en pipelines editoriales: detectar si una imagen y su pie o alt-text son semánticamente consistentes antes de publicar.
- Despliegue en entornos con almacenamiento o ancho de banda limitados: la variante FP16 reduce el checkpoint a la mitad (751,51 MB frente a 1500,99 MB) y está pensada para runners FastForks con descarga CUDA FP16.
- Investigación en visión-lenguaje: punto de partida ligero para experimentos de alineación multimodal y evaluación de representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una validación de equivalencia numérica: en una NVIDIA RTX 5060 Ti, los modos portable (410 tensores) y kernels (362 tensores) producen tensores materializados y salidas de referencia idénticos al cargar el checkpoint original y el convertido para inferencia CUDA FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 751,51 MB en disco, por lo que la inferencia en FP16 cabe holgadamente en GPUs consumer de gama media.
- GPU recomendadas: el autor valida en NVIDIA RTX 5060 Ti; por tamaño, debería ejecutarse en cualquier GPU con al menos 2-4 GB de VRAM libre, incluidas RTX 3060, RTX 4060 y superiores.
- Cabe en GPU consumer: sí, con margen amplio según el tamaño del checkpoint.
- Opciones de despliegue: el modelo está empaquetado para el runner FastForks (`library_name: fastforks`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/siglip2-b16-256-text-fp16` | no disponible (repo 0,8 GB) | no disponible | Equivalente al base en validación CUDA FP16 | Apache-2.0 | Hugging Face (fastforks) |
| `google/siglip2-base-patch16-256` | no disponible | no disponible | Checkpoint de referencia original | Apache-2.0 | Hugging Face (Google) |
| CLIP ViT-B/16 | no disponible | no disponible | No disponible en esta ficha | MIT (según publicación original) | Hugging Face / OpenAI |

La comparativa se limita a señalar que esta variante es funcionalmente equivalente al checkpoint base de Google y que, frente a CLIP, SigLIP 2 emplea pérdida sigmoide en lugar de softmax; no se dispone de cifras de benchmarks en la información proporcionada para cuantificar diferencias.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, generación de texto ni razonamiento conversacional.
- La conversión a FP16 de los embeddings de texto introduce una reducción de precisión; el autor recomienda usar los pesos originales si se necesita precisión completa.
- La variante está pensada para el runner FastForks; fuera de ese ecosistema puede requerir adaptaciones para cargar los pesos y los archivos complementarios (que FastForks descarga por separado según las URL y hashes fijados en `config.json`).
- Sesgos conocidos: no disponibles en la información proporcionada; deben consultarse en la model card del modelo base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas con prompts ambiguos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; deben revisarse también `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/siglip2-b16-256-text-fp16
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
- Checkpoint original (safetensors): https://huggingface.co/google/siglip2-base-patch16-256/resolve/3f9f96cb90da5dbc758b01813f2f6f1aee24c1ab/model.safetensors
- Script de conversión FastForks: https://github.com/kleinicke/fastforks/blob/41615d216a64c6692268d61e4db7f10fc5137f86/tools/convert_fp16.py
- Repositorio FastForks: https://github.com/kleinicke/fastforks
