# alphaedge-ai/siglip2-giant-opt-patch16-384-tgk-16384

## Resumen

`siglip2-giant-opt-patch16-384-tgk-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por el usuario `alphaedge-ai`. El modelo aplica la técnica de *trimming* de vocabulario para reducir el tamaño del vocabulario de 256.000 a 16.384 tokens, lo que disminuye el número de parámetros un 14,75 % (de 1.871.885.426 a 1.595.847.794) y reduce el repositorio a 6,4 GB. El resultado es un modelo optimizado para el idioma tayiko (`tg`), con una huella de memoria notablemente menor.

El modelo conserva la funcionalidad de su base: es un encoder SigLIP 2 con parches de 16×16 a resolución 384, orientado a tareas de clasificación de imágenes zero-shot y similitud texto-imagen. Al eliminar los tokens poco frecuentes en tayiko, el modelo mantiene el rendimiento esperado para ese idioma, pero pierde cobertura para otros idiomas. Es relevante porque demuestra cómo adaptar codificadores multimodales grandes a idiomas de bajos recursos sin reentrenar desde cero, reduciendo costes de almacenamiento y despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder visión-lenguaje, ViT con patch 16 y resolución 384) |
| Parámetros totales | 1.595.847.794 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tayiko (`tg`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-giant-opt-patch16-384`, un codificador multimodal SigLIP 2 que combina un encoder de visión con patch size de 16 y resolución de entrada de 384 píxeles con un encoder de texto, entrenado con pérdida sigmoidea para alinear representaciones imagen-texto. La innovación principal de esta variante es el *trimming* de vocabulario: se analizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en tayiko y eliminar el resto, pasando de 256.000 a 16.384 tokens (una reducción del 93,60 % en el vocabulario).

No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset de preentrenamiento ni si se aplicaron técnicas de RLHF o DPO. La reducción de parámetros se concentra en la matriz de embeddings del encoder de texto, que es la parte más afectada por el tamaño del vocabulario.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en tayiko.
- Cálculo de similitud texto-imagen mediante embeddings (integración con `sentence-transformers`).
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Soporte multilingüe limitado al tayiko; el rendimiento en otros idiomas puede degradarse por la eliminación de tokens.
- No dispone de tool calling, agentes, modo de razonamiento ni capacidades de audio.
- No es un modelo generativo de texto: no produce respuestas conversacionales.

## Casos de uso

- Clasificación automática de imágenes en tayiko: el modelo permite etiquetar imágenes con categorías definidas en tayiko sin entrenamiento adicional, útil para sistemas de moderación o catalogación en ese idioma.
- Búsqueda multimodal en tayiko: generando embeddings de imagen y texto, se puede construir un motor de búsqueda que recupere imágenes a partir de consultas en tayiko.
- Organización de archivos fotográficos: clasificación zero-shot de grandes volúmenes de imágenes con etiquetas en tayiko para sistemas de gestión documental.
- Filtrado de contenido visual: detección de categorías concretas (por ejemplo, contenido no deseado) mediante etiquetas candidatas, con menor huella de memoria que el modelo original.
- Sistemas de recomendación visual: cálculo de similitud entre imágenes y descripciones textuales en tayiko para recomendar productos o contenidos.
- Investigación en visión-lenguaje para idiomas de bajos recursos: el modelo sirve como base para experimentos de adaptación de codificadores multimodales a idiomas con pocos recursos, reduciendo el coste computacional frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.595.847.794 parámetros en precisión completa (fp32) requeriría aproximadamente 6,4 GB; en fp16/bf16 unos 3,2 GB; en cuantización de 8 bits unos 1,6 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPU de consumo como RTX 3090/4090 en fp16, y en GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM en fp16 (estimación no confirmada).
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Relación |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-tgk-16384` | 1.595.847.794 | 16.384 | tayiko | apache-2.0 | Versión trimmed |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | 256.000 | multilingüe | apache-2.0 | Modelo base original |
| Otros SigLIP 2 trimmed | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo trimmed reduce un 14,75 % los parámetros y un 93,60 % el vocabulario respecto al base, a cambio de perder cobertura multilingüe fuera del tayiko.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del tayiko puede degradarse significativamente, ya que se eliminaron tokens no frecuentes en ese idioma.
- Riesgo de alucinación en la clasificación: al ser un modelo de similitud, puede asignar etiquetas incorrectas con alta confianza en imágenes ambiguas.
- No es un modelo generativo; no debe usarse para tareas de generación de texto o diálogo.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google.
- No se han publicado benchmarks que confirmen el rendimiento tras el trimming.
- El modelo tiene muy pocas descargas (32) y ningún like, lo que sugiere poca validación comunitaria.
- No se dispone de información sobre sesgos conocidos ni sobre el proceso de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-tgk-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
