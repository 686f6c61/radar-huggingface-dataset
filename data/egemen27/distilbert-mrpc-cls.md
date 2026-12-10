# Egemen27/distilbert-mrpc-cls

## Resumen

DistilBERT fine-tuned on MRPC es un modelo de clasificación de texto en inglés desarrollado por el usuario Egemen27 como parte de la asignatura EEE 486/586 Statistical Foundations of Natural Language Processing (Assignment 2). Se trata de un ajuste fino del modelo base distilbert-base-uncased sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE, cuyo objetivo es determinar si un par de oraciones en inglés son paráfrasis entre sí (misma idea expresada con distintas palabras) o no.

El modelo resuelve una tarea de clasificación binaria de pares de oraciones, una tarea clásica de detección de paráfrasis con aplicaciones en deduplicación de contenidos, búsqueda semántica y sistemas de preguntas y respuestas. La arquitectura es un transformer encoder destilado (DistilBERT), con 66.955.010 parámetros totales, una ventana de contexto de 128 tokens y un clasificador sobre el token CLS con dropout 0.0.

Es relevante como referencia docente y como punto de partida ligero para tareas de similitud semántica de pares de frases en inglés, aunque su alcance es limitado: no soporta tool calling, no es multilingüe y su licencia no está declarada. No cuenta con descargas ni interacciones en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (DistilBERT base uncased) + cabeza de clasificación sobre token CLS |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0.3 GB) |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento de BERT base. Sobre la representación del token CLS se añade una cabeza de clasificación lineal para la tarea de paráfrasis binaria (0: NOT_PARAPHRASE, 1: PARAPHRASE). El ajuste fino se realizó sobre el split de entrenamiento de MRPC del dataset nyu-mll/glue.

La configuración de entrenamiento reportada en la model card es: tasa de aprendizaje 2e-05, 3 épocas, longitud máxima de secuencia 128, dropout del clasificador 0.0, batch size 32, semilla aleatoria 42 y optimizador AdamW. El autor indica que el modelo se seleccionó según la accuracy de validación entre nueve experimentos controlados de hiperparámetros, con una búsqueda de un factor a la vez (one-factor-at-a-time). No se reportan datos sobre volumen de tokens de entrenamiento, composición del dataset más allá de MRPC, ni uso de RLHF/DPO (no aplicable a esta tarea). No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Clasificación binaria de pares de oraciones en inglés: determina si dos frases son paráfrasis (PARAPHRASE) o no (NOT_PARAPHRASE).
- Generación de embeddings de frase a través de la representación CLS, utilizable para similitud semántica.
- Procesamiento de pares de oraciones con longitud combinada de hasta 128 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Deduplicación de contenidos: comparar titulares o frases de un corpus para detectar duplicados semánticos usando la salida PARAPHRASE como señal de solapamiento.
- Búsqueda semántica de preguntas frecuentes: emparejar la consulta de un usuario con preguntas canónicas de una base de conocimiento cuando la formulación difiere pero el significado coincide.
- Filtrado de pares de preguntas en foros: detectar preguntas duplicadas en comunidades de preguntas y respuestas para redirigir al hilo existente.
- Preprocesado de datasets de instrucciones: identificar pares de instrucciones equivalentes antes de construir conjuntos de entrenamiento, evitando redundancias.
- Evaluación de sistemas de paráfrasis: usar el clasificador como métrica automática de si una generación de paráfrasis conserva el significado de la original.
- Enriquecimiento de sistemas de recuperación: reordenar candidatos recuperados por un motor de búsqueda léxico aplicando el clasificador de paráfrasis como segunda etapa.
- Análisis de similitud en textos legales o académicos: comparar pares de cláusulas o frases para detectar reformulaciones con el mismo contenido.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre MRPC (dataset nyu-mll/glue):

| Metrica | Valor |
|---|---|
| Validation accuracy | 0.8554 |
| Validation loss | 0.3857 |
| Test accuracy | 0.8162 |
| Test F1 score | 0.8641 |
| Test loss | 0.4190 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.3 GB en precisión completa (fp32), ya que el repo pesa 0.3 GB; menos de 0.2 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 y RTX 4090 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag text-embeddings-inference está presente), endpoints compatibles, y exportación a ONNX o cuantización a int8 para CPU.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo, la inferencia por par de frases es del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Egemen27/distilbert-mrpc-cls | 66.955.010 | 128 tokens | Clasificación de paráfrasis (MRPC) | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | ~66 M | 512 tokens | Modelo base sin ajuste | Apache 2.0 | Hugging Face, ampliamente usado |
| BERT base fine-tuned en MRPC (referencia GLUE) | ~110 M | 512 tokens | Clasificación de paráfrasis | Apache 2.0 | Disponible en el ecosistema GLUE |
| RoBERTa base fine-tuned en MRPC (referencia GLUE) | ~125 M | 512 tokens | Clasificación de paráfrasis | MIT | Disponible en el ecosistema GLUE |

La comparación con BERT y RoBERTa ajustados en MRPC se ofrece como referencia de categoría; no se dispone de resultados de benchmarks de este modelo frente a ellos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no generaliza a otros idiomas.
- Ventana de contexto limitada a 128 tokens, insuficiente para pares de oraciones largas o documentos completos.
- Entrenado con una sola semilla aleatoria y una búsqueda de hiperparámetros de un factor a la vez, según reconoce el autor; los resultados pueden no generalizar.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí riesgo de clasificaciones erróneas en pares ambiguos o de dominio distinto a MRPC.
- Licencia no declarada: no se puede asumir uso comercial sin contactar con el autor.
- Sin descargas ni validación comunitaria en Hugging Face; no hay evidencia de uso en producción.
- El dropout del clasificador se fijó a 0.0, lo que puede reducir la regularización y afectar a la calibración de las probabilidades.
- Modelo de ámbito docente (asignatura EEE 486/586); no está pensado como solución de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Egemen27/distilbert-mrpc-cls
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE / MRPC: https://huggingface.co/datasets/nyu-mll/glue
