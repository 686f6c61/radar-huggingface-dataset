# Juanitotk25/beto-conll2002-bs32

## Resumen

beto-conll2002-bs32 es un ajuste fino (fine-tuning) del modelo BERT en castellano `dccuchile/bert-base-spanish-wwm-cased` para la tarea de reconocimiento de entidades nombradas (NER) sobre el corpus conll2002. Lo publica el usuario Juanitotk25 en Hugging Face y está pensado como un modelo de etiquetado de secuencias (token-classification) para texto en español.

El modelo parte de la arquitectura BERT base (12 capas, atención completa bidireccional) con 109.267.209 parámetros totales y un repositorio de 0,4 GB en formato safetensors. Se entrenó durante 6 épocas con un batch size efectivo de 32 y un learning rate de 3e-05, seleccionando la época 5 como mejor checkpoint.

Su relevancia es acotada: se trata de un experimento de ajuste fino con métricas publicadas en test (F1 de 0,8795 y accuracy de 0,9861 con seqeval), útil como referencia para tareas de extracción de entidades en español, pero sin descargas ni validación comunitaria y sin licencia declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), base spanish-wwm-cased |
| Parámetros totales | 109.267.209 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite típicamente 512 tokens, no confirmado en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `dccuchile/bert-base-spanish-wwm-cased`, un BERT base entrenado con whole word masking y texto en castellano. La tarea es token-classification para NER, es decir, asignar una etiqueta BIO a cada token de la secuencia de entrada. La información disponible no detalla la composición del dataset más allá de que se usa conll2002, ni si hubo técnicas de regularización adicionales.

Los hiperparámetros declarados en la model card son: batch size efectivo de 32, 6 épocas de entrenamiento (mejor época: 5) y learning rate de 3e-05. No se especifica el optimizador, el scheduler, la longitud máxima de secuencia ni el número de tokens de entrenamiento. Tampoco se documenta ningún proceso de RLHF o DPO, algo esperable en un modelo encoder-only de etiquetado.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto en español, con etiquetas del esquema de conll2002.
- Etiquetado a nivel de token (token-classification) para secuencias de texto.
- Clasificación de entidades de tipo persona, organización, localización y otras categorías presentes en conll2002 (según el esquema del corpus, no detallado en la información).
- No soporta generación de texto: es un modelo encoder-only.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües limitadas al español según la etiqueta de idioma declarada.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Extracción de entidades en documentos administrativos: el modelo puede etiquetar nombres de personas y organizaciones en expedientes y formularios en castellano, aprovechando que fue ajustado específicamente sobre conll2002, un corpus de noticias en español.
- Enriquecimiento de metadatos en pipelines de noticias: permite identificar automáticamente entidades en titulares y cuerpos de artículo para alimentar índices de búsqueda o sistemas de recomendación.
- Anonimización previa a compartición de datos: detectar nombres de personas y organizaciones antes de publicar conjuntos de datos textuales, reduciendo el riesgo de exponer información identificable.
- Preprocesado para sistemas de extracción de relaciones: las etiquetas NER generadas sirven como entrada a módulos posteriores que construyen grafos de conocimiento o resuelven relaciones entre entidades.
- Búsqueda semántica con filtros por entidad: indexar documentos por las entidades detectadas para permitir consultas del tipo "documentos que mencionan a una organización concreta".
- Evaluación comparativa de NER en español: al publicar métricas de test con seqeval (F1 0,8795), sirve como línea base reproducible para comparar otros ajustes sobre conll2002.
- Moderación y análisis de contenido: identificar entidades mencionadas en comentarios o reseñas para tareas de análisis de sentimiento a nivel de entidad.

## Benchmarks y rendimiento

Métricas declaradas por el autor en el conjunto de test de conll2002, evaluadas con seqeval:

| Métrica | Valor |
|---|---|
| Precision | 0,8719 |
| Recall | 0,8873 |
| F1 | 0,8795 |
| Accuracy | 0,9861 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109 M de parámetros), más activaciones; en la práctica, menos de 2 GB para secuencias cortas.
- VRAM estimada en fp16: alrededor de 0,22 GB para pesos, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, RTX 4090 o RTX 3060 funcionan sin problema, aunque el modelo es pequeño y no aprovecha GPUs de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TGI, vLLM (soporte de encoder-only limitado), y conversión a otros formatos si se requiere.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-conll2002-bs32 | 109.267.209 | no disponible | NER español (conll2002) | no disponible | Hugging Face, 0 descargas |
| dccuchile/bert-base-spanish-wwm-cased | ~110 M | 512 tokens (típico BERT) | Modelo base en español | no disponible en la información | Hugging Face, ampliamente usado |
| Modelos NER en español sobre conll2002 | no disponible | no disponible | NER español | varía | Hugging Face |

La información disponible no permite comparar métricas con alternativas concretas; solo se conoce el resultado del propio modelo en test.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir permiso para uso comercial; es necesario contactar con el autor o verificar la licencia del modelo base.
- Cero descargas y cero likes: no hay validación externa ni evidencia de robustez en dominios distintos a conll2002.
- El modelo está ajustado sobre un corpus de noticias (conll2002); su rendimiento puede degradarse en dominios como texto clínico, legal o conversacional.
- Riesgo de alucinación bajo: al ser un modelo de etiquetado, no genera texto libre, pero puede asignar etiquetas incorrectas en entidades ambiguas o fuera del vocabulario del corpus.
- Sesgos potenciales heredados del corpus conll2002 y del modelo base, no documentados en la información disponible.
- Longitud de contexto no confirmada; si se usa con secuencias largas, habrá que truncar o dividir el texto.
- Sin soporte multilingüe más allá del español declarado.
- No hay información sobre el esquema exacto de etiquetas ni sobre el tokenizador más allá de la referencia al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanitotk25/beto-conll2002-bs32
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Corpus conll2002: no disponible en la información proporcionada
- Paper del modelo base BETO: no disponible en la información proporcionada
- Repositorio o demo: no disponible en la información proporcionada
