# nazjan/sentiment-model-c-cnn-rnn

## Resumen

El modelo `nazjan/sentiment-model-c-cnn-rnn` es una reproducción parcial del trabajo de Abdalla et al. (IEEE Access, 2023) sobre análisis de sentimiento con redes neuronales híbridas. Lo desarrolla el usuario de Hugging Face `nazjan` y se publica bajo licencia MIT. Consiste en una arquitectura híbrida CNN-RNN sobre representaciones Word2Vec, entrenada para clasificación binaria de sentimiento sobre una muestra estratificada de 50.000 reseñas del corpus Amazon Fine Food Reviews.

El modelo se presenta como la variante "C" del estudio original, en concreto la que emplea Word2Vec como capa de embeddings junto con una combinación de red convolucional y recurrente. A diferencia del trabajo de referencia, esta reproducción omite la fase de selección de características mediante Binary Coordinate Ascent (BCA), por lo que no debe interpretarse como una réplica exacta de los resultados publicados por los autores originales.

Su relevancia es limitada pero útil como referencia reproducible: se trata de un clasificador de sentimiento pequeño, entrenado desde cero sobre reseñas de dominio específico (comida y productos de Amazon). El repositorio aparece vacío (0,0 GB) y sin descargas ni likes en el momento de la consulta, lo que sugiere que los pesos pueden no estar disponibles o que el modelo es un ejercicio académico de bajo perfil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida CNN-RNN con embeddings Word2Vec |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es en inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible (framework declarado: PyTorch) |

## Arquitectura y entrenamiento

La arquitectura combina una capa de embeddings Word2Vec con un bloque convolucional (CNN) seguido de un bloque recurrente (RNN). Este esquema híbrido es habitual en clasificación de texto: la CNN extrae n-gramas locales y el RNN modela dependencias secuenciales sobre la representación resultante. La cabecera de clasificación produce una salida binaria de sentimiento (positivo/negativo).

El entrenamiento se realizó sobre una muestra estratificada de 50.000 reseñas del dataset Amazon Fine Food Reviews, según indica la model card. No se especifican el número de épocas, la tasa de aprendizaje, el tamaño de los embeddings, la dimensión de las capas ocultas ni el vocabulario. Tampoco consta el uso de técnicas de ajuste como RLHF o DPO, algo esperable en un modelo de clasificación de este tipo. La omisión de la selección de características BCA respecto al paper original es la principal diferencia metodológica declarada.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés.
- Análisis de sentimiento en el dominio de reseñas de productos y comida (Amazon Fine Food Reviews).
- Inferencia en PyTorch, según los tags del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni de agentes.
- No se documenta multilingüismo; el corpus de entrenamiento es en inglés.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Clasificación de reseñas de productos: el modelo puede etiquetar automáticamente reseñas de comercio electrónico como positivas o negativas, aprovechando que se entrenó sobre un corpus de reseñas de Amazon.
- Monitorización de opiniones en catálogos: útil para agregar el sentimiento de miles de reseñas y generar métricas de satisfacción por producto o categoría.
- Filtrado previo en pipelines de análisis: como clasificador ligero, puede actuar como primera etapa para descartar o priorizar reseñas antes de un análisis más costoso con modelos generativos.
- Investigación reproducible en NLP: sirve como línea base para comparar arquitecturas híbridas CNN-RNN frente a transformers en tareas de sentimiento.
- Prototipado académico: adecuado para prácticas y experimentos sobre Word2Vec, CNN y RNN en cursos de procesamiento de lenguaje natural.
- Detección de quejas en atención al cliente: aplicable a comentarios cortos de usuarios para enrutar casos negativos a revisión humana, siempre que el dominio se parezca al de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo CNN-RNN pequeño con embeddings Word2Vec, es previsible que quepa en cualquier GPU consumer, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: previsiblemente sí (cualquier GPU con soporte PyTorch), aunque no está documentado.
- Opciones de despliegue: PyTorch nativo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no son formatos aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nazjan/sentiment-model-c-cnn-rnn | CNN-RNN + Word2Vec | no disponible | MIT | Repositorio HF vacío (0,0 GB) |
| Modelos de sentimiento basados en transformers (p. ej. destilados de BERT) | Transformer encoder | 512 tokens típicos | variable | Ampliamente disponibles |
| Clasificadores clásicos (TF-IDF + regresión logística) | Lineal | no aplica | variable | Muy extendidos |

No se dispone de datos de rendimiento del modelo para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio aparece con tamaño 0,0 GB, por lo que los pesos pueden no estar disponibles para descarga.
- Entrenado sobre un dominio muy concreto (reseñas de Amazon Fine Food Reviews); el rendimiento fuera de ese dominio es incierto.
- Sin datos de benchmarks ni métricas publicadas (exactitud, F1, etc.).
- El modelo omite la selección de características BCA del paper original, por lo que sus resultados no son directamente comparables con los publicados por Abdalla et al.
- No se documenta el idioma de inferencia; el corpus de entrenamiento es en inglés, por lo que el uso en castellano no está respaldado.
- Riesgo de sesgo heredado del corpus de reseñas de Amazon (sesgo de dominio, de producto y de usuarios).
- Licencia MIT: permite uso comercial, pero sin garantías de rendimiento en producción.
- No apto para tareas generativas ni de razonamiento; es exclusivamente un clasificador binario.

## Enlaces

- Hugging Face: https://huggingface.co/nazjan/sentiment-model-c-cnn-rnn
- Paper de referencia: M. H. Abdalla et al., "Sentiment Analysis Based on Hybrid Neural Network Techniques Using Binary Coordinate Ascent Algorithm," IEEE Access, vol. 11, 2023 (no se proporciona URL directa en la información disponible).
- Dataset: Amazon Fine Food Reviews (no se proporciona URL directa en la información disponible).
