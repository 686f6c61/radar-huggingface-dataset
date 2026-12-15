# alphaedge-ai/siglip2-large-patch16-512-dan-16384

## Resumen

`siglip2-large-patch16-512-dan-16384` es una versión recortada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google, adaptada específicamente al danés mediante reducción del vocabulario. Lo publica el usuario `alphaedge-ai` sobre el modelo base `google/siglip2-large-patch16-512`, aplicando la técnica de trimming descrita por Hugging Face: se conservan solo 16.384 tokens del vocabulario original de 256.000, lo que reduce el tamaño del modelo un 27,81% (de 882.313.218 a 636.946.434 parámetros).

El modelo mantiene la tarea de clasificación de imágenes zero-shot y la generación de embeddings texto-imagen, pero con una huella de memoria notablemente menor, lo que facilita su despliegue en entornos con recursos limitados. Es relevante para desarrolladores que necesitan un codificador multimodal ligero y especializado en danés, aunque su rendimiento fuera de ese idioma se degrada al haberse eliminado tokens poco frecuentes en la lengua objetivo. El repositorio ocupa 2,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, patch16, resolución 512) |
| Parametros totales | 636.946.434 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danés (da) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del modelo base de Google, un codificador visión-lenguaje con parches de 16x16 y resolución de entrada de 512 píxeles. SigLIP 2 introduce mejoras sobre SigLIP original en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786. El modelo original fue entrenado por Google con objetivos de contraste imagen-texto y datos multilingües.

La adaptación al danés se realizó mediante trimming de vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes en danés y se recortó el vocabulario de 256.000 a 16.384 tokens (reducción del 93,60%). No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si hubo fases de ajuste adicional tras el recorte.

## Capacidades

- Clasificación de imágenes zero-shot: asigna etiquetas candidatas en danés a una imagen de entrada.
- Generación de embeddings conjuntos texto-imagen para búsqueda y similitud semántica.
- Similitud texto-imagen mediante `SentenceTransformer.similarity`.
- Procesamiento de imágenes a resolución 512 con parches de 16x16.
- Especialización en danés: el vocabulario recortado está optimizado para textos en esa lengua.
- No se dispone de información sobre tool calling, agentes o razonamiento multi-paso (no aplica a un codificador visión-lenguaje).

## Casos de uso

- Clasificación automática de imágenes en danés: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en danés para etiquetar productos, fotos o contenido multimedia sin entrenamiento adicional.
- Búsqueda multimodal en danés: generar embeddings de imágenes y consultas textuales en danés para construir un motor de búsqueda visual con similitud coseno.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas en danés con un modelo ligero que cabe en memoria reducida.
- Organización de bibliotecas de imágenes: agrupar y etiquetar automáticamente activos visuales en repositorios daneses mediante similitud de embeddings.
- Sistemas de recomendación visual: calcular similitudes entre imágenes y descripciones en danés para sugerir contenido relevante.
- Despliegue en entornos con recursos limitados: al ser un 27,81% más pequeño que el original, es adecuado para servicios en edge o contenedores con VRAM reducida donde el modelo completo no cabe.
- Análisis de accesibilidad: generar descripciones o etiquetas en danés para imágenes en aplicaciones de asistencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 636.946.434 parámetros y el repo ocupa 2,5 GB, lo que sugiere que en fp32 requeriría aproximadamente 2,5 GB de pesos más overhead, y en fp16 aproximadamente 1,3 GB.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible de forma explícita, pero por tamaño (menos de 1 GB en fp16) es probable que quepa en GPUs consumer con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`, según la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-large-patch16-512-dan-16384 | 636.946.434 | no disponible | danés | apache-2.0 | Hugging Face |
| google/siglip2-large-patch16-512 | 882.313.218 | no disponible | multilingüe | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-512 | no disponible | no disponible | multilingüe | apache-2.0 | Hugging Face |

El modelo trimmed ofrece un 27,81% menos de parámetros que el original de Google a cambio de perder cobertura multilingüe, quedando restringido al danés.

## Limitaciones y advertencias

- Rendimiento degradado fuera del danés: los tokens eliminados del vocabulario eran poco frecuentes en danés, por lo que el modelo puede fallar en otros idiomas.
- Riesgo de alucinación en clasificación: como todo modelo de clasificación zero-shot, puede asignar etiquetas incorrectas con alta confianza.
- Sin datos de benchmarks: no hay evidencia publicada de que el rendimiento se mantenga respecto al original en tareas concretas.
- Sesgos: no se dispone de información sobre sesgos del modelo base ni del proceso de trimming.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Google.
- Caveat de producción: el vocabulario recortado puede afectar a la tokenización de textos con caracteres especiales o préstamos lingüísticos en danés.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-large-patch16-512-dan-16384
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
