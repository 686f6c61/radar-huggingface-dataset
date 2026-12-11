# bamnlp/emotionhub-deberta-v3-base-dims-appraisal-strategies-writer

## Resumen

EmotionHub DeBERTa-v3-base (dims, appraisal strategies, writer) es un modelo de clasificación de texto especializado en análisis emocional fino, desarrollado por el grupo bamnlp y publicado en Hugging Face. Se construye mediante fine-tuning de `microsoft/deberta-v3-base` sobre el corpus de estrategias de anotación de appraisal de Hofmann, Troiano y Klinger (WASSA 2021), y forma parte del ecosistema emotionanalysis.de. Su función no es generar texto, sino producir puntuaciones numéricas en el rango 0..1 sobre categorías emocionales y dimensiones de appraisal.

El modelo resuelve un problema concreto: la anotación automática de valoraciones cognitivas (appraisal) en textos en alemán e inglés, un paso previo habitual en pipelines de análisis emocional basados en la teoría de Smith y Ellsworth. Para ello combina una cabeza de clasificación multi-etiqueta para seis emociones (anger, disgust, fear, joy, sadness, shame_guilt) con cabezas auxiliares que estiman siete dimensiones de appraisal (attention, certainty, effort, pleasant, responsibility, control, circumstance), estas últimas como probabilidades de sí/no.

Con 184,4 millones de parámetros y un repositorio de solo 0,4 GB, es un modelo compacto y ligero, adecuado para inferencia en CPU o GPU de consumo. Su relevancia actual radica en que cubre una tarea de nicho (appraisal emocional) con licencia permisiva CC BY 4.0 y un formato de pesos estándar de transformers, lo que facilita su integración en pipelines de investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabezas de clasificación multi-etiqueta |
| Parametros totales | 184.426.758 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atención desacoplada y embeddings relativos de posición, y le añade una cabeza de clasificación de secuencia (`AutoModelForSequenceClassification`) que opera sobre el estado oculto del primer token. Sobre ese mismo estado oculto se aplican cabezas auxiliares independientes, una por tipo de valoración, implementadas como un pequeño perceptrón (Dropout, Linear, Tanh, Dropout, Linear) cuyos pesos se distribuyen en el fichero `heads.pt`. Las salidas se pasan por una sigmoide, de modo que todas las puntuaciones quedan en el rango 0..1; para las emociones se aplican además umbrales específicos definidos en `card.json`.

El entrenamiento se realizó sobre un único corpus, el de estrategias de anotación de appraisal de Hofmann, Troiano y Klinger (WASSA 2021), con semilla 13 y en el formato unificado de emotionanalysis.de. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no procede en un modelo de clasificación). La validación reportada es de 0,848 para el esquema smith-ellsworth-7, combinando Pearson r para las dimensiones valoradas y macro-F1 para las de sí/no.

## Capacidades

- Clasificación multi-etiqueta de seis emociones: anger, disgust, fear, joy, sadness y shame_guilt.
- Estimación de siete dimensiones de appraisal según Smith y Ellsworth: attention, certainty, effort, pleasant, responsibility, control y circumstance.
- Salidas probabilísticas continuas en 0..1, con umbrales configurables para las categorías emocionales.
- Procesamiento bilingüe alemán-inglés.
- Soporte de tool calling / function calling: no disponible (modelo de clasificación, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no dispone de modo thinking, visión ni audio; su única salida son puntuaciones numéricas.

## Casos de uso

- Análisis de sentimiento emocional en reseñas de producto: el modelo puntúa las seis emociones sobre cada reseña, permitiendo segmentar opiniones por perfil emocional (por ejemplo, detectar shame_guilt o disgust en devoluciones) sin necesidad de un LLM generativo.
- Investigación en psicología computacional: anotación automática de corpus con dimensiones de appraisal (control, certeza, responsabilidad), lo que acelera estudios que antes requerían anotación humana y facilita la reproducibilidad con la semilla 13 documentada.
- Moderación de contenido en foros en alemán e inglés: las puntuaciones de anger y disgust, combinadas con umbrales de `card.json`, permiten priorizar mensajes para revisión humana en pipelines de moderación.
- Análisis de atención al cliente: procesar transcripciones de tickets para estimar la carga emocional (effort, pleasant) y enrutar casos con alta insatisfacción a agentes especializados.
- Detección de narrativas en textos periodísticos: las dimensiones de appraisal (certainty, responsibility, circumstance) permiten caracterizar el encuadre cognitivo de noticias y comparar medios entre sí.
- Investigación de mercado bilingüe: al soportar de e en, un mismo pipeline puede analizar encuestas y comentarios en ambos idiomas con un único modelo, reduciendo la complejidad operativa.
- Etiquetado previo para entrenamiento de modelos mayores: generar anotaciones de appraisal a escala sobre grandes corpus que luego se usan como datos de entrenamiento o evaluación de modelos generativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion (esquema smith-ellsworth-7) | 0,848 (Pearson r para dimensiones valoradas, macro-F1 para sí/no) |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de clasificación y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1,5 GB en fp32 para los 184 M de parámetros, más el overhead de activaciones (muy reducido con batches pequeños).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060 o superiores. En A100/H100 el cuello de botella será el batch, no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers (nativo), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; también es posible exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por lote en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-appraisal-strategies-writer | 184 M | no disponible | Clasificación emocional + appraisal | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base (encoder) | MIT | Hugging Face |
| GoEmotions (roberta-base fine-tuned) | ~125 M | 512 tokens | Clasificación de emociones (28 clases) | MIT (varía) | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones (7 clases) | MIT | Hugging Face |

La comparativa con alternativas de appraisal específico no está disponible en la información proporcionada; los modelos citados cubren clasificación emocional general pero no las dimensiones cognitivas de Smith y Ellsworth.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (WASSA 2021, estrategias de anotación de appraisal), lo que limita la generalización a dominios distintos del corpus original.
- Solo soporta alemán e inglés; no se ha validado en otros idiomas.
- Riesgo de sesgo derivado del corpus de anotación: las valoraciones de appraisal son subjetivas y pueden reflejar sesgos de los anotadores originales.
- Las puntuaciones son estimaciones probabilísticas, no etiquetas definitivas; para producción conviene calibrar los umbrales de `card.json` con datos propios.
- No es un modelo generativo: no puede usarse para diálogo, resumen ni generación de código; su uso está restringido a clasificación.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero es obligatorio citar los papers del corpus de entrenamiento (Hofmann, Troiano y Klinger, 2021).
- El modelo requiere cargar `heads.pt` por separado para obtener las dimensiones de appraisal; la cabeza de clasificación estándar de transformers solo cubre las emociones.
- La longitud de contexto no está documentada; el ejemplo oficial trunca a 256 tokens, por lo que textos más largos pueden perder información relevante.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-appraisal-strategies-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus (WASSA 2021): https://aclanthology.org/2021.wassa-1.17/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/#appraisal-strategies@writer
- Portal del proyecto: https://www.emotionanalysis.de/
