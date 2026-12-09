# Alex88Alex/learn_hf_food_not_food_text_calssifier_distilbert

## Resumen

`learn_hf_food_not_food_text_calssifier_distilbert` es un clasificador de texto binario obtenido mediante fine-tuning de DistilBERT base uncased, publicado por el usuario Alex88Alex en Hugging Face. Su propósito declarado, a partir del nombre, es distinguir entre textos que tratan sobre comida y textos que no, aunque la model card no documenta explícitamente ni el dataset ni las etiquetas utilizadas.

El modelo parte de `distilbert/distilbert-base-uncased`, la variante destilada de BERT con 6 capas y 66.955.010 parámetros, y se ha entrenado con la librería Transformers (versión 5.18.0) y PyTorch 2.11.0. Se trata de un artefacto de aprendizaje de tamaño reducido: el entrenamiento constó de una sola época y únicamente 7 pasos, lo que sugiere un conjunto de datos muy pequeño.

Su relevancia es limitada y de ámbito educativo o experimental. No obstante, resulta útil como ejemplo de pipeline completo de clasificación con `Trainer`, como clasificador ligero para filtrado temático en tiempo real y como caso de estudio de las precauciones necesarias al interpretar métricas de evaluación de un solo lote.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo base entrenado en inglés; el fine-tuning no documenta idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,2 GB, incluye checkpoints del Trainer) |

## Arquitectura y entrenamiento

La arquitectura es un encoder Transformer de tipo DistilBERT: 6 capas, 12 cabezas de atención, dimensión oculta de 768 y 66 millones de parámetros, con una cabeza de clasificación sobre el token `[CLS]` adaptada a dos etiquetas. El tokenizador es WordPiece uncased. Al ser un modelo encoder-only, no genera texto: produce una distribución de probabilidad sobre las clases.

El fine-tuning se realizó con `Trainer` sobre un dataset no identificado, con los siguientes hiperparámetros: learning rate 1e-4, batch size 32 en entrenamiento y evaluación, semilla 42, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8), scheduler lineal y una única época. El registro de entrenamiento muestra 7 pasos totales, con una pérdida de entrenamiento de 0,4957 y una pérdida de validación de 0,2229. No se documenta composición del dataset, número de tokens, ni uso de RLHF/DPO (no aplicable en un clasificador).

## Capacidades

- Clasificación de texto binaria (comida / no comida, según el nombre del modelo).
- Inferencia rápida sobre secuencias de hasta 512 tokens.
- Compatible con la pipeline `text-classification` de Transformers.
- Etiqueta `text-embeddings-inference` y `endpoints_compatible`: puede desplegarse en Hugging Face Inference Endpoints y en Text Embeddings Inference.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no documentada; el backbone es uncased en inglés.

## Casos de uso

- Filtrado temático en ingesta de datos: clasificar titulares, reseñas o posts para enrutar contenido gastronómico a un pipeline distinto del general, aprovechando la baja latencia de un encoder de 66 M de parámetros.
- Moderación de foros de recetas: separar hilos culinarios de hilos fuera de tema antes de aplicar reglas específicas por categoría.
- Etiquetado previo en anotación humana: usar el modelo como pre-anotador para reducir el coste de revisión manual en un corpus de temática alimentaria.
- Enrutamiento en asistentes conversacionales: decidir si una consulta debe derivarse a un agente especializado en recetas o a un agente general, con un coste de cómputo mínimo.
- Análisis de sentimiento por dominio: servir como componente base para clasificadores posteriores que solo se aplican a textos gastronómicos.
- Prototipado y docencia: ejemplo reproducible de fine-tuning con `Trainer` y de despliegue en Inference Endpoints para formación de equipos.
- Clasificación en el borde (edge): al caber en CPU y en GPUs de gama baja, permite filtrar contenido en dispositivos sin acelerador.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,2229 |
| Accuracy | 1,0 |
| Epocas | 1 |
| Pasos totales | 7 |

El `model-index` no contiene resultados adicionales (lista vacía). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar en la información disponible. La accuracy de 1,0 procede de una evaluación de un único lote de 32 ejemplos tras 7 pasos de entrenamiento, por lo que no es representativa del rendimiento en producción.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (66,9 M × 4 bytes) más activaciones; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 135 MB de pesos.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU.
- GPU recomendadas para alto throughput: T4, L4, A10G o A100 si se procesan millones de documentos en lote.
- Opciones de despliegue: `transformers` con pipeline, Hugging Face Inference Endpoints, Text Embeddings Inference, ONNX Runtime y TorchScript. No hay pesos GGUF publicados, por lo que llama.cpp/Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera un throughput de miles de secuencias cortas por segundo en una GPU moderna, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | 512 | Apache 2.0 | Hugging Face | Accuracy 1,0 en eval de 7 pasos; dataset no documentado |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 | Apache 2.0 | Hugging Face | Clasificador de sentimiento ampliamente usado y validado |
| bert-base-uncased | 110 M | 512 | Apache 2.0 | Hugging Face | Backbone mayor, sin cabeza de clasificación específica |
| MiniLM-L6-v2 | 22,7 M | 256 | Apache 2.0 | Hugging Face | Más pequeño y rápido, habitual en sentence embeddings |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento no está documentado: se desconoce la composición, el equilibrio de clases y la procedencia de los ejemplos.
- La accuracy de 1,0 sobre 32 ejemplos de evaluación no es una medida fiable; el modelo puede sobreajustar o haber evaluado sobre datos triviales.
- Riesgo elevado de alucinación de etiquetas fuera de dominio: al ser un clasificador binario, siempre asignará una de las dos clases con una probabilidad, aunque el texto no tenga relación con comida.
- Idiomas: el backbone es uncased en inglés; el comportamiento en castellano no está validado.
- Límite de 512 tokens: textos más largos se truncan, perdiendo información.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset impide verificar la procedencia de los datos y posibles obligaciones adicionales.
- Solo 30 descargas y 0 likes: no hay evidencia de uso en producción ni de validación por terceros.
- El repo de 3,2 GB incluye checkpoints intermedios del Trainer; conviene descargar solo los pesos finales para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alex88Alex/learn_hf_food_not_food_text_calssifier_distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
- Pipeline de clasificación de texto: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
