# idoschw3/FlertDate

## Resumen

FlertDate es un modelo de reconocimiento de entidades nombradas (NER) en inglés basado en la arquitectura FLERT (document-level features for NER) y desarrollado por el usuario idoschw3. Se construye mediante un ajuste fino del modelo preentrenado flair/ner-english-large, al que se le añade una quinta categoría de entidad, DATE, ausente en el modelo original de cuatro etiquetas (PER, ORG, LOC, MISC). El modelo se distribuye a través del framework Flair NLP y está pensado para la extracción de entidades en textos ingleses.

El modelo se entrenó y evaluó principalmente sobre un corpus centrado en el conflicto Rusia-Ucrania, con anotación manual revisada. Aunque el autor lo presenta como un modelo de propósito general para NER en inglés, no se ha evaluado sistemáticamente su comportamiento en otros dominios. La relevancia actual reside en la incorporación de la etiqueta DATE dentro de un pipeline NER ya existente, lo que permite extraer expresiones temporales junto con personas, organizaciones, lugares y miscelánea en una sola pasada.

El repositorio ocupa 2,3 GB y contiene el checkpoint `pytorch_model.bin`, correspondiente al modelo final de la segunda etapa de entrenamiento. La licencia es Apache 2.0 y el modelo se carga con la librería Flair, funcionando tanto en CPU como en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FLERT (transformer con features a nivel de documento) sobre Flair SequenceTagger |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento a nivel de documento segun convenciones de Flair) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`), cargable con Flair |

## Arquitectura y entrenamiento

FlertDate se basa en FLERT, una arquitectura de NER que incorpora características a nivel de documento para mejorar la desambiguación de entidades en función del contexto global del texto. El modelo parte de flair/ner-english-large, un tagger de secuencias de Flair preentrenado para cuatro categorías, y se somete a dos etapas de ajuste fino. La primera etapa extiende la clasificación a cinco etiquetas añadiendo DATE; la segunda refina las anotaciones con datos revisados manualmente, prestando atención a los límites de entidad, la consistencia de clasificación y la anotación plana (sin solapamientos).

La segunda etapa de entrenamiento utilizó 1.022 párrafos de entrenamiento y 272 de validación, con separación a nivel de artículo entre ambos conjuntos. Se empleó una tasa de aprendizaje de 5 × 10⁻⁶, tamaño de lote de 4, un máximo de 20 épocas y parada temprana tras 15 épocas. El checkpoint publicado es `final-model.pt` de la segunda etapa, renombrado a `pytorch_model.bin`. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; el ajuste es supervisado sobre anotaciones NER.

## Capacidades

- Reconocimiento de entidades nombradas en inglés con cinco categorías: PER (personas), ORG (organizaciones e instituciones), LOC (ubicaciones geográficas), MISC (otras entidades, incluidos eventos y nacionalidades) y DATE (fechas y expresiones temporales).
- Extracción de expresiones temporales (DATE) como categoría adicional respecto al modelo base de cuatro etiquetas.
- Procesamiento a nivel de documento mediante las convenciones de contexto de Flair, lo que permite mantener contexto entre oraciones relacionadas.
- Inferencia en CPU y GPU con el mismo checkpoint, sin necesidad de versiones separadas.
- No soporta tool calling ni function calling: es un modelo de etiquetado de tokens (token-classification), no un modelo generativo.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Extracción de entidades en noticias y artículos: el modelo identifica personas, organizaciones, lugares, miscelánea y fechas en textos periodísticos, lo que facilita la construcción de índices temáticos y la trazabilidad de eventos con sus fechas asociadas.
- Monitorización de conflictos y análisis geopolítico: dado su entrenamiento sobre textos del conflicto Rusia-Ucrania, resulta adecuado para pipelines que extraigan actores, ubicaciones y fechas de partes de conflicto, alimentando bases de datos de eventos.
- Enriquecimiento de corpus para investigación: permite anotar automáticamente grandes volúmenes de texto en inglés con cinco categorías, reduciendo el esfuerzo de anotación manual previo a estudios de humanidades o ciencias sociales.
- Construcción de líneas temporales automáticas: la etiqueta DATE permite ordenar cronológicamente eventos extraídos de documentos, útil en resúmenes históricos o seguimiento de noticias.
- Preprocesamiento para sistemas de recuperación de información: las entidades extraídas pueden indexarse para búsquedas filtradas por persona, organización, lugar o fecha en motores de búsqueda documental.
- Anonimización y control de privacidad: la detección de PER y ORG permite localizar datos personales o corporativos en textos antes de su publicación o compartición.
- Análisis de documentos legales o administrativos en inglés: la extracción de fechas y organizaciones facilita la clasificación y el resumen de contratos o expedientes.

## Benchmarks y rendimiento

Evaluación en validación (272 párrafos, 2.018 entidades anotadas, coincidencia exacta de límites y etiqueta):

| Metrica | FlertDate anterior | FlertDate |
|---|---:|---:|
| Micro-F1 (5 etiquetas) | 83,00 % | 84,14 % |

Evaluación manual en conjunto retenido (100 párrafos, 675 entidades de referencia):

| Metrica | FLERT original | FlertDate |
|---|---:|---:|
| Precision (4 etiquetas) | 86,88 % | 92,23 % |
| Recall (4 etiquetas) | 91,88 % | 90,36 % |
| Micro-F1 (4 etiquetas) | 89,31 % | 91,28 % |
| Micro-F1 (5 etiquetas) | no disponible | 90,84 % |
| F1 DATE | no disponible | 87,65 % |

La comparación de cuatro etiquetas incluye PER, ORG, LOC y MISC; DATE se evalúa por separado porque el modelo FLERT original no soporta esa categoría. Todas las puntuaciones usan coincidencia estricta de span y etiqueta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 2,3 GB, por lo que el checkpoint completo requiere al menos ese espacio en memoria.
- GPU recomendadas: no especificadas por el autor; al ser un modelo basado en Flair, puede ejecutarse en GPU consumer como RTX 3090 o RTX 4090, así como en A100 o H100 para lotes grandes.
- Cabe en GPU consumer: sí, el checkpoint de 2,3 GB es compatible con GPUs consumer con suficiente VRAM (por encima de 4 GB en la práctica).
- Opciones de despliegue: Flair NLP (carga mediante `SequenceTagger.load`), con inferencia en CPU o GPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de etiquetado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Etiquetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlertDate | no disponible | no disponible (documento) | PER, ORG, LOC, MISC, DATE | Apache 2.0 | Hugging Face (Flair) |
| flair/ner-english-large | no disponible | no disponible (documento) | PER, ORG, LOC, MISC | no disponible en la informacion | Hugging Face (Flair) |
| FLERT original (Schweter y Akbik, 2020) | no disponible | no disponible (documento) | PER, ORG, LOC, MISC | no disponible en la informacion | Paper y código en Flair |

La comparación directa con otros modelos NER de la misma categoría (por ejemplo, spaCy o Stanza) no está disponible en la información proporcionada. La principal diferencia frente al modelo base es la incorporación de la etiqueta DATE y una mejora de Micro-F1 de 4 etiquetas de 89,31 % a 91,28 % en el conjunto de evaluación manual.

## Limitaciones y advertencias

- Generalización de dominio limitada: el modelo se ajustó y evaluó principalmente sobre textos del conflicto Rusia-Ucrania; su rendimiento en otros dominios no se ha evaluado sistemáticamente.
- Riesgo de sesgo hacia el vocabulario y las entidades presentes en el corpus de entrenamiento, lo que puede reducir la cobertura en textos de otras temáticas.
- Riesgo de alucinación de entidades: como todo modelo NER, puede generar falsos positivos en límites de entidad o clasificaciones incorrectas, especialmente en textos alejados del dominio de entrenamiento.
- Limitación de idioma: solo inglés; no se ha validado su uso en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de flair/ner-english-large y de FLERT, cuyas condiciones deben respetarse; el autor indica que no es una versión oficial de FLERT ni de Flair.
- Caveat para producción: el modelo no es generativo ni soporta tool calling; debe integrarse en pipelines de etiquetado de tokens y validarse con datos propios antes de desplegarlo en dominios distintos al de entrenamiento.
- El tamaño del repositorio (2,3 GB) y la dependencia de Flair pueden complicar despliegues ligeros en entornos con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idoschw3/FlertDate
- Modelo base: https://huggingface.co/flair/ner-english-large
- Paper FLERT (Schweter y Akbik, 2020): https://arxiv.org/abs/2011.06993
- Paper FLAIR (Akbik et al., 2019): https://aclanthology.org/N19-4010/
- Repositorio Flair NLP: https://github.com/flairNLP/flair
