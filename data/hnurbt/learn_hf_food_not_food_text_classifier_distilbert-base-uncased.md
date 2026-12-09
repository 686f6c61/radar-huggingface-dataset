# hnurbt/learn_hf_food_not_food_text_classifier_distilbert-base-uncased

## Resumen

El modelo `hnurbt/learn_hf_food_not_food_text_classifier_distilbert-base-uncased` es un clasificador de texto binario obtenido mediante fine-tuning de DistilBERT base uncased, publicado por el usuario hnurbt en Hugging Face. Su propósito, según el identificador, es distinguir textos que tratan sobre comida de los que no, una tarea de clasificación de dos clases típica de ejercicios formativos de Hugging Face. Se trata por tanto de un modelo pequeno, de 66,9 millones de parámetros, pensado para experimentación y aprendizaje más que para producción a gran escala.

La arquitectura subyacente es DistilBERT, una versión destilada de BERT que reduce el número de capas del modelo original (de 12 a 6) manteniendo aproximadamente el 97 por ciento del rendimiento de BERT en tareas de comprensión del lenguaje, con una reducción de tamaño de en torno al 40 por ciento y una inferencia unas dos veces más rápida. El modelo base es `distilbert-base-uncased`, entrenado sobre texto en inglés sin distinción de mayúsculas y minúsculas, y el fine-tuning se ha realizado con la librería Transformers y el Trainer de Hugging Face.

La relevancia de esta ficha es doble: por un lado documenta un modelo concreto de clasificación binaria de bajo coste computacional, adecuado para desplegar en CPU o GPU de gama baja; por otro, sirve como ejemplo de las limitaciones de los modelos publicados automáticamente por el Trainer, cuya model card no documenta el conjunto de datos, los usos previstos ni las limitaciones reales. El modelo declara una accuracy de 1.0 en el conjunto de evaluación, un resultado que debe interpretarse con cautela por la ausencia de información sobre el dataset y su partición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización dinámica a int8 vía PyTorch) |
| Idiomas soportados | no disponible (el modelo base es entrenado principalmente en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo (no LoRA ni adaptadores) de `distilbert-base-uncased`, un transformer encoder de 6 capas con 768 dimensiones ocultas y 12 cabezas de atención, destilado a partir de BERT-base. Sobre la cabeza de clasificación se ha añadido una capa lineal para dos etiquetas, presumiblemente "food" y "not food", aunque la model card no lo especifica. El tokenizador es el WordPiece de BERT uncased, con un vocabulario de 30.522 tokens y un límite de 512 posiciones.

El entrenamiento se realizó con el Trainer de Hugging Face durante 10 épocas, con learning rate 1e-4, batch size de 32 en entrenamiento y evaluación, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, y scheduler lineal. El número de pasos totales fue de 70, lo que implica un conjunto de entrenamiento muy reducido (7 pasos por época con batch 32, es decir, en torno a 224 ejemplos de entrenamiento). No se documenta el dataset, ni si hubo validación cruzada, ni la composición de las clases. No se menciona RLHF, DPO ni ninguna técnica de alineación, algo esperable en un clasificador. No hay innovaciones técnicas destacables más allá del propio proceso de destilación del modelo base.

## Capacidades

- Clasificación de texto binaria: asigna una de dos etiquetas a un texto de entrada, presumiblemente relacionada con la temática alimentaria según el nombre del modelo.
- Inferencia rápida y de bajo coste: al ser un modelo de 67 millones de parámetros, puede ejecutarse en CPU con latencias de milisegundos para secuencias cortas.
- Procesamiento de textos en inglés: hereda el tokenizador y el vocabulario uncased del modelo base, por lo que el rendimiento en otros idiomas no está garantizado ni documentado.
- Integración con el pipeline `text-classification` de Transformers y con Text Embeddings Inference (el tag `text-embeddings-inference` sugiere compatibilidad con endpoints dedicados).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento. Es un clasificador discriminativo, no un modelo generativo.
- No dispone de capacidades multilingües documentadas.

## Casos de uso

- Filtrado de contenidos en foros o redes sociales: el modelo puede clasificar publicaciones o comentarios como relacionados con comida o no, permitiendo enrutar el contenido a secciones temáticas o moderadores especializados. Su tamaño reducido permite procesar grandes volúmenes en CPU.
- Etiquetado de recetas y catálogos gastronómicos: en un pipeline de ingestión de datos, se puede usar para marcar automáticamente entradas de un catálogo como recetas o productos alimentarios frente a otros tipos de contenido.
- Preprocesamiento para motores de búsqueda verticales: clasificar consultas o documentos antes de indexarlos en un buscador especializado en gastronomía, reduciendo el ruido en los resultados.
- Ejercicio formativo y docencia: por su origen (nombre con prefijo `learn_hf`) y su bajo coste, es adecuado como ejemplo práctico en cursos de fine-tuning de transformers y de despliegue de clasificadores con el Trainer.
- Prototipado rápido de clasificadores temáticos: sirve como línea base para comparar con modelos más grandes o con enfoques basados en embeddings y búsqueda vectorial antes de invertir en un modelo mayor.
- Clasificación en dispositivos con recursos limitados: al caber en unos pocos cientos de megabytes en fp32 y menos de 100 MB en int8, puede desplegarse en entornos edge o en contenedores pequeños con requisitos de memoria mínimos.
- Moderación de reseñas de restaurantes: distinguir reseñas que hablan de comida de las que tratan otros aspectos (servicio, ambiente) para analíticas segmentadas.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación, generados automáticamente por el Trainer. No se han publicado resultados en el model-index (`results: []`), por lo que no hay benchmarks estándar (MMLU, GLUE, etc.) disponibles.

| Metrica | Valor declarado |
|---|---|
| Loss (evaluación) | 0,0006 |
| Accuracy (evaluación) | 1,0 |

Advertencia: con solo 7 pasos por época y una accuracy de 1.0 desde la primera época, es muy probable que el conjunto de evaluación sea muy pequeño o esté solapado con el de entrenamiento. Estos números no deben tomarse como evidencia de rendimiento en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 270 MB en fp32 (66,9 M de parámetros × 4 bytes) más el overhead de activaciones, que para secuencias de 512 tokens es de decenas de MB. En int8 dinámico, aproximadamente 70 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente. Funciona sin problema en GTX 1650, RTX 3060, RTX 4090, A100 o H100; las GPU grandes no aportan ventaja significativa porque el modelo está limitado por latencia, no por cómputo.
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU. En CPU moderna, la inferencia por lote de secuencias cortas se mide en milisegundos.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (TEI) para servir clasificadores, TorchServe, FastAPI con `transformers`, ONNX Runtime para acelerar en CPU, y conversión a int8 con `torch.quantization` o `optimum`. No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión manual (y no son el formato natural para un clasificador).
- Latencia y throughput: no disponibles de forma oficial. Como referencia cualitativa, un DistilBERT de 67 M de parámetros suele procesar cientos de secuencias por segundo en una GPU moderna con batch grande, y decenas por segundo en CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hnurbt/learn_hf_food_not_food_text_classifier_distilbert-base-uncased | 66,9 M | 512 | Clasificación binaria temática | apache-2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 | Modelo base (MLM) | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | Modelo base (MLM) | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 512 | Modelo base (MLM) | mit | Hugging Face |

La comparación con modelos base es la más honesta disponible: no se conocen clasificadores públicos equivalentes de "comida / no comida" con los que contrastar. Frente a `distilbert-base-uncased`, este modelo añade una cabeza de clasificación entrenada, pero carece de la documentación y la versatilidad del base. Frente a BERT-base o RoBERTa-base, ofrece menor tamaño y mayor velocidad a costa de capacidad representacional. No hay datos de benchmarks comparativos publicados.

## Limitaciones y advertencias

- La model card no documenta el conjunto de datos de entrenamiento ni de evaluación, por lo que se desconoce la distribución de clases, el dominio y el posible sesgo del modelo.
- La accuracy de 1.0 declarada es sospechosa: con 70 pasos totales de entrenamiento y 7 pasos por época, el conjunto de entrenamiento es minúsculo (en torno a 224 ejemplos) y el de evaluación probablemente también, lo que invalida cualquier conclusión sobre generalización.
- Riesgo alto de sobreajuste y de alucinación de etiquetas en dominios distintos al del entrenamiento. No se recomienda su uso en producción sin una evaluación propia sobre datos representativos.
- El modelo base está entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Licencia apache-2.0: permite uso comercial y modificación, pero al derivar de `distilbert-base-uncased` conviene revisar también las condiciones del modelo base (también apache-2.0).
- Es un modelo discriminativo: no genera texto, no sigue instrucciones y no admite prompts conversacionales. Cualquier uso como "chatbot" sería un error de concepción.
- El límite de 512 tokens implica que textos más largos deben truncarse o dividirse, con posible pérdida de información.
- El modelo fue creado en octubre de 2026 y tiene 29 descargas y 0 likes en el momento de redactar esta ficha, lo que indica escasa validación por parte de la comunidad.
- No hay información sobre evaluación de sesgos, robustez adversarial ni calibración de probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hnurbt/learn_hf_food_not_food_text_classifier_distilbert-base-uncased
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Documentación de Transformers sobre clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Documentación de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
