# bamnlp/emotionhub-deberta-v3-base-dims-cpm-tec-writer

## Resumen

CPM-TEC (writer) es un modelo de clasificación de texto en inglés especializado en el análisis de emociones bajo el marco del Emotion Component Process Model (CPM). Lo desarrolla el grupo bamnlp (emotionanalysis.de) mediante fine-tuning de `microsoft/deberta-v3-base`, un transformer encoder de tipo DeBERTa-v2 con 184.422.913 parámetros. El modelo no predice etiquetas emocionales discretas como "alegría" o "miedo", sino que descompone la emoción en cinco componentes del CPM: cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo, devolviendo probabilidades en el rango 0..1 para cada una.

El modelo está entrenado sobre un único corpus, CPM-TEC (writer), derivado del trabajo de Casel, Heindl y Klinger (2021) presentado en KONVENS, y alcanza una puntuación de validación agregada de 0.755 (Pearson r para dimensiones valoradas y macro-F1 para las binarias). Es relevante para investigadores que necesitan señales emocionales estructuradas y granulares en lugar de clasificaciones planas, y para pipelines de análisis psicolingüístico o de detección de estados afectivos en texto narrativo en inglés.

Se trata de un modelo pequeño (0.4 GB de repositorio), con licencia CC BY 4.0, pensado para inferencia ligera y para ser consumido desde la librería Transformers. Su ámbito es acotado: un solo corpus, un solo idioma y una tarea muy específica, lo que lo hace adecuado como componente dentro de sistemas de investigación más amplios, no como clasificador emocional generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2), fine-tuning de `microsoft/deberta-v3-base` |
| Parametros totales | 184.422.913 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de Transformers, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y `heads.pt` (cabezas de salida en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base, un encoder transformer con atención disentada y embedding de posiciones relativas, y le añade cabezas de salida específicas por tarea. Según la model card, las valoraciones se generan mediante pequeñas capas de salida (`heads.pt`) aplicadas sobre el estado oculto final del primer token; cada tarea del diccionario `aux_dims` de `card.json` tiene su propia cabeza compuesta por Dropout(0.1), Linear(hidden_size, hidden_size), Tanh, Dropout(0.1) y Linear(hidden_size, n_dims). La salida se pasa por una sigmoide, de modo que todas las dimensiones quedan en el intervalo 0..1.

El entrenamiento se realizó únicamente sobre el corpus CPM-TEC (writer), con semilla 13, y el autor reporta una puntuación de validación de 0.755 combinando Pearson r para las dimensiones valoradas y macro-F1 para las binarias. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un encoder de clasificación). Tampoco se detalla el régimen de congelación de capas ni hiperparámetros de fine-tuning.

## Capacidades

- Clasificación multi-etiqueta de componentes emocionales del CPM: cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo.
- Salida de probabilidades calibradas en el rango 0..1 por dimensión, lo que permite umbrales ajustables según el caso de uso.
- Predicción de dimensiones binarias (sí/no) mediante macro-F1, además de dimensiones valoradas mediante correlación de Pearson.
- Procesamiento de texto en inglés, incluyendo narrativa personal y descripciones de experiencias (el ejemplo de la model card es un fragmento de sueño).
- Integración nativa con Transformers (`AutoModelForSequenceClassification`, `AutoTokenizer`) y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.

## Casos de uso

- Análisis psicolingüístico de narrativas: procesar corpus de relatos personales o diarios y extraer el perfil de componentes emocionales (cognitivo, motivacional, etc.) por documento, aprovechando que el modelo está entrenado específicamente sobre narrativa emocional (corpus CPM-TEC writer).
- Investigación en psicología afectiva: usar las cinco dimensiones del CPM como variables dependientes en estudios que comparan respuestas emocionales entre condiciones experimentales, con la ventaja de que la salida es continua y no una etiqueta discreta.
- Detección de estados afectivos en atención al cliente: clasificar transcripciones o mensajes de usuario en inglés para enrutar casos según el componente motivacional o el sentimiento subjetivo, con umbrales ajustables sobre las probabilidades 0..1.
- Moderación de contenido y bienestar: identificar textos con alta probabilidad en componentes neurofisiológicos o de expresión motora como señal de malestar, para priorizar revisiones humanas.
- Enriquecimiento de datasets para entrenamiento de modelos generativos: etiquetar automáticamente grandes volúmenes de texto con dimensiones CPM y usar esas anotaciones como supervisión auxiliar en tareas posteriores.
- Análisis de feedback de producto o encuestas abiertas: agregar las dimensiones emocionales por segmento de usuarios para detectar diferencias entre cohortes, dado el bajo coste de inferencia de un modelo de 184M de parámetros.
- Componente en pipelines de investigación reproducibles: al ser un modelo pequeño con licencia CC BY 4.0 y pesos safetensors, se puede integrar en entornos de experimentación con requisitos de reproducibilidad y citación académica.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Validacion agregada (CPM-TEC writer) | 0.755 | Pearson r para dimensiones valoradas, macro-F1 para binarias |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. El único dato de rendimiento es la puntuación de validación sobre el corpus de entrenamiento, que no es comparable directamente con benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0.75 GB solo para pesos (184M parámetros × 4 bytes), más activaciones; en la práctica, menos de 2 GB para lotes pequeños con truncación a 256 tokens.
- VRAM estimada en fp16/bf16: en torno a 0.4 GB para pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En CPU también es viable para volúmenes moderados.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: Transformers (PyTorch), text-embeddings-inference (según los tags del repositorio), endpoints compatibles, y en general cualquier runtime que cargue safetensors. No se documenta soporte explícito de vLLM, llama.cpp u Ollama (son runtimes orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-cpm-tec-writer | 184.422.913 | No disponible | Clasificación multi-etiqueta de dimensiones CPM | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | ~184M | 512 tokens (estándar DeBERTa-v3) | Modelo base generalista | MIT | Hugging Face |
| Modelos de emoción basados en RoBERTa (p. ej., fine-tunes de `roberta-base` para GoEmotions) | ~125M | 512 tokens | Clasificación de emociones discretas | Varía (MIT/Apache según fine-tune) | Hugging Face |

La comparación directa con otros modelos de emoción no está disponible en la información proporcionada. La diferencia clave frente a clasificadores de emociones discretas es la granularidad del esquema CPM (cinco componentes continuos) y el entrenamiento sobre un único corpus especializado, lo que limita la generalización frente a modelos entrenados con datasets más amplios.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (CPM-TEC writer), lo que reduce la generalización a dominios distintos del narrativo personal.
- Solo inglés; no se documenta soporte de otros idiomas.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sobreconfianza en las probabilidades fuera de la distribución de entrenamiento.
- No se documentan análisis de sesgos demográficos, culturales o de género; conviene auditar antes de usar en producción con poblaciones diversas.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento (Casel, Heindl y Klinger, 2021).
- La longitud de contexto no está documentada; el ejemplo de uso trunca a 256 tokens, por lo que textos más largos pueden perder información relevante.
- El uso requiere cargar `heads.pt` y reconstruir las cabezas manualmente según el código de la model card; no es un pipeline estándar de `pipeline("text-classification")` sin ese paso adicional.
- Validación reportada como un único número agregado (0.755); no hay desglose por dimensión ni intervalos de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-cpm-tec-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus: Casel, Heindl, Klinger (2021), "Emotion Recognition under Consideration of the Emotion Component Process Model", KONVENS: https://aclanthology.org/2021.konvens-1.5/
- Datos del corpus en formato unificado: https://www.emotionanalysis.de/datasets/#cpm-tec@writer
- Sitio del proyecto: https://www.emotionanalysis.de/
