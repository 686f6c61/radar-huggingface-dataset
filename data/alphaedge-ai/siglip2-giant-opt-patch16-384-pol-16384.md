# alphaedge-ai/siglip2-giant-opt-patch16-384-pol-16384

## Resumen

`alphaedge-ai/siglip2-giant-opt-patch16-384-pol-16384` es un modelo de visión-lenguaje de tipo SigLIP 2, derivado del `google/siglip2-giant-opt-patch16-384` mediante la técnica de *trimming* de vocabulario, especializado en polaco. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 (una reducción del 93,60%), lo que se traduce en un 14,75% menos de parámetros (1.595.847.794 frente a 1.871.885.426) y un menor consumo de memoria.

La tarea principal es la clasificación de imágenes zero-shot y el cálculo de similitud texto-imagen, usando la librería `sentence-transformers`. Al eliminar los tokens poco frecuentes en polaco, el modelo mantiene un rendimiento esperado similar al original para ese idioma, pero pierde cobertura multilingüe. Es relevante porque permite desplegar un encoder visión-lenguaje de gran tamaño con menor huella de memoria en entornos de producción centrados en polaco.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato safetensors y un tamaño de repositorio de 6,4 GB. Fue creado el 5 de junio de 2026 y actualizado el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer con patch embeddings de 16x16 y resolución 384) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión completa) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |
| Libreria | sentence-transformers |
| Pipeline | zero-shot-image-classification |
| Modelo base | google/siglip2-giant-opt-patch16-384 |
| Relacion con el base | quantized (trimmed) |
| Dataset de minado | lbourdois/fineweb-2-trimming |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google: un encoder de visión y un encoder de texto entrenados conjuntamente con una función de pérdida sigmoidea, orientados a representaciones alineadas imagen-texto. El modelo base emplea parches de 16x16 a una resolución de 384 píxeles y está diseñado para tareas de comprensión semántica, localización y características densas.

El proceso de *trimming* consiste en reducir el vocabulario del tokenizador eliminando los tokens menos relevantes para el polaco. Para ello se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y se conservaron los 16.384 tokens más frecuentes. El vocabulario resultante reduce el tamaño del modelo en un 14,75% y la memoria asociada a las embeddings del tokenizador de forma drástica. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset original ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en polaco.
- Cálculo de similitud texto-imagen y generación de embeddings multimodales con `sentence-transformers`.
- Representaciones alineadas imagen-texto para búsqueda y recuperación.
- Capacidades de comprensión semántica y características densas heredadas de SigLIP 2.
- Soporte multilingüe limitado al polaco; el resto de idiomas puede degradarse por la reducción de vocabulario.
- No dispone de tool calling, agentes ni razonamiento multi-paso (es un encoder, no un modelo generativo).
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en catálogos de comercio electrónico en polaco: el modelo permite asignar etiquetas candidatas en polaco a imágenes de producto sin entrenamiento específico, gracias a su pipeline de zero-shot-image-classification.
- Moderación de contenido visual: se pueden definir etiquetas candidatas en polaco para detectar categorías de contenido y clasificar imágenes entrantes en tiempo real.
- Búsqueda visual en bases de datos: generando embeddings de imágenes y consultas textuales en polaco, se puede implementar recuperación semántica imagen-texto con `sentence-transformers`.
- Organización de archivos multimedia: clasificación automática de imágenes en carpetas o etiquetas según descripciones textuales en polaco.
- Accesibilidad y descripción de imágenes: emparejamiento de imágenes con descripciones textuales en polaco para sistemas de asistencia.
- Filtrado de datasets de entrenamiento: uso de similitud texto-imagen para depurar conjuntos de datos etiquetados en polaco.
- Sistemas de recomendación visual: cálculo de similitud entre imágenes y descripciones de productos en polaco para sugerir contenido relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 6,4 GB para los pesos, más overhead de activaciones; se recomienda al menos 8 GB de VRAM.
- VRAM estimada en fp16/bf16: alrededor de 3,2 GB para los pesos, más overhead; viable en GPUs de 6-8 GB.
- GPU recomendadas: A100, H100, L4, RTX 4090, RTX 3090 para inferencia en producción; RTX 4060 Ti o superiores para fp16.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más en fp16 (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: `sentence-transformers`, `transformers` pipeline, vLLM no aplica (no es un modelo generativo), llama.cpp no aplica (no hay GGUF), TGI no aplica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-pol-16384 | 1.595.847.794 | 16.384 | pl | Apache 2.0 | no disponible |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingue | Apache 2.0 | no disponible |
| SigLIP 2 base (google/siglip2-base-patch16-384) | no disponible | no disponible | multilingue | Apache 2.0 | no disponible |

El modelo trimmed ofrece un 14,75% menos de parámetros y un vocabulario un 93,60% menor que el modelo base, a costa de perder cobertura multilingüe. Frente a variantes más pequeñas de SigLIP 2, conserva la capacidad del modelo giant pero con menor huella de memoria.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para polaco; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en polaco.
- Riesgo de alucinación en clasificación zero-shot cuando las etiquetas candidatas no se corresponden con el contenido visual o cuando el vocabulario reducido no cubre términos específicos.
- Sesgos heredados del modelo base y del dataset de minado `lbourdois/fineweb-2-trimming`, que no se detallan en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- El contexto máximo no está documentado en la información disponible.
- El modelo tiene pocas descargas (31) y 0 likes, lo que indica una validación comunitaria limitada.
- La reducción de vocabulario puede afectar a la tokenización de términos técnicos, nombres propios o préstamos lingüísticos en polaco.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-pol-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
