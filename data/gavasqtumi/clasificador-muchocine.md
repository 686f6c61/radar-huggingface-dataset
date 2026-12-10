# gavasqtumi/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado del modelo base mrm8488/electricidad-base-discriminator, un discriminador de arquitectura ELECTRA entrenado en castellano. Lo desarrolla el usuario gavasqtumi y se publica en Hugging Face bajo el pipeline text-classification. Por el nombre y el origen del modelo base, está orientado a la clasificación de textos en español, presumiblemente reseñas o contenidos relacionados con la plataforma Muchocine, aunque la model card no documenta explícitamente la tarea ni las etiquetas.

El modelo cuenta con 109.854.725 parámetros (alrededor de 110 millones) y un repositorio de 0,4 GB en formato safetensors. Se entrenó durante 3 épocas con un learning rate de 5e-05, batch size de 64 y el optimizador AdamW fused, alcanzando una accuracy de 0,9977 y una loss de validación de 0,0143 sobre el conjunto de evaluación. Estos resultados deben interpretarse con cautela, ya que la model card no especifica la composición ni el tamaño de dicho conjunto.

Su relevancia es limitada y muy específica: se trata de un clasificador pequeño, ligero y de propósito concreto, útil como ejemplo de fine-tuning de ELECTRA en español o como componente de un pipeline de clasificación de reseñas. No es un modelo generativo ni compite con los LLM actuales; su valor está en la eficiencia (110 M de parámetros, inferencia en CPU o GPU modesta) para tareas de clasificación cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (discriminador, transformer encoder) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo base entrenado en español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ELECTRA del checkpoint mrm8488/electricidad-base-discriminator, un discriminador transformer encoder de aproximadamente 110 M de parámetros entrenado en castellano. ELECTRA se entrena con la tarea de detección de tokens reemplazados (replaced token detection), en la que el discriminador aprende a distinguir tokens originales de tokens generados por un generador auxiliar, lo que aporta señal de entrenamiento densa en todas las posiciones frente al enmascaramiento clásico de BERT. Sobre esta base se añade una cabeza de clasificación para la tarea concreta.

El fine-tuning se realizó durante 3 épocas con batch size de 64, learning rate 5e-05, scheduler lineal, semilla 42 y AdamW fused (betas 0,9 y 0,999, epsilon 1e-08). La model card no documenta el dataset de entrenamiento (aparece como "None"), ni su tamaño, composición, número de tokens ni si se aplicaron técnicas de aumento de datos o balanceo de clases. Tampoco se indica si hubo validación cruzada ni cómo se construyó el conjunto de evaluación. Las versiones de framework empleadas fueron Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto: el modelo devuelve una etiqueta (o distribución de probabilidad sobre etiquetas) para un texto de entrada, según la cabeza de clasificación entrenada.
- Especialización probable en reseñas de cine en español, deducida del nombre del modelo y del dominio de Muchocine; no confirmado en la model card.
- No es un modelo generativo: no produce texto libre, solo clasificaciones.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües no documentadas; el modelo base está orientado al español.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Clasificación de reseñas de cine: el modelo puede etiquetar reseñas de la plataforma Muchocine (por ejemplo, positivas o negativas) en un pipeline de análisis de opinión, aprovechando su especialización y su bajo coste computacional.
- Moderación de comentarios: integrado en un backend, puede filtrar o priorizar comentarios de usuarios según categorías aprendidas durante el fine-tuning.
- Enriquecimiento de datasets: usar el clasificador para etiquetar automáticamente grandes volúmenes de reseñas y construir datasets de sentimiento en español.
- Análisis de opinión a escala: al tener solo 110 M de parámetros, puede ejecutarse en CPU o en una GPU modesta para procesar lotes grandes de textos con latencia baja.
- Componente de un pipeline de NLP: combinar la salida del clasificador con otros modelos (por ejemplo, extracción de entidades o resumen) para construir un sistema de análisis de contenido cinematográfico.
- Prototipado y docencia: sirve como ejemplo reproducible de fine-tuning de ELECTRA en español para experimentos académicos o pruebas de concepto.

## Benchmarks y rendimiento

La model card declara resultados sobre el conjunto de evaluación del autor (no verificables de forma independiente):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0143 |
| Accuracy (evaluacion) | 0,9977 |

Evolución durante el entrenamiento:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 654 | 0,6889 | 0,0967 | 0,9733 |
| 2.0 | 1308 | 0,1029 | 0,0274 | 0,9946 |
| 3.0 | 1962 | 0,0341 | 0,0143 | 0,9977 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El model-index del autor no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 (110 M de parámetros), y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100, aunque estas últimas están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), pipeline de text-classification, ONNX Runtime, TorchScript; no hay versiones GGUF publicadas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,9 M | no disponible | Clasificacion de texto (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Modelo base ELECTRA (es) | no disponible | Hugging Face |
| BERT-base-multilingual-cased | ~178 M | 512 tokens | Modelo base multilingue | Apache 2.0 | Hugging Face |
| RoBERTa-base-bne | ~125 M | 512 tokens | Modelo base en español | Apache 2.0 | Hugging Face |

La comparación con alternativas es limitada porque la model card no documenta la tarea exacta ni las etiquetas, lo que impide comparar rendimiento de forma justa. Frente a los modelos base, este checkpoint está especializado en una tarea concreta, pero carece de documentación sobre su dominio de aplicación y su licencia.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"): no se documentan la tarea, las etiquetas, el dataset ni el uso previsto.
- El dataset de entrenamiento aparece como "None", por lo que se desconoce su composición, tamaño y posibles sesgos.
- La accuracy de 0,9977 es sospechosamente alta y podría reflejar un conjunto de evaluación pequeño, poco representativo o con fuga de datos; no es verificable de forma independiente.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor.
- Idiomas soportados no documentados; probablemente solo español, pero no está confirmado.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de clasificaciones erróneas fuera del dominio de entrenamiento.
- Sin versiones cuantizadas ni formatos alternativos publicados, lo que limita su despliegue en entornos sin PyTorch.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gavasqtumi/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Paper de ELECTRA: https://arxiv.org/abs/2003.10555
- Documentación de Transformers (text-classification): https://huggingface.co/docs/transformers/tasks/sequence_classification
