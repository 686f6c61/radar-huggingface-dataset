# Elmahdi/ai-text-detector

## Resumen

Elmahdi/ai-text-detector es un modelo de clasificación de texto obtenido mediante fine-tuning de distilbert-base-uncased, la variante destilada de BERT desarrollada por Hugging Face. El autor del ajuste es el usuario Elmahdi, que lo publica bajo licencia Apache 2.0. Su propósito declarado, según el identificador del repositorio, es la detección de texto generado por inteligencia artificial, aunque la model card no documenta la tarea, el conjunto de datos ni las métricas de forma explícita.

El modelo se ha generado automáticamente a partir de una callback de Keras, lo que significa que los metadatos de la model card son el resultado de una plantilla sin completar (secciones de descripción, usos previstos, datos de entrenamiento y resultados marcadas como "More information needed"). El repositorio ocupa aproximadamente 0,3 GB y contiene pesos en formato TensorFlow/Keras junto con la configuración estándar de transformers.

La relevancia de este modelo es limitada en su estado actual: se trata de un artefacto de experimentación sin benchmarks publicados, sin dataset documentado y con cero descargas y cero likes en el momento de la consulta. Resulta útil únicamente como punto de partida para quien quiera reproducir o completar un clasificador binario de texto IA/humano, no como componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parámetros totales | 66 millones (arquitectura distilbert-base-uncased; no confirmado en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de distilbert-base-uncased; no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en formato TensorFlow/Keras; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés; el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFlow/Keras (generado desde Keras); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT-base (12 capas, 110 millones). DistilBERT conserva aproximadamente el 97 % del rendimiento de BERT en tareas de comprensión del lenguaje con un 40 % menos de parámetros y una inferencia un 60 % más rápida, según los datos publicados por sus autores originales. El tokenizador es WordPiece con vocabulario uncased en inglés y una ventana máxima de 512 tokens.

El fine-tuning se realizó con el optimizador AdamW (weight decay 0,01, learning rate 2e-5, betas 0,9 y 0,999, epsilon 1e-7), precisión float32 y las versiones de framework Transformers 4.57.6, TensorFlow 2.21.0, Datasets 5.0.1 y Tokenizers 0.22.2. La model card no especifica el número de épocas, el tamaño del batch, el número de tokens de entrenamiento ni la composición del dataset, que aparece como "unknown dataset". No se documenta ninguna innovación técnica adicional (RLHF, DPO, decodificación especulativa ni atención lineal); se trata de un ajuste supervisado convencional de clasificación.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, orientado a una tarea binaria o multiclase sobre secuencias de hasta 512 tokens.
- Detección de texto generado por IA: el identificador del modelo sugiere esta función, aunque el autor no la documenta ni la evalúa.
- Codificación de texto: al ser un encoder, puede emplearse para extraer embeddings contextuales de frases (con la limitación de ser un modelo uncased en inglés).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base está entrenado en inglés y el autor no declara idiomas adicionales.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Filtrado de contenido en foros y comunidades: clasificar mensajes sospechosos de haber sido generados por un LLM antes de su publicación, usando la ventana de 512 tokens para analizar cada entrada de forma individual y derivar a revisión humana los positivos.
- Moderación de reseñas en comercio electrónico: puntuar reseñas de producto para detectar patrones de generación automática masiva, integrándolo como paso previo a un clasificador de spam más completo.
- Investigación académica sobre detección de IA: servir como línea base reproducible (Apache 2.0, pesos abiertos) para comparar contra detectores comerciales o modelos más grandes en un corpus propio.
- Preetiquetado de datasets: usar el modelo para anotar automáticamente grandes volúmenes de texto como IA o humano y revisar manualmente solo los casos de baja confianza, reduciendo el coste de anotación.
- Educación y evaluación: comprobar de forma orientativa si un ensayo entregado presenta señales de generación automática, siempre como indicio y nunca como prueba concluyente.
- Prototipado rápido de pipelines de clasificación: al ser un DistilBERT de 66 millones de parámetros, cabe en CPU y en GPUs de gama baja, lo que permite desplegar un servicio de clasificación con latencia de milisegundos durante la fase de validación de producto.
- Análisis de corpus periodísticos: estimar la proporción de contenido sintético en agregadores de noticias o boletines, procesando cada artículo por fragmentos de 512 tokens.

## Benchmarks y rendimiento

El autor declara un model-index con el nombre "ai-text-detector" y una lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (66 millones de parámetros, aproximadamente 264 MB de pesos) y en torno a 0,3 GB con overhead de activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en T4, L4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- CPU: viable para inferencia en tiempo real gracias al tamaño reducido; se recomienda ONNX Runtime o TensorFlow Serving para optimizar.
- Opciones de despliegue: transformers con pipeline de text-classification, TensorFlow Serving, Text Embeddings Inference (el tag text-embeddings-inference está presente) y endpoints compatibles de Hugging Face. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de pocos milisegundos por secuencia en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elmahdi/ai-text-detector | 66 M (DistilBERT) | 512 tokens | Clasificación de texto (presunta detección de IA) | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base de propósito general | Apache 2.0 | Hugging Face, ampliamente usado |
| RoBERTa-base | 125 M | 512 tokens | Encoder de propósito general | MIT | Hugging Face |
| Detectores comerciales de texto IA (p. ej. GPTZero, Originality.ai) | no disponible | variable | Detección de texto IA | propietaria | API de pago |

La comparación con detectores comerciales es únicamente cualitativa: no se dispone de métricas del modelo de Elmahdi que permitan una comparación cuantitativa. Frente a distilbert-base-uncased, la diferencia es el ajuste fino, pero sin datos de evaluación no puede afirmarse que mejore en la tarea objetivo.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card es una plantilla automática de Keras con secciones sin completar; no se especifican datos de entrenamiento, métricas ni usos previstos.
- Sin benchmarks: el model-index está vacío, por lo que no hay evidencia publicada de precisión, recall ni F1 en la tarea de detección.
- Riesgo elevado de alucinación en la función declarada: un clasificador sin evaluación puede producir falsos positivos y falsos negativos sistemáticos; no debe usarse como prueba única en contextos disciplinarios o legales.
- Sesgos desconocidos: al no documentarse el dataset, no puede evaluarse el sesgo por dominio, registro, idioma o demografía del autor.
- Limitación de idioma: el modelo base es uncased en inglés; su comportamiento en castellano es incierto y probablemente deficiente.
- Límite de contexto de 512 tokens: textos más largos deben fragmentarse, lo que puede diluir las señales de detección.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; el usuario asume la responsabilidad del despliegue.
- Cero tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusiones que permitan validar su calidad.
- Fecha de creación futura (2026-12-14) en los metadatos, lo que sugiere un artefacto de prueba o un error de registro; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elmahdi/ai-text-detector
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Documentación de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
