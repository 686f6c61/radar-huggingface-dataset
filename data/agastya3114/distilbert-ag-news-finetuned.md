# Agastya3114/distilbert-ag-news-finetuned

## Resumen

`distilbert-ag-news-finetuned` es un modelo de clasificación de texto obtenido mediante fine-tuning de `distilbert-base-uncased`, publicado por el usuario Agastya3114 en Hugging Face. DistilBERT es una versión destilada de BERT con 6 capas y unos 67 millones de parámetros, diseñada para reducir el coste computacional manteniendo una parte sustancial de la calidad del modelo original. El sufijo "ag-news" sugiere que el ajuste se ha realizado sobre el conjunto de datos AG News, una tarea clásica de clasificación de noticias en cuatro categorías (mundo, deportes, negocios y ciencia/tecnología), aunque la model card no confirma explícitamente el dataset.

El modelo se entrenó durante 3 épocas con un learning rate de 2e-5, batch size de 16 y precisión mixta nativa (AMP), alcanzando una accuracy de 0,9475 y una pérdida de validación de 0,2188 según los datos declarados por el autor. Es relevante como ejemplo de pipeline de fine-tuning reproducible con `Trainer` de Transformers, pero su utilidad práctica está limitada por la ausencia de documentación sobre el dataset, los idiomas soportados y las métricas por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT) |
| Parametros totales | 66.956.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo base entrenado en ingles no case-sensitive) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-classification |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamano del repo | 0,8 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas obtenido por destilación de conocimiento de BERT-base (12 capas, 110 millones de parámetros) mediante la técnica de Sanh et al. (2019). El modelo reduce el número de capas a la mitad y elimina el token-type embedding, conservando el vocabulario WordPiece de 30.522 tokens y una dimensión de hidden state de 768. Sobre esta base se añadió una cabeza de clasificación de secuencia para la tarea de clasificación de noticias.

El entrenamiento se realizó con el `Trainer` de Transformers (versión 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1, Tokenizers 0.23.3) durante 3 épocas, con `learning_rate=2e-5`, `train_batch_size=16`, `eval_batch_size=16`, `seed=42`, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y precisión mixta nativa (AMP). No se documenta el dataset exacto, el número de tokens de entrenamiento, la composición del corpus ni si se aplicó RLHF o DPO (no procede en un modelo de clasificación). Tampoco se especifica el número de clases de salida ni la longitud máxima de secuencia configurada.

## Capacidades

- Clasificación de texto en secuencias cortas (típicamente titulares o resúmenes de noticias), con una accuracy declarada de 0,9475 en el conjunto de evaluación.
- Generación de embeddings contextuales de tokens y de secuencia (tag `text-embeddings-inference`), reutilizables para tareas downstream.
- Inferencia compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto autoregresiva, tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.
- No soporta visión, audio ni modalidades distintas de texto.
- Capacidades multilingües: no disponibles; el modelo base `distilbert-base-uncased` está entrenado principalmente en inglés.
- No se documenta el número de etiquetas de salida ni el esquema de clasificación.

## Casos de uso

- Clasificación de titulares de noticias por temática (mundo, deportes, negocios, ciencia/tecnología): el modelo puede etiquetar titulares o resúmenes cortos en una pasada de inferencia gracias a su tamaño reducido (67 millones de parámetros) y a la cabeza de clasificación ajustada.
- Enrutado de contenido en agregadores y newsletters: dado un titular, asignar una categoría para dirigirlo al canal o sección correspondiente, con latencia baja en CPU o GPU consumer.
- Filtrado y moderación de flujos informativos: clasificar entradas de un feed RSS o de una API de noticias para descartar o priorizar temáticas concretas antes de un procesamiento posterior.
- Extracción de características para búsqueda semántica: usar las representaciones del encoder (tag `text-embeddings-inference`) como embeddings de documentos cortos en un índice vectorial.
- Prototipado rápido de clasificadores de texto en investigación: servir como línea base reproducible (hyperparámetros documentados, seed fija) antes de escalar a modelos mayores o a datasets propios.
- Despliegue en entornos con recursos limitados: al tratarse de un DistilBERT, cabe en CPU y en GPUs de gama baja, lo que permite servir la clasificación en edge o en contenedores pequeños sin GPU dedicada.
- Integración en pipelines de Transformers: al cargarse con `AutoModelForSequenceClassification` y `AutoTokenizer`, se puede insertar en flujos existentes de la librería `transformers` sin cambios de API.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card durante el entrenamiento:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 7500 | 0,2297 | 0,1785 | 0,9430 |
| 2.0 | 15000 | 0,1397 | 0,1878 | 0,9472 |
| 3.0 | 22500 | 0,0948 | 0,2188 | 0,9475 |

Resultado final en el conjunto de evaluación: loss 0,2188, accuracy 0,9475. El campo `model-index` de la model card está vacío (`results: []`), por lo que no hay benchmarks adicionales (MMLU, GLUE, etc.) publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB solo para pesos (67 M parámetros × 4 bytes), más activaciones; en la práctica, menos de 1 GB para secuencias cortas.
- VRAM estimada en fp16/bf16: aproximadamente 135 MB para pesos, más overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares. También funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face (`endpoints_compatible`), ONNX Runtime y cuantización dinámica con PyTorch. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (tarea noticias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-ag-news-finetuned | 66,96 M | no disponible (base: 512) | 0,9475 (declarada por el autor) | apache-2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,96 M | 512 | no aplica (modelo base sin cabeza) | apache-2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | no disponible en esta ficha | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 512 | no disponible en esta ficha | mit | Hugging Face |

La comparación se limita a arquitecturas encoder de tamaño similar; no hay datos de benchmarks comparativos publicados en la información proporcionada para afirmar superioridad o inferioridad frente a alternativas ajustadas a AG News.

## Limitaciones y advertencias

- La model card indica explícitamente "More information needed" en descripción, usos previstos, limitaciones y datos de entrenamiento; no se confirma el dataset utilizado ni el número de clases.
- Sesgos conocidos: no documentados; al derivar de `distilbert-base-uncased`, hereda los sesgos del corpus inglés de BERT (Wikipedia y BookCorpus), no caracterizados en esta ficha.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: el modelo base está entrenado en inglés y admite hasta 512 tokens; no se documenta comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el autor no añade restricciones adicionales conocidas.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, no hay evaluación por clase (matriz de confusión, F1), no se documenta calibración de probabilidades y la accuracy declarada corresponde a un único conjunto de validación sin intervalos de confianza.
- La fecha de creación del repositorio (2026-12-22) es posterior a la fecha actual de muchos entornos; conviene verificar la integridad y procedencia del artefacto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Agastya3114/distilbert-ag-news-finetuned
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
