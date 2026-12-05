# bamnlp/emotionhub-deberta-v3-base-dims-appraisal-enisear-writer

## Resumen

El modelo `emotionhub-deberta-v3-base-dims-appraisal-enisear-writer` es un clasificador de texto multietiqueta desarrollado por el grupo bamnlp, orientado al análisis de emociones y dimensiones de appraisal (valoración cognitiva) en textos en inglés. Se construye mediante fine-tuning de `microsoft/deberta-v3-base` sobre el corpus Appraisal-enISEAR (writer) de Hofmann, Troiano, Sassenberg y Klinger (COLING, 2020), que anota textos con categorías emocionales y con las siete dimensiones de la teoría de Smith y Ellsworth.

El modelo resuelve dos tareas simultáneas: por un lado, clasifica seis categorías emocionales (anger, disgust, fear, joy, sadness, shame_guilt) mediante sigmoide y umbrales específicos definidos en `card.json`; por otro, predice siete dimensiones de appraisal (attention, certainty, effort, pleasant, responsibility, control, circumstance) en el rango 0..1, remapeadas desde la escala original 0 a 3. Las predicciones de appraisal se generan mediante cabezas lineales adicionales (`heads.pt`) aplicadas sobre el estado oculto del primer token.

Con 184 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto y desplegable en hardware modesto. Su relevancia radica en la combinación de clasificación emocional categórica con dimensiones de appraisal, un enfoque poco frecuente en modelos abiertos que permite análisis psicolingüísticos más matizados que la simple detección de emociones básicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabezas de clasificación lineales adicionales |
| Parámetros totales | 184.426.758 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card usa truncación a 256 tokens en el ejemplo) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no especificada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, más `heads.pt` (PyTorch) y `card.json` (metadatos y umbrales) |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa-v3-base, un transformer encoder con atención desenredada (disentangled attention) y embeddings de posición relativos. Sobre este backbone se añaden dos tipos de salida: una cabeza de clasificación de secuencia estándar para las seis categorías emocionales y, de forma separada, pequeñas cabezas lineales (`heads.pt`) para cada tarea de appraisal. Cada cabeza consiste en un `Sequential` con dropout, una capa lineal de tamaño `hidden_size`, activación tanh, otro dropout y una capa lineal final con tantas salidas como dimensiones tenga la tarea. Las predicciones de appraisal se calculan sobre el estado oculto del primer token de la última capa, y se aplica sigmoide para llevar los valores a 0..1.

El entrenamiento se realizó exclusivamente sobre el corpus Appraisal-enISEAR (writer), con semilla 13. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de clasificación). La validación reportada por el autor es de 0,767 para el esquema smith-ellsworth-7, combinando Pearson r para dimensiones valoradas y macro-F1 para las binarias. No se detalla el proceso de ajuste fino ni hiperparámetros.

## Capacidades

- Clasificación multietiqueta de seis emociones: anger, disgust, fear, joy, sadness y shame_guilt, con umbrales específicos por categoría definidos en `card.json`.
- Predicción de siete dimensiones de appraisal según el esquema Smith-Ellsworth: attention, certainty, effort, pleasant, responsibility, control y circumstance, en escala 0..1.
- Análisis textual en inglés, orientado a textos cortos (el ejemplo usa truncación a 256 tokens).
- Salida probabilística interpretable: sigmoide sobre logits para emociones y valores normalizados para appraisals.
- No soporta tool calling ni function calling (es un modelo de clasificación, no generativo).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento emocional fino en reseñas o redes sociales: el modelo permite ir más allá de positivo/negativo y detectar combinaciones de emociones como shame_guilt o disgust, útiles para moderación de contenido y estudios de opinión.
- Investigación en psicolingüística: las dimensiones de appraisal (control, responsibility, certainty) permiten estudiar cómo los hablantes atribuyen agencia y certidumbre en textos, algo relevante en estudios de narrativa y análisis del discurso.
- Detección de riesgo en salud mental (con cautela): la combinación de sadness, shame_guilt y baja dimensión pleasant puede servir como señal auxiliar en sistemas de triaje, siempre con supervisión humana y validación clínica.
- Análisis de experiencias de cliente: clasificar tickets o encuestas según emociones y dimensiones de control/responsabilidad para priorizar casos de frustración o indefensión.
- Etiquetado asistido de corpus anotados: el modelo puede preanotar datasets de appraisal para revisión humana, acelerando proyectos de anotación en ciencias sociales computacionales.
- Monitorización de comunidades online: detección de picos de anger o fear en foros y canales, con la dimensión circumstance para distinguir emociones atribuidas a causas externas.
- Análisis literario o de guiones: caracterización emocional de personajes o narradores mediante las dimensiones de appraisal y las categorías emocionales.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validación scheme:smith-ellsworth-7 (Pearson r para dimensiones valoradas, macro-F1 para binarias) | 0,767 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de clasificación y no de generación. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos (184 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 2 GB.
- En fp16: aproximadamente 0,37 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, incluidas RTX 3060, RTX 4090, T4, A100 o H100; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer sin problema, incluso en modelos de gama baja.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (según tags), endpoints compatibles; no se menciona soporte nativo para vLLM, llama.cpp u Ollama (no aplica a modelos encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un encoder de 184 M de parámetros, se espera latencia de milisegundos por lote en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-appraisal-enisear-writer | 184 M | no disponible | Clasificación emocional + appraisal | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (otros modelos de la familia) | ~184 M | no disponible | Clasificación emocional | CC BY 4.0 | Hugging Face (presumible) |
| microsoft/deberta-v3-base | 184 M | 512 tokens (típico en DeBERTa-v3) | Modelo base (MLM) | MIT | Hugging Face |
| Modelos tipo RoBERTa-base fine-tuned para emoción (p. ej. j-hartmann/emotion-english-distilroberta-base) | ~82 M | 512 tokens | Clasificación emocional (7 clases) | MIT/Apache según variante | Hugging Face |

La comparativa con alternativas específicas de appraisal no está disponible en la información proporcionada. El modelo se distingue por incluir dimensiones de appraisal además de categorías emocionales, algo que los clasificadores emocionales estándar no ofrecen.

## Limitaciones y advertencias

- Entrenado únicamente con el corpus Appraisal-enISEAR (writer), lo que limita la generalización a otros dominios y estilos de escritura.
- Solo soporta inglés; no se ha validado en otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas en textos fuera de distribución.
- Sesgos potenciales derivados del corpus de entrenamiento (posible sobrerrepresentación de ciertos temas o demografías), no documentados por el autor.
- Los umbrales de las categorías emocionales están fijados en `card.json` y pueden no ser óptimos para todos los dominios; se recomienda calibrarlos.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento.
- El uso en contextos de salud mental requiere validación clínica adicional y supervisión humana; no debe usarse como herramienta diagnóstica autónoma.
- El proceso de carga requiere descargar y aplicar manualmente `heads.pt`, lo que añade complejidad frente a un `pipeline` estándar.
- No se documentan hiperparámetros de entrenamiento ni tamaño del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-appraisal-enisear-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus: Hofmann, Troiano, Sassenberg, Klinger (2020). Appraisal Theories for Emotion Classification in Text. COLING. (no se proporciona URL directa en la información disponible)
- Sitio del proyecto: emotionanalysis.de (mencionado en la model card)
