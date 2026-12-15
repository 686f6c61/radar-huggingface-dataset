# alphaedge-ai/siglip2-giant-opt-patch16-384-mkd-16384

## Resumen

`siglip2-giant-opt-patch16-384-mkd-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, especializada en el idioma macedonio. La desarrolla el usuario `alphaedge-ai` aplicando la técnica de trimming de vocabulario descrita por Hugging Face, que reduce el vocabulario del tokenizador de 256.000 a 16.384 tokens y recorta en consecuencia las matrices de embedding del modelo. El resultado es un modelo un 14,75% más pequeño en parámetros (1.595.847.794 frente a 1.871.885.426) con una huella de memoria notablemente menor.

El modelo conserva la arquitectura SigLIP 2 (Vision-Language Encoder con atención SigLIP, patch size 16 y resolución 384) y se distribuye con la librería `sentence-transformers`, orientado a zero-shot image classification y a similitud texto-imagen. Es relevante porque demuestra una vía práctica de adaptar codificadores multimodales gigantes a un idioma concreto reduciendo el coste de despliegue, aunque a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

El modelo se publicó en junio de 2026, tiene licencia Apache 2.0 y está etiquetado con la región `eu`. Su uso está pensado para pipelines de clasificación y recuperación multimodal en macedonio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch size 16, resolución 384) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base está etiquetado como `quantized` respecto a su original) |
| Idiomas soportados | macedonio (mk) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Dataset de minado | lbourdois/fineweb-2-trimming |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google, un codificador visión-lenguaje con atención SigLIP (sigmoid loss en lugar de softmax contrastivo) y patch size 16 a resolución 384. La modificación respecto al original es exclusivamente de vocabulario: se aplicó trimming para reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens (una reducción del 93,60%), lo que implica recortar las filas correspondientes de la matriz de embeddings de texto y reduce el total de parámetros en un 14,75%.

El proceso de selección de tokens se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` en macedonio para identificar los tokens realmente utilizados en ese idioma y descartar el resto. No se indica en la información disponible si hubo reentrenamiento adicional tras el recorte, ni datos sobre número de tokens de entrenamiento, composición del dataset original ni uso de RLHF/DPO. La model card advierte explícitamente de que el modelo puede no funcionar bien en otros idiomas, ya que los tokens poco frecuentes en macedonio fueron eliminados.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en macedonio.
- Cálculo de similitud texto-imagen mediante embeddings (integración con `sentence-transformers`).
- Generación de embeddings de imagen y de texto para tareas de recuperación multimodal.
- Soporte multilingüe limitado al macedonio (el vocabulario recortado elimina tokens de otros idiomas).
- No dispone de generación de texto libre, razonamiento, tool calling ni modo agente: es un codificador, no un modelo generativo.
- Capacidad de localización y rasgos densos heredada de SigLIP 2 (según el paper del modelo base).

## Casos de uso

- Clasificación automática de imágenes en macedonio: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en macedonio para categorizar imágenes sin entrenamiento específico, aprovechando la reducción de memoria del modelo recortado.
- Búsqueda multimodal en catálogos: indexar imágenes y consultas textuales en macedonio con `model.encode` y `model.similarity` para construir un sistema de recuperación texto-imagen.
- Moderación de contenido visual con etiquetas macedonias: definir etiquetas candidatas de contenido sensible y clasificar imágenes entrantes en un pipeline de moderación.
- Organización de archivos fotográficos: generar embeddings de imágenes y agruparlas por similitud o etiquetarlas automáticamente con descripciones en macedonio.
- Filtrado de datasets para investigación: usar el modelo como clasificador zero-shot para etiquetar grandes volúmenes de imágenes en macedonio antes de entrenar otros modelos.
- Despliegue en entornos con memoria limitada: al ser un 14,75% más pequeño que el original y con vocabulario reducido, es adecuado para servidores con GPU de menor VRAM donde el modelo base no cabría con holgura.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones textuales en macedonio para sugerir productos o contenidos relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.595.847.794 parámetros en safetensors (fp32 serían ~6,4 GB, como indica el tamaño del repo), en fp16 serían ~3,2 GB y en int8 ~1,6 GB, aunque no se confirma qué precisión usa el checkpoint.
- GPU recomendadas: no disponible; por tamaño, cabría en GPU consumer de gama alta (RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en consumer GPU: sí, previsiblemente en GPUs con 8 GB o más en fp16, aunque no hay confirmación oficial.
- Opciones de despliegue: `sentence-transformers`, `transformers` (pipeline `zero-shot-image-classification`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-mkd-16384 | 1.595.847.794 | 16.384 | macedonio | apache-2.0 | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingüe | no disponible en la información | Hugging Face |
| Otros modelos SigLIP 2 recortados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del macedonio; la propia model card advierte de que puede no funcionar bien fuera de ese idioma.
- Riesgo de alucinación no aplica en el mismo sentido que en modelos generativos, pero sí existe riesgo de clasificaciones erróneas en zero-shot con etiquetas ambiguas.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del dataset de entrenamiento de SigLIP 2 y del corpus de minado `fineweb-2-trimming`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base de Google.
- El modelo es un codificador, no un generador: no debe usarse para tareas de generación de texto ni razonamiento.
- Solo 28 descargas y 0 likes en el momento de la consulta: es un modelo poco validado por la comunidad, con riesgo de comportamiento no verificado en producción.
- No se han publicado benchmarks que confirmen que el rendimiento tras el trimming sea equivalente al del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-mkd-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
