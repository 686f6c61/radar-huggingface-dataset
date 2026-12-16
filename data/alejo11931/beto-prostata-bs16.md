# Alejo11931/BETO-Prostata-bs16

## Resumen

BETO-Prostata-bs16 es un modelo de clasificación de tokens (token classification) en español, obtenido mediante ajuste fino (fine-tuning) de `dccuchile/bert-base-spanish-wwm-uncased` (BETO) sobre textos clínicos relacionados con la próstata. Lo publica el usuario Alejo11931 en Hugging Face y su propósito es el reconocimiento de entidades nombradas (NER) en documentación clínica en castellano.

El modelo parte de la arquitectura BERT base en español (109.276.437 parámetros, sin capa de embeddings de posición recortada, típico de BETO), con vocabulario y entrenamiento adaptados al español mediante whole word masking. El ajuste se realizó durante 10 épocas con un tamaño de batch de 16, learning rate de 2e-5 y semilla 42, conservando el checkpoint con mejor F1 en validación.

Su relevancia es limitada pero específica: cubre una tarea de extracción de información clínica en un dominio muy concreto (próstata) con métricas de prueba publicadas (F1 de 0,964), aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo experimental o de proyecto personal más que un recurso consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), base model `dccuchile/bert-base-spanish-wwm-uncased` |
| Parametros totales | 109.276.437 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BETO base trabaja típicamente con 512 tokens, pero no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Librería | transformers |
| Tamaño del repositorio | 0,4 GB |
| Tamaño de batch en entrenamiento | 16 |
| Épocas | 10 |
| Learning rate | 2e-5 |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de BETO, el BERT base entrenado en español por el equipo de dccuchile con whole word masking y vocabulario específico para castellano. La arquitectura es un transformer encoder bidireccional estándar de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con 109.276.437 parámetros totales. Sobre esta base se añade una cabeza de clasificación de tokens para la tarea de NER clínico.

El entrenamiento consistió en 10 épocas con batch size 16, learning rate 2e-5 y semilla 42, seleccionando el checkpoint con mayor F1 de validación. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de regularización, data augmentation o ajuste de hiperparámetros adicionales. Tampoco se indica si el corpus clínico es propio o derivado de un dataset público. La model card menciona un archivo `comparacion_batches.json` con la comparación entre distintos tamaños de batch, pero su contenido no está disponible.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en textos clínicos en español relacionados con la próstata.
- Clasificación de tokens a nivel de secuencia (pipeline `token-classification`).
- Procesamiento de texto en español únicamente.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking.
- No se documenta soporte multilingüe más allá del español.
- No se documenta capacidad de function calling ni de razonamiento multi-paso.

## Casos de uso

- Extracción de entidades clínicas en informes de próstata: el modelo puede etiquetar términos como hallazgos, medidas, diagnósticos o procedimientos en informes urológicos, aprovechando su ajuste específico sobre BETO en dominio clínico.
- Anonimización previa de historiales clínicos: al detectar entidades sensibles en textos de próstata, puede servir como primer paso para enmascarar información identificativa antes de compartir documentos.
- Estructuración de notas clínicas para investigación: permite convertir texto libre de informes prostáticos en campos etiquetados que alimenten bases de datos de estudio.
- Indexación semántica de informes: las entidades extraídas pueden usarse como metadatos para búsqueda y recuperación de documentos clínicos en un archivo hospitalario.
- Control de calidad de codificación clínica: el modelo puede señalar menciones de entidades que deberían haberse codificado en sistemas de facturación o registro, ayudando a detectar omisiones.
- Pipeline de preprocesado en NLP clínico: como componente de un sistema mayor que combine NER con clasificación de documentos o resumen, el modelo aporta etiquetado token a token en español con métricas de prueba publicadas (F1 0,964).
- Prototipado académico: útil como baseline para experimentos de NER clínico en español, dado que parte de BETO y publica métricas de validación y prueba.

## Benchmarks y rendimiento

Resultados de prueba publicados en la model card:

| Precisión | Recall | F1 | Accuracy |
|---|---|---|---|
| 0,960302 | 0,968085 | 0,964178 | 0,993334 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Tampoco se detallan las métricas de validación ni el desglose por entidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 109,3 M de parámetros; en fp32 ocupa aproximadamente 0,44 GB de pesos, y en fp16 alrededor de 0,22 GB. Con activaciones y overhead de inferencia, cabe holgadamente en GPUs consumer de 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: transformers (pipeline `token-classification`), y potencialmente ONNX Runtime o TorchScript para optimización. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder BERT de clasificación de tokens).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BETO-Prostata-bs16 | 109,3 M | no disponible | NER clínico (próstata) | no disponible | Hugging Face, 0 descargas |
| dccuchile/bert-base-spanish-wwm-uncased (BETO base) | 109,3 M | 512 tokens (típico) | Modelo base de lenguaje | no disponible en la información | Hugging Face, ampliamente usado |
| BETO fine-tuned para NER clínico genérico | no disponible | no disponible | NER clínico | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han encontrado en la información proporcionada otros modelos comparables de NER clínico en español con métricas publicadas. El modelo base BETO es la referencia directa; este fine-tuning añade especialización en dominio prostático a costa de perder generalidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un fine-tuning sobre textos clínicos de próstata, puede heredar sesgos del corpus de entrenamiento (por ejemplo, sesgo de género o de subpoblaciones representadas en los datos).
- Riesgo de alucinación: al ser un modelo de clasificación de tokens y no generativo, no produce texto libre; el riesgo se traslada a falsos positivos y falsos negativos en el etiquetado de entidades.
- Limitaciones de contexto o idioma: solo español; la longitud máxima de contexto no está documentada en la model card (BETO base suele limitarse a 512 tokens).
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si permite uso comercial. Es un caveat importante para producción.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere un modelo experimental sin validación externa.
- No se documenta el dataset de entrenamiento ni su procedencia, lo que dificulta evaluar la calidad y representatividad de los datos.
- El archivo `comparacion_batches.json` mencionado en la model card no está disponible en la información proporcionada, por lo que no se puede verificar la comparación entre tamaños de batch.
- Al ser un modelo de dominio muy específico (próstata), su uso fuera de ese ámbito clínico no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/BETO-Prostata-bs16
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
