# alphaedge-ai/siglip2-large-patch16-512-mar-32768

## Resumen

`siglip2-large-patch16-512-mar-32768` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-large-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo aplica la técnica de trimming de vocabulario para reducir el tokenizador de 256.000 a 32.768 tokens, especializándolo en maratí (código de idioma `mr`). El resultado es un modelo un 25,91% más pequeño en número de parámetros (653.723.650 frente a 882.313.218 del original) y con una huella de memoria notablemente inferior, manteniendo la arquitectura SigLIP 2 intacta.

La relevancia de esta variante radica en su eficiencia para despliegues centrados en maratí: al eliminar del vocabulario los tokens poco frecuentes en ese idioma, se reduce el tamaño del repositorio a 2,6 GB y se acelera la inferencia sin necesidad de reentrenar el codificador visual. Es un modelo de embeddings imagen-texto y de clasificación de imágenes zero-shot, no un modelo generativo, por lo que su uso principal es la recuperación multimodal, la similitud imagen-texto y el etiquetado automático de imágenes con etiquetas en maratí. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer de doble torre) |
| Parametros totales | 653.723.650 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings; ventana de texto limitada por el tokenizador, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el trimming reduce el vocabulario, no cuantiza) |
| Idiomas soportados | maratí (`mr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,6 GB |
| Resolucion de parche / imagen | patch16, 512 (segun nombre del modelo base) |
| Tamano de vocabulario | 32.768 tokens (original: 256.000) |
| Libreria | sentence-transformers / transformers |
| Tarea (pipeline) | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base `google/siglip2-large-patch16-512`: un codificador de doble torre que proyecta imágenes (con parches de 16x16 a resolución 512) y textos a un espacio de embeddings compartido, entrenado con la función de pérdida sigmoidea que caracteriza a la familia SigLIP. No es un modelo generativo ni un modelo de lenguaje; su salida son representaciones vectoriales y puntuaciones de similitud.

El único proceso de entrenamiento aplicado por el autor es el trimming del vocabulario, documentado en el blog de Hugging Face "Introduction to Trimming". Se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en maratí, reduciendo el vocabulario un 87,20% (de 256.000 a 32.768 tokens). Según la model card, el modelo recortado debería comportarse de forma similar al original en maratí, pero puede degradarse en otros idiomas porque se eliminaron tokens no usados en el idioma seleccionado. No se indica que se haya realizado un reentrenamiento completo tras el recorte, ni datos sobre RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Clasificación de imágenes zero-shot: permite puntuar una imagen frente a una lista de etiquetas candidatas en maratí.
- Similitud imagen-texto: genera embeddings de imágenes y textos comparables mediante producto escalar.
- Recuperación multimodal (image-text retrieval): búsqueda de imágenes por descripción textual y viceversa.
- Codificación de características densas de imagen y texto (herencia de SigLIP 2).
- Soporte multilingüe limitado: el vocabulario está recortado para maratí; otros idiomas pueden degradarse.
- No es un modelo de generación de texto ni de razonamiento; no dispone de tool calling, agentes ni modo de pensamiento.
- No soporta visión generativa ni descripción libre de imágenes; solo representaciones y puntuaciones.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en maratí: usar el pipeline `zero-shot-image-classification` con listas de etiquetas candidatas en maratí para catalogar imágenes sin entrenamiento supervisado.
- Búsqueda multimodal en maratí: indexar imágenes con embeddings y recuperarlas mediante consultas textuales en maratí, aprovechando la ventana reducida del vocabulario para menor huella de memoria.
- Moderación de contenido visual con taxonomías en maratí: puntuar imágenes contra categorías predefinidas para filtrar contenido en plataformas dirigidas a hablantes de maratí.
- Etiquetado de datasets para entrenamiento posterior: generar etiquetas débiles o embeddings para preanotar grandes colecciones de imágenes en maratí.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones de producto en maratí para motores de recomendación.
- Deduplicación y clustering de imágenes: usar los embeddings de imagen para agrupar imágenes similares en pipelines de curación de datos.
- Integración en aplicaciones de accesibilidad: asociar descripciones en maratí a imágenes para sistemas de lectura asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadísticas de reducción de tamaño (vocabulario 87,20% menor, parámetros 25,91% menores) y no incluye métricas de precisión (por ejemplo, recall@k, accuracy zero-shot o comparativas con el modelo base).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 2,6 GB en safetensors; en fp32 los 653,7 M de parámetros ocupan aproximadamente 2,6 GB, y en fp16/bf16 alrededor de 1,3 GB, más el overhead de los codificadores de imagen y texto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 para lotes grandes y alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 o incluso GPUs de 4-6 GB en fp16 con lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers` (para embeddings y similitud), y exportación a ONNX no documentada en la model card; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un encoder de doble torre).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-mar-32768` | 653,7 M | 32.768 | patch16, 512 | Apache 2.0 | Hugging Face |
| `google/siglip2-large-patch16-512` (base) | 882,3 M | 256.000 | patch16, 512 | Apache 2.0 | Hugging Face |
| `google/siglip2-base-patch16-512` | no disponible en la informacion | no disponible | patch16, 512 | Apache 2.0 | Hugging Face |
| `google/siglip2-so400m-patch14-384` | no disponible en la informacion | no disponible | patch14, 384 | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia SigLIP 2, ya que la información proporcionada no incluye otros modelos de la misma categoría (encoders visión-lenguaje para maratí). El modelo recortado ofrece menor tamaño y menor huella de memoria que el base a cambio de perder cobertura multilingüe.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del maratí: el vocabulario recortado elimina tokens no usados en maratí, por lo que el modelo puede fallar en otras lenguas.
- No es un modelo generativo: no produce texto, descripciones ni razonamiento; solo embeddings y puntuaciones de similitud.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí posible sesgo en las puntuaciones de similitud por el recorte del vocabulario.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base y del dataset de minado `lbourdois/fineweb-2-trimming`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de minado.
- Caveat para producción: la model card advierte explícitamente de que el modelo "may not perform well for other languages"; validar en el dominio concreto antes de desplegar.
- No se han publicado benchmarks que confirmen que el rendimiento en maratí se mantiene respecto al original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-mar-32768
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
