# Athekunal/ultrabert-jev-380m-softmax-yesno

## Resumen

UltraBERT-JEV 380M softmax-yesno es un modelo de decisión basado en encoder, desarrollado por el usuario Athekunal sobre el modelo base dmis-lab/UltraBERT-380M. Su propósito es resolver tareas de selección de opciones (múltiple elección, preguntas de sí/no, clasificación sobre un conjunto finito de alternativas) en un único forward pass, sin generar texto. El modelo lee un estado (uno o varios pasajes), una pregunta y una lista de opciones, y asigna a cada opción una puntuación derivada de los logits de un token máscara situado delante de cada alternativa.

Técnicamente es un encoder transformer de aproximadamente 430 millones de parámetros (según los metadatos del Hub), afinado completamente a partir de UltraBERT-380M con la receta descrita en el paper "UltraBERT-JEV: Encoder models for System One Applications" (arXiv 2611.17867). La innovación clave es el paradigma de "modelo de decisión": en lugar de generar tokens de respuesta, se compara el logit del token " yes" frente al token " no" bajo el token máscara insertado antes de cada opción, y se elige la opción con mayor puntuación. Esto reduce drásticamente la latencia frente a enfoques generativos para tareas de selección.

La relevancia actual radica en que ofrece una alternativa eficiente y determinista a los LLM generativos para tareas de decisión estructurada (preguntas sobre documentos, contratos, verificación de hechos, pruebas de opción múltiple), manteniendo un coste computacional de encoder (una pasada, sin decodificación autoregresiva) y una licencia permisiva Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT), fine-tuning completo sobre dmis-lab/UltraBERT-380M |
| Parametros totales | 429.966.336 (metadatos del Hub; el nombre comercial indica 380M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Pesos en safetensors; se recomienda cargar en fp32 o fp16 (bf16 altera ligeras decisiones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | fill-mask |
| Modelo base | dmis-lab/UltraBERT-380M |
| Tamaño del repositorio | 3.4 GB |
| Librería | transformers (>= 5.20.2 recomendado, con torch 2.9) |

## Arquitectura y entrenamiento

El modelo parte de UltraBERT-380M, un encoder transformer, y se ajusta completamente con una tarea de enmascarado modificada: se inserta un token máscara delante de cada opción candidata. La puntuación de cada opción se obtiene comparando los logits del token " yes" y del token " no" en la posición de la máscara correspondiente (receta " yes" − " no", con normalización softmax sobre las opciones). El entrenamiento se realizó durante una época con batch 32 y tasa de aprendizaje 2e-5, sobre la mezcla de 13 datasets "Reason+Long" del trabajo LLM-as-Jev (arXiv 2610.02076), con Nimble añadido. La tasa de aprendizaje se seleccionó sobre el split de desarrollo entre {0,5; 1; 1,5; 2; 3}×1e-5 (media de dos semillas); después se entrenó con cinco semillas nuevas y se eligió el checkpoint con mayor precisión en desarrollo, sin usar el split de test para la selección.

El repositorio incluye además una "evidence head" (cabecera de evidencia) entrenada sobre el encoder congelado: un MLP sobre la concatenación del estado oculto de cada token del estado y el del token máscara de la opción elegida (`[h_t ; h_k ; h_t * h_k]`). Produce una puntuación de evidencia entre 0 y 1 por token, orientada a predecir evidencias anotadas por humanos (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas con una recompensa adaptada de SelfCite. No es una explicación fiel del razonamiento interno del modelo, sino una predicción de evidencia anotada.

## Capacidades

- Selección de una opción entre una lista finita de candidatos en un único forward pass, sin generación autoregresiva.
- Preguntas de sí/no y de opción múltiple sobre un estado (por ejemplo, un contrato o un conjunto de hechos).
- Razonamiento de múltiples pasos y largo plazo (entrenado sobre la mezcla Reason+Long, con 13 datasets de razonamiento y contexto largo).
- Soporte nativo de formato de prompt específico con token máscara delante de cada opción.
- Cabeza auxiliar de evidencia por token (puntuación 0-1 por token del estado) entrenada sobre evidencias anotadas.
- Idiomas: únicamente inglés.
- Capacidades no presentes: generación de texto libre, visión, audio, tool calling, agentes conversacionales multi-turno (no disponibles en la información proporcionada).

## Casos de uso

- Revisión de contratos y cláusulas: el modelo marca sí/no ante preguntas como "¿La cláusula de rescisión exige preaviso?" usando el contrato como estado; su naturaleza de decisión en una pasada permite procesar muchas cláusulas por documento con coste bajo.
- Verificación de hechos sobre documentos: dado un estado con pasajes de referencia y una afirmación, se decide si la afirmación está respaldada por las opciones Yes/No, útil en pipelines de control factual.
- Preguntas de opción múltiple sobre contexto largo (squads de razonamiento como MuSiQue): encaja directamente por su entrenamiento en la mezcla Reason+Long.
- Atención al cliente con decisiones cerradas: clasificar intenciones o resolver preguntas de sí/no (por ejemplo, "¿Es elegible para devolución?") con un encoder de bajo coste comparado con un LLM generativo.
- Moderación y filtrado binario: como clasificador de políticas sobre un estado de texto (política + mensaje), devolviendo Yes/No con la puntuación.
- Sistemas de búsqueda y reranking: puntuar candidatos textuales como opciones y elegir el más probable, aprovechando la cabecera de evidencia para señalar el fragmento justificativo.
- Extracción de evidencia para auditabilidad: usar la evidence head junto con la decisión para devolver los tokens marcados como evidencia en el estado, útil en flujos con requisito de trazabilidad documental.

## Benchmarks y rendimiento

| Métrica | Este checkpoint | Media ± SD (5 semillas) |
|---|---|---|
| Precisión media en 13 datasets (dev) | 74,5% | 73,1 ± 1,2% |
| Precisión media en 13 datasets (test) | 73,4% | 72,7 ± 0,6% |
| Evaluación externa (6 benchmarks) | 59,9% | 59,3 ± 1,1% |

El autor advierte explícitamente de que este checkpoint fue seleccionado por su precisión en desarrollo, por lo que debe reportarse la media de las cinco semillas en lugar de la métrica puntual de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp32 (430M parámetros × 4 bytes) y en torno a 0,9 GB en fp16; añadir memoria para activaciones y búferes del contexto.
- GPU recomendadas: cualquier GPU moderna con más de 2-4 GB de VRAM libre; por ejemplo, A100, H100, L4, A10G, RTX 4090, RTX 3090, e incluso GPUs de consumo de gama media y algunas integradas con suficiente memoria son plausibles dado el tamaño.
- Cabe en GPU de consumo: sí, ampliamente, siempre que se use fp16 o fp32 y se limite la longitud de entrada; en bf16 el autor recomienda precaución por variaciones en decisiones fronterizas.
- Opciones de despliegue: `transformers` (5.20.2+ con `torch` 2.9), servidores de inferencia basados en transformers (TGI y similares); no se recomienda `trust_remote_code=True` porque el código remoto del repositorio base nombra los pesos de forma distinta y dejaría pesos sin cargar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder sin decodificación, la latencia esperada es de una sola pasada de propagación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Agenda |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-softmax-yesno | ~430M (metadatos) | No disponible | Decisión multi-opción (fill-mask) | Apache 2.0 | Checkpoint de decisión sobre UltraBERT |
| Athekunal/ultrabert-jev-380m-softmax-yes | ~430M (mismo encoder) | No disponible | Decisión multi-opción con logit " yes" | Apache 2.0 | Variante de receta: logit " yes" + softmax |
| Athekunal/ultrabert-jev-380m-sigmoid-norm | ~430M (mismo encoder) | No disponible | Decisión multi-opción con sigmoide normalizado | Apache 2.0 | Variante de receta: score " yes"−" no", sigmoid/sum |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | ~430M (mismo encoder) | No disponible | Decisión multi-opción con softplus raíz normalizado | Apache 2.0 | Variante de receta: score " yes"−" no", sqrt(softplus)/sum |
| dmis-lab/UltraBERT-380M | ~380M (denominación) | No disponible | Encoder base | No disponible | Modelo base sobre el que se afinan los JEV |

No se han identificado en la información proporcionada otros modelos de decisión comparables fuera de las cuatro variantes de receta de UltraBERT-JEV; no hay datos comparativos con LLM generativos de tamaño similar en la documentación disponible.

## Limitaciones y advertencias

- Uso de prompt obligatorio: el modelo solo ofrece los resultados reportados si se usa el formato exacto de la model card (Estado, pregunta y opciones con un token máscara delante de cada una); el uso genérico de `fill-mask` no reproduce los resultados.
- Precisión en inglés: el modelo solo está etiquetado para inglés; no hay evidencia de comportamiento multilingüe.
- Selección por split de desarrollo: las métricas puntuales del checkpoint pueden estar ligeramente optimistas; el autor pide reportar la media de cinco semillas.
- Carga: cargar en bf16 puede alterar decisiones fronterizas (diferencias de hasta 2 puntos en MuSiQue y 0,4 puntos en media global en pruebas informadas); se recomienda fp32 o fp16.
- No usar `trust_remote_code=True`: el código remoto del repositorio base nombra los pesos de otro modo y dejaría el modelo sin cargar.
- La evidence head no es una explicación del razonamiento: predice evidencias anotadas por humanos, no el mecanismo interno; además, sus puntuaciones no están calibradas como probabilidad (tokens positivos se ponderaron al alza en entrenamiento).
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto), pero sí existe riesgo de decisión errónea en casos ambiguos o fuera de distribución (precisión externa del 59,9% sobre 6 benchmarks).
- Contexto: no se ha publicado la longitud máxima de contexto del modelo en la información disponible; debe validarse en producción para entradas largas.
- Licencia Apache 2.0 permisiva para uso comercial con atribución y avisos habituales; consultar los términos del modelo base y del paper asociado si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV (System One Applications): https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Checkpoint hermano softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint hermano sigmoid-norm: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Checkpoint hermano sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
