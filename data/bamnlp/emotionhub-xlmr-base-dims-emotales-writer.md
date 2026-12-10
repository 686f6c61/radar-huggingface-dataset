# bamnlp/emotionhub-xlmr-base-dims-emotales-writer

## Resumen

EmoTales (writer) es un modelo de clasificación de emociones derivado de FacebookAI/xlm-roberta-base, publicado por el grupo bamnlp dentro del ecosistema emotionanalysis.de. Su función es doble: por un lado clasifica categorías emocionales discretas (anger, disgust, fear, joy, sadness, surprise, none) mediante activación sigmoide y umbrales calibrados; por otro, regresiona tres dimensiones continuas del modelo dimensional (valence, arousal y dominance) en el rango 0..1, remapeadas desde la escala original 1-9.

El modelo tiene 278 millones de parámetros (la práctica totalidad corresponden al encoder XLM-RoBERTa base) y se ha afinado exclusivamente sobre el corpus EmoTales (writer), un conjunto de cuentos populares con anotaciones emocionales publicado por Francisco et al. en 2012. Esta especialización en un único corpus es un dato clave para interpretar sus resultados: el modelo no pretende ser un detector emocional generalista, sino una pieza concreta dentro de una familia de modelos EmotionHub entrenados corpus a corpus.

Su relevancia es acotada pero útil: sirve como referencia reproducible de análisis emocional sobre narrativa breve en inglés, con licencia permisiva CC BY 4.0 y un formato de pesos estándar (safetensors más un fichero `heads.pt` con las cabezas auxiliares). No es un modelo generativo ni conversacional, sino un encoder de clasificación pensado para integrarse en pipelines de análisis de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación y regresión |
| Parametros totales | 278.049.031 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de XLM-RoBERTa; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni GPTQ publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y `heads.pt` (cabezas auxiliares), más `card.json` con umbrales y dimensiones |

## Arquitectura y entrenamiento

El modelo parte del encoder XLM-RoBERTa base, un transformer de 12 capas y 768 dimensiones de ocultación, y le añade dos tipos de cabezas. La clasificación de categorías emocionales se resuelve con una capa de clasificación estándar sobre el token especial de inicio, aplicando sigmoide y umbrales específicos almacenados en `card.json`, lo que permite multi-label. Las dimensiones valence, arousal y dominance se calculan mediante pequeñas cabezas auxiliares definidas en `heads.pt`, cada una compuesta por dropout, una capa lineal de 768 a 768, activación tanh, otro dropout y una capa lineal final, aplicadas sobre el estado oculto del primer token.

El entrenamiento se realizó sobre el corpus EmoTales (writer) con semilla 13, según indica la model card. No se documentan en la información disponible el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO; tratándose de un modelo de clasificación, lo habitual sería un ajuste supervisado directo con función de pérdida binaria para categorías y de regresión para dimensiones, pero esto no se confirma en la ficha del autor. La puntuación de validación reportada es de Pearson r = 0.157 para las dimensiones valoradas y macro-F1 para las tareas sí/no, un valor bajo que refleja la dificultad del corpus y la especialización estrecha del ajuste.

## Capacidades

- Clasificación multi-label de emociones discretas: anger, disgust, fear, joy, sadness, surprise y none, con umbrales calibrados por categoría.
- Regresión de dimensiones emocionales continuas: valence, arousal y dominance, normalizadas al rango 0..1.
- Análisis de texto narrativo breve en inglés, especialmente cuentos y relatos populares.
- Procesamiento por lotes con truncamiento configurable (el ejemplo oficial usa max_length=256).
- Integración con la librería transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo thinking ni de generación de texto libre.

## Casos de uso

- Análisis emocional de corpus narrativos: el modelo permite etiquetar cuentos y relatos con categorías discretas y dimensiones continuas, útil para estudios literarios computacionales que necesiten comparar arcos emocionales entre textos.
- Moderación de contenido en foros de ficción: clasificar relatos cortos por presencia de emociones negativas intensas (fear, anger) para priorizar revisión humana, aprovechando la salida multi-label.
- Investigación en psicología computacional: obtener puntuaciones de valence y arousal sobre estímulos textuales en inglés para experimentos que requieran una línea base reproducible con licencia abierta.
- Enriquecimiento de metadatos en bibliotecas digitales: añadir etiquetas emocionales a colecciones de dominio público en inglés, con la ventaja de que el modelo es pequeño (278M) y puede ejecutarse en CPU para volúmenes moderados.
- Evaluación comparativa de modelos emocionales: al formar parte de la familia EmotionHub, sirve como punto de referencia para medir cuánto aporta un corpus específico frente a entrenamientos multi-corpus.
- Pipeline de análisis de reseñas creativas: detectar la carga emocional de relatos enviados por usuarios en plataformas de escritura, combinando las categorías discretas con las dimensiones continuas para segmentar por tono.
- Docencia y prototipado: por su tamaño reducido y su licencia CC BY 4.0, es adecuado para talleres donde se enseñe a montar cabezas auxiliares sobre un encoder preentrenado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pearson r (dimensiones valoradas) | 0.157 |
| Macro-F1 (tareas sí/no) | no disponible en la información proporcionada |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible. El único dato de validación reportado por el autor es el coeficiente de Pearson para las dimensiones continuas, que indica una correlación débil.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos, más memoria de activaciones; en la práctica, menos de 2 GB para lotes pequeños.
- VRAM estimada en fp16: en torno a 0,6 GB para pesos, aunque el ejemplo oficial fuerza `.float()`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona correctamente en RTX 3060, RTX 4090, A100 y H100, aunque el modelo es demasiado pequeño para aprovechar estas dos últimas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: transformers (vía `AutoModelForSequenceClassification`), text-embeddings-inference según los tags del repositorio, y endpoints compatibles. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no están soportados de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-emotales-writer | 278M | 512 | en | CC BY 4.0 | Ajustado a un solo corpus (EmoTales writer); Pearson r = 0.157 en dimensiones |
| FacebookAI/xlm-roberta-base | 278M | 512 | 100 idiomas | MIT | Modelo base sin ajuste emocional; no produce etiquetas directamente |
| j-hartmann/emotion-english-distilroberta-base | ~82M | 512 | en | Apache 2.0 | Clasificador de 7 emociones en inglés, más ligero y con más adopción comunitaria |
| SamLowe/roberta-base-go_emotions | ~125M | 512 | en | MIT | Clasificación multi-label de 28 emociones sobre GoEmotions; mayor granularidad |

La comparación con alternativas es aproximada: no se dispone de resultados de benchmarks comunes en la información proporcionada, por lo que la elección entre estos modelos debería basarse en el dominio objetivo y en la validación propia sobre el corpus de interés.

## Limitaciones y advertencias

- El ajuste se realizó sobre un único corpus (EmoTales writer), lo que limita la generalización a otros dominios narrativos o a texto no literario.
- El coeficiente de Pearson r = 0.157 para las dimensiones continuas es bajo; las puntuaciones de valence, arousal y dominance deben interpretarse con cautela y no como medidas psicométricas fiables.
- El modelo solo declara soporte para inglés; su uso con otros idiomas, aunque XLM-RoBERTa sea multilingüe en origen, no está validado.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de etiquetado erróneo o sobreconfiado en textos fuera de distribución.
- Los sesgos del corpus original (cuentos populares europeos) pueden trasladarse a las predicciones, incluyendo estereotipos de género o culturales presentes en el material de entrenamiento.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el autor exige citar los papers del corpus de entrenamiento; conviene revisar los términos de EmoTales antes de un despliegue comercial.
- Requiere cargar `heads.pt` y `card.json` de forma manual para obtener las dimensiones continuas; no basta con la API estándar de transformers.
- No debe emplearse como sistema de detección de riesgo psicológico ni en contextos clínicos sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-emotales-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus EmoTales: https://doi.org/10.1007/s10579-011-9140-5
- Datos del corpus en formato unificado: https://www.emotionanalysis.de/datasets/#emotales@writer
- Portal del proyecto: https://www.emotionanalysis.de
