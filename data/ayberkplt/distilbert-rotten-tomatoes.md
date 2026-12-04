# Ayberkplt/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de distilbert-base-uncased, publicado por el usuario Ayberkplt en Hugging Face. Por el nombre y la tarea declarada (text-classification), está orientado a la clasificación de reseñas de la crítica de cine Rotten Tomatoes, presumiblemente en categorías de sentimiento (positiva/negativa) o de "fresh/rotten". El modelo base es una versión destilada de BERT con 6 capas, diseñada para reducir el coste computacional manteniendo buena parte del rendimiento del modelo original.

El modelo tiene 66.955.010 parámetros totales en formato safetensors y un repositorio de 0,8 GB. La model card es la generada automáticamente por el Trainer de Hugging Face y no incluye información sobre el dataset de entrenamiento, la composición de los datos, las métricas de evaluación ni los usos previstos, por lo que buena parte de los detalles técnicos no están disponibles.

Su relevancia es limitada: se trata de un fine-tuning pequeño, con 27 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados y con documentación mínima. Resulta útil únicamente como ejemplo de fine-tuning de DistilBERT para clasificación de sentimiento en dominio cinematográfico, o como punto de partida para experimentos similares, no como modelo listo para producción sin validación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parámetros totales | 66.955.010 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite hasta 512 tokens) |
| Tipos de cuantización | no disponible (compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base está entrenado principalmente en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT: un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta de 768, destilado a partir de BERT-base. Sobre esta base se ha añadido una cabeza de clasificación de secuencias para la tarea de clasificación de texto. El modelo base distilbert-base-uncased emplea un tokenizador WordPiece con vocabulario en minúsculas y fue preentrenado en inglés.

El fine-tuning se realizó con los siguientes hiperparámetros declarados en la model card: learning rate de 2e-05, batch size de entrenamiento y de evaluación de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas. No se especifica el dataset utilizado (la model card indica "unknown dataset"), ni el número de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO (poco habituales en este tipo de modelos). Tampoco se documenta ninguna innovación técnica adicional más allá de la propia destilación del modelo base.

## Capacidades

- Clasificación de texto: la tarea declarada en el pipeline es text-classification, orientada presumiblemente a la clasificación de reseñas cinematográficas.
- Análisis de sentimiento en dominio de crítica de cine (por el nombre del modelo), aunque las etiquetas concretas no están documentadas.
- Codificación de texto en inglés mediante el tokenizador uncased del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base está orientado al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de reseñas cinematográficas: el modelo puede etiquetar reseñas de Rotten Tomatoes como positivas o negativas (según las etiquetas reales del fine-tuning, no documentadas), aprovechando su entrenamiento específico en ese dominio.
- Filtrado de opiniones en plataformas de críticas: integrado en un pipeline de ingestión para separar reseñas favorables de desfavorables antes de un análisis agregado.
- Análisis de sentimiento en estudios de mercado sobre cine: procesamiento por lotes de reseñas recopiladas para obtener una señal rápida de polaridad.
- Prototipado de clasificadores de texto: sirve como ejemplo reproducible de fine-tuning de DistilBERT con hiperparámetros documentados (lr 2e-05, 2 épocas, AdamW).
- Etiquetado asistido en anotación de datos: preetiquetar reseñas para que anotadores humanos revisen y corrijan, reduciendo el coste de anotación.
- Moderación o triaje de contenido en foros de cine: clasificación rápida de comentarios para detectar polaridad extrema antes de una revisión humana.
- Base para fine-tuning adicional en dominios similares (series, videojuegos): el checkpoint puede reentrenarse con datos propios dada su licencia Apache 2.0 y su reducido tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model-index de la model card declara una lista de resultados vacía (`results: []`), por lo que no existen métricas de precisión, F1, MMLU, HumanEval ni GSM8K reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,27 GB para los pesos (66,9 M de parámetros); en fp16, alrededor de 0,13 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutar el modelo. Para lotes grandes, una A100 o H100 no aportan ventaja significativa por el reducido tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para inferencia por lotes de tamaño moderado.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (según los tags del repositorio), endpoints compatibles de Hugging Face, ONNX Runtime y llama.cpp no aplican directamente (no es un modelo generativo GGUF). vLLM y TGI no están optimizados para este tipo de clasificador pequeño, aunque TGI puede servirlo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-rotten-tomatoes | 66,9 M | no disponible (base: 512) | sin benchmarks publicados | apache-2.0 | Hugging Face, 27 descargas |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | métricas publicadas en su model card (no comparables directamente) | apache-2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 tokens | benchmarks estándar GLUE publicados | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | benchmarks estándar GLUE publicados | mit | Hugging Face |

La comparación directa con alternativas es difícil porque este modelo no publica métricas. Frente a distilbert-base-uncased-finetuned-sst-2-english, la diferencia principal es la documentación: el modelo de SST-2 incluye métricas de evaluación y un dataset conocido, mientras que este no. Frente a bert-base-uncased o roberta-base, este modelo es más pequeño y rápido, pero carece de benchmarks que permitan justificar su elección en producción.

## Limitaciones y advertencias

- La model card indica explícitamente "More information needed" en descripción, usos previstos, limitaciones y datos de entrenamiento: no se conoce el dataset, las etiquetas ni el dominio exacto.
- No hay métricas de evaluación publicadas, por lo que no es posible estimar su precisión real ni compararla con alternativas.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificaciones erróneas sin forma de medirlo.
- Sesgos conocidos: no documentados; al derivar de BERT uncased entrenado en inglés, puede heredar sesgos del corpus original.
- Limitaciones de idioma: el modelo base está orientado al inglés; no se declara soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al no conocerse el dataset de fine-tuning no se puede garantizar que los datos de entrenamiento no impongan restricciones adicionales.
- Para producción: no se recomienda su uso sin una validación previa con datos propios, dado que no hay evidencia de rendimiento ni documentación de usos previstos.
- El repositorio tiene muy poca tracción (27 descargas, 0 likes) y fue actualizado por última vez el mismo día de su creación, lo que sugiere un experimento puntual más que un modelo mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayberkplt/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de transformers: https://huggingface.co/docs/transformers
