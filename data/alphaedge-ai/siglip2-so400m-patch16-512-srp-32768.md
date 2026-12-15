# alphaedge-ai/siglip2-so400m-patch16-512-srp-32768

## Resumen

`siglip2-so400m-patch16-512-srp-32768` es una versión podada (trimming) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 32.768, orientándolo específicamente al serbio (`sr`) y eliminando tokens poco frecuentes en ese idioma. El resultado es un modelo un 22,63 % más pequeño (879.392.434 parámetros frente a 1.136.555.698) con una huella de memoria notablemente inferior.

La poda se realizó mediante la técnica de trimming documentada por Hugging Face, usando 200.000 textos en serbio del dataset `lbourdois/fineweb-2-trimming` para minar los tokens a conservar. El modelo mantiene la arquitectura SigLIP 2 con parches de 16x16 y resolución 512, y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte para `sentence-transformers` y para la tarea de clasificación de imágenes zero-shot.

Su relevancia radica en que permite desplegar un codificador visión-lenguaje competitivo en entornos con restricciones de memoria y centrados en serbio, manteniendo el rendimiento esperado del modelo original en ese idioma a cambio de perder cobertura multilingüe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer de parches 16x16, resolución 512) |
| Parámetros totales | 879.392.434 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings visión-lenguaje; no aplica ventana de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | serbio (`sr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-so400m-patch16-512`: un codificador de imágenes y un codificador de texto entrenados conjuntamente con pérdida sigmoidea (SigLIP), con parches de 16x16 y resolución de entrada 512. La innovación de esta versión concreta no está en la arquitectura sino en la poda del vocabulario: se reduce de 256.000 a 32.768 tokens (un 87,20 % menos), lo que elimina los embeddings de tokens poco relevantes para el serbio y reduce el número total de parámetros en un 22,63 %.

La selección de tokens se realizó mediante la técnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos en serbio del dataset `lbourdois/fineweb-2-trimming` para identificar qué tokens conservar. No se dispone de información sobre datos de entrenamiento adicionales, ajuste fino posterior, RLHF/DPO ni detalles del proceso de poda más allá de lo indicado en la model card.

## Capacidades

- Clasificación de imágenes zero-shot: permite etiquetar imágenes frente a un conjunto de etiquetas candidatas en serbio.
- Similitud texto-imagen: genera embeddings de imagen y de texto comparables para búsqueda y recuperación multimodal.
- Codificación de imágenes: extracción de representaciones vectoriales de imágenes para tareas de recuperación y clustering.
- Codificación de texto en serbio: representaciones textuales alineadas con el espacio de imágenes.
- Integración con `sentence-transformers` y con el pipeline `zero-shot-image-classification` de Transformers.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni visión generativa: es un codificador, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en serbio: usar el pipeline `zero-shot-image-classification` para etiquetar imágenes con categorías definidas en serbio sin entrenamiento específico, aprovechando el vocabulario podado para ese idioma.
- Búsqueda multimodal en serbio: generar embeddings de imágenes y de consultas textuales en serbio con `sentence-transformers` y calcular similitudes para recuperación de imágenes por texto.
- Moderación de contenido visual: clasificar imágenes frente a etiquetas de categorías sensibles en serbio en pipelines de revisión, con menor huella de memoria que el modelo original.
- Organización de catálogos y archivos: indexar imágenes de una biblioteca o catálogo y agruparlas por similitud con descripciones textuales en serbio.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones de producto en serbio para sugerir contenido relacionado.
- Clasificación en entornos con recursos limitados: al ser un 22,63 % más pequeño que el original, es adecuado para despliegues en memoria reducida donde el modelo base completo no cabe.
- Filtrado y anotación de datasets: preetiquetar imágenes de un corpus con etiquetas en serbio antes de una revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (por ejemplo, precisión zero-shot en ImageNet u otros conjuntos) ni comparaciones cuantitativas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 879.392.434 parámetros en safetensors, la inferencia en fp32 requiere aproximadamente 3,5 GB solo de pesos, y en fp16/bf16 alrededor de 1,8 GB, a lo que hay que sumar memoria para activaciones y procesamiento de imágenes a 512x512.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es viable en GPU de gama media y alta (por ejemplo, RTX 3090/4090, A100, H100), aunque no se han publicado recomendaciones concretas.
- Cabe en GPU de consumo: previsiblemente sí en GPU con 8 GB o más en fp16, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: `sentence-transformers`, pipeline `zero-shot-image-classification` de Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-srp-32768` | 879.392.434 | 32.768 | serbio | Apache 2.0 | Versión podada del SigLIP 2 so400m |
| `google/siglip2-so400m-patch16-512` | 1.136.555.698 | 256.000 | multilingüe | Apache 2.0 | Modelo base original, mayor huella |
| Otros SigLIP 2 podados | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del serbio: los tokens no frecuentes en serbio se eliminaron del vocabulario, por lo que el modelo puede fallar en otros idiomas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación en clasificación: como todo modelo zero-shot, puede asignar etiquetas incorrectas con alta confianza; se recomienda validación en producción.
- Sesgos: no se documentan sesgos específicos, pero hereda los del modelo base `google/siglip2-so400m-patch16-512` y los de los datos de minería.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.
- Advertencia de la model card: el modelo "debería" comportarse de forma similar al original en serbio, pero no se aportan métricas que lo confirmen.
- El proceso de trimming puede afectar a la calidad de los embeddings de texto en dominios especializados no representados en los 200.000 textos de minería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-srp-32768
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
