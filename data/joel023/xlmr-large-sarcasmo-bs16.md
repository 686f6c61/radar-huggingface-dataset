# joel023/xlmr-large-sarcasmo-bs16

## Resumen

xlmr-large-sarcasmo-bs16 es un modelo de clasificación de texto en español desarrollado por el usuario joel023, consistente en un ajuste fino (fine-tuning) de FacebookAI/xlm-roberta-large para la tarea binaria de detectar sarcasmo. El modelo recibe un texto en español y devuelve una de dos etiquetas: SARCASMO o NO_SARCASMO. Resuelve un problema concreto de análisis de opinión y moderación de contenido, donde la ironía y el sarcasmo degradan sistemáticamente el rendimiento de los clasificadores de sentimiento convencionales.

Se trata de un transformer encoder de tipo XLM-RoBERTa en su variante large, con 559.892.482 parámetros, licencia Apache 2.0 y pesos en formato safetensors. El autor lo entrenó con un dataset local de 12.145 frases de entrenamiento y 3.037 de validación, equilibrado al 50/50 entre las dos clases y compuesto mayoritariamente por titulares de prensa. La longitud máxima de entrada durante el entrenamiento fue de 128 tokens.

Es relevante ahora por su carácter práctico: ofrece un F1 macro de 0,9331 en validación sobre una tarea difícil, con un modelo de tamaño medio que se puede desplegar en hardware asequible, y con una licencia permisiva que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large), fine-tuning para clasificación de secuencias |
| Parametros totales | 559.892.482 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento; el modelo base soporta hasta 512) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas; al ser safetensors, admite conversión a GGUF, ONNX e int8 mediante herramientas estándar) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Etiquetas de salida | SARCASMO, NO_SARCASMO |
| Tamaño del repositorio | 2,3 GB |
| Librería | transformers |
| Modelo base | FacebookAI/xlm-roberta-large |
| Descargas en el Hub | 34 |
| Fecha de creación | 2026-11-23 |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un transformer encoder de 24 capas con atención multi-cabeza estándar y embeddings multilingües, al que se le añade una cabeza de clasificación sobre el token de pooling para producir dos logits (SARCASMO / NO_SARCASMO). No se emplean innovaciones arquitectónicas adicionales: es un ajuste fino supervisado clásico de clasificación de secuencias.

El entrenamiento usó un dataset local no publicado en el Hub, compuesto por 12.145 frases de entrenamiento y 3.037 de validación, equilibrado al 50/50 y mayoritariamente formado por titulares de prensa. Los hiperparámetros fueron batch size 16, learning rate 1e-05, máximo de 10 épocas con early stopping (paciencia 2 sobre F1 de validación) y longitud máxima de 128 tokens con padding. Se ejecutaron 7 épocas y la mejor fue la 5. No se documenta el uso de RLHF, DPO ni técnicas de aumento de datos. La pérdida de validación repunta a partir de la época 2 mientras el F1 sigue subiendo, lo que indica sobreconfianza del modelo: sus pocos errores concentran una penalización creciente en la entropía cruzada, por lo que la selección del checkpoint se hizo por F1 y no por pérdida.

## Capacidades

- Clasificación binaria de sarcasmo en textos cortos en español (frases y titulares).
- Análisis de sentimiento con detección de ironía como señal auxiliar.
- Procesamiento de titulares de prensa, comentarios y mensajes breves.
- Salida de probabilidades por clase mediante el pipeline de text-classification de transformers.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No soporta visión, audio ni modo de pensamiento extendido.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino se realizó solo con datos en español, por lo que su uso fuera de este idioma no está validado.

## Casos de uso

- Moderación de comentarios en foros y redes: el modelo puede marcar automáticamente mensajes con carga sarcástica o irónica que los filtros de toxicidad clásicos no detectan, usando la probabilidad de la clase SARCASMO como umbral configurable.
- Análisis de opinión en prensa y redes: integrado en un pipeline de NLP, permite separar reseñas y comentarios literales de aquellos irónicos antes de pasarlos a un clasificador de sentimiento, evitando que un comentario sarcástico positivo se etiquete como negativo.
- Enriquecimiento de datasets de opinión: sirve para anotar de forma automática grandes volúmenes de titulares y comentarios con una etiqueta de sarcasmo, reduciendo el coste de anotación manual previo al entrenamiento de modelos mayores.
- Investigación en pragmática computacional: como baseline reproducible con licencia Apache 2.0 y métricas detalladas por época, es útil para comparar estrategias de detección de ironía en español.
- Filtrado previo en sistemas de atención al cliente: permite detectar mensajes de usuarios con tono sarcástico para enrutarlos a agentes humanos o a un modelo generativo con instrucciones específicas de trato.
- Análisis de reputación de marca: al procesar menciones y titulares, ayuda a distinguir críticas literales de burlas irónicas, mejorando la señal que se entrega a los paneles de monitorización.
- Detección de reseñas engañosas o irónicas en comercio electrónico: como clasificador previo, marca reseñas cuyo tono no coincide con la valoración por estrellas y que conviene revisar manualmente.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de validación (mejor época, época 5):

| Metrica | Valor |
|---|---|
| F1 macro | 0,9331 |
| F1 ponderado | 0,9331 |
| Accuracy | 0,9332 |

Evolución por época:

| Epoca | Perdida entrenamiento | Perdida validacion | Accuracy | F1 |
|---|---|---|---|---|
| 1 | 0,5350 | 0,3983 | 0,8416 | 0,8397 |
| 2 | 0,2883 | 0,2388 | 0,9019 | 0,9017 |
| 3 | 0,1996 | 0,2942 | 0,9223 | 0,9223 |
| 4 | 0,1412 | 0,4937 | 0,9065 | 0,9063 |
| 5 | 0,0939 | 0,4617 | 0,9332 | 0,9331 |
| 6 | 0,0492 | 0,4679 | 0,9279 | 0,9278 |
| 7 | 0,0377 | 0,5544 | 0,9239 | 0,9239 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros modelos de detección de sarcasmo en español.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos, más memoria de activaciones y del tokenizador; en la práctica, unos 3 GB.
- VRAM estimada en fp16/bf16: alrededor de 1,1 GB de pesos, con un consumo total en torno a 1,5-2 GB.
- VRAM estimada en int8: aproximadamente 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes. Cabe en GPU de consumo sin problemas.
- También es viable en CPU para inferencia por lotes de baja frecuencia, dado el tamaño moderado del modelo.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Generation Inference no aplica por ser un encoder, vLLM no soporta clasificación de secuencias en todas sus versiones, ONNX Runtime y conversión a GGUF para llama.cpp/Ollama si se convierte manualmente.
- Latencia y throughput: no disponibles en la información proporcionada; con entradas de 128 tokens y lotes pequeños, se espera una latencia de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlmr-large-sarcasmo-bs16 | 559,9 M | 128 tokens (entrenamiento) | Clasificación de sarcasmo en español | Apache 2.0 | Hugging Face (34 descargas) |
| FacebookAI/xlm-roberta-large | 559,9 M | 512 tokens | Modelo base multilingüe (MLM) | MIT | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | 110 M | 512 tokens | Modelo base en español | Apache 2.0 | Hugging Face |
| robertuito (pysentimiento/robertuito-base-uncased) | 110 M | 128 tokens | Modelo base para español de redes sociales | MIT | Hugging Face |

No se dispone de comparaciones publicadas frente a otros clasificadores específicos de sarcasmo en español, por lo que la comparativa se limita a modelos base de la misma familia y a alternativas de tamaño reducido que podrían ajustarse para la misma tarea.

## Limitaciones y advertencias

- El entrenamiento se hizo casi exclusivamente con titulares de prensa, por lo que el modelo puede apoyarse en el tema o en el medio de la noticia más que en la ironía real; el rendimiento puede caer en dominios distintos (redes sociales, conversación, reseñas).
- Puede fallar con sarcasmo conversacional, jerga regional y textos largos; la longitud de entrada usada en entrenamiento fue de 128 tokens.
- Riesgo de sobreajuste al dataset local: la pérdida de validación sube desde la época 2 y el modelo se vuelve muy seguro, lo que puede traducirse en falsos positivos con alta confianza.
- El dataset de entrenamiento no está publicado en el Hub, lo que impide reproducir los resultados y auditar la composición de los datos.
- Sesgos potenciales derivados de la sobrerrepresentación de titulares de prensa y del equilibrio artificial 50/50 entre clases, que no refleja la prevalencia real de sarcasmo en textos generales.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, pero no se ofrece ninguna garantía de rendimiento en producción.
- No debe usarse como único criterio en decisiones sensibles (moderación automática sin revisión humana, filtrado de candidatos, etc.).
- Solo validado en español; el ajuste fino no cubre otros idiomas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/joel023/xlmr-large-sarcasmo-bs16
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Documentación del pipeline de text-classification: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
- BETO (alternativa en español): https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- robertuito (alternativa en español): https://huggingface.co/pysentimiento/robertuito-base-uncased
