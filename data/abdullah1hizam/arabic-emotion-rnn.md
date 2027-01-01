# Abdullah1Hizam/arabic-emotion-rnn

## Resumen

`Abdullah1Hizam/arabic-emotion-rnn` es un modelo de clasificación de emociones en texto árabe desarrollado por el usuario Abdullah1Hizam y publicado en Hugging Face. Resuelve una tarea de clasificación multiclase con ocho etiquetas: anger, fear, joy, love, none, sadness, surprise y sympathy. La entrada esperada es texto corto en árabe, fundamentalmente tuits.

El modelo se implementa con Keras/TensorFlow sobre una arquitectura RNN muy ligera: embeddings FastText en árabe (`cc.ar.300`, congelados) seguidos de dos capas `SimpleRNN` (64 y 32 unidades), `Dropout(0.2)` y una capa densa de salida. Se entrenó sobre dos conjuntos del propio autor (`arabic-emotion-tweets-raw` y `arabic-emotion-tweets-cleaned`) con un split estratificado 80/20.

Es relevante ahora como ejemplo práctico de clasificador de emociones en árabe de bajo coste computacional, aunque su rendimiento es modesto (accuracy de 0,5825 y F1 macro de 0,5679 en el conjunto de test de 2000 ejemplos). Resulta útil para prototipos, investigación docente y pipelines de análisis de sentimiento con requisitos ligeros de hardware, no para producción de alta precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embeddings FastText `cc.ar.300` congelados + SimpleRNN(64) + Dropout(0.2) + SimpleRNN(32) + Dense |
| Parámetros totales | No disponible (no se declara el recuento; el repo ocupa 0,8 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de atención; el ejemplo de uso aplica `maxlen=30` tokens con truncado posterior |
| Tipos de cuantización | No disponible (formato Keras nativo, sin cuantizaciones publicadas) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | Keras (`model.keras`) con `tokenizer.json`, `labels.json` y `preprocess.py` |

## Arquitectura y entrenamiento

La arquitectura es una red recurrente simple sobre representaciones estáticas de palabras. Los vectores de entrada provienen de FastText `cc.ar.300` (300 dimensiones, congelados y con licencia CC BY-SA 3.0), y la cobertura de vocabulario declarada es del 68,5 %. Sobre ellos se apilan dos capas `SimpleRNN` de 64 y 32 unidades, con un `Dropout(0.2)` entre ambas, y una capa densa final para las ocho clases. El preprocesado se implementa en `preprocess.py` mediante la función `clean_arabic`.

El entrenamiento usó un split estratificado 80/20 con `validation_split=0.2`, optimizador Adam, tamaño de batch 100 y `EarlyStopping`. El conjunto de evaluación contiene 2000 ejemplos. Como innovación técnica no se declara ninguna; el autor señala explícitamente varias limitaciones metodológicas, entre ellas que el `Tokenizer` se entrenó sobre el conjunto completo antes de la partición, lo que introduce fuga de información en la evaluación.

## Capacidades

- Clasificación multiclase de emociones en texto árabe corto en ocho categorías: anger, fear, joy, love, none, sadness, surprise y sympathy.
- Procesamiento de texto en árabe con una función de limpieza específica (`clean_arabic`).
- Inferencia mediante Keras/TensorFlow con un `Tokenizer` serializado en JSON y un fichero `labels.json` para mapear índices a etiquetas.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe: solo árabe.
- No se declara modo thinking, visión ni audio.
- Incluye una demostración en Hugging Face Spaces (`arabic-emotion-detector`).

## Casos de uso

- Monitorización de redes sociales en árabe: clasificar tuits en tiempo real para segmentar volumen de menciones por emoción (por ejemplo, detectar picos de anger o fear tras un evento) con un coste de inferencia muy bajo.
- Análisis de opinión de clientes en árabe: etiquetar reseñas o comentarios cortos en las ocho categorías para alimentar paneles agregados de satisfacción y frustración.
- Investigación académica y docencia: usar el modelo como línea base reproducible de clasificación de emociones en árabe, dado que el autor publica datasets, código de preprocesado y métricas detalladas por clase.
- Filtrado previo en pipelines de moderación: identificar mensajes con carga emocional negativa (anger, fear, sadness) para priorizar su revisión humana, teniendo en cuenta que la precisión por clase es limitada.
- Enrutamiento de atención al cliente: clasificar mensajes entrantes y dirigir los de tono negativo o de queja hacia agentes especializados o colas prioritarias.
- Enriquecimiento de datasets: etiquetar automáticamente corpus árabes no anotados para generar conjuntos de entrenamiento iniciales de mayor tamaño, que luego se depuran manualmente.
- Análisis de campañas y encuestas abiertas: procesar respuestas de texto libre en árabe y agregar la distribución emocional por segmento o por pregunta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de 2000 ejemplos:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| anger | 0.580 | 0.569 | 0.574 |
| fear | 0.792 | 0.851 | 0.820 |
| joy | 0.465 | 0.392 | 0.426 |
| love | 0.738 | 0.653 | 0.693 |
| none | 0.567 | 0.834 | 0.675 |
| sadness | 0.431 | 0.237 | 0.306 |
| surprise | 0.321 | 0.361 | 0.339 |
| sympathy | 0.717 | 0.703 | 0.710 |

| Métrica agregada | Valor |
|---|---|
| accuracy | 0.5825 |
| precision_macro | 0.5763 |
| recall_macro | 0.5751 |
| f1_macro | 0.5679 |

El autor publica además una matriz de confusión (`confusion_matrix.png`). No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: viable. El modelo está formado por embeddings FastText y dos capas `SimpleRNN` de 64 y 32 unidades, con una longitud de secuencia corta (`maxlen=30`), por lo que el coste por ejemplo es bajo.
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,8 GB y los embeddings de 300 dimensiones dominan el tamaño. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se requieren; opcionalmente cualquier GPU con soporte TensorFlow (por ejemplo, una RTX 4090 o una T4 en cloud) acelera el procesado por lotes.
- Cabe en GPU de consumo: sí, en cualquier modelo con al menos unos pocos GB de memoria.
- Opciones de despliegue: Keras/TensorFlow nativo, TensorFlow Serving, o exportación a otros formatos; el pipeline estándar de la model card carga el `.keras` y el `tokenizer.json` con `tf.keras`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. Como referencia de categoría, el modelo pertenece al grupo de clasificadores ligeros de texto árabe basados en embeddings estáticos y redes recurrentes; no se han encontrado tablas comparativas publicadas por el autor.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Abdullah1Hizam/arabic-emotion-rnn | No disponible | No disponible (`maxlen=30` en el ejemplo) | CC BY-SA 3.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento bajo en clases clave: F1 de 0,306 en sadness, 0,339 en surprise y 0,426 en joy; f1_macro de 0,5679.
- Fuga de datos en la evaluación: el `Tokenizer` se entrenó sobre el conjunto completo antes de la partición, por lo que las métricas reportadas pueden estar sobreestimadas.
- Cobertura de vocabulario limitada: FastText cubre el 68,5 % del vocabulario, lo que degrada las predicciones sobre términos fuera del vocabulario.
- Sesgo hacia la clase `none`, con recall de 0,834 frente a recalls muy bajos en sadness (0,237) y joy (0,392).
- Preprocesado agresivo: los emojis se eliminan pese a su relevancia emocional, lo que perjudica la detección de emociones en texto informal.
- Dificultades declaradas por el autor con la ironía y con las variantes dialectales del árabe.
- Arquitectura `SimpleRNN` sin mecanismos de atención: la capacidad de capturar dependencias largas es limitada y el ejemplo de uso trunca a 30 tokens.
- Riesgo de etiquetado erróneo si se usa como fuente automática de datos: conviene revisión humana, especialmente en joy, sadness y surprise.
- Licencia CC BY-SA 3.0: permite uso comercial con atribución, pero impone compartir bajo la misma licencia las obras derivadas; los embeddings FastText subyacentes tienen la misma licencia y deben cumplir sus condiciones.
- No se declara robustez fuera de tuits cortos en árabe; el uso sobre textos largos o de otros dominios no está validado.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), ya que no es un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullah1Hizam/arabic-emotion-rnn
- Dataset crudo: https://huggingface.co/datasets/Abdullah1Hizam/arabic-emotion-tweets-raw
- Dataset limpio: https://huggingface.co/datasets/Abdullah1Hizam/arabic-emotion-tweets-cleaned
- Demostración en Hugging Face Spaces: https://huggingface.co/spaces/Abdullah1Hizam/arabic-emotion-detector
- Embeddings FastText `cc.ar.300`: no disponible en la información proporcionada
