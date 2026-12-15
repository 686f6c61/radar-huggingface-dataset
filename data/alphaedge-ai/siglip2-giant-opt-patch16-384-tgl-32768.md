# alphaedge-ai/siglip2-giant-opt-patch16-384-tgl-32768

## Resumen

`siglip2-giant-opt-patch16-384-tgl-32768` es una versión recortada (trimmed) del modelo multimodal `google/siglip2-giant-opt-patch16-384` de Google, publicada por `alphaedge-ai`. Se trata de un encoder visión-lenguaje SigLIP 2 optimizado para tagalo (tl) mediante reducción del vocabulario: pasa de 256.000 tokens a 32.768, lo que reduce el número de parámetros un 13,74 % (de 1.871.885.426 a 1.614.722.162) y el tamaño en disco a 6,5 GB.

El modelo resuelve tareas de similitud imagen-texto y clasificación de imágenes zero-shot, así como generación de embeddings multimodales, usando la librería `sentence-transformers` o el pipeline de Transformers. Su relevancia radica en que permite desplegar un encoder SigLIP 2 de gran tamaño con menor huella de memoria en contextos donde solo se necesita el idioma tagalo, manteniendo un comportamiento cercano al modelo original.

La arquitectura subyacente es un transformer de visión-lenguaje con parches de 16x16 y resolución de entrada de 384 píxeles, heredada íntegramente de SigLIP 2. La licencia es Apache 2.0 y el modelo se distribuye en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje SigLIP 2 (parches 16x16, resolución 384) |
| Parametros totales | 1.614.722.162 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tagalo (tl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un recorte del SigLIP 2 Giant de Google, un encoder visión-lenguaje basado en transformer con atención de imagen por parches de 16x16 a 384 píxeles. La innovación de esta versión concreta no está en la arquitectura sino en el proceso de *trimming*: se reduce el vocabulario del tokenizador de 256.000 a 32.768 tokens, eliminando los tokens poco frecuentes en tagalo y conservando los relevantes para ese idioma. Esto reduce el tamaño del modelo un 13,74 % y el vocabulario un 87,20 %.

El proceso de selección de tokens se realizó con un corpus de 110.351 textos del dataset `lbourdois/fineweb-2-trimming`. No se documentan en la información disponible detalles sobre el entrenamiento original de SigLIP 2 (número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO), más allá de la referencia al paper arXiv:2502.14786. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de imágenes zero-shot: permite asignar etiquetas candidatas en tagalo a una imagen y obtener probabilidades.
- Similitud imagen-texto: genera embeddings de imágenes y de textos en un espacio común para calcular similitudes.
- Generación de embeddings multimodales: utilizable con `sentence-transformers` para búsqueda y recuperación.
- Procesamiento de imágenes a resolución 384 con parches de 16x16.
- Soporte multilingüe limitado al tagalo (los tokens de otros idiomas fueron eliminados del vocabulario).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni modo thinking.

## Casos de uso

- Clasificación automática de imágenes en catálogos para mercados filipinos: el modelo puede etiquetar productos con categorías en tagalo mediante zero-shot, sin necesidad de entrenamiento específico, gracias a su espacio de embeddings compartido imagen-texto.
- Búsqueda visual en aplicaciones con interfaz en tagalo: se generan embeddings de imágenes y consultas textuales en tagalo para recuperación semántica en un motor de búsqueda interno.
- Moderación de contenido con etiquetas en tagalo: clasificación zero-shot de imágenes frente a un conjunto de etiquetas candidatas definidas por el operador, aprovechando la reducción de memoria para despliegue en servidores modestos.
- Anotación asistida de datasets: generación de embeddings y etiquetas preliminares para acelerar el etiquetado humano de imágenes en proyectos centrados en tagalo.
- Sistemas de recomendación visual: cálculo de similitud entre imágenes y descripciones textuales en tagalo para ordenar resultados.
- Detección de duplicados y agrupación de imágenes: uso de los embeddings de imagen para clustering y deduplicación en pipelines de datos.
- Integración en pipelines de visión con requisitos de memoria reducidos: al ocupar un 13,74 % menos de parámetros que el original, es adecuado para entornos con VRAM limitada donde solo se necesita tagalo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.614.722.162 parámetros en fp16 se estiman aproximadamente 3,2 GB solo de pesos, más overhead de activaciones y procesamiento de imagen.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no confirmado; por tamaño de pesos (unos 3,2 GB en fp16) es plausible en GPUs con 8 GB o más, pero no se documenta.
- Opciones de despliegue: `sentence-transformers`, pipeline de `transformers` (`zero-shot-image-classification`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-tgl-32768` | 1.614.722.162 | 32.768 | No disponible | Apache 2.0 | Hugging Face |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | 256.000 | No disponible | Apache 2.0 | Hugging Face |
| Otros recortes de SigLIP 2 por idioma | No disponible | No disponible | No disponible | Apache 2.0 (presumible) | No disponible |

La comparativa principal es frente al modelo original de Google: el recorte reduce parámetros un 13,74 % y vocabulario un 87,20 %, a costa de perder capacidad en idiomas distintos del tagalo.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del tagalo puede degradarse notablemente.
- Riesgo de alucinación en etiquetas: la clasificación zero-shot depende de las etiquetas candidatas proporcionadas; etiquetas mal formuladas o fuera de dominio pueden producir asignaciones incorrectas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al derivar de SigLIP 2 hereda los posibles sesgos del modelo base.
- Limitaciones de contexto: no se documenta la longitud máxima de texto admitida.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveat para producción: el modelo está optimizado solo para tagalo; para despliegues multilingües conviene usar el modelo base de Google.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia distintos de `sentence-transformers`/`transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-tgl-32768
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
