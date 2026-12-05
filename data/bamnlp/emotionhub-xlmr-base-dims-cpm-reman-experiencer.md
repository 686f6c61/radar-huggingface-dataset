# bamnlp/emotionhub-xlmr-base-dims-cpm-reman-experiencer

## Resumen

CPM-REMAN (experiencer) es un modelo de clasificación de texto multietiqueta especializado en el análisis de dimensiones emocionales según el Component Process Model (CPM) de Scherer. Lo desarrolla el grupo bamnlp y se distribuye a través de emotionanalysis.de. Se trata de un fine-tuning de FacebookAI/xlm-roberta-base sobre un único corpus anotado, el trabajo de Casel, Heindl y Klinger (2021) presentado en KONVENS, que modela la emoción como un proceso con componentes cognitivos, neurofisiológicos, motivacionales, de expresión motora y de sentimiento subjetivo.

El modelo no genera texto: es un clasificador que produce, para cada texto de entrada, un vector de probabilidades en el rango 0..1 sobre cada una de las dimensiones emocionales del CPM. La arquitectura subyacente es un transformer encoder XLM-RoBERTa base con 278 millones de parámetros, sobre el que se añaden cabezas lineales específicas por tarea que operan sobre el estado oculto del primer token. El contexto de entrada está limitado a 256 tokens según el ejemplo de uso de la model card.

Su relevancia es acotada y muy específica: sirve como componente de análisis emocional fino en pipelines de investigación en psicología computacional y NLP afectivo, no como modelo de propósito general. El rendimiento reportado es moderado (Pearson r de 0,587 en las dimensiones valoradas y macro-F1 equivalente en las binarias), y el entrenamiento se realizó con una sola semilla (seed 13) sobre un único corpus, lo que limita su generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas lineales de clasificación multietiqueta |
| Parametros totales | 278.044.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (según el ejemplo de uso de la model card; el máximo nativo de XLM-R base es 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo base) y heads.pt (cabezas de salida en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder de 278 millones de parámetros preentrenado de forma multilingüe. Sobre ese backbone se añaden, para cada tarea de clasificación, cabezas compuestas por dropout (0,1), una capa lineal de tamaño oculto a tamaño oculto, activación tanh, otro dropout (0,1) y una capa lineal final al número de dimensiones de la tarea. Las predicciones se calculan sobre el estado oculto de la última capa correspondiente al primer token y se pasan por una sigmoide para obtener valores en 0..1.

El fine-tuning se realizó exclusivamente sobre el corpus CPM-REMAN (experiencer) de Casel, Heindl y Klinger (2021), con una única semilla (seed 13). No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un clasificador de este tipo). Tampoco se detallan estrategias de aumento de datos ni validación cruzada. La innovación técnica es la descomposición de la emoción en las cinco componentes del CPM en lugar de una clasificación categórica plana.

## Capacidades

- Clasificación multietiqueta de dimensiones emocionales: componentes cognitivo, neurofisiológico, motivacional, de expresión motora y de sentimiento subjetivo.
- Salidas de probabilidad en el rango 0..1 para cada dimensión, interpretables como grado de presencia.
- Procesamiento de texto en inglés con truncamiento a 256 tokens.
- Inferencia por lotes (batch) mediante tokenizer con padding y truncation.
- Integración con la librería transformers y con text-embeddings-inference (según tags del repo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de generación de texto, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés pese a partir de un backbone multilingüe.

## Casos de uso

- Análisis de diarios personales o textos autobiográficos: el modelo descompone cada entrada en las cinco componentes del CPM, permitiendo estudiar la evolución del componente cognitivo frente al motivacional a lo largo del tiempo en corpus de investigación psicológica.
- Investigación en psicología computacional: como instrumento de anotación automática de corpus emocionales siguiendo el marco teórico de Scherer, sustituyendo o complementando la anotación manual en estudios a gran escala.
- Análisis de reseñas y opiniones con granularidad fina: en lugar de clasificar en positivo/negativo, el modelo distingue si la emoción expresada es predominantemente cognitiva (evaluaciones) o de sentimiento subjetivo (experiencia afectiva), útil en estudios de experiencia de usuario.
- Detección de matices afectivos en narrativas clínicas: procesamiento de relatos de pacientes en inglés para extraer componentes emocionales estructurados que alimenten variables de investigación, siempre con supervisión humana y sin uso diagnóstico directo.
- Filtrado y priorización de corpus: uso del modelo como primera pasada para seleccionar textos con alta probabilidad en una dimensión concreta (por ejemplo, expresión motora) antes de una revisión manual más costosa.
- Componente en pipelines de NLP afectivo: integración como etapa de extracción de features emocionales dentro de sistemas mayores de análisis de texto, aprovechando su naturaleza de clasificador ligero (0,6 GB de repo) y su compatibilidad con text-embeddings-inference.
- Análisis comparativo de corpus literarios o periodísticos: medir la distribución de componentes emocionales entre distintos géneros o autores en inglés, con la cautela de que el modelo solo fue entrenado en un corpus concreto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pearson r (dimensiones valoradas) | 0,587 |
| Macro-F1 (dimensiones sí/no) | 0,587 |
| Score de validación global (cpm) | 0,587 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo. El único dato de rendimiento es el score de validación reportado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (278 M parámetros × 4 bytes) más el overhead de activaciones, lo que sitúa el consumo real en torno a 1,5-2 GB para lotes pequeños.
- En fp16: aproximadamente 0,6 GB de pesos, con consumo total inferior a 1 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, así como A100 o H100 para despliegues de alto throughput.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (según tags), y potencialmente ONNX o TorchScript previa conversión (no documentada en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CPM-REMAN (experiencer) | 278 M | 256 tokens | Clasificación de dimensiones CPM | CC BY 4.0 | Hugging Face (bamnlp) |
| XLM-RoBERTa base (original) | 278 M | 512 tokens | Masked LM / backbone | MIT | Hugging Face (FacebookAI) |
| Modelos de emoción categórica basados en RoBERTa | ~125-355 M | 512 tokens | Clasificación de emociones (Ekman, GoEmotions) | variable | Hugging Face |

La comparación con alternativas de la misma categoría es limitada: no se dispone en la información proporcionada de otros modelos que implementen específicamente el Component Process Model de Scherer. Frente a clasificadores de emoción categórica convencionales, CPM-REMAN ofrece una descomposición teóricamente fundamentada pero con un rendimiento de validación moderado (0,587) y entrenado sobre un solo corpus, lo que reduce su robustez frente a alternativas entrenadas con datasets más amplios como GoEmotions. Los datos de rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (CPM-REMAN, Casel et al. 2021) y con una sola semilla (seed 13): la generalización a otros dominios, géneros o registros no está validada.
- Rendimiento de validación moderado (Pearson r / macro-F1 de 0,587): las predicciones tienen margen de error considerable y no deben usarse como única fuente en decisiones sensibles.
- Solo inglés: aunque el backbone XLM-R es multilingüe, el fine-tuning se realizó únicamente en inglés y el comportamiento en otros idiomas no está documentado.
- Contexto limitado a 256 tokens en el ejemplo de uso: textos más largos se truncan, perdiendo información emocional del resto del documento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones espurias o sobreconfiadas en textos fuera de distribución.
- Sesgos potenciales derivados del corpus de entrenamiento (anotadores, dominio, demografía) no documentados en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento según indica la model card.
- No apto para uso clínico o diagnóstico: es una herramienta de investigación, no un instrumento validado psicológicamente.
- Requiere cargar por separado el modelo base (safetensors) y las cabezas (heads.pt) con el código de la model card, lo que añade complejidad de integración frente a un pipeline estándar.
- Popularidad muy baja (2 descargas, 0 likes en el momento de la consulta): escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-cpm-reman-experiencer
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus de entrenamiento: Casel, Heindl, Klinger (2021). Emotion Recognition under Consideration of the Emotion Component Process Model. KONVENS.
- Sitio del proyecto: https://emotionanalysis.de
- Repositorio de modelos del grupo: https://huggingface.co/bamnlp
