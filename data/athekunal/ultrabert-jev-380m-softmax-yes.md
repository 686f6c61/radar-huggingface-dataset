# Athekunal/ultrabert-jev-380m-softmax-yes

## Resumen

Athekunal/ultrabert-jev-380m-softmax-yes es un modelo de decisión basado en encoder, desarrollado por Athekunal a partir de dmis-lab/UltraBERT-380M. Su tarea es leer un estado (uno o varios pasajes de contexto), una pregunta y una lista de opciones, y seleccionar una opción en un único pase hacia delante (forward pass), sin generar texto. Se entrenó con fine-tuning completo sobre la mezcla Reason+Long de 13 conjuntos de datos del trabajo LLM-as-Jev, añadiendo el conjunto Nimble, y con una receta de softmax sobre el logit " yes" de cada opción.

El modelo es relevante porque propone una alternativa eficiente a los modelos generativos para tareas de selección múltiple y clasificación de decisiones: en lugar de decodificar tokens autoregresivamente, introduce un token de máscara delante de cada opción y puntúa cada una a partir de los logits del token enmascarado. Con aproximadamente 430 millones de parámetros (metadatos del Hub) y licencia Apache 2.0, es un encoder compacto orientado a aplicaciones de "System One", es decir, decisiones rápidas de un solo paso.

El checkpoint reporta una precisión media del 71,1 % en el split de desarrollo y del 68,7 % en el de test sobre los 13 conjuntos de datos de evaluación. Incluye además una cabeza de evidencia (evidence head) que puntúa tokens del estado como posibles evidencias de la opción elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT), con fine-tuning completo para fill-mask y decisión |
| Parametros totales | 429.966.336 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor recomienda cargar los pesos en fp32; bf16 degrada la precisión hasta 8 puntos en MuSiQue) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-380M, un encoder transformer, y se ha sometido a fine-tuning completo con una tarea de fill-mask diseñada para selección de opciones. El prompt de entrenamiento coloca un token de máscara delante de cada opción, y la opción k se puntúa a partir de los logits del token enmascarado en su posición. En este checkpoint concreto, la receta de puntuación es el logit de " yes" (softmax sobre las opciones), y la decisión final es la opción con el score más alto.

El entrenamiento se realizó durante una época, con tamaño de batch 32 y tasa de aprendizaje 1,5e-5, sobre la mezcla Reason+Long de 13 conjuntos de datos del trabajo LLM-as-Jev (arXiv:2610.02076), a la que se añadió Nimble. El modelo se entrenó con los tokens " yes" y " no" en el formato exacto del prompt, de modo que un uso genérico de fill-mask no reproduce los resultados reportados. El autor indica que el modelo se probó con transformers 5.20.2 y torch 2.9, y advierte de no usar trust_remote_code=True, ya que el código remoto del repositorio base nombra los pesos de forma distinta y dejaría los pesos sin cargar.

## Capacidades

- Selección de una opción entre varias en un único pase hacia delante, sin generación de texto.
- Tareas de selección múltiple y clasificación de decisiones sobre contextos (state) formados por uno o varios pasajes.
- Evaluación de preguntas de tipo sí/no y de opciones arbitrarias mediante el formato de prompt con token de máscara por opción.
- Puntuación de evidencias a nivel de token mediante la cabeza de evidencia incluida (evidence_head/), entrenada sobre etiquetas humanas (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas con una recompensa adaptada de SelfCite.
- Procesamiento de documentos largos, si bien el autor advierte de que los logits del token enmascarado son grandes (en torno a 200) y que bf16 degrada la precisión en documentos largos.
- Soporte únicamente en inglés.

## Casos de uso

- Atención al cliente automatizada: el modelo puede clasificar consultas o estados de conversación eligiendo entre opciones predefinidas (por ejemplo, tipo de incidencia o siguiente acción) en un solo pase, lo que reduce la latencia frente a un modelo generativo.
- Verificación de contratos y documentos legales: dado un contrato como estado y una pregunta con opciones (por ejemplo, si una cláusula está presente o si una obligación se cumple), el modelo selecciona la opción y la cabeza de evidencia señala los tokens del documento relevantes para la decisión.
- Sistemas de pregunta-respuesta extractiva con opciones: en lugar de generar una respuesta libre, el modelo puntúa opciones candidatas generadas por otro componente, lo que resulta útil en pipelines de QA con verificación.
- Clasificación de decisiones en flujos de negocio: con un estado compuesto por contexto y hechos, el modelo decide entre opciones discretas (aprobado/rechazado, categoría de riesgo, etc.) en un único forward pass.
- Filtrado y enrutamiento en pipelines de datos: el modelo puede decidir si un pasaje cumple una condición o a qué categoría pertenece, integrándose en procesos de limpieza o etiquetado automático.
- Evaluación de razonamiento en conjuntos de datos: al estar entrenado sobre la mezcla Reason+Long de 13 datasets, puede emplearse como componente de evaluación o como línea base para tareas de selección múltiple en inglés.
- Análisis de evidencias en documentos largos: la cabeza de evidencia permite marcar los tokens del estado que probablemente forman parte de la evidencia anotada por un humano, útil para resaltar pasajes en interfaces de revisión.

## Benchmarks y rendimiento

| Conjunto | Precisión media (13 datasets) |
|---|---|
| Dev split | 71,1 % |
| Test split | 68,7 % |

No se han publicado en la información disponible resultados desglosados por dataset ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,7 GB de pesos más activaciones; el autor recomienda explícitamente cargar los pesos en fp32, y advierte de que bf16 degrada la precisión hasta 8 puntos en MuSiQue.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32 en inferencia; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Opciones de despliegue: transformers (probado con transformers 5.20.2 y torch 2.9, que incluyen la clase UltraBERT); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. Al tratarse de un encoder con un único forward pass, la latencia es previsiblemente baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-softmax-yes | 429.966.336 | No disponible | Apache 2.0 | Decisión en un forward pass; precisión media 71,1 % dev / 68,7 % test |
| Athekunal/ultrabert-jev-380m-softmax-yesno | No disponible | No disponible | Apache 2.0 | Misma data y prompt; score " yes" − " no" |
| Athekunal/ultrabert-jev-380m-sigmoid-norm | No disponible | No disponible | Apache 2.0 | Misma data y prompt; sigmoid normalizado |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | No disponible | No disponible | Apache 2.0 | Misma data y prompt; raíz cuadrada de softplus normalizado |
| dmis-lab/UltraBERT-380M | No disponible | No disponible | No disponible | Modelo base sin fine-tuning para decisión |

No se dispone de comparativas numéricas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés.
- El autor advierte de que debe cargarse en fp32: los logits del token enmascarado son grandes (en torno a 200) y bf16 cambia la precisión hasta 8 puntos en documentos largos (MuSiQue).
- Es imprescindible usar el prompt exacto de entrenamiento con los tokens " yes" y " no"; un uso genérico de fill-mask no reproduce los resultados reportados.
- No debe pasarse trust_remote_code=True, ya que el código remoto del repositorio base nombra los pesos de forma distinta y dejaría los pesos sin cargar.
- La cabeza de evidencia predice evidencia anotada por humanos; no es una explicación de cómo el modelo llegó a la decisión, y sus puntuaciones no son probabilidades calibradas (los tokens positivos se ponderaron al alza en el entrenamiento).
- No se han publicado datos sobre sesgos, riesgo de alucinación ni comportamiento fuera del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales específicas del checkpoint.
- No se dispone de información sobre la longitud máxima de contexto soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Checkpoint softmax-yesno: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Checkpoint sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
