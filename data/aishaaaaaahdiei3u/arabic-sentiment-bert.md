# Aishaaaaaahdiei3u/arabic-sentiment-bert

## Resumen

`arabic-sentiment-bert` es un modelo de clasificación de texto en árabe que etiqueta reseñas en tres clases de sentimiento: negativo, neutro y positivo. Lo publica el usuario de Hugging Face Aishaaaaaahdiei3u (Aisha Mohammed, Universidad de Ciencia y Tecnología, Taiz, rama de Al-Hawban) como segunda iteración de un proyecto académico; parte del modelo base `aubmindlab/bert-base-arabertv02` y se ha ajustado sobre una mezcla de LABR y Arabic 100K Reviews.

El problema que resuelve es el análisis de sentimiento en árabe estándar sobre reseñas de libros y textos generales, incluyendo la clase neutra, que suele ser la más difícil de separar. Es relevante porque ofrece pesos safetensors y una versión ONNX INT8 para navegador, con métricas de test publicadas y trazabilidad del proceso de ajuste (dos épocas, selección por Macro F1).

Arquitectura BERT base (encoder transformer) con 135.195.651 parámetros y ventana de entrenamiento de 64 tokens. La licencia es Apache 2.0 para los pesos, aunque el autor advierte que los derechos de los textos fuente pertenecen a sus titulares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer), base `aubmindlab/bert-base-arabertv02` |
| Parametros totales | 135.195.651 (más cabeza de clasificación de 3 clases) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens en el ajuste (tokenizador AraBERTv02 con vocabulario propio); la arquitectura base admite hasta 512, pero no se validó más allá de 64 |
| Tipos de cuantizacion | FP16 y ONNX INT8 (versión para navegador publicada en el Space) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Apache 2.0 (pesos); derechos de los textos fuente reservados a sus titulares |
| Formato de pesos | safetensors (`model.safetensors`, FP16), además de ONNX INT8 en el Space |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `aubmindlab/bert-base-arabertv02`, un encoder BERT base preentrenado sobre grandes volúmenes de texto árabe. En la segunda iteración se congelaron las capas de embeddings y las 11 primeras capas del encoder, y se entrenaron la última capa, la capa de pooling y la cabeza de clasificación de 3 clases. Se usaron 7.164 ejemplos de entrenamiento, batch de 32, longitud máxima de 64 tokens, optimizador AdamW con tasa de aprendizaje 0,00003 y dos épocas. El checkpoint se seleccionó por Macro F1 sobre un conjunto de validación de 894 reseñas (época 1: 62,98 % de precisión y Macro F1 0,6317; época 2: 64,77 % y 0,6429).

Los datos proceden de una mezcla propia (`Aishaaaaaahdiei3u/arabic-sentiment-reviews`), construida a partir de LABR (reseñas de libros con estrellas 1–5, mapeadas a negativo 1–2, neutro 3, positivo 4–5) y `arabic_100k_reviews` (Positive/Mixed/Negative, mapeadas a positivo/neutro/negativo). El conjunto completo tiene 8.956 ejemplos balanceados (unas 2.983 instancias por clase), con partición estratificada 7.164 / 894 / 898. La versión inicial se entrenó sobre una muestra equilibrada de 3.000 ejemplos. No hay datos publicados de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Clasificación de texto en árabe en tres etiquetas: `negative`, `neutral` y `positive`.
- Análisis de sentimiento sobre reseñas de libros (dominio LABR) y textos generales (dominio Arabic 100K).
- Inferencia vía `transformers` (`pipeline("text-classification")`) sin necesidad de código de integración manual.
- Ejecución en navegador mediante el modelo ONNX INT8 publicado en el Space de Gradio.
- Ajuste opcional de la decisión para la clase neutra (subir el logit de neutro en 0,35 antes de softmax), que mejora la detección de neutros.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un modelo discriminativo de clasificación.

## Casos de uso

- Monitorización de reseñas de libros en árabe: se pasa cada reseña truncada a 64 tokens y se agrega el porcentaje de opiniones negativas, neutras y positivas por título o catálogo; la mezcla de entrenamiento incluye LABR, segmento clave para este escenario.
- Clasificación a escala de comentarios de usuarios en un foro o marketplace: el modelo es reversible a safetensors y ONNX, con ~52 ms de latencia mediana en CPU Xeon con dos hilos, lo que permite lotes de alta concurrencia en servidor sin GPU.
- Análisis de encuestas abiertas: pese a la ventana de 64 tokens, se puede partir cada respuesta en fragmentos y agregar los logits por documento para estimar la distribución de sentimiento.
- Etiquetado asistido en un pipeline de anotación: se prefiltran neutrales o positivos para que los anotadores humanos solo revisen los casos de baja confianza, dado que la clase neutra concentra la mayor parte del error.
- Clasificación en cliente o extensión de navegador: la versión ONNX INT8 permite puntuar críticas directamente en el dispositivo sin enviar texto al servidor, útil para privacidad.
- Detección de riesgo reputacional en referencias arabo-hablantes: aplicar el umbral sobre logits de `negative` para activar alertas cuando el modelo identifica la reseña como negativa con cierta confianza, y revisar manualmente las cercanas al umbral.
- Investigación sobre neutralización de dominios: sirve como línea base para experimentos de adaptación de dominio en árabe (por ejemplo, reseñas de restaurantes), que el autor no evaluó y deja como trabajo futuro.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test (898 reseñas):

| Version | Precision | Macro F1 |
|---|---|---|
| V1 (registro de entrenamiento) | 61,80 % | 0,6075 |
| V2, representaciones almacenadas FP16 | 62,69 % | 0,6230 |
| V2, PyTorch completo | 62,69 % | 0,6230 |
| V2, ONNX INT8 para navegador | 62,81 % | 0,6256 |

Matriz de confusión de la versión ONNX INT8 (filas = clase real, columnas = predicción; orden: negativo, neutro, positivo):

| Clase real | Negativo | Neutro | Positivo |
|---|---|---|---|
| Negativo | 203 | 63 | 33 |
| Neutro | 73 | 145 | 81 |
| Positivo | 17 | 67 | 216 |

Métricas de validación por época: época 1 (loss 0,7658; precisión 62,98 %; Macro F1 0,6317), época 2 (loss 0,7289; precisión 64,77 %; Macro F1 0,6429). Con el ajuste de logits de neutro (+0,35) el F1 de neutro en test sube del 50,52 % al 54,52 % y las instancias neutras detectadas pasan de 145 a 178 sobre 299, con un descenso de la precisión de neutro del 52,73 % al 50,28 % y un aumento de precisión global de una sola unidad (564 → 565 de 898).

Prueba independiente (no usada para ajustar): 29 aciertos sobre 36 ejemplos yemeníes sintéticos redactados con ayuda de ChatGPT, muestra pequeña que no representa a clientes reales. La versión V1 obtuvo 61,80 % / 0,6075, frente al 62,69 % / 0,6230 de V2 en el mismo test.

No hay resultados publicados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia en FP32/FP16: parámetros de 135,2 M → ~540 MB en FP32, ~270 MB en FP16, ocupación pico práctica por debajo de 1 GB en GPU.
- Inferencia con ONNX INT8: medida en Xeon Platinum 8573C con ONNX Runtime 1.32.0 y dos hilos, 1513,9 MiB de memoria máxima del proceso completo (incluye runtime y tokenizador), 3,687 s de carga de sesión y tokenizador, latencia mediana de 52,4 ms por petición y p95 de 99,1 ms; los tiempos incluyen tokenización e inferencia y excluyen descarga.
- GPU: cabe holgadamente en cualquier GPU consumer con más de 1 GB de VRAM (GTX 1650, RTX 3060, RTX 4090), así como en T4, A100 o H100 sin necesidad de paralelización.
- CPU: es viable como servicio con vLLM no aplica (modelo de clasificación, no generativo); alternativas: `transformers` en servidor, `text-embeddings-inference`, ONNX Runtime y ejecución directa en navegador mediante WebGPU/WASM (la versión INT8 está publicada en el Space).
- Detalle importante: el autor remarca que la versión de navegador mide con ONNX Runtime en CPU; los resultados en móvil y navegador pueden variar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Aishaaaaaahdiei3u/arabic-sentiment-bert` (este) | 135,2 M | 64 tokens (ajuste) | 3 clases (neg/neut/pos) | Apache 2.0 | Hugging Face + ONNX INT8 + Space |
| `aubmindlab/bert-base-arabertv02` (base) | ~136 M | 512 tokens (preentrenamiento) | Sin cabeza de clasificación (necesita ajuste) | Apache 2.0 (según el autor del base) | Hugging Face |
| `Aishaaaaaahdiei3u/arabic-sentiment-bert` V1 (revisión `140fed49...`) | 135,2 M | 64 tokens | 3 clases | Apache 2.0 | Hugging Face |
| `CAMeL-Lab/bert-base-arabic-camelbert-*` (familia) | variable, base ~135 M | hasta 512 tokens | requiere ajuste para sentimiento | depende del modelo | Hugging Face |

No se han publicado en la información disponible comparativas numéricas con otros modelos de análisis de sentimiento en árabe; el único contraste cuantitativo documentado es frente a la propia V1, que mejora 0,89 puntos de precisión y 0,0155 de Macro F1.

## Limitaciones y advertencias

- Ventana de entrenamiento de solo 64 tokens: reseñas más largas se truncan al uso, con la consiguiente pérdida de señal; evaluar con `max_length=64` como mínimo y no asumir comportamiento fuera de esa longitud.
- El rendimiento en el dominio de destino es mediocre: 62,8 % de precisión y 0,6256 de Macro F1 en test, con confusión notable entre neutro y las otras dos clases (81 neutrales predichos como positivos, 73 como negativos).
- La clase neutra es la más débil: influye la ambigüedad del mapeo de etiquetas del dataset (Mixed → neutro, 3 estrellas → neutro).
- No se ha evaluado en datos yemeníes reales ni en muestras independientes de restaurantes de Taiz; el único test fuera de distribución son 36 ejemplos sintéticos, no representativos.
- Sesgos de dominio y de género textual: LABR son reseñas de libros y Arabic 100K textos generales; el modelo puede degradar en dialectos, jerga o dominios alejados (restaurantes, redes sociales, noticias).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay riesgo de falsos positivos/negativos en la clasificación; usar umbrales por clase y revisión humana en decisiones sensibles.
- Licencia Apache 2.0 sobre los pesos, pero el autor advierte que los textos originales mantienen los derechos de sus titulares y que el uso del dataset requiere verificar los permisos de las fuentes.
- Trazabilidad: los archivos `training_summary.json`, `classification_report.txt` y los ONNX antiguos pertenecen a la V1; el ONNX INT8 aprobado para navegador se publica en el Space, no en el repo principal. El entrenamiento se hizo con apoyo de ChatGPT, según el propio autor.
- Repositorio pequeño (1,7 GB, 73 descargas) y sin validación comunitaria; conviene reproducir la evaluación antes de integrarlo en producción.
- Limitación de idioma: solo árabe; entradas en otros idiomas o mezclas de alfabetos pueden producir salidas sin sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/arabic-sentiment-reviews
- Versión V1: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert/tree/140fed49d72bbf6ec535121d9da2a225759b7495
- Notebook de entrenamiento: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert/blob/main/AraBERT-v2.ipynb
- Demostración (Space): https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-sentiment-gradio
- ONNX INT8 para navegador: https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-sentiment-gradio/blob/main/arabert-int8.onnx
- Revisión del dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/arabic-sentiment-reviews/tree/2b32c0c0e44c70a632a374fcf0c445deb48d6893
- Archivos de métricas y matriz de confusión en el repo: `metrics.json`, `full-test.json`, `web-test.json`, `neutral.json`, `learning.png`, `yemen-test.json`

No se han encontrado en la búsqueda web enlaces relevantes a este modelo: los resultados devueltos corresponden a la filmografía de un director de cine y no guardan relación con el proyecto.
