# bamnlp/emotionhub-xlmr-base-emotales-writer

## Resumen

EmoTales (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el paraguas del proyecto EmotionHub. Se construye mediante fine-tuning del encoder multilingue FacebookAI/xlm-roberta-base sobre el corpus EmoTales, un conjunto de cuentos populares anotados emocionalmente por Francisco, Hervás, Peinado y Gervás en 2012. El modelo resuelve una tarea concreta: asignar, para un texto en inglés, una o varias de siete categorías emocionales (anger, disgust, fear, joy, sadness, surprise, none) aplicando umbrales calibrados por clase en lugar de un simple argmax.

La relevancia de este modelo es acotada pero clara: frente a clasificadores de emoción genéricos que fuerzan una única etiqueta, EmoTales emplea una formulación multi-label con umbrales ajustados individualmente (por ejemplo, 0,85 para joy y 0,10 para surprise), lo que refleja la naturaleza solapada de las emociones en textos narrativos. Su tamaño contenido (278 millones de parámetros, pesos en float16, repo de 0,6 GB) lo hace desplegable en infraestructura modesta.

No obstante, conviene contextualizar sus cifras: el macro-F1 de validación reportado es de 0,365, un valor bajo que refleja tanto la dificultad del corpus como el desequilibrio entre clases. Es un modelo de investigación especializado, no un clasificador de propósito general para producción a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-label |
| Parametros totales | 278.049.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de xlm-roberta-base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de 12 capas y 278 millones de parámetros preentrenado de forma multilingüe con objetivos enmascarados. Sobre esa base se añade una cabeza de clasificación con siete salidas y se realiza un fine-tuning supervisado sobre el corpus EmoTales en su variante "writer", que corresponde a los cuentos tal como fueron escritos por sus autores. La formulación es multi-label: se aplica una sigmoide sobre los logits para obtener una probabilidad independiente por emoción, y se predice toda etiqueta que supere su umbral calibrado (anger 0,75; disgust 0,50; fear 0,75; joy 0,85; sadness 0,30; surprise 0,10; none 0,10). Si ninguna etiqueta alcanza su umbral, se devuelve la más probable.

El entrenamiento se realizó con semilla 13, según indica la model card. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de su origen (EmoTales) ni si se aplicaron técnicas de RLHF, DPO o aumentación de datos. Tampoco se detallan innovaciones arquitectónicas adicionales: se trata de un fine-tuning estándar de clasificación sobre un encoder preentrenado.

## Capacidades

- Clasificación de emociones multi-etiqueta en textos en inglés, con siete categorías: anger, disgust, fear, joy, sadness, surprise y none.
- Predicción con umbrales por clase calibrados, lo que permite detectar emociones coexistentes en un mismo texto.
- Fallback al argmax cuando ninguna etiqueta supera su umbral, garantizando siempre al menos una predicción.
- Procesamiento de entradas de hasta 512 tokens (truncado configurable; el ejemplo oficial usa 256).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada en la práctica al inglés, pese a partir de un encoder multilingüe.

## Casos de uso

- Análisis de sentimiento emocional en narrativa: el modelo está entrenado específicamente sobre cuentos populares, por lo que es adecuado para etiquetar corpus literarios o relatos cortos con emociones solapadas, aprovechando su formulación multi-label.
- Moderación de contenido en foros de escritura creativa: permite detectar textos con carga emocional negativa (anger, fear, disgust) para revisión humana, usando los umbrales calibrados para reducir falsos positivos en clases minoritarias.
- Investigación en psicología computacional: sirve como baseline reproducible (semilla 13, pesos públicos) para estudios sobre anotación emocional en textos narrativos, comparando contra el macro-F1 de 0,365 reportado.
- Enriquecimiento de metadatos en bibliotecas digitales: clasificar automáticamente relatos y cuentos con etiquetas emocionales para mejorar la búsqueda y recomendación, procesando lotes con la API de transformers.
- Análisis de reseñas o comentarios creativos: detectar la emoción dominante en textos de usuarios (por ejemplo, relatos enviados a concursos) para segmentación editorial, con la cautela de que el dominio de entrenamiento es narrativo y no conversacional.
- Pipeline de etiquetado asistido: generar preanotaciones emocionales que anotadores humanos revisan después, reduciendo el coste de construir nuevos corpus; el fallback al argmax asegura cobertura total de las entradas.
- Detección de sorpresa y alegría en contenido de marketing narrativo: con umbrales bajos para surprise (0,10) y altos para joy (0,85), el modelo permite ajustar la sensibilidad según el objetivo del análisis.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 (EmoTales writer) | 0,365 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado es el macro-F1 de validación sobre el propio corpus de entrenamiento, sin comparación con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (tamaño del repo); en float32, alrededor de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3060, RTX 4090 funcionan sin problema. Para lotes grandes, A100 o H100 aportan margen de throughput pero no son necesarias.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (nativo), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles; también es viable exportar a ONNX para inferencia optimizada. No se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 278M parámetros, la inferencia por lote en GPU es del orden de milisegundos por muestra, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-emotales-writer | 278M | 512 | Clasificación emocional multi-label (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M | 512 | Encoder multilingüe base (sin fine-tuning emocional) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82M | 512 | Clasificación emocional multi-clase (en) | MIT | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110M | 512 | Clasificación emocional multi-clase (en) | Apache 2.0 | Hugging Face |

La comparación directa con alternativas es limitada porque no se han publicado benchmarks cruzados en la información disponible. Frente a clasificadores multi-clase como los de Hartmann o Savani, EmoTales se distingue por su formulación multi-label con umbrales por clase, pero su macro-F1 de 0,365 es sustancialmente inferior al que suelen reportar esos modelos en sus respectivos corpus (no comparable directamente por diferencias de dataset). La licencia CC BY 4.0 exige atribución, a diferencia de las licencias MIT o Apache 2.0 de las alternativas.

## Limitaciones y advertencias

- Macro-F1 de validación bajo (0,365): el rendimiento real en producción puede ser insuficiente para decisiones automatizadas sin revisión humana.
- Dominio restringido: entrenado sobre cuentos populares; su generalización a otros géneros (conversación, redes sociales, textos técnicos) no está validada.
- Idioma: aunque el modelo base es multilingüe, solo se declara soporte para inglés; el rendimiento en castellano u otros idiomas es desconocido y probablemente degradado.
- Riesgo de sesgo: los cuentos populares contienen estereotipos culturales y de género que pueden reflejarse en las predicciones emocionales.
- Umbrales calibrados sobre un corpus pequeño y específico: pueden no transferirse bien a otros dominios; conviene recalibrarlos con datos propios.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto), pero sí puede asignar emociones inexistentes por el fallback al argmax cuando ninguna etiqueta supera su umbral.
- Licencia CC BY 4.0: permite uso comercial con atribución; además, la model card solicita citar los papers de los corpus de entrenamiento (EmoTales, 2012).
- Contexto máximo de 512 tokens: textos más largos requieren truncado o segmentación, lo que puede perder información emocional relevante.
- Madurez: creado en noviembre de 2026, con 13 descargas y 0 likes; no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-emotales-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Portal del proyecto: https://www.emotionanalysis.de/
- Dataset EmoTales (writer): https://www.emotionanalysis.de/datasets/#emotales@writer
- Paper del corpus EmoTales: https://doi.org/10.1007/s10579-011-9140-5
