# MehmetAliEroglu/berturk-bank-review-sentiment-v2

## Resumen

BERTurk Banking Review Sentiment Analysis V2 es un modelo de clasificación de sentimiento en turco, ajustado a partir de `dbmdz/bert-base-turkish-cased` y orientado específicamente a reseñas de aplicaciones bancarias. Lo desarrolla Mehmet Ali Eroglu en el contexto de un proyecto académico de fin de curso (CIF425 End-to-End LLM Application) y clasifica cada reseña en tres clases: negativa, neutra o positiva.

El modelo emplea la arquitectura BERT base en versión cased, con 110,6 millones de parámetros y una longitud de secuencia máxima de 128 tokens durante el entrenamiento. Su relevancia radica en el ajuste en dos fases: una primera fase supervisada sobre 11.964 muestras y una segunda fase de refinamiento con 191 etiquetas corregidas manualmente más 300 muestras de experience replay, lo que eleva la precisión sobre un conjunto de evaluación humana del 70,9 % (V1) al 85,0 % (V2).

Es un modelo pequeño, desplegable en CPU o en GPU de gama baja, pensado para análisis de opiniones en el dominio bancario turco. No está destinado a uso general ni a generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, variante cased) |
| Parámetros totales | 110.619.651 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización a cargo del usuario) |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | dbmdz/bert-base-turkish-cased |
| Tarea (pipeline) | text-classification |
| Clases de salida | 3 (negativo, neutro, positivo) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un BERT base cased (12 capas de encoder, atención bidireccional, 110,6 M de parámetros) con una cabeza de clasificación de secuencia para tres clases. Se partió de `dbmdz/bert-base-turkish-cased`, un checkpoint preentrenado en turco, y se ajustó en dos etapas.

La primera etapa usó 11.964 muestras de entrenamiento, 3 épocas, learning rate 2e-5, batch size 32 y longitud máxima de 128 tokens, seleccionando el checkpoint de la época 2. La segunda etapa empleó 191 muestras etiquetadas manualmente junto con 300 muestras de experience replay (491 en total), 2 épocas, learning rate 5e-6, batch size 16 y semilla 42. No se documenta el uso de RLHF, DPO ni datos de preentrenamiento adicionales; el ajuste es puramente supervisado sobre etiquetas de sentimiento.

## Capacidades

- Clasificación de sentimiento en turco en tres clases (negativo, neutro, positivo) para reseñas de aplicaciones bancarias.
- Procesamiento de texto corto: la entrada se trunca a 128 tokens, adecuado para reseñas y comentarios breves.
- Extracción de probabilidades por clase (logits/softmax) para umbralización y análisis de confianza.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multimodales (visión, audio) ni multilingües más allá del turco.
- No está diseñado para agentes ni para conversaciones multi-turno.

## Casos de uso

- Monitorización de reseñas en tiendas de aplicaciones: clasificar automáticamente comentarios de usuarios de apps bancarias turcas en positivos, neutros y negativos para alimentar paneles de reputación.
- Enrutado de tickets de soporte: usar la etiqueta de sentimiento para priorizar quejas negativas hacia atención al cliente y derivar comentarios neutros a colas de menor urgencia.
- Análisis de satisfacción por funcionalidad: agrupar reseñas por sentimiento y cruzarlas con palabras clave (transferencias, tarjetas, login) para detectar módulos problemáticos.
- Detección temprana de incidentes: seguir la proporción de reseñas negativas en ventanas de tiempo y activar alertas cuando aumente tras un despliegue.
- Investigación académica en PLN turco: servir de línea base para estudios de análisis de sentimiento en dominio financiero con conjuntos de evaluación propios.
- Evaluación de campañas: medir el cambio en la distribución de sentimiento antes y después de una actualización de la app o de una campaña de comunicación.
- Filtrado previo en pipelines de análisis: reducir el volumen de reseñas que requieren revisión humana, enviando solo casos de baja confianza o etiqueta neutra.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjunto de evaluación humana (488 reseñas):

| Modelo | Accuracy | Macro F1 |
|---|---:|---:|
| TF-IDF + Logistic Regression | 0,7049 | 0,6251 |
| BERTurk V1 | 0,7090 | 0,6220 |
| BERTurk V2 | 0,8504 | 0,7029 |

Evaluación externa IsCep (90 reseñas):

| Modelo | Accuracy | Macro F1 |
|---|---:|---:|
| TF-IDF + Logistic Regression | 0,7000 | 0,5779 |
| BERTurk V1 | 0,8000 | 0,6575 |
| BERTurk V2 | 0,9444 | 0,6494 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en fp16 alrededor de 0,23 GB.
- Cabe con holgura en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y también en CPU.
- GPU recomendadas para lotes grandes: T4, L4, A10, A100 o H100, aunque el modelo no las requiere.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, TorchScript, vLLM (soporte de modelos encoder limitado), TGI, o exportación a GGUF para llama.cpp/Ollama si se convierte.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, es esperable inferencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (gold) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| BERTurk Banking V2 | 110,6 M | 128 tokens | 0,8504 | No disponible | Hugging Face |
| BERTurk V1 | 110,6 M | 128 tokens | 0,7090 | No disponible | Hugging Face |
| TF-IDF + Logistic Regression | No aplica | No aplica | 0,7049 | No disponible | Baseline del proyecto |

No se dispone de comparación con otros modelos de sentimiento en turco (por ejemplo, variantes de XLM-R o modelos específicos de turco) en la información proporcionada.

## Limitaciones y advertencias

- El sentimiento neutro es difícil de clasificar; la macro F1 global (0,70) es notablemente inferior a la accuracy (0,85), lo que indica bajo rendimiento en clases minoritarias.
- El sentimiento mixto y el sarcasmo pueden producir predicciones incorrectas.
- En la evaluación externa solo había dos ejemplos neutros, por lo que la métrica de esa clase no es fiable.
- Las anotaciones manuales las realizó un único anotador, sin medida de acuerdo inter-anotador.
- La licencia no está especificada; no se puede asumir uso comercial sin consultar al autor.
- La longitud de contexto de 128 tokens trunca reseñas largas.
- Solo soporta turco; no debe usarse con otros idiomas.
- Modelo académico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en casos ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/MehmetAliEroglu/berturk-bank-review-sentiment-v2
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
