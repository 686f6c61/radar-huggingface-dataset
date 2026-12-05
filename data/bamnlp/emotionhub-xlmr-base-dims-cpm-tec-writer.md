# bamnlp/emotionhub-xlmr-base-dims-cpm-tec-writer

## Resumen

CPM-TEC (writer) es un modelo de clasificación de texto multietiqueta desarrollado por el grupo bamnlp, especializado en la predicción de dimensiones emocionales según el Component Process Model (CPM) de Scherer. Se construye mediante fine-tuning del modelo base FacebookAI/xlm-roberta-base y predice cinco componentes emocionales: cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo. Cada componente se devuelve como una probabilidad en el rango 0..1.

El modelo se ha entrenado exclusivamente sobre el corpus CPM-TEC (writer), descrito en el trabajo de Casel, Heindl y Klinger (2021) presentado en KONVENS, centrado en el reconocimiento de emociones bajo el marco del Component Process Model. La validación reportada por el autor alcanza un score agregado de 0,735 combinando la correlación de Pearson para las dimensiones valoradas y el macro-F1 para las dimensiones de tipo sí/no.

Se trata de un modelo de nicho, orientado a investigación en análisis emocional fino y a aplicaciones que requieran descomponer la emoción en componentes teóricamente fundamentados en lugar de etiquetas discretas. Su tamaño (278 millones de parámetros, 0,6 GB en safetensors) y su licencia CC BY 4.0 lo hacen accesible para experimentación, aunque su cobertura lingüística se limita al inglés y su corpus de entrenamiento es único.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación por tarea |
| Parámetros totales | 278.044.417 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa base; el ejemplo de uso trunca a 256) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder con 278 millones de parámetros y vocabulario multilingüe, aunque el fine-tuning se ha realizado únicamente sobre datos en inglés. Sobre la representación del primer token (hidden_states[-1][:, 0]) se aplican cabezas de salida independientes, una por cada tipo de valoración. Cada cabeza es un pequeño perceptrón con dropout (0,1), una capa lineal de tamaño hidden_size a hidden_size, activación Tanh, otro dropout (0,1) y una capa lineal final al número de dimensiones de la tarea. Las predicciones se pasan por una sigmoide para obtener valores en 0..1.

El entrenamiento se realizó exclusivamente sobre el corpus CPM-TEC (writer) de Casel, Heindl y Klinger (2021), con semilla 13. No se documenta en la información disponible el número de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica explícitamente que el modelo se entrenó "on one corpus only", lo que limita su generalización. Las cabezas se distribuyen en un archivo separado (heads.pt) y deben cargarse manualmente según el procedimiento indicado por el autor, ya que el modelo principal se carga como AutoModelForSequenceClassification.

## Capacidades

- Predicción multietiqueta de cinco componentes emocionales del Component Process Model: cognitive, neurophysiological, motivational, motor_expression y subjective_feeling.
- Cada componente se devuelve como probabilidad en el rango 0..1, permitiendo umbrales ajustables según la aplicación.
- Procesamiento de texto en inglés con truncamiento a 256 tokens en el ejemplo de referencia.
- Integración con la librería transformers y con text-embeddings-inference (endpoints_compatible).
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, visión, audio ni generación de texto: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés pese a la base XLM-RoBERTa.

## Casos de uso

- Análisis de diarios personales o narrativas autobiográficas: el modelo puede descomponer cada entrada en los cinco componentes emocionales del CPM, permitiendo estudiar la evolución del estado afectivo a lo largo del tiempo con una granularidad teórica mayor que las etiquetas discretas.
- Investigación en psicología afectiva computacional: útil para replicar o extender los experimentos de Casel et al. (2021) sobre el corpus CPM-TEC y comparar la descomposición emocional entre distintos corpus o poblaciones.
- Moderación de contenido con matiz emocional: permite detectar componentes como motivacional o neurofisiológico elevados en textos de usuarios para priorizar revisiones humanas, aunque su limitación a un único corpus exige validación previa en el dominio objetivo.
- Análisis de reseñas y feedback de producto: descomponer las opiniones en sentimiento subjetivo y expresión motora ayuda a distinguir entre quejas racionales (componente cognitivo) y reacciones viscerales.
- Etiquetado asistido para anotación humana: el modelo puede preanotar corpus emocionales con las cinco dimensiones, reduciendo el coste de anotación manual antes de la revisión por expertos.
- Sistemas de apoyo a la escritura terapéutica: integrado en una aplicación de journaling, el modelo puede ofrecer al usuario una lectura estructurada de sus emociones según el marco CPM, siempre como herramienta de reflexión y no de diagnóstico.
- Investigación en detección de emociones en textos narrativos cortos: el ejemplo de la model card (sueños, narrativa personal) sugiere su idoneidad para corpus de textos breves y expresivos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Score de validación agregado (Pearson r para dimensiones valoradas, macro-F1 para sí/no) | 0,735 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de clasificación y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (278 M parámetros × 4 bytes), más overhead de activaciones y cabezas auxiliares.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (procedimiento oficial con carga manual de heads.pt), text-embeddings-inference (endpoints_compatible), y servidores de inferencia compatibles con transformers.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder base, se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-cpm-tec-writer | 278 M | 512 | Clasificación multietiqueta de dimensiones CPM | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (no específico de emoción) | MIT | Hugging Face |
| Modelos de emoción discretos basados en RoBERTa (p. ej. j-hartmann/emotion-english-distilroberta-base) | ~82 M | 512 | Clasificación de emociones discretas (alegría, tristeza, etc.) | MIT/Apache | Hugging Face |

La comparación con modelos de emoción discreta es aproximada: CPM-TEC opera sobre dimensiones del Component Process Model, no sobre categorías discretas, por lo que no son directamente intercambiables. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (CPM-TEC writer), lo que limita la generalización a otros dominios, géneros o registros.
- Cobertura lingüística restringida al inglés, a pesar de que la base XLM-RoBERTa es multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones poco calibradas fuera de la distribución de entrenamiento.
- Las cabezas auxiliares (heads.pt) deben cargarse manualmente; un uso incorrecto del procedimiento puede producir predicciones erróneas sin aviso.
- Sesgos potenciales derivados del corpus de entrenamiento (posible sobrerrepresentación de cierto tipo de textos narrativos o expresivos).
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento según indica la model card.
- Validación reportada por el propio autor (0,735 agregado); no se han verificado de forma independiente.
- No apta para diagnóstico clínico ni para toma de decisiones automatizadas de alto riesgo sin supervisión humana.
- El número de descargas (2) y likes (0) sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-cpm-tec-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus de entrenamiento: Casel, Heindl, Klinger (2021). Emotion Recognition under Consideration of the Emotion Component Process Model. KONVENS. (referencia citada en la model card; sin URL directa en la información disponible)
- Sitio del autor: https://emotionanalysis.de (mencionado en la model card)
