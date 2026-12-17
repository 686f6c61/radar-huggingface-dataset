# Athekunal/ultrabert-jev-380m-sqrt-softplus

## Resumen

UltraBERT-JEV 380M (sqrt-softplus) es un modelo de decisión de tipo encoder desarrollado por el usuario Athekunal, obtenido mediante fine-tuning completo de dmis-lab/UltraBERT-380M. No genera texto: lee un estado (uno o varios pasajes), una pregunta y una lista de opciones, y selecciona una opción en un único forward pass puntuando cada opción a partir de los logits del token de máscara situado delante de ella.

La receta de entrenamiento combina una función de puntuación basada en la diferencia de logits entre los tokens " yes" y " no", transformada con una softplus de raíz cuadrada y normalizada sobre las opciones. Se entrenó durante una época (batch 32, learning rate 1.5e-5) sobre la mezcla Reason+Long de 13 datasets del trabajo LLM-as-Jev, con Nimble añadido. El checkpoint reporta un 73,2 % de precisión media en dev y un 71,9 % en test sobre esos 13 datasets.

Su relevancia radica en que ofrece una alternativa determinista y de bajo coste computacional a los LLM generativos para tareas de selección múltiple y clasificación con contexto largo (hasta 10.240 tokens en entrenamiento), con pesos de 430 millones de parámetros y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT), con fine-tuning completo para fill-mask |
| Parámetros totales | 429.966.336 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento; longitud máxima nativa no disponible |
| Tipos de cuantización | No disponible (el autor recomienda explícitamente cargar en fp32; bf16 degrada hasta 8 puntos en MuSiQue) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de dmis-lab/UltraBERT-380M, un encoder transformer de 430 millones de parámetros, y se somete a fine-tuning completo con una tarea de fill-mask modificada: se inserta un token de máscara delante de cada opción candidata y se puntúa cada opción con los logits de ese token de máscara. La puntuación final es la softplus de la raíz cuadrada de la diferencia entre los logits de " yes" y " no", dividida por la suma de las puntuaciones de todas las opciones. La opción elegida es la de mayor puntuación.

El entrenamiento se realizó durante una época con batch size 32 y learning rate 1.5e-5 sobre la mezcla Reason+Long de 13 datasets del trabajo LLM-as-Jev (arXiv:2610.02076), con el dataset Nimble añadido. El prompt de entrenamiento es fijo: `State: ...` seguido de la pregunta y una lista de opciones con el formato `[k] <mask> opción`. El autor advierte que el modelo debe usarse con ese formato exacto y con los tokens " yes" y " no", y que no se debe pasar `trust_remote_code=True` porque el código remoto del repo base nombra los pesos de forma distinta y dejaría pesos sin cargar. Se probó con transformers 5.20.2 y torch 2.9. La configuración completa está en `training_config.yaml`.

## Capacidades

- Selección de una opción entre varias candidatas en un único forward pass, sin generación de texto.
- Tareas de decisión con estado multi-pasaje: el campo `state` acepta una lista de pasajes (contratos, contexto más hechos, etc.), cada uno seguido de línea en blanco.
- Clasificación binaria y de opción múltiple (por ejemplo, preguntas de sí/no o elección entre alternativas).
- Manejo de contexto largo: entradas de hasta 10.240 tokens en entrenamiento, adecuado para documentos extensos.
- Puntuación continua por opción (`s_k`), lo que permite umbralizar o rankear opciones además de elegir la máxima.
- No soporta tool calling, agentes, generación de texto, visión ni audio.
- No proporciona justificación ni razonamiento de la elección.

## Casos de uso

- Revisión de contratos y cláusulas: dado un contrato como `state` y una pregunta del tipo "¿Esta cláusula permite la rescisión unilateral?", el modelo elige entre opciones predefinidas en un solo forward pass, con coste muy inferior al de un LLM generativo.
- Verificación de hechos sobre contexto largo: se pasa un conjunto de pasajes y una afirmación con opciones "Yes"/"No"; el modelo decide si el contexto respalda la afirmación, aprovechando la ventana de hasta 10.240 tokens.
- Enrutado y clasificación en pipelines: seleccionar la categoría o intención correcta entre una lista cerrada de etiquetas, integrándolo como paso de clasificación previo a un sistema mayor.
- Evaluación automática de respuestas: puntuar si una respuesta candidata cumple un criterio comparándola con opciones de veredicto, útil en pipelines de evaluación de modelos.
- Filtrado de documentos en recuperación: decidir si un fragmento recuperado es relevante para una consulta, con opciones "Yes"/"No", como re-ranker binario de bajo coste.
- Triage de tickets o incidencias: clasificar un ticket (con historial multi-pasaje en `state`) en una de varias categorías operativas definidas como opciones.
- Control de calidad en anotación: verificar etiquetas humanas comparando la decisión del modelo con la etiqueta propuesta en conjuntos de datos de selección múltiple.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Precisión media en dev (13 datasets) | 73,2 % |
| Precisión media en test (13 datasets) | 71,9 % |
| Rendimiento en 6 benchmarks externos (MMLU, BoolQ, etc.) | Aproximadamente 58–60 % |

No se han publicado resultados desglosados por dataset ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 1,7 GB de pesos más activaciones; el repo ocupa 1,7 GB. El autor recomienda fp32 y advierte que bf16 degrada la precisión (hasta 8 puntos en MuSiQue).
- GPU recomendadas: cualquier GPU con al menos 2–3 GB de VRAM libre para fp32; cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Despliegue: compatible con transformers (probado con transformers 5.20.2 y torch 2.9). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un encoder con fill-mask y código específico de la clase UltraBERT, las opciones de despliegue están limitadas a transformers.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un único forward pass sin generación, la latencia esperada es baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-sqrt-softplus | 430 M | hasta 10.240 tokens en entrenamiento | Decisión / fill-mask | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yes | 430 M | hasta 10.240 tokens en entrenamiento | Decisión / fill-mask | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | 430 M | hasta 10.240 tokens en entrenamiento | Decisión / fill-mask | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 430 M | hasta 10.240 tokens en entrenamiento | Decisión / fill-mask | Apache 2.0 | Hugging Face |
| dmis-lab/UltraBERT-380M (base) | 430 M | no disponible | Encoder base | no disponible en la información | Hugging Face |

Los cuatro checkpoints JEV comparten datos, ajustes y prompt, y difieren únicamente en la función de puntuación y la pérdida. No se dispone de comparativas de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en inglés; el rendimiento fuera de la mezcla de entrenamiento baja a aproximadamente 58–60 % en seis benchmarks externos como MMLU y BoolQ.
- Las entradas de entrenamiento fueron de como máximo 10.240 tokens; entradas más largas pueden degradar el rendimiento.
- No proporciona razones ni justificación de su elección, lo que limita su uso en escenarios que requieran explicabilidad.
- El prompt debe usarse exactamente como se especifica, con los tokens " yes" y " no"; un uso genérico de fill-mask no reproduce los resultados.
- Debe cargarse en fp32: bf16 altera los resultados hasta 8 puntos en MuSiQue.
- No pasar `trust_remote_code=True`: el código remoto del repo base nombra los pesos de forma distinta y dejaría pesos sin cargar.
- Riesgo de alucinación no aplica en el sentido generativo (no genera texto), pero sí puede seleccionar opciones incorrectas fuera de su dominio de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Checkpoint softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint softmax-yesno: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
