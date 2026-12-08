# MarBad/metaclip-2-worldwide-huge-378-eng-4096-coco-train

## Resumen

MarBad/metaclip-2-worldwide-huge-378-eng-4096-coco-train es un fine-tune del modelo MetaCLIP 2 worldwide huge (378 px) de Meta, en el que se ha aplicado una técnica de poda de vocabulario (vocabulary trimming). El autor, MarBad, ha reducido el vocabulario del tokenizador de texto del modelo base a los 4.096 tokens considerados más relevantes según el conjunto de datos COCO-train, manteniendo el resto de pesos idénticos a la versión original de Facebook. El resultado es un modelo de visión-lenguaje más ligero en su cabecera de embeddings de texto, lo que reduce el tamaño del repositorio y puede acelerar la inferencia en tareas de clasificación o recuperación con vocabulario cerrado.

El modelo base, MetaCLIP 2, es un modelo de alineación imagen-texto (estilo CLIP) entrenado por Meta con un enfoque de curación de datos a escala mundial. La variante "huge" con resolución 378 corresponde a una de las configuraciones de mayor tamaño de la familia, con cerca de 940 millones de parámetros en total según los pesos en safetensors. Este fine-tune no modifica la arquitectura ni el entrenamiento multimodal, sino únicamente el espacio de tokens de texto.

La relevancia de esta ficha es limitada pero concreta: es un artefacto experimental de poda de vocabulario, con 0 descargas y 0 likes en el momento de la consulta, y sin licencia ni idiomas declarados en la model card. No obstante, ilustra una técnica útil para reducir el coste de modelos de embeddings multimodales en despliegues con vocabulario controlado, como la clasificación de imágenes en dominios específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) basado en MetaCLIP 2 |
| Parametros totales | 940.315.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el vocabulario podado se orienta a inglés y COCO-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/metaclip-2-worldwide-huge-378, un transformer de doble torre (codificador de imagen y codificador de texto) entrenado con objetivos de contraste imagen-texto. La variante "huge" con entrada de 378 píxeles emplea un Vision Transformer de gran tamaño y un codificador de texto transformer; el total de parámetros reportado en safetensors es de 940.315.392, lo que incluye ambos torres y las proyecciones de alineación.

La modificación introducida por MarBad consiste en un vocabulary trimming: se conservan únicamente 4.096 tokens del vocabulario original, seleccionados como los más frecuentes o relevantes en el conjunto COCO-train. Según la model card, "les textes entièrement couverts par le vocabulaire donnent exactement les mêmes vecteurs que la base", es decir, para secuencias de texto cuyos tokens estén todos dentro del vocabulario podado, los embeddings resultantes son idénticos a los del modelo base. No se especifica si hubo reentrenamiento adicional, ajuste fino o RLHF; la model card indica que "le reste du modèle est identique à la base". No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset más allá de la referencia a COCO-train para la selección de vocabulario.

## Capacidades

- Generación de embeddings de imagen y de texto alineados en un espacio común (estilo CLIP), útiles para similitud imagen-texto.
- Clasificación zero-shot de imágenes mediante prompts de texto, siempre que los tokens empleados estén dentro de los 4.096 conservados.
- Recuperación imagen-texto y texto-imagen en dominios con vocabulario controlado.
- Extracción de características visuales para downstream tasks (detección, segmentación con cabeceras adicionales, etc.).
- Capacidades multilingües: no disponibles; el vocabulario podado se orienta a inglés y al dominio COCO.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento multi-paso, dado que es un modelo de embeddings y no un LLM generativo.
- Capacidades especiales: reducción del espacio de tokens de texto, lo que puede disminuir el uso de memoria en la torre de texto.

## Casos de uso

- Clasificación de imágenes en dominios cerrados: usar el modelo para obtener embeddings de imagen y compararlos con embeddings de texto de un conjunto fijo de etiquetas (por ejemplo, categorías COCO), aprovechando que el vocabulario podado cubre esos términos y que los vectores coinciden con los del modelo base para textos dentro del vocabulario.
- Búsqueda semántica de imágenes en catálogos: indexar embeddings visuales y consultar con descripciones textuales breves en inglés, con la ventaja de un tokenizador más pequeño que reduce el coste de la torre de texto.
- Filtrado y moderación de contenido visual: comparar embeddings de imágenes contra prompts de texto predefinidos para detectar categorías concretas, siempre que los prompts usen vocabulario cubierto.
- Etiquetado automático de datasets: generar pseudo-etiquetas para imágenes comparando su embedding con un conjunto cerrado de descripciones, útil en pipelines de curación de datos.
- Prototipado de sistemas de recuperación multimodal: al ser un artefacto ligero (3,8 GB) y con pesos safetensors, sirve para validar pipelines de embeddings antes de desplegar el modelo base completo.
- Investigación sobre poda de vocabulario: usar este modelo como referencia para estudiar el impacto del vocabulary trimming en la calidad de los embeddings y en el rendimiento de la inferencia.
- Despliegue en entornos con restricciones de memoria: la reducción del vocabulario de texto puede aliviar la presión de memoria en GPUs de gama media, aunque no se han publicado mediciones concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 940 millones de parámetros en fp32 el modelo ronda los 3,8 GB de pesos, por lo que en fp16 se estiman aproximadamente 1,9 GB solo para pesos, más activaciones y memoria del tokenizador.
- GPU recomendadas: no disponibles; por tamaño, cabría en GPUs consumer con al menos 6-8 GB de VRAM en fp16, como RTX 3060, RTX 4060 o superiores, aunque no hay validación publicada.
- Cabe en GPU consumer: probablemente sí en modelos con 8 GB o más, pero no confirmado por el autor.
- Opciones de despliegue: no documentadas; al ser safetensors y arquitectura MetaCLIP 2, podría cargarse con transformers si la arquitectura está soportada, pero no se especifica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-4096-coco-train | 940.315.392 | no disponible | no disponible | Hugging Face (0 descargas) |
| facebook/metaclip-2-worldwide-huge-378 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | no disponible en la informacion | 77 tokens de texto (tipico) | no disponible en la informacion | Hugging Face / OpenAI |
| SigLIP (Google) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a aspectos estructurales y de disponibilidad.

## Limitaciones y advertencias

- El vocabulario podado a 4.096 tokens implica que cualquier texto con tokens fuera de ese conjunto producirá embeddings distintos o degradados respecto al modelo base; la equivalencia exacta solo se garantiza para textos completamente cubiertos por el vocabulario.
- No hay licencia declarada en la model card, lo que impide confirmar si el uso comercial está permitido; se debe consultar la licencia del modelo base facebook/metaclip-2-worldwide-huge-378 antes de cualquier despliegue en producción.
- No se declaran idiomas soportados; el vocabulario está orientado a inglés y a COCO-train, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de sesgos heredados del modelo base y del conjunto COCO-train, que no está documentado en esta ficha.
- Riesgo de alucinación en tareas de captioning o generación: al ser un modelo de embeddings, no genera texto libre, pero las similitudes pueden ser engañosas fuera del dominio de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; es un artefacto experimental.
- No se documentan requisitos de hardware, cuantizaciones ni métodos de despliegue, lo que dificulta su uso en producción sin pruebas adicionales.
- La fecha de creación indicada (2026-12-08) es futura respecto a la información habitual disponible; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-4096-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
