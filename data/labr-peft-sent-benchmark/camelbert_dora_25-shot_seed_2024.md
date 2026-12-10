# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_2024

## Resumen

CAMeLBERT_dora_25-shot_seed_2024 es un adaptador PEFT (DoRA/LoRA) publicado por la organización LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, de un checkpoint de ajuste fino paramétricamente eficiente orientado a una tarea de clasificación de sentimiento en árabe, entrenado en un régimen de 25 ejemplos por clase (few-shot) y con una semilla concreta (2024). El repositorio no incluye pesos completos del modelo base, sino únicamente los pesos del adaptador en formato safetensors, que deben cargarse junto al checkpoint original de CAMeL-Lab.

El modelo base, CAMeLBERT Mix, es un transformer encoder de tipo BERT entrenado sobre grandes corpus árabes (MSA, dialectal y clásico), por lo que el adaptador hereda su tokenizador, su vocabulario y su representación contextual del árabe. La relevancia de esta ficha es acotada: se trata de un artefacto de investigación para reproducir experimentos de evaluación few-shot en clasificación de sentimiento, no de un modelo generativo de propósito general.

La model card del autor está prácticamente vacía (marcadores "More Information Needed" en la mayoría de secciones), por lo que buena parte de las especificaciones técnicas, datos de entrenamiento y resultados deben marcarse como no disponibles. La información fiable se limita a los metadatos del repositorio: librería peft, tags lora y transformers, modelo base y tamaño del repo (0,0 GB, indicativo de que solo contiene el adaptador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix) con adaptador PEFT DoRA/LoRA |
| Parametros totales | no disponible (el adaptador es de tamaño reducido; el modelo base CAMeLBERT Mix es un BERT-base, aproximadamente 110-136 M de parámetros según la variante, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT estándar admite 512 tokens, no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card; el modelo base está orientado al árabe |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT sobre un encoder BERT. El nombre del repositorio indica el uso de DoRA (Weight-Decomposed Low-Rank Adaptation), una variante de LoRA que descompone los pesos en magnitud y dirección para mejorar la estabilidad del ajuste fino con pocos datos. El tag de la librería confirma peft y lora, y la versión de framework declarada es PEFT 0.22.0. El adaptador se aplica sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT-base preentrenado con corpus árabes multimodales (MSA, dialectos y árabe clásico).

El régimen de entrenamiento, según el identificador del repositorio, es de 25 ejemplos por clase (25-shot) con la semilla 2024, lo que sitúa el experimento en el ámbito de la evaluación few-shot de clasificación de sentimiento. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, hiperparámetros, si hubo búsqueda de hiperparámetros o técnicas adicionales de regularización. La model card no documenta ni el dataset ni el procedimiento de entrenamiento.

## Capacidades

- Clasificación de sentimiento en árabe (tarea para la que fue ajustado, según el identificador del repositorio).
- Extracción de representaciones contextuales del árabe heredadas del modelo base CAMeLBERT Mix.
- Ajuste fino adicional: al ser un adaptador PEFT, puede combinarse con otros adaptadores o seguir entrenándose.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, visión, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles; el modelo base está especializado en árabe.

## Casos de uso

- Reproducción de experimentos few-shot: cargar el adaptador junto al modelo base para replicar el resultado de 25-shot con semilla 2024 en un benchmark de sentimiento en árabe.
- Clasificación de opiniones en árabe en dominios acotados: usar el adaptador como clasificador de polaridad sobre textos cortos (reseñas, tuits) cuando el dominio se parezca al del conjunto de evaluación.
- Punto de partida para ajuste adicional: al ser un adaptador PEFT, sirve como inicialización para fine-tuning con más datos en tareas de análisis de sentimiento.
- Evaluación comparativa de métodos PEFT: útil como referencia para comparar DoRA frente a LoRA estándar en regímenes de pocos ejemplos.
- Investigación sobre robustez few-shot: permite estudiar la varianza entre semillas (esta corresponde a la semilla 2024) en clasificación de sentimiento en árabe.
- Componente en pipelines de análisis de opinión: integrable con transformers y PEFT para inferencia por lotes sobre corpus árabes, siempre que se valide el rendimiento en el dominio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de tamaño reducido; el modelo base BERT-base cabe holgadamente en GPUs de consumo (menos de 2 GB en fp16 para el encoder completo, estimación orientativa no confirmada en la información proporcionada).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para el modelo base en fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el modelo base); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_25-shot_seed_2024 | Adaptador PEFT sobre BERT-base | no disponible | Clasificación de sentimiento en árabe (25-shot) | no disponible | Hugging Face (repo LABR-PEFT-Sent-Benchmark) |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | BERT-base (~110-136 M, no confirmado) | no disponible | Representaciones del árabe (preentrenamiento) | no disponible | Hugging Face (CAMeL-Lab) |
| Alternativas PEFT sobre el mismo modelo base | Adaptadores comparables | no disponible | Clasificación de sentimiento | no disponible | no disponible en la información proporcionada |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card está incompleta: la mayoría de secciones contienen marcadores "More Information Needed", por lo que no hay documentación sobre sesgos, datos o evaluación.
- El adaptador está entrenado con solo 25 ejemplos por clase, lo que implica alta varianza y riesgo de sobreajuste; el rendimiento fuera del conjunto de evaluación es incierto.
- Específico de una semilla (2024): los resultados pueden no generalizar a otras particiones de datos.
- Orientado al árabe; no se debe esperar un comportamiento fiable en castellano u otros idiomas.
- No es un modelo generativo: no admite instrucciones en lenguaje natural ni conversación.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en dominios distintos al de entrenamiento.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-shot_seed_2024
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de referencia citado en los tags (ML Impact calculator, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
