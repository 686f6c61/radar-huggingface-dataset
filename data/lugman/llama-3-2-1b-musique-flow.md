# lugman/Llama-3.2-1B-MuSiQue-Flow

## Resumen

Llama-3.2-1B-MuSiQue-Flow es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B-Instruct realizado por el usuario lugman. El modelo está especializado en razonamiento multi-salto (multi-hop reasoning) mediante el entrenamiento sobre 2.000 preguntas del conjunto MuSiQue (de 2 y 3 saltos), con soluciones paso a paso generadas por Claude Haiku 5.5 y utilizadas tal cual (el conjunto denominado "Flow").

El objetivo del ajuste es mejorar la capacidad del pequeño modelo de 1.235.814.400 parámetros para resolver preguntas que requieren encadenar varios pasos de razonamiento sobre distintos fragmentos de contexto, una tarea en la que los modelos de este tamaño suelen tener dificultades. El entrenamiento se realizó con semilla 3407 y el repositorio incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda de las tres épocas.

Se trata de un modelo de nicho, con 188 descargas y sin likes en el momento de la consulta, orientado a investigación y experimentación con modelos compactos en tareas de razonamiento compuesto. Al estar basado en Llama 3.2, hereda su licencia y sus limitaciones, y su uso principal es la generación de texto conversacional en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Llama-3.2-1B-Instruct, un transformer decoder-only de aproximadamente 1.236 millones de parámetros. No se introducen cambios arquitectónicos: se parte de los pesos del modelo base y se realiza un fine-tuning supervisado sobre el dataset lugman/MuSiQue-Haiku-5.5-Flow-2K (configuración `flow`), compuesto por 2.000 preguntas multi-salto de MuSiQue (2 y 3 saltos) con soluciones paso a paso redactadas por Claude Haiku 5.5.

El entrenamiento se ejecutó durante tres épocas con semilla 3407, y el repositorio conserva los pesos intermedios de las épocas 1 y 2 en las ramas `epoch-1` y `epoch-2`. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales, ni el número total de tokens de entrenamiento, la composición detallada del dataset o innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-salto sobre preguntas de 2 y 3 saltos (especialidad del ajuste).
- Resolución de problemas matemáticos a nivel básico (evaluado en MATH).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento científico y de sentido común (evaluado en ARC-Challenge).
- Generación de código a nivel elemental (evaluado en MBPP).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a multi-hop reasoning, aunque no se documenta un modo agente explícito.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en razonamiento multi-salto: el modelo sirve como banco de pruebas para estudiar cómo un modelo de 1B parámetros afronta preguntas que requieren encadenar evidencia de varios pasos, gracias a su ajuste específico sobre MuSiQue.
- Experimentación con destilación de soluciones paso a paso: permite analizar si el estilo de solución generado por Claude Haiku 5.5 se transfiere a un modelo pequeño y cómo afecta a la precisión final.
- Evaluación comparativa de fine-tuning en modelos compactos: útil para comparar el efecto de distintas épocas (ramas `epoch-1` y `epoch-2`) sobre el rendimiento en F1 y exact match.
- Generación de respuestas con razonamiento explícito en dominios de conocimiento general: adecuado para prototipos donde se necesita que el modelo muestre los pasos intermedios antes de la respuesta final.
- Docencia y demostraciones: modelo ligero para ilustrar técnicas de ajuste fino y evaluación en tareas de QA multi-salto en entornos con recursos limitados.
- Filtrado y preprocesamiento de preguntas compuestas: puede emplearse para clasificar o descomponer preguntas multi-salto en subpreguntas dentro de pipelines de recuperación aumentada (RAG), aunque con las limitaciones de precisión indicadas en los benchmarks.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Resultado |
|---|---|
| MuSiQue (F1) | 43,7 |
| MuSiQue (exact match) | 35,3 |
| MATH (accuracy) | 7,6 |
| IFEval (accuracy) | 33,5 |
| ARC-Challenge (accuracy) | 31,4 |
| MBPP (pass rate) | 20,7 |

No se proporcionan en la información disponible resultados comparativos con el modelo base ni con otros modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~1,24B parámetros en precisión completa (fp16) se requieren aproximadamente 2,5 GB de pesos, cifra que aumenta con el contexto y el estado de la caché KV.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es apto para GPU de consumo.
- ¿Cabe en GPU de consumo? Sí, por su tamaño de ~1,24B parámetros es viable en GPU consumer, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: la model card indica compatibilidad con transformers y text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`). No se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-Flow | 1.235.814.400 | no disponible | llama3.2 | Hugging Face (188 descargas) |
| meta-llama/Llama-3.2-1B-Instruct (modelo base) | ~1,24B | no disponible en esta ficha | llama3.2 | Hugging Face (oficial) |
| Otros fine-tunes de Llama-3.2-1B para QA multi-salto | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; su uso en castellano u otros idiomas no está garantizado.
- Rendimiento bajo en matemáticas (7,6% en MATH) y en generación de código (20,7% en MBPP), lo que limita su uso en tareas técnicas.
- Precisión moderada en razonamiento multi-salto (43,7 F1 y 35,3 exact match en MuSiQue), insuficiente para aplicaciones de producción que requieran alta fiabilidad.
- Riesgo de alucinación inherente a los modelos de 1B parámetros y al ajuste sobre un dataset sintético generado por otro modelo.
- Sesgos potenciales heredados del modelo base y del dataset de ajuste; no se documentan evaluaciones de sesgo.
- Restricciones de licencia: se rige por la licencia llama3.2, que impone condiciones de uso comercial y de redistribución que deben revisarse antes de desplegar el modelo.
- El dataset de entrenamiento es pequeño (2.000 ejemplos) y de dominio específico, lo que puede provocar sobreajuste y escasa generalización fuera de MuSiQue.
- No se documentan mecanismos de tool calling ni modo agente, por lo que no debe asumirse su disponibilidad en producción.
- Los pesos de las épocas 1 y 2 están en ramas separadas; debe verificarse qué rama corresponde a los pesos principales antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-Flow
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Haiku-5.5-Flow-2K
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
