# alphaedge-ai/siglip2-base-patch16-512-fin-16384

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-fin-16384` es una versión podada (trimmed) del codificador visión-lenguaje SigLIP 2 de Google, concretamente de `google/siglip2-base-patch16-512`, optimizada para el idioma finés mediante la reducción del vocabulario del tokenizador de texto de 256.000 a 16.384 tokens. El modelo lo publica el usuario `alphaedge-ai` y se apoya en la metodología de trimming descrita por Hugging Face, usando como corpus de minería `lbourdois/fineweb-2-trimming` (200.000 textos en finés).

El resultado es un modelo un 48,97% más pequeño en parámetros (191.798.786 frente a 375.823.874 del original) y con un vocabulario reducido un 93,60%, lo que se traduce en un repositorio de 0,8 GB y una huella de memoria notablemente inferior. Mantiene la arquitectura SigLIP 2 base con parches de 16x16 y resolución de 512 píxeles, y se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte para `sentence-transformers` y para la tarea de clasificación de imágenes zero-shot.

Su relevancia radica en que permite desplegar un codificador visión-lenguaje de calidad en entornos con recursos limitados para aplicaciones en finés, a costa de perder cobertura multilingüe: los tokens eliminados del vocabulario hacen que el modelo rinda peor en otros idiomas distintos del finés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje tipo transformer de doble torre), base con patch 16 y resolución 512 |
| Parametros totales | 191.798.786 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings; no se especifica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la cuantización dependería de la herramienta de despliegue) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google, un codificador visión-lenguaje de doble torre que proyecta imágenes y textos a un espacio de embeddings compartido, lo que permite calcular similitudes imagen-texto y realizar clasificación zero-shot. La variante base usa parches de 16x16 y procesa imágenes a 512 píxeles de resolución. El modelo original tiene 375.823.874 parámetros y un vocabulario de 256.000 tokens; esta versión podada reduce el vocabulario a 16.384 tokens, eliminando los tokens poco frecuentes en finés.

El proceso de trimming se apoya en la minería de vocabulario sobre 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` en finés, de modo que solo se conservan los tokens relevantes para ese idioma. No se ha realizado un reentrenamiento completo del modelo más allá del ajuste derivado de la reducción del vocabulario; la model card indica que el modelo podado debería comportarse de forma similar al original en finés, pero puede degradarse en otros idiomas. No se dispone de información sobre datos de entrenamiento originales de SigLIP 2, número de tokens vistos, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de imágenes zero-shot: permite etiquetar imágenes contra un conjunto de etiquetas candidatas en finés sin entrenamiento específico.
- Similitud imagen-texto: genera embeddings de imágenes y de textos en un espacio común para calcular similitudes (vía `sentence-transformers`).
- Búsqueda y recuperación multimodal: los embeddings permiten indexar y recuperar imágenes a partir de consultas textuales en finés.
- Procesamiento de imágenes a 512 píxeles con parches de 16x16.
- Soporte para la librería `sentence-transformers` y para el pipeline `zero-shot-image-classification` de Transformers.
- Capacidad multilingüe limitada: el vocabulario reducido está orientado al finés, por lo que el rendimiento en otros idiomas no está garantizado.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa ni audio.

## Casos de uso

- Clasificación automática de imágenes en finés: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en finés para categorizar imágenes de producto, contenidos o archivos sin necesidad de entrenar un clasificador específico.
- Búsqueda multimodal en catálogos: indexar un catálogo de imágenes mediante embeddings y permitir consultas en lenguaje natural en finés, devolviendo las imágenes más similares por similitud coseno.
- Moderación de contenido visual: clasificar imágenes frente a etiquetas de contenido no deseado en finés, aprovechando la reducción de memoria para desplegar en servidores modestos.
- Filtrado y organización de archivos multimedia: etiquetar automáticamente grandes volúmenes de imágenes en repositorios finlandeses para facilitar su organización y recuperación.
- Sistemas de recomendación visual: calcular similitudes entre imágenes y descripciones textuales para sugerir contenidos relacionados en aplicaciones orientadas al público finlandés.
- Despliegue en entornos con recursos limitados: al tener 191,8 millones de parámetros y un repositorio de 0,8 GB, es adecuado para inferencia en CPU o GPU consumer en aplicaciones de nicho en finés donde no se requiere cobertura multilingüe.
- Prototipado de aplicaciones visión-lenguaje en finés: usar los embeddings para experimentar con tareas de recuperación y clasificación antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 191,8 millones de parámetros en safetensors (aproximadamente 0,8 GB en el repositorio), la inferencia en precisión completa requeriría del orden de 1-2 GB de memoria, y menos con cuantización.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPU consumer como RTX 3060, RTX 4090 o superiores, así como en A100/H100 para despliegues de mayor volumen.
- Cabe en GPU consumer: sí, por su tamaño reducido (191,8 millones de parámetros).
- Opciones de despliegue: `sentence-transformers`, pipeline de Transformers (`zero-shot-image-classification`); no se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-fin-16384 | 191.798.786 | 16.384 | Finés | Apache 2.0 | Versión podada del SigLIP 2 base |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | Multilingüe | Apache 2.0 | Modelo original completo |
| Otros modelos SigLIP 2 podados | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El vocabulario reducido a 16.384 tokens está optimizado para finés; el rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens poco frecuentes en finés.
- La model card advierte de que el modelo podado "debería" comportarse de forma similar al original, pero no se aportan métricas que lo confirmen.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa del rendimiento real en tareas de clasificación o recuperación.
- Riesgo de sesgos y alucinación: no disponible en la información proporcionada; al ser un modelo de embeddings y clasificación, no genera texto, pero los sesgos del corpus de minería (`lbourdois/fineweb-2-trimming`) pueden reflejarse en los embeddings.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Al ser un modelo de codificación visión-lenguaje, no soporta generación de texto ni razonamiento multi-paso; su uso está limitado a tareas de similitud y clasificación.
- El modelo tiene pocas descargas (25) y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-fin-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
