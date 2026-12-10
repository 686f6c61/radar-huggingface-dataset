# bamnlp/emotionhub-deberta-v3-base-dims-emotales-writer

## Resumen

EmoTales (writer) es un modelo de clasificación de texto derivado de `microsoft/deberta-v3-base` y ajustado por el grupo bamnlp para la predicción de dimensiones emocionales sobre textos narrativos en inglés. Forma parte del ecosistema EmotionHub/emotionanalysis.de, una familia de modelos que comparten una misma arquitectura de cabezas de salida ligeras sobre el estado oculto del token inicial, lo que permite reutilizar el mismo tronco DeBERTa-v3 para distintas tareas emocionales. Este checkpoint concreto se ha entrenado exclusivamente sobre el corpus EmoTales en su variante "writer", un conjunto de cuentos populares anotados emocionalmente.

El modelo resuelve dos tareas simultáneas: clasificación multi-etiqueta de siete categorías emocionales (anger, disgust, fear, joy, sadness, surprise, none) y regresión de tres dimensiones continuas del modelo valence-arousal-dominance (VAD), reescaladas de la escala original 1-9 al rango 0-1. Con 184,4 millones de parámetros y una ventana de entrenamiento de 256 tokens, es un modelo compacto pensado para inferencia económica en CPU o GPU de gama baja, no para generación de texto.

Su relevancia es acotada: se trata de un checkpoint de investigación con 17 descargas, sin datos de benchmarks publicados más allá de una validación de Pearson r de 0,242 para las dimensiones VAD, lo que sugiere un ajuste limitado. Resulta útil como componente especializado dentro de pipelines de análisis emocional, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabezas de clasificación/regresión |
| Parametros totales | 184.427.527 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de truncamiento usada en el ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (tronco) + heads.pt (cabezas de salida) + card.json (umbrales) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atención desacoplada y embeddings relativos, y le añade cabezas de salida específicas. Según la model card, las predicciones se obtienen a partir de capas de salida pequeñas (`heads.pt`) aplicadas al estado oculto de la última capa correspondiente al primer token. Cada tarea tiene su propia cabeza: una secuencia de dropout (0,1), capa lineal de tamaño oculto, activación tanh, segundo dropout y capa lineal final con tantas salidas como dimensiones tenga la tarea. Las categorías emocionales se calculan con sigmoide sobre los logits y umbrales definidos en `card.json`; las dimensiones VAD se mapean de la escala 1-9 a 0-1.

El entrenamiento se realizó exclusivamente sobre el corpus EmoTales (variante writer), descrito en Francisco, Hervás, Peinado y Gervás (2012), *EmoTales: Creating a Corpus of Folk Tales with Emotional Annotations*, publicado en Language Resources and Evaluation 46(3). La semilla de entrenamiento fue la 13. No se documentan en la información disponible detalles sobre número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del esquema de cabezas ligeras compartidas sobre el tronco DeBERTa.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés: anger, disgust, fear, joy, sadness, surprise y none, con umbrales configurables en `card.json`.
- Regresión de dimensiones afectivas continuas: valence, arousal y dominance, en rango 0-1.
- Análisis sobre texto narrativo corto (cuentos populares), dominio para el que fue entrenado.
- Inferencia económica: el tronco es un encoder de 184 M de parámetros, apto para CPU.
- Integración con `transformers` (`AutoModelForSequenceClassification` y `AutoTokenizer`).
- Compatible con Text Embeddings Inference y endpoints según los tags del repositorio.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Análisis emocional de relatos y cuentos: el modelo está entrenado sobre EmoTales, por lo que es adecuado para etiquetar emociones y dimensiones VAD en narraciones populares o textos narrativos breves con un único paso de inferencia.
- Investigación en psicología computacional: permite obtener puntuaciones continuas de valence, arousal y dominance sobre corpus narrativos para estudios de afecto, con la salvedad de su limitada validación (Pearson r de 0,242).
- Etiquetado asistido de datasets emocionales: sirve como preanotador en pipelines de anotación humana, reduciendo el coste inicial de marcado de categorías emocionales en textos en inglés.
- Moderación de contenido narrativo: detección de presencia de emociones negativas (fear, anger, disgust) en relatos generados o enviados por usuarios, con umbrales ajustables en `card.json`.
- Enriquecimiento de metadatos editoriales: clasificación automática de cuentos y ficción corta por tono emocional para sistemas de recomendación o catalogación.
- Componente en pipelines de análisis de sentimiento fino: combinado con modelos de polaridad, aporta la dimensión emocional específica (qué emoción, no solo positiva/negativa) sobre textos en inglés.
- Prototipado rápido en CPU: al ser un encoder de 184 M de parámetros, puede desplegarse en entornos sin GPU para pruebas de concepto de análisis emocional.

## Benchmarks y rendimiento

La model card únicamente reporta la métrica de validación agregada:

| Metrica | Valor |
|---|---|
| Pearson r (dimensiones VAD) / macro-F1 (tareas sí/no) | 0,242 |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican a este tipo de modelo, y no se aportan métricas por tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,5 GB en fp32 (184 M de parámetros), y menos de 0,5 GB en fp16/int8.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y también en CPU sin problemas.
- GPU recomendadas: no requiere GPU dedicada; una T4 o RTX 3060 es más que suficiente para throughput alto en lotes.
- Opciones de despliegue: `transformers` en Python, Text Embeddings Inference (según tags), endpoints compatibles; no se documenta soporte de vLLM, llama.cpp ni Ollama (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-emotales-writer | 184,4 M | 256 tokens | Clasificación emocional multi-etiqueta + VAD | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens (típico) | Modelo base de propósito general | MIT | Hugging Face |
| Modelos de emoción basados en RoBERTa (p. ej. j-hartmann/emotion-english-distilroberta-base) | ~82 M | 512 tokens | Clasificación de emociones (7 clases) | MIT/Apache-2.0 según checkpoint | Hugging Face |

La comparación directa con alternativas de emoción es limitada porque este checkpoint no publica métricas por tarea ni comparativas frente a otros modelos. El modelo base DeBERTa-v3-base ofrece contexto mayor (512 tokens frente a los 256 usados en el ejemplo) y licencia MIT, mientras que este fine-tune restringe el uso a CC BY 4.0 con atribución.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (EmoTales writer) y solo en inglés; el rendimiento fuera de ese dominio narrativo es incierto.
- Validación débil: Pearson r de 0,242 para las dimensiones VAD indica un ajuste limitado y alto riesgo de predicciones poco fiables en las dimensiones continuas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas o sobreconfiadas en textos fuera de distribución.
- Contexto limitado a 256 tokens en el ejemplo de uso; textos más largos requieren truncamiento o segmentación.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento (EmoTales, 2012).
- Repositorio con muy poca tracción (17 descargas, 0 likes) y sin mantenimiento documentado más allá de la actualización de diciembre de 2026; no se garantiza soporte.
- Las cabezas de salida requieren cargar `heads.pt` y `card.json` por separado, lo que complica el despliegue frente a un checkpoint estándar de `transformers`.
- No debe usarse como modelo de propósito general ni para generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-emotales-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus EmoTales: https://doi.org/10.1007/s10579-011-9140-5
- Datos del corpus en formato unificado: https://www.emotionanalysis.de/datasets/#emotales@writer
- Sitio del proyecto: https://www.emotionanalysis.de
