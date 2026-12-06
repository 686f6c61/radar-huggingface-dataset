# AhamedT04/textsense-distilcamembert-sentiment-3c

## Resumen

TextSense DistilCamemBERT sentiment 3c es un clasificador de sentimiento en francés con tres clases (`negative`, `neutral`, `positive`) desarrollado por Ahamed Tidiane Tall como modelo principal de la aplicación TextSense. Parte de `cmarkea/distilcamembert-base-sentiment`, un DistilCamemBERT entrenado originalmente para predecir de 1 a 5 estrellas en reseñas de Amazon y Allociné, y sustituye su cabeza de 5 clases por una de 3 clases inicializada a partir de la original (negativo = media de 1★ y 2★, neutro = 3★, positivo = media de 4★ y 5★), seguida de un fine-tuning completo.

El modelo resuelve un problema concreto: los clasificadores de sentimiento binarios o derivados de reseñas fallan sistemáticamente en textos factuales, preguntas y consignas, que no expresan valencia. La inclusión de una clase neutra real, junto con la calibración de un umbral de confianza (0,81), permite distinguir entre predicciones fiables y casos que requieren revisión humana. Con 68,1 millones de parámetros y un repositorio de 0,4 GB, es un modelo pequeño y desplegable en CPU.

Es relevante por su proceso de evaluación: dos conjuntos de test nunca usados durante el entrenamiento, intervalos de confianza por bootstrap, análisis por fenómeno lingüístico (negación, ironía, contraste, texto factual) y una versión ONNX int8 con métricas publicadas. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilCamemBERT (transformer encoder, 6 capas) + cabeza de clasificación de 3 clases |
| Parametros totales | 68.097.027 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens en entrenamiento, 512 tokens en inferencia |
| Tipos de cuantizacion | ONNX int8 (cuantización dinámica per-channel con `reduce_range`); safetensors en fp32 en la raíz del repo |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (`onnx/model.int8.onnx`, 69 MB) |

## Arquitectura y entrenamiento

DistilCamemBERT es una destilación de CamemBERT con 6 capas y unos 68 millones de parámetros, orientada a clasificación de texto en francés. Sobre el checkpoint base `cmarkea/distilcamembert-base-sentiment` (revisión `5716940`), el autor reemplazó la cabeza de 5 estrellas por una de 3 clases, inicializando los pesos nuevos a partir de la cabeza original para conservar la información aprendida sobre valencia, y aplicó fine-tuning completo con AdamW (learning rate 3e-5, weight decay 0,01), planificación lineal con 10 % de warmup, batch de 16 y un máximo de 4 épocas con early stopping por macro-F1 de validación (paciencia 2). El entrenamiento se ejecutó en CPU (Intel Core i7-1255U, 12 hilos) en unos 9 minutos, con semilla 42.

Los datos provienen de la parte francesa de `cardiffnlp/tweet_sentiment_multilingual` (revisión `14b13ed`): 1.839 ejemplos de entrenamiento, 324 de validación y 870 de test, con tres clases equilibradas. La configuración se fijó antes de consultar los conjuntos de test, y las variantes con otras semillas (13 y 7) se usaron para medir estabilidad (macro-F1 0,883 ± 0,003 en el conjunto de evaluación propio y 0,724 ± 0,004 en tweets), no para seleccionar el mejor resultado. El umbral de confianza de 0,81 se calibró sobre validación y se almacena en `config.json` como `textsense_confidence_threshold`.

## Capacidades

- Clasificación de sentimiento en tres clases (`negative`, `neutral`, `positive`) para textos cortos y medios en francés.
- Manejo explícito de la clase neutra en textos factuales, preguntas y consignas, fenómeno en el que el modelo base fallaba casi por completo (exactitud 0,00–0,05 frente a 0,93–1,00 de este modelo).
- Robustez ante negación (0,97) y contraste (0,97) en el conjunto de evaluación propio.
- Detección de baja confianza mediante umbral calibrado, útil para derivar casos a revisión humana.
- Capacidad multilingüe: no disponible; solo francés.
- Tool calling / function calling: no disponible (es un modelo de clasificación, no generativo).
- Razonamiento multi-step o agentes: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Moderación de comentarios en comunidades francófonas: clasificar mensajes de usuarios en negativos, neutros y positivos, usando el umbral de 0,81 para enviar solo los casos dudosos a revisión humana y reducir la carga de moderadores.
- Análisis de opiniones de producto: procesar reseñas cortas en francés y agregar la distribución de sentimiento por producto; el modelo está entrenado parcialmente en dominio de reseñas (Allociné, Amazon) y generaliza a tweets y frases cotidianas.
- Enrutamiento de tickets de soporte: detectar el tono de un mensaje entrante para priorizar clientes con sentimiento negativo, con la clase neutra evitando falsos positivos en mensajes puramente informativos o preguntas.
- Monitorización de reputación en redes sociales: analizar lotes de tuits en francés con la versión ONNX int8 (unas 3 veces más rápida en CPU) en un pipeline de ingesta sin GPU.
- Análisis de encuestas abiertas: clasificar respuestas de texto libre en francés y calcular la proporción de respuestas negativas, neutras y positivas por segmento, con intervalos de confianza derivados de la calibración.
- Filtro previo en pipelines de datos: descartar o etiquetar automáticamente textos neutros antes de un análisis más costoso, aprovechando la clase neutra y el bajo coste computacional del modelo (68 M de parámetros).
- Despliegue en dispositivos sin GPU: el modelo entrena y se ejecuta en CPU; la versión int8 de 69 MB cabe en entornos con poca memoria y sirve para clasificación en tiempo real de mensajes de chat.

## Benchmarks y rendimiento

Macro-F1 con intervalo de confianza al 95 % (bootstrap, 1.000 remuestreos):

| Modelo | `textsense_eval_v1` (360 frases, otro dominio) | `tweets_fr_test` (870 tuits) |
|---|---|---|
| Modelo original (estrellas agrupadas) | 0,510 [0,480–0,541] | 0,363 [0,335–0,390] |
| TF-IDF + regresión logística | 0,513 [0,462–0,564] | 0,264 [0,238–0,292] |
| Este modelo | 0,885 [0,851–0,917] | 0,723 [0,692–0,754] |
| Este modelo, ONNX int8 | 0,887 | 0,692 |

Por clase (precisión / recall / F1):

| Clase | `textsense_eval_v1` | `tweets_fr_test` |
|---|---|---|
| negative | 0,89 / 0,84 / 0,87 | 0,77 / 0,82 / 0,79 |
| neutral | 0,93 / 0,84 / 0,88 | 0,75 / 0,65 / 0,70 |
| positive | 0,85 / 0,97 / 0,91 | 0,66 / 0,70 / 0,68 |

Exactitud por fenómeno en `textsense_eval_v1` (n = número de ejemplos):

| Fenómeno | n | Modelo original | Este modelo |
|---|---|---|---|
| explícito | 80 | 0,99 | 1,00 |
| negación | 40 | 0,95 | 0,97 |
| contraste | 30 | 0,90 | 0,97 |
| implícito | 30 | 0,90 | 0,80 |
| ironía | 15 | 0,27 | 0,20 |
| factual | 45 | 0,00 | 0,93 |
| pregunta | 20 | 0,05 | 1,00 |
| consigna / anuncio | 20 | 0,00 | 0,80 |
| léxico emocional sin juicio | 15 | 0,07 | 0,33 |

Estabilidad con tres semillas (42, 13, 7): macro-F1 0,883 ± 0,003 en `textsense_eval_v1` y 0,724 ± 0,004 en `tweets_fr_test`.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (68 M de parámetros, unos 272 MB de pesos); la versión ONNX int8 ocupa 69 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada. El autor entrenó y evaluó en CPU (Intel Core i7-1255U, 12 hilos).
- Cabe en cualquier GPU consumer y en CPU de portátil; el repositorio completo pesa 0,4 GB.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, ONNX Runtime con `onnx/model.int8.onnx`, Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el repo). vLLM, llama.cpp, Ollama y TGI no están indicados para este tipo de modelo en la información disponible.
- Latencia y throughput: la versión ONNX int8 es aproximadamente 3 veces más rápida que la fp32 en CPU según la model card; no se publican cifras absolutas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 en `textsense_eval_v1` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilCamemBERT 3c) | 68,1 M | 512 tokens (inferencia) | 0,885 | MIT | Hugging Face, ONNX int8 |
| `cmarkea/distilcamembert-base-sentiment` (original, estrellas agrupadas) | ~68 M | 512 tokens | 0,510 | no disponible en la información | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no disponible | no aplica | 0,513 | no disponible | no disponible |

No se dispone de datos de otros clasificadores de sentimiento en francés comparables en la información proporcionada.

## Limitaciones y advertencias

- Ironía: exactitud de 0,20 en el conjunto de evaluación propio (15 ejemplos), inferior al modelo original (0,27); no es fiable para detectar sarcasmo.
- Texto implícito: 0,80 frente a 0,90 del modelo original; el fine-tuning mejora lo factual y las preguntas pero degrada ligeramente la inferencia implícita.
- Léxico emocional sin juicio: 0,33 de exactitud; textos con palabras emocionales pero sin valoración real se clasifican mal.
- Longitud: textos de más de 512 tokens se truncan; el entrenamiento se hizo con 128 tokens, por lo que el rendimiento en secuencias largas no está validado.
- Dominio: entrenado con tuits franceses; el rendimiento cae en el conjunto de otro dominio (0,885 en `textsense_eval_v1` frente a 0,723 en `tweets_fr_test`), con especial debilidad en la clase positiva en tweets (F1 0,68).
- Idiomas: solo francés; no se ha evaluado en otras lenguas.
- Uso previsto restringido por el autor: no apto para decisiones individuales de alto impacto (selección de personal, moderación automática sin control humano, salud) ni para detección fina de emociones.
- Alucinación: al ser un clasificador, no genera texto; el riesgo equivalente es la sobreconfianza en predicciones erróneas, mitigado parcialmente por el umbral de 0,81 y la etiqueta `low_confidence`.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhamedT04/textsense-distilcamembert-sentiment-3c
- Modelo base: https://huggingface.co/cmarkea/distilcamembert-base-sentiment
- Dataset de entrenamiento: https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual
- Repositorio de la aplicación TextSense: https://github.com/AhamedT04/TexteSense
- Demo en línea: https://textesense.onrender.com
