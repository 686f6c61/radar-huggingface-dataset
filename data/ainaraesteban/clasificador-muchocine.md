# ainaraesteban/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning del modelo base mrm8488/electricidad-base-discriminator, un transformer de tipo ELECTRA de 109,8 millones de parámetros entrenado originalmente para la detección de tokens genuinos frente a generados. El autor, ainaraesteban, lo publica en Hugging Face con la etiqueta de pipeline text-classification y el tag generated_from_trainer, lo que indica que se ha producido con el Trainer de la librería transformers.

El modelo resuelve una tarea concreta de clasificación de textos, presumiblemente reseñas o contenidos relacionados con el portal Muchocine, aunque la model card no especifica el número de clases, las etiquetas ni la composición del dataset de entrenamiento (aparece como "None dataset"). Su relevancia es limitada a nivel general: se trata de un ajuste fino de un encoder pequeño y eficiente, adecuado para tareas de clasificación con requisitos de latencia bajos y hardware modesto.

La información pública disponible es escasa: no se declaran métricas formales en el model-index (la lista de resultados está vacía), no consta licencia, no se indican idiomas soportados explícitamente y no hay documentación sobre usos previstos. Los únicos datos verificables son el tamaño del repositorio (0,4 GB), el número de parámetros (109.854.725) y las métricas de validación reportadas durante el entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo base entrenado en castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en mrm8488/electricidad-base-discriminator, un ELECTRA base adaptado al castellano. ELECTRA emplea un esquema de preentrenamiento con dos redes: un generador que sustituye tokens y un discriminador que debe identificar cuáles son genuinos. En este caso, el discriminador es el que se ha ajustado para la tarea de clasificación de secuencias, sustituyendo la cabeza de detección de tokens por una cabeza de clasificación.

El fine-tuning se realizó durante 3 épocas con un learning rate de 5e-05, batch size de 64, scheduler lineal, semilla 42 y el optimizador AdamW en su variante fused (betas 0,9 y 0,999, epsilon 1e-08). Se reportan 654 pasos por época (1962 pasos totales) y la evolución de la pérdida de validación desde 0,0578 en la época 1 hasta 0,0138 en la época 3, con una accuracy de validación que pasa de 0,9874 a 0,9981. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación de texto: el pipeline text-classification permite asignar una etiqueta a una secuencia de entrada, presumiblemente relacionada con reseñas de cine.
- Comprensión del castellano: hereda del modelo base Electricidad el conocimiento del idioma español, aunque no se documenta explícitamente el conjunto de idiomas.
- Inferencia eficiente: al tratarse de un encoder de 109,8 millones de parámetros, la inferencia es rápida incluso en CPU.
- Integración con transformers: compatible con AutoModelForSequenceClassification y con el pipeline de Hugging Face.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere que puede desplegarse en la infraestructura de inferencia de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Clasificación de reseñas cinematográficas: el modelo puede etiquetar automáticamente reseñas de películas según su tono o categoría, aprovechando su ajuste sobre datos de Muchocine. Es adecuado por su bajo coste computacional y su especialización en el dominio.
- Moderación de comentarios en portales de cine: integrado en un pipeline de ingestión, permite filtrar o etiquetar comentarios de usuarios en tiempo real gracias a la baja latencia de un encoder de 110 millones de parámetros.
- Análisis de sentimiento en castellano: aunque la model card no especifica las etiquetas, un clasificador ajustado sobre reseñas puede emplearse para tareas de polaridad si las clases entrenadas lo permiten; conviene verificar el id2label antes de usarlo en producción.
- Enrutamiento de contenido: clasificar textos entrantes para dirigirlos al equipo o sección correspondiente en un CMS de contenido cinematográfico.
- Etiquetado de datasets: usar el modelo como anotador automático para preetiquetar grandes volúmenes de reseñas y reducir el trabajo manual de revisión.
- Prototipado rápido en investigación: servir como línea base de clasificación en castellano para experimentos académicos, dado su tamaño reducido y su compatibilidad con transformers.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de consumo, puede ejecutarse en contenedores pequeños o en el edge para tareas de clasificación puntuales.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados formales (lista de resultados vacía). Las únicas métricas disponibles son las de validación reportadas durante el entrenamiento:

| Epoca | Paso | Perdida de entrenamiento | Perdida de validacion | Accuracy |
|---|---|---|---|---|
| 1.0 | 654 | 0.6674 | 0.0578 | 0.9874 |
| 2.0 | 1308 | 0.0824 | 0.0227 | 0.9959 |
| 3.0 | 1962 | 0.0250 | 0.0138 | 0.9981 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La accuracy de 0,9981 corresponde al conjunto de evaluación del propio autor y no es comparable con benchmarks públicos sin conocer la composición y el equilibrio de clases del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB solo para pesos (109,8 M × 4 bytes), más activaciones y overhead; en fp16, alrededor de 0,22 GB. Cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para alto throughput, una T4, L4 o RTX 4090 son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline), Text Generation Inference no aplica por ser encoder; sí es compatible con Hugging Face Inference Endpoints, con servidores de clasificación basados en transformers y con exportación a ONNX para optimización.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ainaraesteban/clasificador-muchocine | 109,8 M | no disponible | Clasificacion de texto (castellano) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA (castellano) | no disponible | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | ~125 M | 512 tokens | Modelo base RoBERTa (castellano) | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría es limitada porque no se dispone de métricas públicas del modelo ni de detalles sobre las clases. Frente a los modelos base, clasificador-muchocine aporta una cabeza de clasificación ya entrenada, pero carece de la documentación y la validación externa que suelen acompañar a los modelos de referencia del ecosistema castellano.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset no especificado (probablemente reseñas de Muchocine), puede heredar sesgos de ese corpus.
- Riesgo de alucinación: bajo en sentido estricto, ya que es un clasificador y no genera texto; sin embargo, puede producir etiquetas erróneas con alta confianza en entradas fuera de distribución.
- Limitaciones de contexto o idioma: no se documenta la longitud máxima de secuencia ni los idiomas soportados; se asume castellano por el modelo base, pero no está confirmado.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de usarlo en producción.
- Dataset de entrenamiento no documentado: la model card indica "None dataset" y deja secciones como "Intended uses & limitations" sin completar, lo que dificulta evaluar la idoneidad del modelo.
- Métricas no verificables: la accuracy de 0,9981 no va acompañada de información sobre el conjunto de evaluación, el número de clases ni la distribución de etiquetas.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validación por parte de la comunidad.
- Caveat para producción: conviene inspeccionar la configuración (id2label, max_length) y realizar una evaluación propia antes de integrarlo en cualquier flujo crítico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ainaraesteban/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Documentación de transformers: https://huggingface.co/docs/transformers
