# Ligrenchik/bert-base-Daichi_support

## Resumen

bert-base-Daichi_support es un modelo de clasificación de texto obtenido mediante fine-tuning de google-bert/bert-base-uncased, publicado por el usuario Ligrenchik en Hugging Face. Se trata de un ajuste supervisado clásico de BERT base (encoder transformer de 12 capas y 109.490.699 parámetros) para una tarea de clasificación de secuencias, presumiblemente orientada a soporte técnico o atención al cliente, a juzgar por el sufijo "support" del nombre.

El modelo no aporta innovaciones arquitectónicas: reutiliza la arquitectura BERT original con vocabulario uncased en inglés y cabecera de clasificación, y ha sido entrenado con el Trainer de Hugging Face durante 5 épocas con AdamW fused, learning rate 5e-05, batch de 32 y warmup lineal de 100 pasos. La model card es la generada automáticamente por el Trainer y no documenta el dataset, las etiquetas ni los resultados de evaluación.

Su relevancia práctica es limitada: cuenta con 0 descargas y 0 likes en el momento de la consulta, carece de métricas publicadas y no especifica los idiomas ni el esquema de clases. Resulta útil únicamente como artefacto de referencia para quien conozca el dominio concreto sobre el que fue ajustado, o como ejemplo de pipeline de fine-tuning de BERT para clasificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer, 12 capas, 768 de dimensión oculta) |
| Parámetros totales | 109.490.699 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de bert-base-uncased; no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original; admite cuantización dinámica vía PyTorch/ONNX) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base: un encoder transformer bidireccional de 12 capas, 12 cabezas de atención, 768 dimensiones ocultas y aproximadamente 110 millones de parámetros, sobre el que se añade una cabecera de clasificación (pooler más capa lineal) para producir logits por clase. El tokenizador es el WordPiece uncased de bert-base-uncased, con un vocabulario de 30.522 tokens y límite de 512 posiciones.

El entrenamiento se realizó con el Trainer de Hugging Face sobre un dataset no identificado en la model card. Los hiperparámetros declarados son: learning rate 5e-05, batch de entrenamiento y evaluación de 32, semilla 42, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con 100 pasos de warmup y 5 épocas. Las versiones de framework indicadas son Transformers 5.24.1, PyTorch 2.15.0+cu134, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta el número de tokens de entrenamiento, la composición del dataset, el número de clases ni si hubo etapas de RLHF o DPO (no aplicables en un fine-tuning supervisado de clasificación).

## Capacidades

- Clasificación de texto: el modelo devuelve logits y etiquetas predichas para una secuencia de entrada, presumiblemente en un dominio de soporte (no especificado).
- Comprensión de lenguaje natural en inglés: hereda las representaciones contextuales de bert-base-uncased.
- Extracción de embeddings: la salida del pooler o de la última capa oculta puede usarse como representación vectorial de frases.
- No soporta generación de texto: es un modelo exclusivamente de encoder y clasificación.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües: no disponibles; el modelo base está entrenado principalmente en inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de tickets de soporte: si el ajuste se realizó sobre categorías de incidencias, el modelo puede asignar una etiqueta a cada mensaje entrante para enrutarlo al equipo adecuado, con una latencia de milisegundos en GPU.
- Moderación o triaje de mensajes: clasificar consultas de usuarios en categorías como queja, consulta técnica o solicitud comercial, siempre que las etiquetas coincidan con las del entrenamiento original.
- Análisis de sentimiento en reseñas o encuestas: reutilizando la cabecera de clasificación si el dataset de ajuste incluía polaridad; requiere validación previa porque la model card no lo confirma.
- Etiquetado por lotes en pipelines de datos: procesar grandes volúmenes de texto con batch de 32 en GPU consumer, dado el reducido tamaño del modelo (0,4 GB en safetensors).
- Generación de embeddings para búsqueda semántica: usar la salida del pooler como vector de frase en un sistema de recuperación, aunque para esta tarea conviene evaluar frente a modelos específicos de embeddings.
- Servicio de inferencia ligero: desplegar con Text Embeddings Inference o un endpoint de Hugging Face para clasificación en tiempo real con bajo coste de infraestructura.
- Base para un segundo fine-tuning: partir de estos pesos y reajustar sobre un dataset propio de soporte si el dominio original no encaja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index de la model card declara una lista de resultados vacía y no se aportan métricas de accuracy, F1 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 (0,44 GB de pesos más activaciones), y menos de 0,5 GB en FP16 o cuantización int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en T4, L4, RTX 3060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (el tag endpoints_compatible lo indica), ONNX Runtime, TorchScript y servicios gestionados de Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de pocos milisegundos por lote en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-base-Daichi_support | 109,5 M | 512 | Clasificación de texto | Apache 2.0 | Hugging Face (0 descargas) |
| google-bert/bert-base-uncased | 110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face (ampliamente usado) |
| distilbert-base-uncased | 66 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 | Modelo base (MLM) | MIT | Hugging Face |

La comparación se limita a parámetros, contexto y licencia: no hay resultados de rendimiento publicados para bert-base-Daichi_support que permitan contrastar accuracy o F1 frente a estas alternativas.

## Limitaciones y advertencias

- Model card incompleta: no documenta el dataset, las etiquetas, el número de clases ni el dominio exacto, lo que impide conocer qué predice realmente el modelo.
- Sin métricas de evaluación: no hay accuracy, F1 ni matriz de confusión publicadas; no se puede afirmar su calidad en producción.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Idiomas: el modelo base está entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Sesgos: hereda los sesgos presentes en los corpus de preentrenamiento de bert-base-uncased (texto web en inglés), no evaluados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que el dataset de ajuste no imponga restricciones adicionales, dato que no se publica.
- Contexto limitado a 512 tokens: textos más largos deben truncarse o dividirse.
- Repositorio sin tracción (0 descargas, 0 likes) y con fecha de creación futura en los metadatos; conviene tratar el artefacto con cautela y validarlo antes de cualquier uso.
- No apto para generación, razonamiento ni tareas de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ligrenchik/bert-base-Daichi_support
- Modelo base: https://huggingface.co/bert-base-uncased
- Documentación de BERT en Transformers: https://huggingface.co/docs/transformers/model_doc/bert
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
