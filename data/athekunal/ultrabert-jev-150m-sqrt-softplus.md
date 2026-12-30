# Athekunal/ultrabert-jev-150m-sqrt-softplus

## Resumen

Athekunal/ultrabert-jev-150m-sqrt-softplus es un modelo de decisión de tipo encoder basado en dmis-lab/UltraBERT-150M (189.960.960 parámetros en el repositorio del Hub), afinado completamente para seleccionar una opción entre varias en un único pase directo, sin generar texto. Se publica bajo la familia UltraBERT-JEV, descrita en el artículo arXiv:2611.17867, y se orienta a aplicaciones de "Sistema 1": tareas de respuesta rápida y determinista donde el modelo recibe un estado (pasajes de contexto), una pregunta y una lista de opciones, y devuelve la opción elegida junto con puntuaciones por opción.

El método consiste en insertar un token de máscara delante de cada opción y puntuar la opción k a partir de los logits del token de máscara en esa posición, usando la diferencia entre los logits de `" yes"` y `" no"`. La receta concreta de este checkpoint es softplus de raíz cuadrada de esa diferencia, normalizada por la suma sobre las opciones. Se entrenó durante una época (batch 32, tasa de aprendizaje 1.5e-5) sobre la mezcla Reason+Long de 13 conjuntos de datos procedente de LLM-as-Jev (arXiv:2610.02076), con Nimble añadido.

Es relevante porque ofrece una alternativa de ~190 millones de parámetros a los clasificadores generativos y a los LLM grandes para tareas de elección múltiple y verificación, con precisión media de test del 62,3% en los 13 conjuntos de datos y del 51,0% en seis benchmarks externos. Además, el repositorio incluye una cabeza de evidencia (`evidence_head/`) entrenada sobre el encoder congelado que asigna puntuaciones de evidencia a los tokens del estado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT), con afinado completo y token de máscara por opción |
| Parámetros totales | 189.960.960 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; los pesos se distribuyen en fp32 y el autor recomienda cargar en fp32 o fp16 (bf16 altera algunas decisiones límite) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | transformers (requiere transformers 5.20.2 y torch 2.9 según la model card) |
| Pipeline | fill-mask (etiquetado como decision-model y multiple-choice) |
| Modelo base | dmis-lab/UltraBERT-150M |
| Tamaño del repositorio | 1.5 GB |
| Descargas / likes | 53 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT-150M afinado por completo para una tarea de decisión de elección múltiple. El prompt de entrenamiento incluye los pasajes de estado, la pregunta, una instrucción ("Mark the correct option with yes and every other option with no.") y una lista de opciones en la que cada opción va precedida por un token de máscara. La puntuación de la opción k se calcula como logit(`" yes"`) − logit(`" no"`) en la posición de su máscara. La función de pérdida específica de este checkpoint es softplus de raíz cuadrada de la puntuación de cada opción, dividida por la suma de las puntuaciones de todas las opciones. La decisión final es siempre la opción con mayor puntuación `s`.

El entrenamiento se realizó durante una época con tamaño de batch 32 y tasa de aprendizaje 1.5e-5. Esta tasa se seleccionó sobre el split de desarrollo a partir de {0.5, 1, 1.5, 2, 3}×1e-5 (media de dos semillas). Después se entrenó con cinco semillas nuevas y se eligió el checkpoint con mayor precisión de desarrollo, sin usar el split de test para la selección. El conjunto de datos es la mezcla Reason+Long de 13 datasets de LLM-as-Jev, con Nimble añadido. El autor no detalla el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (en un encoder de clasificación no es lo habitual). El repositorio incluye una cabeza de evidencia adicional entrenada sobre el encoder congelado con evidencia marcada por humanos (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas seleccionadas con una recompensa adaptada de SelfCite (arXiv:2502.09604).

## Capacidades

- Decisión de elección múltiple en un único pase directo: recibe estado, pregunta y opciones y devuelve un índice de opción y puntuaciones por opción.
- Respuesta a preguntas de sí/no y de opción múltiple sobre contextos aportados (verificación de afirmaciones sobre pasajes, contratos, hechos).
- Puntuación de evidencia a nivel de token mediante la cabeza `evidence_head/`, con un umbral en `evidence_head/threshold.json` ajustado en desarrollo.
- Clasificación de relevancia y verificación de hechos cuando se formula como elección entre opciones.
- No genera texto libre: no es un modelo de chat ni de continuación de texto.
- No dispone de tool calling, modo pensamiento, visión ni audio según la información disponible.
- Multilingüe: no; solo inglés.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con la clase UltraBERT incluida en transformers.

## Casos de uso

- Verificación de afirmaciones sobre documentos: dado un contrato o un pasaje como estado y una afirmación como pregunta con opciones "Yes"/"No", el modelo decide en un solo pase si el documento respalda la afirmación; encaja con la cabeza de evidencia para señalar los tokens relevantes.
- Enrutado y clasificación de tickets: con el mensaje del usuario como estado y la lista de categorías como opciones, se obtiene una categoría en una llamada de bajo coste y latencia mínima, adecuada para un encoder de ~190 millones de parámetros.
- Evaluación de opciones en sistemas de recomendación o configuración: comparar alternativas descritas en texto (productos, planes, cláusulas) eligiendo la más coherente con un estado dado.
- Filtro previo en pipelines RAG: comprobar si un fragmento recuperado responde a la pregunta del usuario antes de invocar un LLM generativo, reduciendo coste y alucinaciones en la fase final.
- Anotación asistida de evidencia: con `evidence_head/`, marcar tokens del estado que probablemente formaron parte de la evidencia anotada por humanos, para acelerar tareas de etiquetado en conjuntos como ContractNLI o MuSiQue.
- Evaluación rápida de modelo en investigación: servir como línea base de decisión de 150M frente a modelos generativos en los benchmarks de JevBench o en los seis benchmarks externos (BoolQ, MMLU, MMLU-Pro, ARC-Challenge, WinoGrande, SciQ).
- Clasificación de múltiples clases en producción con vLLM o TGI no aplica; el despliegue se hace con transformers en un servicio de inferencia de encoder, por ejemplo batcheando prompts de decisión.

## Benchmarks y rendimiento

| Benchmark | Este checkpoint | Media ± DE (5 semillas) |
|---|---|---|
| Precisión media en 13 datasets (dev) | 64,5% | 64,1 ± 0,6% |
| Precisión media en 13 datasets (test) | 62,3% | 62,6 ± 0,4% |
| Benchmark externo (6 benchmarks) | 51,0% | 50,9 ± 1,6% |
| Media en BoolQ, MMLU, MMLU-Pro, ARC-Challenge, WinoGrande, SciQ | 50,6% | no disponible |
| JevBench v1.4.2.2 (231 ítems públicos) | 57,6% | no disponible |

El autor indica explícitamente que debe reportarse la media de las cinco semillas y no la puntuación de test de este checkpoint concreto. El hermano mayor, UltraBERT-380M, es aproximadamente 8 a 10 puntos más preciso en test y en los benchmarks externos.

## Requisitos de hardware

- VRAM estimada: con 189.960.960 parámetros, en fp32 ocupa aproximadamente 760 MB solo de pesos; en fp16 unos 380 MB. Sumando activaciones y buffers, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para lotes pequeños.
- Cabe en consumer GPU: sí, en prácticamente todas las GPU con más de 2 GB de VRAM.
- Opciones de despliegue: transformers (versión 5.20.2 con torch 2.9, que incluye la clase UltraBERT); no se debe usar `trust_remote_code=True` porque el código remoto del repositorio base nombra los pesos de forma distinta y no los cargaría. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en tarea de decisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-150m-sqrt-softplus | 189.960.960 | no disponible | 62,3% test (13 datasets), 51,0% externo | Apache 2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yes | no disponible (familia 380M) | no disponible | ~8-10 puntos por encima en test y externo | no disponible | Hugging Face |
| dmis-lab/UltraBERT-150M (base) | no disponible | no disponible | no disponible (sin afinado para decisión) | no disponible | Hugging Face |

Los cuatro checkpoints de la familia 150M (softmax-yes, sqrt-softplus, sigmoid-norm y sqrt-softplus) comparten datos, ajustes y prompt; solo cambian la puntuación y la pérdida.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos encoder de clasificación: la elección entre opciones puede ser incorrecta sin indicar incertidumbre; las puntuaciones no están calibradas como probabilidades.
- Requiere usar el prompt exacto de entrenamiento (máscara delante de cada opción, tokens `" yes"` y `" no"`): un uso genérico de fill-mask no reproduce los resultados.
- Cargar los pesos en bf16 altera algunas decisiones límite (hasta 2 puntos en MuSiQue); se recomienda fp32 o fp16.
- Solo inglés; no hay soporte multilingüe.
- Longitud de contexto no disponible; el autor no publica el límite máximo de tokens.
- Precisión modesta en benchmarks externos (50,6% de media), lo que limita su uso en dominios no vistos.
- La cabeza de evidencia predice evidencia anotada por humanos, no explica el razonamiento del modelo; sus puntuaciones no son probabilidades calibradas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los conjuntos de datos de entrenamiento (LLM-as-Jev, Reason+Long) si se redistribuye el modelo.
- El checkpoint público no es necesariamente el de mejor rendimiento en test: el autor seleccionó por precisión de desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-150m-sqrt-softplus
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Checkpoint hermano 380M: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoints relacionados 150M: https://huggingface.co/Athekunal/ultrabert-jev-150m-softmax-yes, https://huggingface.co/Athekunal/ultrabert-jev-150m-sigmoid-norm, https://huggingface.co/Athekunal/ultrabert-jev-150m-sqrt-softplus
