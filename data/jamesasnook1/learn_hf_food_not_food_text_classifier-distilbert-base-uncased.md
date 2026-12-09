# JamesASnook1/learn_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

`learn_hf_food_not_food_text_classifier-distilbert-base-uncased` es un modelo de clasificación de texto binaria obtenido mediante fine-tuning de DistilBERT base uncased. Lo publica el usuario JamesASnook1 en Hugging Face y su propósito declarado, a partir del nombre, es distinguir textos que describen comida de los que no. Se trata, por tanto, de un clasificador de dominio muy acotado, no de un modelo generativo de propósito general.

El modelo parte de `distilbert/distilbert-base-uncased`, la versión destilada de BERT con 6 capas y 66,9 millones de parámetros. La model card es la generada automáticamente por el `Trainer` de Transformers y no aporta información sobre el dataset de entrenamiento, los usos previstos ni las limitaciones, más allá de los hiperparámetros y de las métricas de validación.

Su relevancia es limitada fuera del contexto educativo: parece un ejercicio de fine-tuning dentro de un curso de Hugging Face. Aun así, resulta útil como ejemplo mínimo de pipeline de clasificación con DistilBERT y como base para tareas de filtrado de contenido relacionado con alimentación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas |
| Parámetros totales | 66.955.010 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización dinámica vía PyTorch/ONNX) |
| Idiomas soportados | no disponible (el modelo base es uncased en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT: un encoder transformer de 6 capas, 12 cabezas de atención y dimensión oculta de 768, con alrededor de 66 millones de parámetros, destilado a partir de BERT-base. Sobre esa base se ha añadido una cabeza de clasificación para una tarea binaria (comida / no comida), lo que explica el recuento de 66.955.010 parámetros.

El entrenamiento se realizó con el `Trainer` de Transformers durante 10 épocas, con `learning_rate` de 1e-4, `train_batch_size` y `eval_batch_size` de 32, semilla 42, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-8) y scheduler lineal. El dataset de entrenamiento no se especifica ("unknown dataset" en la model card). No se documenta RLHF, DPO ni ninguna innovación técnica adicional; el proceso es un fine-tuning supervisado estándar.

## Capacidades

- Clasificación de texto binaria: asigna una etiqueta a cada texto de entrada (presumiblemente comida / no comida).
- Razonamiento, generación de texto, código y matemáticas: no soportados; no es un modelo generativo.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no documentadas; el modelo base es uncased en inglés, por lo que el rendimiento en castellano es incierto.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Filtrado de reseñas gastronómicas: clasificar automáticamente reseñas o comentarios de usuarios para separar los que tratan sobre comida de los que no, como paso previo a un análisis de sentimiento específico del dominio alimentario.
- Moderación de foros de cocina: etiquetar mensajes en un foro o comunidad culinaria para detectar contenido fuera de tema antes de la revisión humana.
- Enrutamiento de tickets de soporte: en una empresa de reparto o restauración, dirigir los tickets que mencionan productos alimentarios al equipo adecuado y el resto a soporte general.
- Etiquetado de datasets: preanotar grandes volúmenes de texto para construir corpus de dominio alimentario, reduciendo el esfuerzo de anotación manual.
- Clasificación de catálogos de productos: distinguir descripciones de productos alimentarios de las de otros tipos de producto en un e-commerce.
- Prototipado y docencia: servir como ejemplo de referencia en cursos o talleres sobre fine-tuning de transformers para clasificación, dado su tamaño reducido y su licencia permisiva.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación, según el autor del modelo:

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 0,0005 |
| Accuracy | 1,0 |

El `model-index` no contiene resultados adicionales (lista vacía). No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La accuracy de 1,0 debe interpretarse con cautela: es habitual en datasets de evaluación pequeños o poco diversos, y no implica generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 270 MB en fp32 (66,9 M de parámetros × 4 bytes); unos 135 MB en fp16 y menos de 70 MB en int8.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU sin problema.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), Text Embeddings Inference (el tag `text-embeddings-inference` lo indica), ONNX Runtime y TorchScript. No aplica llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | 512 tokens | Clasificación binaria comida/no comida | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,4 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| MiniLM-L6 (p. ej. all-MiniLM-L6-v2) | 22,7 M | 256-512 tokens | Embeddings / clasificación | Apache 2.0 | Hugging Face |

La comparación de rendimiento con estos modelos no está disponible: no hay benchmarks publicados que permitan situar este clasificador frente a alternativas.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones; falta información esencial para evaluar su validez.
- La accuracy de 1,0 en validación sugiere un conjunto de evaluación pequeño o poco representativo; el rendimiento real en producción puede ser muy inferior.
- Riesgo de sobreajuste: 10 épocas sobre un dataset presumiblemente pequeño (70 pasos de entrenamiento en total) con pérdida de entrenamiento que cae a 0,0005.
- El modelo base es uncased y en inglés; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- No es un modelo generativo: no puede usarse para chat, resumen ni generación de código.
- Sesgos: no documentados, pero hereda los sesgos del corpus de preentrenamiento de DistilBERT.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento impide verificar la procedencia de los datos.
- Para producción, se recomienda validar el modelo con un conjunto de evaluación propio y representativo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JamesASnook1/learn_hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
