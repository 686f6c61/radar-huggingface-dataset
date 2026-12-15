# alphaedge-ai/siglip2-large-patch16-512-zho-16384

## Resumen

`alphaedge-ai/siglip2-large-patch16-512-zho-16384` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-large-patch16-512`, especializada para chino (código de idioma `zh`) mediante reducción del vocabulario. El modelo conserva la arquitectura SigLIP 2 de Google (pares imagen-texto con pérdida sigmoide, parches de 16x16 a resolución 512x512) pero recorta el vocabulario de 256.000 a 16.384 tokens, lo que reduce el número de parámetros un 27,81% y el tamaño en disco a 2,5 GB.

El problema que resuelve es el coste de memoria y almacenamiento de los codificadores multilingües de gran vocabulario en despliegues monolingües: si solo se va a trabajar en chino, mantener 256.000 entradas de embedding es innecesario. La poda se realizó con el método de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en chino.

Es relevante porque permite desplegar búsqueda y clasificación imagen-texto en chino con un modelo de 636.946.434 parámetros y licencia Apache 2.0, sin dependencias propietarias y con integración directa en `sentence-transformers` y `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador dual imagen-texto, transformer con parches de 16x16 a 512x512) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings imagen-texto; ventana de texto no especificada en la información proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas en la información disponible) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 2,5 GB, 24 descargas, 0 likes, creado el 2026-03-05 y actualizado el 2026-12-15. Modelo base: `google/siglip2-large-patch16-512` (relación: quantized/trimmed).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, presentada en el paper arXiv:2502.14786 ("SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features"). Se trata de un codificador dual que proyecta imágenes (divididas en parches de 16x16 a 512x512 píxeles) y textos a un espacio vectorial común, entrenado con una función de pérdida sigmoide en lugar del softmax contrastivo clásico. El modelo original tiene 882.313.218 parámetros y un vocabulario de 256.000 tokens.

La modificación respecto al original es exclusivamente de vocabulario: se aplicó el método de trimming documentado en el blog de Hugging Face, que elimina las entradas de embedding de tokens poco frecuentes en el idioma objetivo. Para identificar esos tokens se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El resultado es un vocabulario de 16.384 tokens (reducción del 93,60%) y 636.946.434 parámetros (reducción del 27,81%). No se indica en la información disponible si hubo reentrenamiento posterior a la poda ni detalles sobre el dataset de preentrenamiento original de SigLIP 2 (número de tokens, composición, uso de RLHF/DPO).

## Capacidades

- Clasificación de imágenes zero-shot: el pipeline `zero-shot-image-classification` permite asignar etiquetas candidatas en chino a una imagen sin entrenamiento adicional.
- Similitud imagen-texto: genera embeddings de imagen y de texto comparables mediante `sentence_transformers.SentenceTransformer`, con método `similarity` para calcular matrices de similitud.
- Búsqueda multimodal: recuperación de imágenes a partir de consultas textuales en chino y viceversa, usando los embeddings del modelo.
- Codificación de imágenes a resolución 512x512 con parches de 16x16 (patch16-512).
- Soporte monolingüe en chino: el vocabulario recortado está optimizado para `zh`; el rendimiento en otros idiomas puede degradarse según advierte la model card.
- Integración con las librerías `transformers` y `sentence-transformers`.
- No dispone de capacidades generativas de texto, tool calling, agentes, visión generativa, audio ni modo de razonamiento: es un codificador, no un modelo de lenguaje generativo.

## Casos de uso

- Clasificación automática de catálogo de producto en chino: usar `zero-shot-image-classification` con etiquetas candidatas en chino para etiquetar imágenes de producto sin entrenar un clasificador específico, aprovechando que el vocabulario está optimizado para ese idioma.
- Búsqueda visual en comercio electrónico: indexar embeddings de imágenes de producto y recuperar por consulta textual en chino mediante similitud coseno, con un modelo de 2,5 GB desplegable en infraestructura propia.
- Moderación de contenido visual: clasificar imágenes en categorías definidas en chino (por ejemplo, contenido sensible) usando etiquetas candidatas configurables sin reentrenamiento.
- Organización de archivos fotográficos: generar embeddings de imágenes y agruparlas por similitud o etiquetarlas con descripciones en chino para un sistema de gestión documental.
- Recuperación aumentada multimodal (RAG visual): combinar el codificador con un LLM para responder preguntas sobre imágenes recuperadas por similitud texto-imagen en chino.
- Detección de duplicados y near-duplicates visuales: comparar embeddings de imágenes para identificar copias o variantes en un corpus, con un coste de memoria reducido respecto al modelo original.
- Filtrado de datasets de entrenamiento: usar la similitud imagen-texto para descartar pares mal alineados en corpus en chino antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta las estadísticas de reducción (vocabulario 256.000 → 16.384 tokens, parámetros 882.313.218 → 636.946.434) y afirma que el modelo podado "debería rendir de forma similar al original" en chino, sin cifras de evaluación que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia, el repo ocupa 2,5 GB en safetensors, por lo que la inferencia en fp32 requeriría aproximadamente 2,5 GB de pesos más activaciones; en fp16/bf16 el peso sería de aproximadamente 1,3 GB.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPU de consumo con al menos 4-6 GB de VRAM en fp16, y en GPU de datacenter (A100, H100) para procesamiento por lotes de alto volumen.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, ambas documentadas en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un codificador de este tipo sin conversión adicional).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-large-patch16-512-zho-16384` | 636.946.434 | 16.384 | no disponible | Apache 2.0 | Hugging Face (24 descargas) |
| `google/siglip2-large-patch16-512` (original) | 882.313.218 | 256.000 | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos SigLIP 2 podados por idioma | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa con datos en la información proporcionada es frente al modelo base: el podado reduce parámetros un 27,81% y vocabulario un 93,60%, a cambio de perder cobertura multilingüe fuera del chino. No se dispone de datos de benchmarks que permitan comparar rendimiento con el original ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- Rendimiento degradado fuera del chino: la model card advierte explícitamente de que los tokens poco usados en chino fueron eliminados, por lo que el modelo puede no funcionar bien en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el rendimiento en chino se mantenga respecto al original; la afirmación de la model card es una expectativa, no un resultado medido.
- Modelo de codificación, no generativo: no puede generar texto, razonar ni ejecutar tool calling; solo produce embeddings y puntuaciones de similitud.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al derivar de SigLIP 2 y de un corpus de minería en chino (fineweb-2), es previsible que herede sesgos del corpus y del modelo base.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas con alta confianza si las etiquetas candidatas no cubren bien el dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del dataset de minería (`lbourdois/fineweb-2-trimming`) si se redistribuye.
- Repositorio con muy poca tracción (24 descargas, 0 likes) y autor no verificado como organización oficial de Google: para producción conviene validar el modelo frente al original en el caso de uso concreto.
- No se especifican cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos sin soporte de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-zho-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Imagen de estadísticas de trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/siglip2-large-patch16-512-16384.png
