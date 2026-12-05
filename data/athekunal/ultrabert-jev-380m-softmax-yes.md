# Athekunal/ultrabert-jev-380m-softmax-yes

## Resumen

UltraBERT-jev-380m-softmax-yes es un modelo de decisión (decision model) publicado por el usuario Athekunal, consistente en un ajuste fino completo del encoder UltraBERT-380M de dmis-lab. A diferencia de un modelo generativo, no produce texto: recibe un estado (uno o varios pasajes), una pregunta y una lista de opciones, y selecciona una opción en un único forward pass puntuando cada candidata mediante el logit del token de máscara colocado delante de ella. Es, en la práctica, un clasificador de elección múltiple de un solo paso.

El modelo resuelve el problema de seleccionar la respuesta correcta entre un conjunto cerrado de opciones con bajo coste computacional y latencia mínima, evitando la generación autoregresiva. Se entrena sobre la mezcla Reason+Long del trabajo LLM-as-Jev (arXiv 2610.02076) más el conjunto Nimble, cubriendo 13 datasets de razonamiento y contexto largo. Con 429.966.336 parámetros reales y licencia Apache 2.0, está pensado para integrarse como componente de decisión dentro de pipelines más amplios.

Es relevante ahora porque ofrece una alternativa determinista y barata a los LLM generativos para tareas de verificación, selección y respuesta a preguntas de opción múltiple, con un rendimiento medio del 68,7 % en test sobre 13 datasets. Incluye además una cabeza de evidencia opcional que puntúa tokens del estado como soporte de la opción elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-380M), ajuste fino completo con enmascaramiento por opción |
| Parametros totales | 429.966.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor recomienda explícitamente cargar en fp32; bf16 degrada hasta 8 puntos en MuSiQue) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-380M, un encoder transformer, y se ajusta de forma completa (full fine-tuning) durante una época con batch de 32 y learning rate 1,5e-5. La innovación clave está en el formato de entrada: se antepone un token de máscara a cada opción y la puntuación de la opción k se obtiene del logit del token de máscara correspondiente. En esta receta concreta, la puntuación es directamente el logit del token " yes" para cada opción, y la decisión es la opción con mayor puntuación (softmax sobre las opciones como función de pérdida durante el entrenamiento).

Los datos de entrenamiento provienen de la mezcla Reason+Long de 13 datasets del trabajo LLM-as-Jev, a la que se añade Nimble. El prompt de entrenamiento es fijo y debe reproducirse exactamente: estado en forma de lista de pasajes separados por línea en blanco, pregunta, instrucción "Mark the correct option with yes and every other option with no." y lista de opciones con el formato `[k] <mask> opción`. El autor advierte que el uso como fill-mask convencional no reproduce los resultados. Adicionalmente, el repositorio incluye una cabeza de evidencia (evidence_head) entrenada sobre el encoder congelado que asigna a cada token del estado una puntuación de evidencia entre 0 y 1 para la opción elegida; se entrenó con evidencia marcada por humanos (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas con una recompensa adaptada de SelfCite (arXiv 2502.09604).

## Capacidades

- Decisión de elección múltiple: selecciona una opción entre varias en un único forward pass, sin generación de texto.
- Razonamiento de opción múltiple sobre contextos y estados estructurados (contratos, hechos, pasajes).
- Manejo de contexto largo en formato de múltiples pasajes (la mezcla de entrenamiento incluye datasets Long).
- Puntuación de evidencia por token mediante la cabeza auxiliar evidence_head (no es una explicación causal de la decisión).
- Clasificación binaria sí/no y elección entre N opciones mediante el mismo mecanismo de puntuación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step generativo.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Verificación de contratos y cláusulas: dado un contrato como estado y una pregunta sobre cumplimiento u obligaciones, el modelo elige entre opciones predefinidas (por ejemplo, "entailed", "contradiction", "neutral"), adecuado por su entrenamiento en ContractNLI y su bajo coste por consulta.
- Respuesta a preguntas extractivas de opción múltiple: en pipelines de evaluación o exámenes automatizados, selecciona la respuesta correcta entre candidatas sin generar texto, con latencia de un solo forward pass.
- Enrutamiento y clasificación de intenciones: usar opciones como etiquetas de categoría para decidir la ruta de una consulta en un sistema mayor, aprovechando la naturaleza determinista de la salida.
- Validación de hechos en pipelines de RAG: dado un contexto recuperado y una afirmación, decidir entre "sí" y "no" sobre si el contexto la respalda, con la cabeza de evidencia para señalar los tokens de soporte.
- Filtrado de candidatos en generación: puntuar varias respuestas candidatas de un LLM generativo y seleccionar la mejor, actuando como reranker de decisión.
- Auditoría y revisión documental: procesar lotes de documentos largos con preguntas de sí/no y registrar la evidencia marcada por token para revisión humana posterior.
- Evaluación de consistencia en razonamiento: comprobar si una conclusión se sigue de un conjunto de premisas en tareas tipo ProofWriter.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision media (split dev, 13 datasets) | 71,1 % |
| Precision media (split test, 13 datasets) | 68,7 % |

No se han publicado resultados desglosados por dataset ni comparaciones con modelos similares en la informacion disponible.

Nota del autor: los pesos deben cargarse en fp32; en bf16 la precisión cambia hasta 8 puntos en documentos largos (MuSiQue).

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,7 GB para los pesos (429,9 M de parámetros × 4 bytes), más overhead de activaciones y del tokenizador; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 y H100; el modelo es pequeño y no requiere GPU de datacenter.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (versión 5.20.2 probada, con torch 2.9), endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible; el formato de decisión con máscaras por opción hace que los servidores de inferencia genéricos no sean directamente aplicables.
- Latencia y throughput: no disponibles. Al ser un único forward pass sobre un encoder de ~430 M de parámetros, la latencia esperada es baja, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-softmax-yes | 429,9 M | no disponible | Decisión de elección múltiple | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | 429,9 M (misma base) | no disponible | Decisión de elección múltiple (puntuación yes−no) | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 429,9 M (misma base) | no disponible | Decisión de elección múltiple (sigmoide normalizada) | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-380M | ~380 M | no disponible | Encoder base (fill-mask) | no disponible | Hugging Face |

Los tres checkpoints derivados comparten datos, ajustes y prompt, y difieren únicamente en la función de puntuación y la pérdida. No se dispone de comparaciones con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo admite inglés; no se ha validado su comportamiento en otros idiomas.
- Requiere cargar los pesos en fp32: el uso en bf16 degrada la precisión hasta 8 puntos en documentos largos según el autor.
- El prompt debe reproducirse exactamente como se especifica; un uso convencional como fill-mask no da los resultados reportados.
- No debe pasarse trust_remote_code=True: el código remoto del repositorio base nombra los pesos de forma distinta y dejaría pesos sin cargar.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de selección errónea: el modelo siempre elige una opción, incluso cuando ninguna es correcta.
- La cabeza de evidencia predice evidencia anotada, no explica el razonamiento del modelo; sus puntuaciones no son probabilidades calibradas.
- No soporta tool calling, agentes ni generación de texto; no es adecuado para tareas conversacionales o de síntesis.
- La longitud máxima de contexto no está documentada; el rendimiento en documentos muy largos puede degradarse.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base dmis-lab/UltraBERT-380M.
- Modelo con muy poca tracción (138 descargas, 1 like) y sin validación externa conocida; tratar como experimental para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Checkpoint softmax-yesno: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Checkpoint sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
