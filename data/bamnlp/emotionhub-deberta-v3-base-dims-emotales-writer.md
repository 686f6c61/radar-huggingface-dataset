# bamnlp/emotionhub-deberta-v3-base-dims-emotales-writer

## Resumen

EmoTales (writer) es un modelo de clasificación de texto multietiqueta desarrollado por bamnlp, un grupo de investigación vinculado a emotionanalysis.de. Se trata de un ajuste fino de `microsoft/deberta-v3-base` (184 millones de parámetros) orientado a la predicción de dimensiones emocionales en textos en inglés: por un lado, las seis categorías emocionales básicas (anger, disgust, fear, joy, sadness, surprise) más una etiqueta `none`, y por otro, las dimensiones continuas de valencia, arousal y dominancia (modelo VAD), originalmente en escala 1-9 y remapeadas al intervalo 0-1.

El modelo se ha entrenado exclusivamente sobre el corpus EmoTales (cuentos populares anotados emocionalmente, Francisco et al., 2012), lo que lo convierte en una pieza muy especializada dentro de un ecosistema mayor de modelos de análisis emocional. Su relevancia es limitada fuera de ese dominio: la validación reportada (Pearson r = 0,242 para dimensiones puntuadas) es baja, y el número de descargas (2) sugiere un uso prácticamente nulo en producción.

Arquitectónicamente es un transformer encoder DeBERTa-v3 con cabezas de clasificación adicionales implementadas como capas lineales independientes sobre el estado oculto del primer token. No es un modelo generativo ni conversacional: es un extractor de características emocionales pensado para integrarse en pipelines de análisis de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3), con cabezas lineales de clasificación sobre el token [CLS] |
| Parametros totales | 184.427.527 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncación indicada en el ejemplo de uso); máximo nativo de DeBERTa-v3: 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas adicionales en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder con atención desacoplada y embeddings relativos de posición, preentrenado por Microsoft. Sobre ese backbone, el autor añade varias cabezas de salida independientes: una para las categorías emocionales (7 dimensiones con activación sigmoide y umbrales específicos almacenados en `card.json`) y otra para las dimensiones VAD (valencia, arousal, dominancia). Cada cabeza es un pequeño perceptrón (Dropout 0,1 → Linear → Tanh → Dropout 0,1 → Linear) que opera sobre el estado oculto del primer token de la última capa.

El entrenamiento se realizó únicamente con el corpus EmoTales (semilla 13), un conjunto de cuentos populares con anotaciones emocionales. No se documenta el número de tokens, la composición exacta del dataset, ni si hubo técnicas de RLHF o DPO (no aplicables a un clasificador de este tipo). La validación reportada es Pearson r = 0,242 para las dimensiones puntuadas y macro-F1 para las etiquetas binarias (sin valor numérico explícito en la información disponible). No se mencionan innovaciones técnicas destacables más allá del esquema de cabezas múltiples sobre el primer token.

## Capacidades

- Clasificación multietiqueta de emociones básicas: anger, disgust, fear, joy, sadness, surprise y none, con umbrales configurables en `card.json`.
- Predicción de dimensiones afectivas continuas: valencia, arousal y dominancia en el rango 0-1.
- Análisis de texto en inglés a nivel de frase o fragmento corto (hasta 256 tokens en el ejemplo del autor).
- Soporte de tool calling / function calling: no.
- Soporte de agentes y razonamiento multi-paso: no.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: salida dual (categorías discretas + dimensiones continuas) mediante cabezas separadas; permite umbrales personalizados por emoción.

## Casos de uso

- Análisis de sentimiento emocional en narrativa breve: el modelo está entrenado sobre cuentos populares, por lo que es adecuado para clasificar pasajes de ficción corta en categorías emocionales y obtener un perfil VAD por fragmento.
- Investigación en psicología computacional: permite obtener puntuaciones de valencia, arousal y dominancia sobre estímulos textuales en inglés para experimentos que requieran un modelo ligero y reproducible (semilla fija 13).
- Moderación de contenido sensible en textos cortos: las etiquetas fear, anger o disgust con umbrales ajustables pueden usarse como señal auxiliar en pipelines de revisión, siempre con validación humana.
- Enriquecimiento de datasets: anotación automática preliminar de corpus en inglés con dimensiones emocionales para su posterior revisión manual.
- Análisis de reseñas o comentarios breves: clasificación de emociones predominantes en textos de una o dos frases, aprovechando la ventana de 256 tokens.
- Detección de tono en chatbots de investigación: integración como módulo de análisis afectivo en sistemas conversacionales experimentales de dominio acotado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pearson r (dimensiones puntuadas, validación) | 0,242 |
| Macro-F1 (etiquetas sí/no) | No disponible (mencionado sin cifra) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a un clasificador de emociones.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB (184 M parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 0,4 GB; en int8: en torno a 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU para lotes pequeños.
- Cabe holgadamente en GPU consumer e incluso en entornos integrados.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-emotales-writer | 184 M | 256-512 tokens | Emociones + VAD (inglés) | CC BY 4.0 | Hugging Face |
| bamnlp (otros modelos de la familia emotionhub) | No disponible | No disponible | Emociones (variantes de corpus) | No disponible | Hugging Face |
| microsoft/deberta-v3-base (base) | 184 M | 512 tokens | Modelo base, sin cabeza emocional | MIT | Hugging Face |
| Modelos tipo RoBERTa-base fine-tuned para emoción (p. ej. j-hartmann/emotion-english-distilroberta-base) | ~82 M | 512 tokens | Emociones (7 clases) | MIT/Apache según variante | Hugging Face |

La comparación directa con alternativas de la misma categoría no está documentada por el autor; los datos de la tercera fila son orientativos y no provienen de la información proporcionada.

## Limitaciones y advertencias

- Rendimiento de validación bajo (Pearson r = 0,242): las predicciones de valencia, arousal y dominancia deben tratarse como señal débil.
- Entrenado con un único corpus (EmoTales, cuentos populares): probable sesgo de dominio y escasa generalización a otros géneros textuales.
- Solo inglés; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación no aplica directamente (no es generativo), pero sí de falsos positivos/negativos en la clasificación emocional.
- Ventana efectiva de 256 tokens en el ejemplo del autor; textos más largos requieren truncado o segmentación.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el autor exige citar los papers del corpus de entrenamiento (EmoTales, Francisco et al., 2012).
- El uso requiere cargar `heads.pt` por separado y reconstruir las cabezas manualmente; no es un pipeline estándar de `transformers` listo para producción.
- Sin métricas de benchmarks estándar ni validación externa; no recomendable como único componente en sistemas críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-emotales-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Referencia del corpus: Francisco, Hervás, Peinado, Gervás (2012). EmoTales: Creating a Corpus of Folk Tales with Emotional Annotations. Language Resources and Evaluation 46(3).
- Sitio del proyecto: https://emotionanalysis.de (mencionado en la model card)
- Paper de DeBERTa-v3: no disponible en la información proporcionada
