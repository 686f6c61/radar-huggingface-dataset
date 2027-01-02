# agentlans/GIST-small-finewebhq-vs-fineweb

## Resumen

GIST-small-finewebhq-vs-fineweb es un modelo de clasificación de secuencias basado en BERT, desarrollado por agentlans como un ajuste fino de avsolatorio/GIST-small-Embedding-v0. Su tarea concreta es discriminar si un texto en inglés proviene del conjunto de datos de mayor calidad FineWeb-HQ (epfml/FineWeb-HQ) o del conjunto FineWeb estándar (HuggingFaceFW/fineweb). Se trata, por tanto, de un clasificador binario especializado en procedencia y calidad de datos de entrenamiento para modelos de lenguaje.

El modelo cuenta con 33.360.770 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo sitúa en la categoría de modelos compactos aptos para ejecución en CPU o GPU de gama baja. Su relevancia es práctica: permite auditar o filtrar corpus de texto según su origen y calidad percibida, una operación útil en pipelines de curación de datos para entrenamiento de LLM.

La model card advierte explícitamente de que el modelo se proporciona como referencia y para reproducibilidad, no para uso autónomo en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (BertForSequenceClassification) |
| Parametros totales | 33.360.770 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configuración BERT estándar, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 30522 tokens |
| Número de etiquetas | 2 (0: fineweb, 1: fineweb-hq) |
| Tipo de problema | single_label_classification |

## Arquitectura y entrenamiento

El modelo es un BERT fine-tuned para clasificación de secuencias con dos clases. Parte de avsolatorio/GIST-small-Embedding-v0, un modelo de embeddings de la familia GIST, y se ajusta sobre el conjunto de datos agentlans/finewebhq-vs-fineweb. La tarea de entrenamiento es clasificación binaria con etiquetas mapeadas como 0 = fineweb y 1 = fineweb-hq.

Los hiperparámetros de ajuste fino documentados incluyen: tasa de aprendizaje 5e-05, batch de entrenamiento y evaluación de 8, optimizador AdamW fused, 3 épocas, precisión mixta BF16, acumulación de gradientes de 1 paso, scheduler lineal sin warmup, weight decay 0.0, norma máxima de gradiente 1.0, una sola GPU y semilla 42. El entrenamiento consumió 7,0948e+15 FLOPs totales y tardó 974,7315 segundos, procesando 441,986 muestras por segundo en entrenamiento y 1625,568 en evaluación. La pérdida de entrenamiento final fue de 0,3325 y la pérdida de validación de 0,5338. No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset, más allá de las dos fuentes citadas.

## Capacidades

- Clasificación binaria de secuencias de texto en inglés: determina si un fragmento proviene de FineWeb-HQ o de FineWeb.
- Salida mediante logits por clase con mapeo id2label (0 = fineweb, 1 = fineweb-hq).
- Procesamiento de una única etiqueta por ejemplo (single_label_classification).
- Inferencia rápida: el autor reporta 1625,568 muestras por segundo en evaluación sobre una GPU.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No dispone de modo de pensamiento (thinking mode) ni capacidades de audio o visión.

## Casos de uso

- Auditoría de corpus de entrenamiento: clasificar fragmentos de un dataset para estimar qué proporción proviene de fuentes de alta calidad frente a fuentes estándar, usando la salida de logits como indicador de procedencia.
- Filtrado en pipelines de curación de datos: integrar el modelo como paso de filtrado previo o posterior a otros clasificadores de calidad, descartando o priorizando textos según la etiqueta predicha.
- Reproducción de experimentos de procedencia de datos: emplear el modelo como referencia para reproducir análisis sobre la mezcla de FineWeb y FineWeb-HQ en estudios de ablación.
- Investigación sobre calidad de datos: cuantificar el efecto de la calidad del corpus en el entrenamiento de LLM utilizando el clasificador para etiquetar conjuntos de validación.
- Detección de contaminación de datos: comparar la distribución de un corpus nuevo con las dos fuentes conocidas para detectar mezclas inesperadas.
- Servicio de clasificación por lotes en CPU: al tener 33 millones de parámetros y pesos safetensors de 0,1 GB, puede desplegarse en infraestructura sin GPU para procesar millones de documentos en tareas de etiquetado masivo.

## Benchmarks y rendimiento

Los datos declarados por el autor en el model-index son los siguientes:

| Metrica | Valor |
|---|---|
| Evaluation Loss | 0,5338 |
| Evaluation F1 | N/A (no disponible) |
| Train Loss | 0,3325 |
| Validation Loss | 0,5338 |
| Validation F1 Score | N/A (no disponible) |
| Total FLOPs | 7,0948e+15 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite a un archivo report.md para métricas del conjunto de test, pero su contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (33,36 millones de parámetros, aproximadamente 0,13 GB de pesos) y aproximadamente 0,07 GB en FP16/BF16. Con overhead de activaciones, el consumo real es de unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo también funciona en CPU sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU.
- Opciones de despliegue: Hugging Face Transformers (AutoModelForSequenceClassification), vLLM (soporte limitado para clasificación), TGI, ONNX Runtime y llama.cpp no son opciones naturales para un BERT de clasificación; la vía recomendada es Transformers o un servidor de inferencia basado en PyTorch.
- Latencia y throughput estimados: el autor reporta 1625,568 muestras por segundo en evaluación sobre una GPU no especificada; en CPU el rendimiento será notablemente inferior y no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agentlans/GIST-small-finewebhq-vs-fineweb | 33,36 M | no disponible | Clasificación binaria de procedencia | MIT | Hugging Face |
| avsolatorio/GIST-small-Embedding-v0 (modelo base) | no disponible | no disponible | Embeddings de texto | no disponible | Hugging Face |
| BERT-base (google-bert/bert-base-uncased) | 110 M | 512 tokens | Clasificación general / embeddings | Apache 2.0 | Hugging Face |
| DistilBERT (distilbert-base-uncased) | 66 M | 512 tokens | Clasificación general / embeddings | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con estos modelos en la información proporcionada. La comparativa se limita a parámetros, tarea y licencia; el rendimiento relativo no está documentado.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo se proporciona para referencia y reproducibilidad, no para uso autónomo en producción.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El modelo clasifica procedencia entre dos datasets concretos (FineWeb y FineWeb-HQ); no es un clasificador general de calidad de texto y puede fallar fuera de esa distribución.
- El F1 de evaluación no está disponible (N/A), lo que impide evaluar la precisión de la clasificación a partir de los datos publicados.
- No se documenta la longitud máxima de contexto soportada en la model card; se asume la configuración estándar de BERT, pero no está confirmada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas cuando el texto de entrada no se parece a ninguna de las dos fuentes de entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No hay información sobre sesgos específicos del modelo más allá de los inherentes al corpus de entrenamiento (FineWeb y FineWeb-HQ).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentlans/GIST-small-finewebhq-vs-fineweb
- Modelo base: https://huggingface.co/avsolatorio/GIST-small-Embedding-v0
- Dataset de entrenamiento: https://huggingface.co/datasets/agentlans/finewebhq-vs-fineweb
- Dataset FineWeb-HQ: https://huggingface.co/datasets/epfml/FineWeb-HQ
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Informe de test (referenciado en la model card): report.md (no incluido en la información proporcionada)
