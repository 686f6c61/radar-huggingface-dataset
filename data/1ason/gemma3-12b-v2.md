# 1ason/Gemma3-12B-v2

## Resumen

Gemma3-12B-v2 es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-3-12b-it, publicado por el usuario 1ason en Hugging Face. El modelo se distribuye en formato GGUF, lo que facilita su ejecución con llama.cpp y Ollama, y está orientado a tareas de conversación e image-text-to-text. Según las etiquetas de la model card, el ajuste incorpora DPO (Direct Preference Optimization) con un enfoque de debiasing, lo que sugiere una especialización en reducir sesgos en las respuestas generadas.

El modelo base, Gemma 3 12B IT, es un transformer multimodal de Google con 11.766.034.176 parámetros (aproximadamente 11,8 mil millones), capacitado para procesar texto e imágenes. Esta versión ajustada conserva esa arquitectura y añade una capa de alineación adicional mediante DPO. El repositorio ocupa 44,2 GB, lo que es coherente con múltiples cuantizaciones GGUF del modelo de 12B.

Su relevancia actual radica en que ofrece una alternativa ajustada para reducir sesgos en un modelo multimodal de tamaño medio, desplegable en hardware de consumo mediante cuantización. Sin embargo, el acceso está restringido (gated) y el modelo declara soporte únicamente para chino (zh), lo que limita su aplicabilidad fuera de ese idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basado en google/gemma-3-12b-it |
| Parámetros totales | 11.766.034.176 (aproximadamente 11,8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF (múltiples cuantizaciones, repo de 44,2 GB) |
| Idiomas soportados | Chino (zh) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-3-12b-it, un transformer multimodal de 11,8B parámetros que procesa entradas de texto e imagen. La versión v2 de 1ason aplica un ajuste fino con DPO (Direct Preference Optimization) orientado a debiasing, según las etiquetas del repositorio. Esto implica que el entrenamiento incluyó pares de preferencia para alinear las respuestas del modelo hacia una menor presencia de sesgos.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni hiperparámetros específicos del DPO. El modelo base Gemma 3 12B IT fue entrenado por Google con datos multilingües e imágenes, pero esta versión ajustada declara soporte únicamente para chino, lo que sugiere que el ajuste se realizó sobre datos en ese idioma o que la model card restringe el uso a ese idioma.

## Capacidades

- Generación de texto conversacional en chino.
- Procesamiento de entradas imagen-texto (image-text-to-text): el modelo puede recibir imágenes y texto para generar respuestas.
- Razonamiento y generación de código heredados del modelo base Gemma 3 12B IT (no verificado específicamente tras el ajuste DPO).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a chino según la model card.
- Capacidad especial: ajuste con DPO para debiasing.

## Casos de uso

- Atención al cliente en chino: el modelo puede gestionar conversaciones multi-turno en chino, aprovechando su naturaleza conversacional y el ajuste DPO para reducir sesgos en respuestas sensibles. Es adecuado para entornos donde se requiere un tono neutral.
- Moderación de contenido con imágenes: gracias a su pipeline image-text-to-text, puede analizar imágenes acompañadas de texto y generar descripciones o respuestas en chino, útil en sistemas de moderación.
- Asistente multimodal para usuarios chinos: integración en aplicaciones que reciben imágenes (capturas, fotos) y texto, y devuelven respuestas en chino con menor sesgo gracias al ajuste DPO.
- Generación de descripciones de imágenes en chino: el modelo puede describir el contenido de una imagen en chino, aplicable en accesibilidad o catalogación automática.
- Investigación sobre debiasing: el modelo sirve como caso de estudio para evaluar el efecto de DPO en la reducción de sesgos en un modelo multimodal de 12B, comparándolo con el base google/gemma-3-12b-it.
- Despliegue local con Ollama o llama.cpp: al estar en GGUF, puede ejecutarse en estaciones de trabajo con GPU de consumo para prototipos de chat multimodal en chino sin depender de la nube.
- Evaluación de calidad de respuestas: uso en pipelines de investigación para comparar respuestas antes y después del ajuste DPO en tareas de conversación con imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 11,8B en GGUF, las cuantizaciones Q4 suelen requerir alrededor de 7-8 GB de VRAM, y Q8 alrededor de 12-13 GB, pero estos valores no están confirmados en la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada, pero el formato GGUF y el tamaño de 12B sugieren que cuantizaciones bajas podrían caber en GPUs de consumo con 8-12 GB de VRAM (no verificado).
- Opciones de despliegue: llama.cpp y Ollama (según las etiquetas gguf, llama.cpp, ollama); endpoints_compatible indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Acceso |
|---|---|---|---|---|---|---|
| 1ason/Gemma3-12B-v2 | 11,8B | No disponible | Chino | Gemma | GGUF | Restringido (gated) |
| google/gemma-3-12b-it | 11,8B | No disponible | Multilingüe (según modelo base) | Gemma | Safetensors, GGUF | Restringido (gated) |
| Gemma 3 12B (versión base) | 11,8B | No disponible | Multilingüe | Gemma | Safetensors | Restringido (gated) |

La comparativa se limita al modelo base y su versión instruct, ya que no se dispone de información sobre otros modelos ajustados con DPO y debiasing de tamaño similar en la información proporcionada. La principal diferencia de esta versión es el ajuste DPO para debiasing y la restricción a chino.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste DPO busca reducir sesgos, pero no se garantiza la eliminación total; el modelo base puede conservar sesgos residuales.
- Riesgo de alucinación: como cualquier modelo de lenguaje de 12B, puede generar información falsa o inventada, especialmente en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: el modelo declara soporte únicamente para chino (zh), lo que limita su uso en castellano u otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: la licencia Gemma de Google impone condiciones de uso, incluidas restricciones para uso comercial y requisitos de atribución; es necesario revisar los términos completos.
- Acceso restringido: el repositorio es gated, por lo que requiere aceptar condiciones en Hugging Face antes de descargar.
- Caveat para producción: no hay benchmarks publicados que validen el rendimiento tras el ajuste DPO; se recomienda evaluar en el dominio objetivo antes de desplegar.
- El modelo tiene pocas descargas (11) y 0 likes, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/1ason/Gemma3-12B-v2
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
