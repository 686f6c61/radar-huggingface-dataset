# Giuseppe22/customer-feedback-analyzer

## Resumen

Customer Feedback Analyzer es un paquete de dos clasificadores de texto en inglés construidos sobre DeBERTa-v3-base: uno detecta ironía (dos clases) y otro clasifica emociones en cuatro categorías (rabia, alegría, optimismo, tristeza). Lo publica el desarrollador Giuseppe22 como parte de una aplicación de análisis de comentarios de clientes que tiene en cuenta la ironía, con el código fuente disponible en GitHub.

El modelo resuelve un problema concreto en analítica de voz del cliente: los comentarios irónicos o sarcásticos suelen invertir el sentimiento aparente del texto, lo que degrada los sistemas de análisis de sentimiento convencionales. Al separar la detección de ironía de la clasificación emocional, el sistema permite decidir qué comentarios revisar primero antes de extraer conclusiones.

Es relevante porque ofrece pesos entrenados y evaluados sobre TweetEval con métricas publicadas (macro F1 de 0,731 en ironía sin los hashtags reveladores y 0,801 en emociones), empaquetados en safetensors a 16 bits. No obstante, no son modelos estándar de `transformers`: requieren código propio de carga e inferencia, y no hay documentación sobre licencia ni soporte fuera del inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base con cabeza de clasificación propia (no estándar de `transformers`) |
| Parámetros totales | No disponible (el modelo base, DeBERTa-v3-base, ronda los 184 millones, aunque el dato no se indica en la ficha) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (el autor advierte que no se ha medido con textos largos; el entrenamiento se hizo sobre tweets) |
| Tipos de cuantización | Pesos guardados a 16 bits (safetensors); el proceso de cuantización disponible no se especifica |
| Idiomas soportados | Inglés |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`irony_deberta.safetensors` y `emotion_deberta.safetensors`) |

## Arquitectura y entrenamiento

Cada clasificador parte de `microsoft/deberta-v3-base` (licencia MIT) y le añade una cabeza de clasificación y un preprocesado propios, lo que impide cargarlos con `AutoModel.from_pretrained` y obliga a usar la clase `Classifier` del proyecto `irorag`. El entrenamiento se hizo sobre TweetEval (`cardiffnlp/tweet_eval`), un corpus de tweets en inglés que no se incluye en el repositorio.

El clasificador de ironía distingue entre no irónico e irónico y se evalúa en el conjunto de test de TweetEval tras eliminar los hashtags `#irony`, `#sarcasm` y `#not`, que filtrarían la respuesta. El de emociones distingue cuatro clases: rabia, alegría, optimismo y tristeza. No se documentan detalles sobre hiperparámetros, número de épocas, composición exacta del dataset ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Clasificación binaria de ironía en texto en inglés (no irónico / irónico).
- Clasificación multiclase de emociones en cuatro categorías (rabia, alegría, optimismo, tristeza).
- Salida de probabilidades por clase (`classifier.probabilities(...)` en el código del proyecto).
- Integración en un pipeline de análisis de feedback de clientes junto a la aplicación Customer Feedback Analyzer.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión u otras modalidades.
- Capacidad multilingüe: no disponible; el soporte se limita al inglés.

## Casos de uso

- Análisis de sentimiento resistente a la ironía: en un sistema de atención al cliente, el clasificador de ironía marca los comentarios irónicos antes de aplicar un análisis de sentimiento convencional, evitando que comentarios como "Otra vez este retraso, ¡qué bien!" se clasifiquen como positivos.
- Priorización de quejas en panel de atención al cliente: usar la probabilidad de ironía junto con la emoción dominante para ordenar los tickets que requieren revisión humana primero, dado que los comentarios irónicos suelen señalar frustración.
- Análisis de reseñas y encuestas en inglés: segmentar el feedback por emoción (rabia, tristeza, alegría, optimismo) para generar estadísticas agregadas de satisfacción sin etiquetado manual.
- Monitorización de redes sociales sobre marcas: al estar entrenado sobre tweets de TweetEval, es directamente aplicable a menciones en inglés en Twitter/X, donde la ironía y el sarcasmo son habituales.
- Investigación en procesamiento de lenguaje natural: uso como línea base para tareas de detección de ironía y reconocimiento de emociones en inglés en datasets estilo TweetEval, con métricas de referencia publicadas.
- Filtrado previo en pipelines de moderación o de análisis de opinión: destacar comentarios probablemente irónicos para análisis automático o revisión manual cuando el volumen impide leer todo el feedback.
- Demostraciones y prototipos educativos: aplicación de ejemplo de clasificación de texto con DeBERTa-v3-base y pesos en safetensors, útil para estudiar el ajuste fino sobre Twitter.

## Benchmarks y rendimiento

| Tarea | Dataset | Métrica | Resultado |
|---|---|---|---|
| Detección de ironía | TweetEval (test sin `#irony`, `#sarcasm`, `#not`) | Macro F1 | 0,731 |
| Detección de ironía | TweetEval (test con hashtags incluidos) | Macro F1 | 0,772 |
| Reconocimiento de emociones | TweetEval (test) | Macro F1 | 0,801 |

No se han publicado resultados de benchmarks en la información disponible comparando estos clasificadores con otros modelos fuera de TweetEval.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base DeBERTa-v3-base ronda los 184 millones de parámetros; con pesos a 16 bits el uso de memoria es de aproximadamente 0,4-1 GB por clasificador, si bien el dato no está publicado.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2 GB de VRAM debería ejecutar la inferencia.
- Compatibilidad con GPU de consumo: al ser un modelo del orden de 0,4 GB en 16 bits, cabe en cualquier GPU de consumo moderna; no hay datos oficiales de requisitos.
- Opciones de despliegue: no hay soporte estándar de vLLM, TGI, llama.cpp ni Ollama; la carga se realiza mediante el código del proyecto (`irorag.classifier.Classifier`) a partir de los pesos safetensors descargados de Hugging Face.
- Latencia y throughput: no disponible.
- Tamaño del repositorio: 0,7 GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Resultado en TweetEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Customer Feedback Analyzer (este) | DeBERTa-v3-base + cabeza propia | No disponible | Macro F1 0,731 (ironía) / 0,801 (emociones) | No disponible | Hugging Face + GitHub |
| microsoft/deberta-v3-base | DeBERTa-v3-base | 512 tokens (referencia del modelo base) | Sin métricas de estas tareas | MIT | Hugging Face |
| Modelos oficiales de TweetEval | RoBERTa-base / DeBERTa | No disponible en esta fuente | No disponible | Variable según modelo | GitHub cardiffnlp/tweeteval |

La información proporcionada no incluye comparaciones con modelos alternativos de detección de ironía o emoción, por lo que no se pueden presentar cifras comparativas adicionales.

## Limitaciones y advertencias

- Solo inglés y entrenado sobre tweets: el autor indica que en otras lenguas o textos largos no se ha medido el rendimiento.
- Las probabilidades no están calibradas; para ironía se debe usar la umbral fijada en validación, disponible en `results/selection.json` del proyecto GitHub.
- La métrica de ironía sin hashtags (0,731) es inferior a la obtenida con hashtags (0,772), lo que reduce la confianza en el rendimiento real.
- No son modelos estándar de `transformers`: requieren el código del proyecto `irorag`, lo que limita la portabilidad e integración con frameworks de despliegue habituales.
- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base es MIT, pero la licencia de la distribución no está declarada.
- Sesgos: el corpus de tweets puede reflejar sesgos lingüísticos y demográficos de la plataforma; no se documentan análisis de sesgo.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas por no calibración.
- El autor advierte que los clasificadores sirven para decidir qué leer primero y no para juzgar a personas.
- Uso en producción: no hay documentación sobre rendimiento fuera del dominio Twitter, throughput ni monitorización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuseppe22/customer-feedback-analyzer
- Modelo base DeBERTa-v3-base: https://huggingface.co/microsoft/deberta-v3-base
- Repositorio del proyecto en GitHub: https://github.com/GiuseppeGiuliani19/customer-feedback-analyzer
- Dataset TweetEval: https://github.com/cardiffnlp/tweeteval
- Ficha del dataset en Hugging Face: https://huggingface.co/datasets/cardiffnlp/tweet_eval
