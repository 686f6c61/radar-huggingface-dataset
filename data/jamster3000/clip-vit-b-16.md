# jamster3000/clip-vit-b-16

## Resumen

CLIP ViT-B/16 (ONNX, INT8) es una conversión y cuantización del modelo CLIP ViT-B/16 de OpenAI, publicada por el usuario jamster3000 para su uso en Scout, una aplicación de escritorio de búsqueda de imágenes. El modelo original es un modelo contrastivo de visión y lenguaje que alinea representaciones de imágenes y texto, permitiendo tareas de clasificación zero-shot de imágenes mediante la comparación de embeddings.

Esta versión mantiene intacta la arquitectura y los pesos entrenados del original, pero exporta tanto el codificador de imagen como el de texto a formato ONNX y los cuantiza a INT8, reduciendo el tamaño del repositorio a 0,8 GB. Es relevante para desarrolladores que necesiten integrar clasificación o búsqueda de imágenes por texto en aplicaciones locales sin depender de PyTorch, con un footprint de memoria reducido.

El repositorio tiene 0 descargas y 1 like, fue creado el 27 de diciembre de 2026 y actualizado el mismo día. La licencia declarada es MIT, aunque el autor advierte que los pesos originales de OpenAI no tienen una licencia formal publicada y heredan las restricciones de uso de la model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ViT-B/16 para imagen + transformer de texto CLIP) |
| Parametros totales | no disponible (el modelo original CLIP ViT-B/16 tiene ~151M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP usa una ventana de texto fija de 77 tokens en el original) |
| Tipos de cuantizacion | INT8 (codificadores de imagen y texto) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada; restricciones de la model card original aplican) |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CLIP original: un codificador de imagen basado en Vision Transformer con parches de 16x16 (ViT-B/16) y un codificador de texto transformer, entrenados de forma contrastiva para alinear embeddings de imagen y texto en un espacio común. Esta conversión no modifica la arquitectura ni los pesos entrenados; únicamente exporta ambos codificadores a ONNX y los cuantiza a INT8.

No se dispone de información sobre el proceso de entrenamiento original en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO). La model card del repositorio indica que no se realizaron cambios en los pesos más allá de la conversión y cuantización, y advierte que la cuantización reduce la precisión, por lo que los resultados pueden diferir ligeramente del modelo original.

## Capacidades

- Clasificación zero-shot de imágenes mediante prompts de texto.
- Generación de embeddings de imagen y de texto para búsqueda semántica.
- Búsqueda de imágenes por descripción textual (uso principal en la aplicación Scout).
- Inferencia con ONNX Runtime, sin dependencia de PyTorch.
- Ejecución local con requisitos de memoria reducidos gracias a INT8.
- No se documentan capacidades de tool calling, agentes, visión generativa ni modo de razonamiento.

## Casos de uso

- Búsqueda de imágenes en escritorio: la aplicación Scout compara embeddings de texto e imagen para recuperar imágenes relevantes a partir de consultas en lenguaje natural, usando los codificadores ONNX INT8.
- Clasificación zero-shot en pipelines locales: etiquetar imágenes según categorías definidas por prompts sin entrenamiento adicional, aprovechando el tamaño reducido del modelo cuantizado.
- Moderación de contenido visual: filtrar imágenes por categorías definidas textualmente en servicios que requieran inferencia local sin GPU dedicada.
- Organización automática de bibliotecas de fotos: agrupar o etiquetar colecciones locales mediante embeddings de imagen generados con el codificador ONNX.
- Integración en aplicaciones de escritorio multiplataforma: el formato ONNX permite desplegar el modelo con ONNX Runtime en Windows, macOS y Linux sin stack de PyTorch.
- Prototipado de sistemas de recuperación multimodal: usar los embeddings de texto e imagen como base para motores de búsqueda vectorial en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 0,8 GB en disco con pesos INT8, por lo que la memoria en ejecución es del orden de cientos de MB.
- GPU recomendadas: no disponible; al ser ONNX INT8 puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM disponible, aunque no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se proporcionan pesos GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jamster3000/clip-vit-b-16 (este) | no disponible (~151M en el original) | no disponible | ONNX INT8 | MIT declarada | Hugging Face, 0 descargas |
| openai/clip-vit-base-patch16 | ~151M | 77 tokens (texto) | PyTorch | Sin licencia formal de pesos; uso de investigación | Hugging Face, modelo original |
| openai/clip-vit-large-patch14 | ~428M | 77 tokens (texto) | PyTorch | Sin licencia formal de pesos; uso de investigación | Hugging Face |

## Limitaciones y advertencias

- La cuantización INT8 reduce la precisión; los resultados pueden diferir del modelo original.
- La model card original de OpenAI restringe el uso a investigación y señala usos fuera de alcance, incluidos despliegues en producción, vigilancia y reconocimiento facial.
- OpenAI no ha publicado una licencia formal para los pesos; la etiqueta MIT del repositorio se aplica al código original de CLIP, no necesariamente a los pesos.
- Riesgo de sesgos y alucinación inherente al modelo CLIP original; no se documentan evaluaciones específicas en esta conversión.
- Idiomas soportados no disponibles; el rendimiento multilingüe no está verificado.
- Repositorio con 0 descargas y 1 like; sin evidencia de validación comunitaria ni benchmarks publicados.
- No se proporcionan pesos en formatos alternativos (GGUF, safetensors) para otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jamster3000/clip-vit-b-16
- Modelo original: https://huggingface.co/openai/clip-vit-base-patch16
- Código original CLIP: https://github.com/openai/CLIP
- Aplicación Scout: https://github.com/Jamster3000/Scout
