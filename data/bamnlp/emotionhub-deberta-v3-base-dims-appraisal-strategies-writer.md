# bamnlp/emotionhub-deberta-v3-base-dims-appraisal-strategies-writer

## Resumen

El modelo `emotionhub-deberta-v3-base-dims-appraisal-strategies-writer` es un clasificador de texto multietiqueta desarrollado por el grupo bamnlp (emotionanalysis.de) para el análisis de emociones y dimensiones de appraisal (valoración cognitiva). Se construye sobre el encoder `microsoft/deberta-v3-base` y añade cabezas de salida específicas que predicen, por un lado, seis categorías emocionales (anger, disgust, fear, joy, sadness, shame_guilt) y, por otro, siete dimensiones de appraisal según el esquema Smith-Ellsworth (attention, certainty, effort, pleasant, responsibility, control, circumstance).

El modelo está entrenado sobre un único corpus: el conjunto de anotaciones de estrategias de anotación de appraisal descrito por Hofmann, Troiano y Klinger (2021) en WASSA. No es un modelo generativo: produce puntuaciones continuas en el rango 0..1 mediante una sigmoide sobre los logits de cada cabeza, con umbrales de decisión almacenados en `card.json`. Su relevancia actual reside en que cubre una tarea poco representada en la literatura open source, como es la extracción de dimensiones cognitivas de appraisal a partir de texto en alemán e inglés, y lo hace con un modelo compacto (184 millones de parámetros) que cabe en GPU de consumo.

El contexto de publicación (noviembre de 2026) y el escaso número de descargas (2) indican que se trata de un modelo de investigación recién publicado, orientado a experimentación académica más que a producción a gran escala.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabezas de clasificación lineal adicionales |
| Parametros totales | 184.426.758 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncación indicada en el ejemplo de uso; no se especifica máximo nativo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y `heads.pt` (cabezas auxiliares, PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un encoder DeBERTa-v3-base (transformer con atención disentangled y embeddings de posición relativos) del que se toma el estado oculto del primer token (`[CLS]`). Sobre ese vector se aplican cabezas pequeñas: una capa `Dropout(0.1) -> Linear(hidden, hidden) -> Tanh -> Dropout(0.1) -> Linear(hidden, n_dims)` por cada tarea de appraisal, más las cabezas de clasificación emocional integradas en el modelo de `transformers`. Las predicciones se obtienen aplicando sigmoide a la salida de cada cabeza, de modo que todas las dimensiones quedan en el rango 0..1.

El entrenamiento se realizó sobre un único corpus, el de anotaciones de appraisal de Hofmann, Troiano y Klinger (2021), con semilla 13. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de ajuste fino adicionales más allá del entrenamiento supervisado sobre el corpus citado. La puntuación de validación reportada es de 0.848 (Pearson r para las dimensiones valoradas y macro-F1 para las dimensiones sí/no bajo el esquema Smith-Ellsworth), lo que sugiere un ajuste razonable sobre el dominio de entrenamiento, aunque sin datos de generalización fuera de él.

## Capacidades

- Clasificación multietiqueta de seis categorías emocionales: anger, disgust, fear, joy, sadness, shame_guilt.
- Predicción de siete dimensiones de appraisal Smith-Ellsworth: attention, certainty, effort, pleasant, responsibility, control, circumstance.
- Salidas continuas en 0..1 con umbrales configurables por tarea en `card.json`.
- Procesamiento bilingüe alemán-inglés.
- Análisis de textos cortos (hasta 256 tokens) como sueños, narrativas o descripciones de eventos.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de diarios de sueños: el modelo puede extraer emociones y dimensiones de appraisal (por ejemplo, control percibido o responsabilidad) de narrativas oníricas, un dominio directamente alineado con el ejemplo de la model card.
- Investigación en psicología cognitiva: permite anotar automáticamente corpus de eventos con dimensiones Smith-Ellsworth para estudios sobre appraisal emocional, reduciendo el coste de anotación manual.
- Análisis de opiniones y reseñas: la combinación de emociones y appraisal permite distinguir no solo qué emoción se expresa sino cómo se atribuye la responsabilidad o el control del evento descrito.
- Moderación de contenido sensible: la detección de shame_guilt, fear o anger con umbrales ajustables puede integrarse en pipelines de revisión de textos generados por usuarios.
- Enriquecimiento de datasets para entrenamiento de modelos generativos: las etiquetas de appraisal pueden usarse como señal auxiliar para fine-tuning de modelos de diálogo empático.
- Análisis de narrativas en alemán e inglés: útil en estudios comparativos cross-lingüe sobre expresión emocional en redes sociales o foros.
- Investigación en humanidades digitales: clasificación de corpus literarios o históricos según dimensiones cognitivas de appraisal.

## Benchmarks y rendimiento

| Metrica | Esquema | Valor |
|---|---|---|
| Pearson r (dimensiones valoradas) / macro-F1 (dimensiones sí/no) | smith-ellsworth-7 | 0.848 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es la puntuación de validación agregada de 0.848 sobre el corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0.8 GB para los pesos (184 M parámetros), más overhead de activaciones; en la práctica menos de 2 GB.
- VRAM estimada en fp16: en torno a 0.4 GB para pesos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para throughput alto: A100, H100 o L4 para servir múltiples peticiones concurrentes.
- Opciones de despliegue: `transformers` (referencia), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no hay versiones GGUF publicadas, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-appraisal-strategies-writer | 184 M | 256 tokens | Emociones + appraisal Smith-Ellsworth (de/en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base, sin cabezas de emoción | MIT | Hugging Face |
| Modelos de emoción tipo GoEmotions (RoBERTa-base) | ~125 M | 512 tokens | Clasificación de emociones (en) | Varía | Hugging Face |

La comparativa directa con alternativas de appraisal es limitada porque la tarea es poco común en modelos open source. Frente al modelo base DeBERTa-v3-base, este modelo añade cabezas específicas pero hereda su ventana de contexto y su naturaleza de encoder. Frente a clasificadores de emoción tipo GoEmotions, cubre un conjunto de etiquetas distinto y añade las dimensiones de appraisal, aunque no se dispone de comparación numérica entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (Hofmann, Troiano y Klinger, 2021); la generalización a otros dominios o estilos de texto no está validada.
- Solo soporta alemán e inglés; otros idiomas no están cubiertos.
- Ventana de contexto limitada a 256 tokens en el ejemplo de uso, insuficiente para documentos largos.
- Riesgo de alucinación en el sentido de predicciones espurias: al ser un clasificador multietiqueta con sigmoide, puede asignar probabilidad no nula a emociones o dimensiones ausentes, especialmente en textos ambiguos.
- Los umbrales de decisión están fijados en `card.json` y pueden no ser óptimos para dominios distintos al de entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar los papers del corpus de entrenamiento según indica la model card.
- Modelo de investigación con muy pocas descargas y sin validación externa conocida; no recomendado para producción crítica sin evaluación propia.
- No dispone de versiones cuantizadas publicadas ni de soporte nativo en runtimes ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-appraisal-strategies-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus de entrenamiento: Hofmann, Troiano, Klinger (2021), "Emotion-Aware, Emotion-Agnostic, or Automatic: Corpus Creation Strategies to Obtain Cognitive Event Appraisal Annotations", WASSA.
- Sitio del grupo: https://emotionanalysis.de
