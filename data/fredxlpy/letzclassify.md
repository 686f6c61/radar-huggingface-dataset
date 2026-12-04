# fredxlpy/LETZClassify

## Resumen

LETZClassify es un modelo de clasificación de texto zero-shot para luxemburgués, desarrollado por Fred Philippy. Se trata de un fine-tuning de Qwen/Qwen3-Embedding-0.6B sobre el dataset LETZ v2.0, construido a partir del Lëtzebuerger Online Dictionnaire (LOD). El modelo resuelve el problema de clasificación temática en un idioma de bajos recursos donde no existen datasets de entrenamiento supervisados para cada tarea: basta con proporcionar una lista de etiquetas candidatas en luxemburgués y el modelo devuelve una probabilidad independiente para cada una.

La arquitectura subyacente es un transformer encoder de Qwen3 con 595.776.512 parámetros totales, adaptado como modelo de embeddings mediante Sentence Transformers. La innovación clave es el enfoque "Forget NLI, Use a Dictionary": en lugar de depender de modelos de inferencia de lenguaje natural (NLI) para zero-shot classification, utiliza pares etiqueta/texto extraídos de un diccionario. Cada etiqueta se inserta en una plantilla fija ("An dësem Beispill geet et em {label}.") y se codifica como documento, mientras que el texto se codifica como query con una instrucción de clasificación.

El modelo es relevante porque demuestra que es posible hacer clasificación temática multi-etiqueta en luxemburgués sin datos de entrenamiento específicos por tarea, con una licencia Apache 2.0 permisiva y un tamaño que cabe en GPU de consumo. La salida es multi-label por diseño (probabilidades independientes que no suman 1), lo que permite detectar textos con varios temas o ninguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3-Embedding-0.6B fine-tuned con Sentence Transformers) |
| Parametros totales | 595.776.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (los textos se truncan a 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Luxemburgues (lb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B, un transformer encoder de 0.6B parámetros, y se fine-tunea con la librería Sentence Transformers (requiere versión >= 6.0). El entrenamiento utiliza los tres subconjuntos de LETZ v2.0: LETZ-SYN, LETZ-WoT y LETZ-TOP. La función de pérdida es sigmoid (binary cross-entropy) aplicada a cada par texto/etiqueta de forma independiente, lo que produce un clasificador multi-label donde las probabilidades de cada etiqueta no están acopladas.

El mecanismo de inferencia es específico: el texto se codifica con `encode_query` (que añade una instrucción de clasificación) y cada etiqueta se inserta en la plantilla fija "An dësem Beispill geet et em {label}." y se codifica con `encode_document`. La similitud coseno resultante se transforma en probabilidad mediante una cabeza logística con dos parámetros fijos (SCALE = 35.9613, BIAS = -12.5985) almacenados en `classifier_head.json`. Los hiperparámetros de entrenamiento están en `letz_training_args.json` y el código en el repositorio github.com/fredxlpy/LETZ. El dataset LETZ se construyó a partir del LOD, publicado bajo CC0.

## Capacidades

- Clasificación de texto zero-shot: asigna probabilidades independientes a cualquier lista de etiquetas candidatas en luxemburgués sin necesidad de datos de entrenamiento por tarea.
- Clasificación multi-label: un texto puede recibir alta probabilidad en varias etiquetas simultáneamente (por ejemplo, deporte y política), o en ninguna si el tema no está entre las etiquetas.
- Etiquetas arbitrarias: las etiquetas se definen en tiempo de inferencia como sustantivos o sintagmas nominales cortos en luxemburgués; añadir o quitar etiquetas no altera las probabilidades de las demás.
- Reutilización de embeddings de etiquetas: al depender solo de las etiquetas, se calculan una vez y se reutilizan para muchos textos.
- Similitud semántica de frases: al ser un modelo Sentence Transformers, expone `encode_query`, `encode_document` y `similarity` para tareas de similitud textual.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings, no un modelo generativo.
- No soporta visión, audio ni modo thinking.
- No es un modelo NLI: no funciona con el pipeline `zero-shot-classification` de transformers.

## Casos de uso

- Clasificación temática de noticias en luxemburgués: dado un conjunto de artículos y una lista de temas (Sport, Politik, Wirtschaft, Kultur, Technologie), el modelo asigna probabilidades por tema y permite enrutar cada artículo a la sección correspondiente sin entrenar un clasificador específico.
- Moderación y etiquetado de contenido en foros o redes: clasificar mensajes en categorías temáticas definidas por el operador para organizar o filtrar contenido, aprovechando que las etiquetas se pueden cambiar en tiempo de inferencia.
- Organización de corpus y archivos documentales: etiquetar automáticamente documentos en luxemburgués por área temática para facilitar la búsqueda y el filtrado, calculando los embeddings de etiquetas una sola vez y reutilizándolos.
- Análisis de encuestas abiertas: procesar respuestas de texto libre en luxemburgués y detectar qué temas aparecen (vivienda, transporte, economía) mediante umbrales de probabilidad configurables.
- Detección de multi-temática: identificar textos que abordan varios temas a la vez (por ejemplo, un partido de fútbol con implicaciones políticas) usando umbrales por etiqueta en lugar de argmax.
- Filtrado de relevancia temática: descartar textos que no encajan en ninguna categoría predefinida, ya que el modelo asigna probabilidades bajas a todas las etiquetas cuando el tema no está presente.
- Pipeline de enriquecimiento de metadatos: integrar el modelo como paso de etiquetado en un ETL de contenido luxemburgués, generando metadatos temáticos multi-label para cada registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.2 GB en precisión completa (FP32, tamaño del repo), y alrededor de 0.6-0.7 GB en FP16/BF16. La cuantización a 8 bits reduciría el uso a unos 0.6 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, una A100 o H100 permite mayor throughput pero no es necesaria.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Sentence Transformers (Python), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` en el repo) y endpoints compatibles. No se documenta soporte para vLLM, llama.cpp u Ollama, ya que es un modelo de embeddings, no generativo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Enfoque | Licencia |
|---|---|---|---|---|---|
| LETZClassify | 595.776.512 | 512 tokens | Luxemburgués | Embeddings + plantilla de diccionario | Apache 2.0 |
| Qwen/Qwen3-Embedding-0.6B (base) | 595.776.512 | No disponible | Multilingüe | Embeddings generales | Apache 2.0 |
| Modelos NLI zero-shot (p. ej. basados en mDeBERTa) | Variable | Variable | Multilingüe | Inferencia de lenguaje natural | Variable |

La comparativa directa con alternativas de clasificación zero-shot para luxemburgués no está disponible en la información proporcionada. Frente a su modelo base Qwen3-Embedding-0.6B, LETZClassify añade la cabeza logística calibrada y la plantilla de etiquetas específica para luxemburgués, pero pierde generalidad multilingüe. Frente a enfoques NLI, el modelo del autor propone prescindir de NLI y usar el diccionario como fuente de pares etiqueta/texto, según el paper citado.

## Limitaciones y advertencias

- El modelo aprendió de frases de ejemplo de diccionario, que son cortas; puede ser menos preciso en textos largos o muy especializados.
- Cuando un texto cubre varios temas, no siempre detecta todos.
- Está pensado para temas; es débil en análisis de sentimiento.
- Los textos se truncan a 512 tokens, por lo que se pierde información en documentos largos.
- No es un modelo NLI y no funciona con el pipeline `zero-shot-classification` de transformers.
- Las probabilidades de las etiquetas son independientes y no suman 1; hay que interpretarlas con umbrales, no como una distribución.
- Solo soporta luxemburgués; no es multilingüe.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede asignar probabilidades engañosas a etiquetas mal formuladas o fuera de la plantilla de entrenamiento.
- La licencia Apache 2.0 permite uso comercial; el dataset LETZ deriva del LOD, publicado bajo CC0.
- El modelo tiene muy poca adopción (17 descargas, 0 likes en el momento de la consulta), por lo que no hay validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fredxlpy/LETZClassify
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Dataset LETZ: https://huggingface.co/datasets/fredxlpy/LETZ
- Repositorio de código: https://github.com/fredxlpy/LETZ
- Código de entrenamiento: https://github.com/fredxlpy/LETZ/blob/main/train.py
- Paper (SIGUL 2024): https://aclanthology.org/2024.sigul-1.13/
- Lëtzebuerger Online Dictionnaire (LOD): https://lod.lu
- Licencia CC0: https://creativecommons.org/publicdomain/zero/1.0/
