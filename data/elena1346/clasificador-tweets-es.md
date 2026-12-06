# elena1346/clasificador-tweets-es

## Resumen

clasificador-tweets-es es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning del modelo base mrm8488/electricidad-base-discriminator, un ELECTRA de dominio castellano. Lo desarrolla la usuaria elena1346 y su propósito declarado es el análisis de sentimiento en tuits en español, entrenado en el marco de un curso de Machine Learning. El modelo se distribuye a través de Hugging Face con la librería transformers y pesos en formato safetensors.

El modelo parte de una arquitectura ELECTRA de tipo base con aproximadamente 110 millones de parámetros y una ventana de contexto limitada a la longitud máxima de secuencia del tokenizador del modelo base (no documentada explícitamente en la información disponible, habitualmente 512 tokens en esta familia). La tarea es clasificación de secuencias, por lo que la salida es una etiqueta de sentimiento por cada entrada de texto, no texto generativo.

Su relevancia es limitada: se trata de un experimento académico con una accuracy de validación de 0,6517, sin métricas adicionales, sin licencia declarada y sin descargas ni interacciones en el momento de la consulta. Resulta útil como referencia de fine-tuning sobre ELECTRA castellano, pero no está pensado ni validado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.853.187 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por el tokenizador del modelo base, habitualmente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en float32/float16; no se documentan variantes GGUF, ONNX u otras) |
| Idiomas soportados | es (castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | text-classification (clasificación de secuencias) |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Etiquetas | transformers, safetensors, electra, text-classification, classification, generated_from_trainer, es, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo es un ELECTRA base: un transformer encoder entrenado con el objetivo de detección de tokens reemplazados (replaced token detection), en lugar del enmascaramiento clásico de BERT. Sobre ese checkpoint castellano (electricidad-base-discriminator) se añade una cabeza de clasificación de secuencias y se realiza un fine-tuning supervisado para la tarea de sentimiento. No se trata de un modelo generativo ni de un modelo con modo de razonamiento.

El conjunto de datos de entrenamiento es mteb/tweet_sentiment_multilingual, la porción en castellano de tuits etiquetados por sentimiento. Los hiperparámetros documentados son: learning rate 5e-05, batch de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-08), scheduler lineal y 3 épocas completas (345 pasos). El entrenamiento se ejecutó con Transformers 5.26.0, PyTorch 2.14.1+cpu, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo técnicas de regularización adicionales.

## Capacidades

- Clasificación de sentimiento en textos cortos en castellano (tuits y mensajes similares).
- Salida de una etiqueta por secuencia de entrada; no genera texto libre.
- Soporte multilingüe limitado al castellano según la model card.
- No documenta soporte de tool calling ni function calling.
- No documenta capacidades de agente ni razonamiento multi-paso.
- No documenta visión, audio ni modo de pensamiento.
- Capacidad de clasificación de secuencias genérica: al ser un modelo de clasificación fine-tuneado, puede reutilizarse para otras taxonomías solo mediante nuevo fine-tuning.

## Casos de uso

- Análisis de sentimiento en redes sociales: clasificar tuits en castellano en positivo, negativo o neutro para monitorización de marca, aprovechando que el fine-tuning se hizo sobre el corpus mteb/tweet_sentiment_multilingual.
- Investigación académica en procesamiento del lenguaje natural: servir como línea base reproducible para comparar fine-tunings de ELECTRA castellano en tareas de clasificación de textos cortos.
- Filtrado de comentarios en foros y comunidades: etiquetar automáticamente comentarios de baja calidad o de tono negativo para moderación asistida, con revisión humana dado el rendimiento moderado del modelo.
- Prototipado rápido de pipelines de clasificación: al ser un modelo pequeño (110 M de parámetros, 0,4 GB), permite iterar en local sin infraestructura GPU dedicada.
- Enseñanza de fine-tuning con transformers: ejemplo completo y documentado de entrenamiento con Trainer, útil en cursos y talleres.
- Extracción de señal de sentimiento en encuestas abiertas: procesar respuestas cortas en castellano para agregar tendencias, siempre con validación previa sobre el dominio concreto.

## Benchmarks y rendimiento

Los únicos resultados declarados por el autor son los de validación durante el entrenamiento. El model-index oficial no contiene resultados adicionales.

| Metrica | Valor |
|---|---|
| Loss de validacion (epoca 1) | 0,9063 |
| Accuracy de validacion (epoca 1) | 0,5575 |
| Loss de validacion (epoca 2) | 0,8339 |
| Accuracy de validacion (epoca 2) | 0,6598 |
| Loss de validacion (epoca 3) | 0,8592 |
| Accuracy de validacion (epoca 3) | 0,6517 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. No se dispone de comparación con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para 110 M de parámetros; en la práctica cabe en CPU sin problema.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 o superior, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, con amplio margen, incluidas GPUs de gama baja y portátiles.
- Opciones de despliegue: transformers con pipeline de text-classification, TorchServe, FastAPI con transformers, o exportación a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por secuencia en CPU y throughput alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-tweets-es | 109,8 M | no disponible | Clasificacion de sentimiento en es | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA en es | no disponible en esta ficha | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ~110 M | 512 tokens | Modelo base BERT en es | no disponible en esta ficha | Hugging Face |
| pysentimiento/robertuito-sentiment-analysis | ~110 M | 128 tokens (RoBERTa base) | Analisis de sentimiento en es | no disponible en esta ficha | Hugging Face |

La comparación con alternativas de la misma categoría se limita a la arquitectura y el tamaño; no se dispone de métricas comparables publicadas para este modelo frente a las alternativas citadas. Cualquier comparación de rendimiento requeriría evaluar los modelos sobre el mismo conjunto de test.

## Limitaciones y advertencias

- Rendimiento moderado: accuracy de validación de 0,6517 en la última época, con una loss que no mejora de forma monotónica; el modelo no está validado más allá de ese conjunto.
- Dataset de entrenamiento no documentado en detalle: solo se indica mteb/tweet_sentiment_multilingual, sin número de ejemplos ni distribución de clases.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; la model card indica uso académico.
- Sesgos potenciales: al entrenarse sobre tuits, puede heredar sesgos de género, origen o ideología presentes en el corpus, y su rendimiento puede degradarse fuera del registro informal de Twitter.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o irónicos.
- Limitación de idioma: solo castellano; no se documenta comportamiento en otras lenguas ni en variantes dialectales.
- Limitación de longitud: textos largos deben truncarse a la longitud máxima del tokenizador del modelo base, lo que puede perder información.
- Sin mantenimiento aparente: cero descargas y cero likes en el momento de la consulta; no hay garantía de soporte ni actualizaciones.
- No apto como componente crítico en producción sin una evaluación propia sobre el dominio objetivo y sin revisión humana en decisiones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elena1346/clasificador-tweets-es
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/mteb/tweet_sentiment_multilingual
