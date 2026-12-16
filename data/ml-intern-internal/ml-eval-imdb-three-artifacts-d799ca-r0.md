# ml-intern-internal/ml-eval-imdb-three-artifacts-d799ca-r0

## Resumen

`ml-intern-internal/ml-eval-imdb-three-artifacts-d799ca-r0` es un modelo de clasificación de texto derivado de `distilbert-base-uncased` y ajustado (fine-tuning) para análisis de sentimiento binario sobre el dataset `stanfordnlp/imdb`. Lo publica la organización `ml-intern-internal` dentro de lo que parece ser un banco de pruebas interno de evaluación de modelos (el identificador incluye "ml-eval"), no un modelo orientado a producción.

La arquitectura subyacente es DistilBERT, un transformer destilado de BERT-base con aproximadamente 66 millones de parámetros, entrenado para clasificación de secuencias con dos etiquetas (`NEGATIVE` / `POSITIVE`). El ajuste se hizo sobre una configuración denominada `plain_text` con 5.000 ejemplos de entrenamiento mezclados, 2.000 de evaluación, 1 época, tasa de aprendizaje 2e-5, tamaño de lote 16, longitud máxima de secuencia 256 y semilla 42.

Su relevancia es limitada fuera del contexto de evaluación: se trata de un artefacto experimental con 0 descargas y 0 likes, cuya model card advierte de que el entrenamiento estaba en cola en el momento de la publicación y que la precisión final de test se añadirá cuando el run termine. Es útil como referencia de pipeline de fine-tuning y como ejemplo reproducible, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | No disponible en la informacion proporcionada (DistilBERT-base tiene aproximadamente 66 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia usada en el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base es uncased en inglés; el dataset IMDB es en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `distilbert-base-uncased`, un encoder transformer de 6 capas obtenido por destilación de conocimiento de BERT-base. La cabeza de clasificación produce dos clases (`NEGATIVE` y `POSITIVE`) sobre secuencias de hasta 256 tokens.

El entrenamiento se realizó sobre el split de `stanfordnlp/imdb` en configuración `plain_text`: 5.000 ejemplos de entrenamiento mezclados, 2.000 de evaluación, 1 época, learning rate 2e-5, batch size 16 y semilla 42. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). La model card indica que el run de entrenamiento estaba en cola y que la precisión final de test se publicaría al completarse.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, orientada a reseñas de películas.
- Salida de logits/probabilidades por clase mediante la pipeline `text-classification` de transformers.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base es uncased en inglés y el dataset es en inglés.
- No se documentan capacidades especiales (modo thinking, visión, audio).

## Casos de uso

- Clasificación de reseñas de películas en un pipeline de análisis de opinión: el modelo recibe texto de hasta 256 tokens y devuelve `POSITIVE` o `NEGATIVE` con su puntuación, adecuado para procesar volúmenes moderados de reseñas en inglés.
- Etiquetado automático de corpus de sentimiento para arrancar proyectos de análisis: al estar ajustado sobre IMDB, sirve como línea base rápida antes de entrenar un modelo propio.
- Filtrado de comentarios en foros o plataformas de contenido en inglés: permite separar reseñas negativas de positivas para moderación o enrutamiento.
- Evaluación comparativa de pipelines de fine-tuning: el identificador y la configuración documentada lo convierten en un artefacto reproducible para comparar hiperparámetros (épocas, learning rate, tamaño de muestra) en tareas de clasificación.
- Prototipado de APIs de clasificación con la librería transformers: al usar `text-classification`, se integra directamente en servidores de inferencia estándar sin conversión de formato.
- Docencia y experimentación: ejemplo mínimo de ajuste fino de un encoder destilado sobre un dataset público, útil para demostrar el flujo completo de entrenamiento y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la precisión final de test se añadirá cuando el run de entrenamiento termine; no hay cifras de accuracy, F1 ni comparaciones publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo base (aproximadamente 66 M de parámetros), la inferencia en fp32 requiere del orden de cientos de MB, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeño para ejecutarse en CPU y en GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna, aunque no se documenta explícitamente.
- Opciones de despliegue: pipeline `text-classification` de transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned IMDB) | No disponible (base ~66 M) | 256 tokens | Clasificación de sentimiento binario | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | ~66 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face, muy usado |
| BERT-base-uncased | ~110 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face, muy usado |
| RoBERTa-base | ~125 M | 512 tokens | Modelo base (MLM) | MIT | Hugging Face, muy usado |

No se dispone de datos de rendimiento comparativo para este artefacto concreto; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- El entrenamiento estaba en cola en el momento de la publicación; los pesos y métricas finales pueden no estar disponibles o haber cambiado.
- El modelo está ajustado sobre solo 5.000 ejemplos de entrenamiento y 1 época, por lo que su precisión puede ser inferior a la de modelos entrenados sobre el split completo de IMDB.
- La longitud máxima de secuencia es 256 tokens; reseñas más largas se truncan y pueden perder información relevante.
- El modelo está orientado a inglés y a reseñas de películas; su generalización a otros dominios o idiomas no está documentada.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos o sarcásticos.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- La licencia Apache 2.0 permite uso comercial, pero al ser un artefacto interno de evaluación sin métricas publicadas, no se recomienda su uso en producción sin validación propia.
- No se documentan formatos de cuantización ni opciones de despliegue optimizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-imdb-three-artifacts-d799ca-r0
- Dataset IMDB: https://huggingface.co/datasets/stanfordnlp/imdb
- Demo Space: https://huggingface.co/spaces/ml-intern-internal/ml-eval-imdb-three-artifacts-d799ca-r0-demo
- Dashboard de métricas (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/imdb-sentiment-trackio
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
