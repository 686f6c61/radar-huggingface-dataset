# AL-mozahem/NLP-03-Arabic-Sentiment-Finetuned

## Resumen

NLP-03-Arabic-Sentiment-Finetuned es un modelo de clasificación de sentimiento en árabe obtenido mediante fine-tuning de CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT base preentrenado específicamente para árabe por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. El autor, AL-mozahem, lo publica como parte de un proyecto educativo de investigación, no como un modelo fundacional nuevo.

El modelo resuelve una tarea concreta: clasificar texto en árabe en tres etiquetas de sentimiento (Negative, Neutral, Positive). Con 109 millones de parámetros y una ventana de contexto típica de BERT base (512 tokens), está pensado para experimentación académica y para despliegue ligero en navegador mediante Transformers.js con cuantización q8.

Su relevancia es limitada pero útil: cubre el hueco de modelos de sentimiento en árabe con licencia permisiva (CC-BY-4.0), pesos en safetensors y ONNX, y métricas de evaluación publicadas por el propio script de entrenamiento (accuracy 0,8677 y macro-F1 0,7939 sobre 650 muestras de test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder-only) |
| Parametros totales | 109.083.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT base estandar: 512 tokens) |
| Tipos de cuantizacion | float32 (ONNX, 416,32 MB) y q8 (ONNX, 104,75 MB) |
| Idiomas soportados | arabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX (model_quantized.onnx para q8) |

## Arquitectura y entrenamiento

El modelo parte de CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT base de 12 capas y 109 millones de parámetros preentrenado sobre corpus árabes mixtos (árabe moderno estándar, dialectos y árabe clásico). Sobre esa base se añadió una cabeza de clasificación de secuencias para tres clases (Negative, Neutral, Positive) y se realizó fine-tuning supervisado durante 3 épocas.

El conjunto de datos es HebArabNlpProject/ArabicSentimentDataSet, del que se usó un subconjunto con 12.000 muestras de entrenamiento, 650 de validación y 650 de test. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales; se trata de un fine-tuning supervisado estándar. El autor advierte explícitamente de que las métricas provienen del script de entrenamiento y miden únicamente ese subconjunto reservado, sin validación independiente de calidad de producción.

## Capacidades

- Clasificación de texto en árabe en tres etiquetas de sentimiento: Negative, Neutral, Positive.
- Inferencia en Python mediante `transformers.pipeline('text-classification', ...)`.
- Inferencia en navegador mediante Transformers.js v3 con `dtype: 'q8'` y el archivo `onnx/model_quantized.onnx`.
- Exportación a ONNX en precisión float32 y q8 para despliegue ligero.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio: es un encoder de clasificación, no un modelo generativo.
- Capacidad multilingüe limitada al árabe; no se ha evaluado en otros idiomas ni en dialectos fuera del conjunto de datos.

## Casos de uso

- Análisis de opiniones en redes sociales árabes: el modelo clasifica publicaciones o comentarios en Negative, Neutral o Positive, lo que permite agregar el sentimiento por tema o por período en un pipeline de monitorización.
- Moderación de comentarios en foros y plataformas de contenido en árabe: se puede usar como primera capa de filtrado para detectar mensajes negativos y derivarlos a revisión humana.
- Encuestas de satisfacción en árabe: clasificación automática de respuestas abiertas para obtener métricas agregadas de satisfacción sin etiquetado manual.
- Análisis de reseñas de productos o servicios en árabe: extracción de polaridad a escala para informes de reputación o cuadros de mando.
- Investigación académica en procesamiento de lenguaje natural árabe: el modelo sirve como línea base reproducible con métricas publicadas y licencia permisiva para comparar técnicas de fine-tuning.
- Despliegue en navegador o en dispositivos con recursos limitados: gracias a la versión ONNX q8 de 104,75 MB, puede ejecutarse en el cliente con Transformers.js sin servidor backend.
- Clasificación por lotes en pipelines de datos: con un throughput de evaluación de aproximadamente 930 muestras por segundo en el entorno de entrenamiento, es adecuado para procesar grandes volúmenes de texto árabe en batch.

## Benchmarks y rendimiento

Métricas de evaluación sobre el conjunto de test reservado (650 muestras), según el script de entrenamiento del autor:

| Metrica | Valor |
|---|---|
| eval_loss | 0,499229 |
| eval_accuracy | 0,86769 |
| eval_macro_f1 | 0,79387 |
| eval_weighted_f1 | 0,86135 |
| eval_runtime (s) | 0,6984 |
| eval_samples_per_second | 930,735 |
| eval_steps_per_second | 58,708 |
| epocas | 3,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores corresponden exclusivamente al subconjunto de test del dataset HebArabNlpProject/ArabicSentimentDataSet y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,45 GB de pesos (416,32 MB en ONNX), más overhead de activaciones; cabe holgadamente en cualquier GPU con 2 GB o más.
- VRAM estimada en q8: aproximadamente 0,11 GB de pesos (104,75 MB), apta para CPU y para ejecución en navegador.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo consumer como RTX 3060, RTX 4090 o superiores es más que suficiente; también A100 o H100 si se integra en un servidor compartido.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, Transformers.js v3 en navegador, y servidores de inferencia compatibles con modelos de clasificación como TGI o vLLM (aunque estos están más orientados a modelos generativos).
- Latencia y throughput estimados: el autor reporta 930,735 muestras por segundo en evaluación con el entorno de entrenamiento; no se proporcionan cifras de latencia por petición ni de throughput en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AL-mozahem/NLP-03-Arabic-Sentiment-Finetuned | 109 M | no disponible (BERT base: 512) | Clasificacion de sentimiento en arabe (3 clases) | CC-BY-4.0 | Hugging Face, ONNX, Transformers.js |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | 109 M | 512 | Modelo base preentrenado en arabe | no disponible en la informacion proporcionada | Hugging Face |
| Modelos de sentimiento en arabe basados en AraBERT | ~110 M | 512 | Clasificacion de sentimiento en arabe | variable segun modelo | Hugging Face |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de precisión o F1 frente a ellas.

## Limitaciones y advertencias

- Uso educativo y de investigación: el autor indica explícitamente que el modelo no está validado para producción.
- Riesgo de alucinación y sesgo: las salidas pueden ser incorrectas o sesgadas; no se han auditado sesgos por dialecto, género o dominio.
- Cobertura lingüística limitada: solo se ha evaluado en árabe y sobre el dominio del dataset de origen; dialectos y dominios fuera de ese conjunto no están establecidos.
- Métricas no verificadas de forma independiente: los resultados provienen del script de entrenamiento del autor sobre un subconjunto de 650 muestras de test, lo que implica un intervalo de confianza amplio.
- Restricciones de licencia: CC-BY-4.0 exige atribución y conservar los créditos y obligaciones de la fuente original; es compatible con uso comercial siempre que se cumplan esas condiciones.
- No debe usarse para decisiones de alto impacto o punitivas basadas únicamente en sus predicciones.
- Las anotaciones del dataset pertenecen a sus autores originales; el modelo hereda cualquier sesgo de etiquetado de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AL-mozahem/NLP-03-Arabic-Sentiment-Finetuned
- Dataset de origen: https://huggingface.co/datasets/HebArabNlpProject/ArabicSentimentDataSet
- Dataset preparado por el autor: https://huggingface.co/datasets/AL-mozahem/NLP-03-Arabic-Sentiment-Data
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
