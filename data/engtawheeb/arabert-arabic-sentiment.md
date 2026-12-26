# engtawheeb/arabert-arabic-sentiment

## Resumen

AraBERTv02 — Arabic Sentiment Analysis es un modelo de clasificación de texto en árabe desarrollado por el usuario de Hugging Face engtawheeb. Se trata de un ajuste fino (fine-tuning) de `aubmindlab/bert-base-arabertv02`, un transformer BERT preentrenado específicamente para árabe, que clasifica reseñas y textos en tres categorías de sentimiento: Negative (0), Mixed (1) y Positive (2).

El modelo resuelve la tarea de análisis de sentimiento en árabe con granularidad de tres clases, incluyendo una clase intermedia "Mixed" que captura opiniones mixtas o neutras, algo poco frecuente en los clasificadores binarios habituales. Con 135,2 millones de parámetros y una ventana de contexto de 128 tokens, está orientado a la inferencia rápida tanto en servidor (PyTorch/ONNX) como en navegador mediante Transformers.js gracias a sus pesos cuantizados en QInt8.

Su relevancia actual radica en que combina un backbone específico para árabe (AraBERTv02) con un pipeline completo de publicación: pesos en safetensors, exportación ONNX fp32 y QInt8, demo en un Space de Hugging Face y notebook de entrenamiento extremo a extremo. Bajo licencia Apache 2.0, es directamente utilizable en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base AraBERTv02 |
| Parametros totales | 135.195.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max sequence length de entrenamiento) |
| Tipos de cuantizacion | ONNX fp32 y ONNX QInt8 (cuantizacion dinamica sobre capas MatMul) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp32 y QInt8) |

## Arquitectura y entrenamiento

El modelo parte de `aubmindlab/bert-base-arabertv02`, un transformer tipo BERT encoder con 12 capas y 135,2 millones de parámetros, preentrenado en árabe. Sobre esta base se realizó un ajuste fino supervisado para clasificación de secuencias con tres etiquetas (Negative, Mixed, Positive) durante 3 épocas, con learning rate 2e-5, batch size 32, weight decay 0.01 y longitud máxima de secuencia de 128 tokens.

Los datos de entrenamiento provienen de una muestra balanceada del dataset `abedkhooli/arabic-100k-reviews`, dividida en 12.000 ejemplos de entrenamiento, 1.500 de validación y 1.500 de test (500 por clase). No se indica en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales; se trata de un fine-tuning supervisado clásico. Como innovación práctica destacable, el autor publica una versión ONNX con cuantización dinámica QInt8 apta para Transformer.js y despliegue en navegador.

## Capacidades

- Clasificación de sentimiento en texto árabe en tres clases: Negative, Mixed y Positive.
- Manejo de reseñas y opiniones con polaridad mixta o neutra (clase Mixed).
- Inferencia en servidor con PyTorch (safetensors) y con ONNX Runtime (fp32 o QInt8).
- Ejecución en navegador mediante Transformers.js con los pesos ONNX cuantizados.
- Compatible con el pipeline `text-classification` de la librería `transformers`.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un clasificador puro de secuencias.

## Casos de uso

- Moderación de reseñas en plataformas de comercio electrónico árabe: el modelo permite etiquetar automáticamente reseñas de usuarios como positivas, negativas o mixtas con una ventana de 128 tokens, suficiente para reseñas cortas y medias típicas de marketplaces.
- Monitorización de redes sociales y foros en árabe: clasificación por lotes de comentarios y publicaciones para detectar opiniones negativas y priorizar alertas de atención al cliente con un throughput alto al estar cuantizado en ONNX QInt8.
- Análisis de opiniones de clientes en aplicaciones de reseñas de hoteles y restaurantes: la clase Mixed permite separar críticas con componentes positivos y negativos (por ejemplo, "el sitio es bonito pero los precios son altos"), lo que afina los informes de satisfacción.
- Inferencia en el cliente (navegador) con Transformers.js: los pesos ONNX QInt8 permiten clasificar reseñas o comentarios directamente en la app web sin enviar datos a un servidor, útil para aplicaciones de privacidad o entornos con conectividad limitada.
- Enriquecimiento de datasets para análisis de mercado: clasificación masiva de 100.000+ reseñas árabes para generar series temporales de sentimiento por producto o categoría.
- Filtrado de feedback en encuestas internas de atención al cliente: integración como microservicio de Hugging Face Endpoints para etiquetar automáticamente respuestas abiertas en árabe antes de su agregación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test equilibrado de 1.500 muestras (500 por clase):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Baseline (TF-IDF + LogisticRegression) | 66,13% | 66,17% |
| Fine-tuned AraBERTv02 (este modelo) | 72,40% | 72,34% |

Desglose por clase del modelo fine-tuneado:

| Clase | Precision | Recall | F1-Score | Support |
|---|---|---|---|---|
| Negative | 0,78 | 0,77 | 0,77 | 500 |
| Mixed | 0,64 | 0,62 | 0,63 | 500 |
| Positive | 0,74 | 0,78 | 0,76 | 500 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5-0,6 GB para los pesos (135M parámetros a 4 bytes) más overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada con ONNX QInt8: aproximadamente 0,15-0,2 GB, apta para CPU y ejecución en navegador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100, H100 o incluso iGPU son suficientes. No requiere GPUs de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, Transformers.js, Text Embeddings Inference (tag `text-embeddings-inference`), Hugging Face Inference Endpoints (tag `endpoints_compatible`) y vLLM/llama.cpp no están indicados en la información disponible para este modelo de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño del modelo (135M) y la cuantización QInt8 sugieren inferencia en decenas de milisegundos por secuencia en GPU y de baja latencia en CPU, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engtawheeb/arabert-arabic-sentiment | 135,2M | 128 tokens | Sentimiento árabe 3 clases | Apache 2.0 | Hugging Face + ONNX + Transformers.js |
| aubmindlab/bert-base-arabertv02 | 135,2M | 512 tokens (config base) | Modelo base árabe (preentrenado) | Apache 2.0 | Hugging Face |
| Modelos de análisis de sentimiento árabe basados en XLM-R / MARBERT | 278M aprox. | 512 tokens aprox. | Sentimiento / clasificación árabe | variable | Hugging Face |

Nota: no se dispone en la información proporcionada de benchmarks comparativos con modelos de terceros; la única comparación publicada es frente al baseline TF-IDF + LogisticRegression (66,13% accuracy frente a 72,40% del modelo fine-tuneado).

## Limitaciones y advertencias

- Ventana de contexto limitada a 128 tokens: textos más largos se truncan, lo que puede degradar la precisión en reseñas extensas o documentos largos.
- La clase Mixed es la menos fiable (F1 de 0,63 frente a 0,76-0,77 de Positive y Negative): la clasificación de opiniones mixtas tiene mayor tasa de error.
- Accuracy global del 72,40%: es un rendimiento moderado que puede no ser suficiente para casos de uso de alto riesgo sin validación adicional.
- Riesgo de sesgo y alucinación: al ser un modelo de clasificación, no genera texto, pero puede clasificar erróneamente textos con ironía, sarcasmo o dialectos árabes no representados en el dataset de entrenamiento.
- Idioma único: solo árabe; no soporta castellano ni otras lenguas.
- Restricción de licencia: Apache 2.0 permite uso comercial, modificación y redistribución; no se indican restricciones adicionales.
- Modelo de reciente creación (23 de diciembre de 2026) con solo 88 descargas y 2 likes: validación comunitaria escasa y sin auditorías independientes conocidas.
- El dataset de entrenamiento proviene de una muestra de `abedkhooli/arabic-100k-reviews`; el dominio (reseñas) condiciona el rendimiento en otros tipos de texto como noticias o conversaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/engtawheeb/arabert-arabic-sentiment
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Dataset del proyecto: https://huggingface.co/datasets/engtawheeb/arabic-sentiment-dataset
- Demo en vivo (Space): https://huggingface.co/spaces/engtawheeb/arabic-sentiment-demo
- Notebook de entrenamiento y publicación: `Arabic_Sentiment_EndToEnd_HF.ipynb` (en el repositorio del modelo)
