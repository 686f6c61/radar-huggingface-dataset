# Jeanievas/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en español obtenido mediante fine-tuning supervisado de mrm8488/electricidad-base-discriminator, un transformer de tipo ELECTRA preentrenado en castellano. Lo desarrolla el usuario Jeanievas y su tarea concreta es asignar una valoración de 1 a 5 estrellas a reseñas de películas escritas en español, es decir, convertir texto libre en una etiqueta ordinal de satisfacción.

El modelo parte de una arquitectura ELECTRA base con 109.854.725 parámetros totales, un tamaño manejable que permite desplegarlo en hardware modesto. Se ha entrenado sobre el dataset rubrix/frases_muchocine durante 3 épocas con un batch size de 64 y una tasa de aprendizaje de 5e-05, alcanzando una accuracy de 0,9977 y una pérdida de validación de 0,0130 en el conjunto de evaluación.

Su relevancia es acotada pero práctica: cubre un caso de uso muy específico (análisis de sentimiento granular en reseñas cinematográficas en español) con un coste computacional bajo. No es un modelo generativo ni un asistente conversacional, sino un clasificador discriminativo pensado para integrarse en pipelines de procesamiento de reseñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ELECTRA, una arquitectura de transformer encoder en la que el preentrenamiento sustituye la predicción de tokens enmascarados por una tarea de detección de tokens reemplazados (replaced token detection), lo que suele ofrecer buena eficiencia computacional para el tamaño del modelo. Sobre esta base, el autor aplica un fine-tuning de clasificación con una cabeza de clasificación de 5 clases (una por cada nivel de estrellas).

El entrenamiento se realizó durante 3 épocas con el dataset rubrix/frases_muchocine, con un total de 1962 pasos globales, batch size de 64, optimizador AdamW con betas (0,9; 0,999), scheduler lineal y semilla 42. La pérdida de entrenamiento final fue de 0,2062 y el runtime total de 1867 segundos a 67,2 muestras por segundo. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo técnicas de regularización adicionales más allá del fine-tuning estándar.

## Capacidades

- Clasificación de texto en español: asigna una etiqueta de 1 a 5 estrellas a reseñas de películas.
- Análisis de sentimiento granular: distingue entre valoraciones negativas, neutras y positivas con cinco niveles.
- Procesamiento de reseñas cinematográficas: entrenado específicamente sobre el dominio de críticas de cine.
- Inferencia rápida y ligera: al ser un modelo base de 110M de parámetros, es adecuado para entornos con recursos limitados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.
- Capacidad multilingüe limitada al español según la model card.

## Casos de uso

- Moderación y análisis de reseñas en plataformas de cine: el modelo puede procesar automáticamente las reseñas enviadas por usuarios y asignarles una puntuación de estrellas, lo que permite agregar valoraciones y detectar reseñas con sentimiento negativo de forma masiva.
- Generación automática de ratings en bases de datos: para plataformas que reciben reseñas en texto libre y necesitan poblar un campo de valoración numérica sin intervención manual.
- Análisis de sentimiento en estudios de mercado: procesar grandes volúmenes de críticas cinematográficas para extraer la distribución de opiniones sobre estrenos.
- Filtrado y priorización de reseñas: clasificar reseñas por estrellas para que los equipos de atención al cliente prioricen las de 1-2 estrellas.
- Enriquecimiento de datasets: etiquetar automáticamente corpus de reseñas no anotadas para entrenar otros modelos o para análisis estadístico.
- Integración en pipelines de NLP con Transformers: al ser compatible con la librería transformers y con endpoints, se puede desplegar como servicio de clasificación en una API REST o en un flujo de procesamiento por lotes.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes (conjunto de evaluación del dataset rubrix/frases_muchocine):

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0,0130 |
| Accuracy | 0,9977 |
| Loss (entrenamiento, época 3) | 0,0302 |
| Accuracy (validación, época 2) | 0,9962 |
| Accuracy (validación, época 1) | 0,9707 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 para los 110M de parámetros; en FP16 alrededor de 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100, H100). Para inferencia por lotes se recomienda al menos 4 GB.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU con latencia aceptable.
- Opciones de despliegue: transformers (Pipeline de text-classification), vLLM no aplica para clasificación, llama.cpp no soporta ELECTRA de forma nativa, TGI (Text Generation Inference) no aplica, ONNX Runtime y TorchScript son alternativas viables.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera un throughput alto (cientos de muestras por segundo en GPU moderna) y latencia de milisegundos por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeanievas/clasificador-muchocine | 109,8M | no disponible | Clasificación de reseñas 1-5 estrellas (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110M | 512 tokens (típico en ELECTRA base) | Modelo base ELECTRA en español | no disponible | Hugging Face |
| BERT-base-multilingual-cased | 178M | 512 tokens | Clasificación y NLU multilingüe | Apache 2.0 | Hugging Face |
| roberta-base-bne | 125M | 512 tokens | Modelo base en español (RoBERTa) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos base de tamaño similar, ya que no se dispone de información sobre otros clasificadores específicos de reseñas cinematográficas en español con los que comparar directamente. El modelo destaca por su especialización y su accuracy reportada, pero carece de licencia declarada, lo que limita su uso comercial sin aclaración previa.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre un dataset específico de reseñas de Muchocine, puede heredar sesgos de ese corpus (tipo de películas, vocabulario, distribución de valoraciones).
- Riesgo de alucinación: bajo en sentido estricto (es un clasificador, no genera texto), pero puede asignar etiquetas incorrectas en reseñas ambiguas, irónicas o fuera de dominio.
- Limitaciones de contexto: no se especifica la longitud máxima de entrada; al derivar de ELECTRA base, es probable que esté limitado a 512 tokens, por lo que reseñas muy largas podrían truncarse.
- Limitaciones de idioma: solo se declara español; su rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial. Es imprescindible contactar con el autor antes de usarlo en producción.
- Caveat de producción: la accuracy de 0,9977 se ha medido sobre el conjunto de evaluación del mismo dataset de entrenamiento; el rendimiento en datos reales fuera de distribución puede ser inferior. Se recomienda validar con un conjunto propio antes de desplegar.
- El modelo tiene muy pocas descargas (19) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jeanievas/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset: https://huggingface.co/datasets/rubrix/frases_muchocine
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
