# klpeng/uce-gemini-80k

## Resumen

UCE Gemini 80K es un codificador disperso (sparse encoder) de interpretabilidad desarrollado por klpeng, diseñado para mapear embeddings de texto de Gemini a 80.513 activaciones de conceptos etiquetados. El modelo toma como entrada arrays NumPy de forma `(N, 3072)` generados con `gemini-embedding-2-preview` (task type `RETRIEVAL_DOCUMENT`) y produce una matriz CSR dispersa de `(N, 80513)` en la que cada columna corresponde a un concepto del diccionario.

Pertenece a la familia de Universal Concept Encoders (UCE), un enfoque de interpretabilidad que traduce representaciones densas de un modelo profesor (Gemini) a activaciones conceptos dispersas y humanamente etiquetadas, útil para analizar, auditar y explicar embeddings sin requerir acceso al modelo original. Cuenta con aproximadamente 247 millones de parámetros en los pesos (metadatos del Hub) y un tamaño de repositorio de 1,2 GB.

Es relevante como herramienta de análisis de representaciones para investigadores que trabajan con embeddings de Gemini y necesitan atributos interpretables y reutilizables (el diccionario de conceptos puede usarse sin cargar los pesos neuronales). No obstante, la propia model card indica que el modelo está **deprecado** y recomienda usar `klpeng/uce-gemini` (sustituto) o `klpeng/uce-gemma` como alternativa de pesos abiertos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse encoder que mapea embeddings (3072 dim) a activaciones conceptos; top-128 selección por fila, salida en matriz CSR dispersa |
| Parametros totales | 247.339.008 |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | No disponible (opera sobre embeddings, no sobre texto) |
| Tipos de cuantizacion | No disponible; la model card indica mantener el modelo en float32 |
| Idiomas soportados | No disponible (la etiqueta de conceptos está en inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch); incluye scripts Python (`gemini_uce.py`, `_gemini_model.py`, `concept_metadata.py`) |

## Arquitectura y entrenamiento

El modelo no procesa texto directamente: consume embeddings D de 3072 dimensiones producidos por `gemini-embedding-2-preview` con el task type `RETRIEVAL_DOCUMENT`, sin normalización unitaria adicional. La salida es una matriz SciPy CSR de forma `(N, 80513)` donde cada columna es un concepto etiquetado; el encoder aplica una selección top-128 por fila y devuelve los conceptos activos ordenados por activación decreciente mediante `model.explain(row, top_n=10)`.

El modelo se construye como encoder disperso sobre el profesor Gemini (denominación "Gemini teacher corpus" en la documentación de prevalencias). Los metadatos de fidelidad guardados (f1, precision, recall) y las prevalencias del corpus del profesor se almacenan por concepto y se pueden cargar opcionalmente (`include_fidelity`, `include_prevalence`). La model card no especifica número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF/DPO. Tampoco se detalla la innovación de entrenamiento más allá del enfoque UCE descrito en el enlace del autor (`https://kennypeng.me/uce`).

## Capacidades

- Mapeo de embeddings Gemini (3072 dim) a 80.513 activaciones de conceptos etiquetados.
- Selección top-128 de conceptos activos por fila y salida dispersa en formato CSR.
- Explicación interpretable de embeddings por fila: `model.explain(row, top_n=10)` devuelve `concept_id`, `label` y `activation`.
- Diccionario de conceptos consultable sin pesos neuronales (`load_concept_dict`), con búsqueda por etiqueta y exportación a CSV.
- Metadatos de fidelidad por concepto (f1, precision, recall) cuando están disponibles.
- Prevalencias del corpus del profesor (p. ej. `prevalence_gt_0p05`) opcionales.
- Procesamiento en lotes con `encode` o iterativo con `encode_iter` para evitar acumular toda la salida en memoria.
- No soporta generación de texto, tool calling, agentes, visión ni audio (es un encoder, no un modelo generativo).

## Casos de uso

- Análisis de embeddings para interpretabilidad: dado un conjunto de embeddings de documentos de Gemini, `encode()` produce qué conceptos se activan en cada documento y permite estudiar qué representaciones captura el espacio latente.
- Auditoría de sesgos y conceptos: inspeccionar qué conceptos y con qué activación aparecen en corpus concretos para detectar sesgos o temas emergentes.
- Búsqueda por concepto en corpus grandes: construir un índice disperso de conceptos (CSR) y filtrar documentos por conceptos concretos sin reconsultar un LLM.
- Etiquetado y enriquecimiento de datasets: añadir etiquetas de conceptos interpretables a cada documento a partir de sus embeddings, usando `explain()` para obtener las 10 activaciones principales.
- Construcción de ontologías a partir de un corpus: analizar el diccionario de conceptos etiquetados y sus prevalencias para caracterizar categorías y jerarquías de temas.
- Pipelines de moderación o clasificación temática no supervisada: usar la salida dispersa como features de alta dimensionalidad para clasificadores posteriores o reglas por umbral de activación.
- Investigación en concept-based interpretability: usar el diccionario de conceptos y las métricas de fidelidad (f1, precision, recall) para evaluar el propio encoder y comparar con otros UCE (uce-gemini, uce-gemma).
- Integración con sistemas de recuperación: complementar el retrieval semántico con conceptos activos para reordenar o explicar resultados a usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe funcionalidad (salida CSR de `(N, 80513)`, top-128 por fila, explicación con `explain`), pero no incluye números de MMLU, HumanEval, GSM8K ni métricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~247 millones de parámetros en float32 (la model card recomienda mantener float32), la carga de pesos ronda los 1 GB; el cuello de botella real es la salida dispersa `(N, 80513)` en formato CSR, que crece con el número de filas procesadas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos ~2 GB de VRAM para los pesos (p. ej. RTX 3060, RTX 4060, RTX 4090). También funciona en CPU (`device="cpu"`).
- Cabe en GPU de consumidor sin problema para inferencia en lotes pequeños; para corpus grandes usar `encode_iter` con `batch_size=64` para evitar acumular toda la salida en memoria.
- Opciones de despliegue: paquete propio de Python (`gemini_uce.GeminiUCE`) con `pip install -r requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica al ser un encoder).
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias: `huggingface_hub` para carga remota; NumPy si se incluyen prevalencias; para solo diccionario no se requieren PyTorch, Transformers, SciPy ni pandas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida | Licencia | Estado |
|---|---|---|---|---|---|
| klpeng/uce-gemini-80k | 247.339.008 | No disponible | 80.513 conceptos (top-128 CSR) | No disponible | Deprecado (sustituido por uce-gemini) |
| klpeng/uce-gemini | No disponible | No disponible | No disponible | No disponible | Recomendado como sustituto por el autor |
| klpeng/uce-gemma | No disponible | No disponible | No disponible | No disponible | Alternativa de pesos abiertos recomendada por el autor |

No se dispone de otros modelos comparables en la información proporcionada más allá de los dos enlaces citados en la propia model card (`klpeng/uce-gemini` y `klpeng/uce-gemma`), cuyos parámetros, contexto, rendimiento y licencia no se detallan.

## Limitaciones y advertencias

- Modelo **deprecado**: la model card recomienda usar `klpeng/uce-gemini` o `klpeng/uce-gemma`. No usarlo en nuevos desarrollos.
- Modelo dependiente del profesor: la entrada debe ser exactamente un array `(N, 3072)` de embeddings de `gemini-embedding-2-preview` con task type `RETRIEVAL_DOCUMENT` y sin normalización unitaria adicional; cualquier desviación degrada las activaciones.
- No procesa texto directamente: la generación de embeddings es responsabilidad del usuario (y requiere acceso a la API de Gemini), por lo que hay dependencia de infraestructura externa.
- Requiere mantener precisión float32: no se documenta soporte de cuantización y no se recomienda su conversión sin validación.
- Licencia no disponible: no se puede confirmar el uso comercial sin verificar la licencia del repositorio.
- Idiomas no disponibles en metadatos; las etiquetas del diccionario están en inglés, por lo que la interpretabilidad para textos en castellano puede ser menor.
- Riesgo de alucinación no aplica en sentido generativo (no genera texto), pero sí es posible que la asignación de conceptos (fidelidad f1/precision/recall) sea imperfecta; las etiquetas son herencia del corpus del profesor Gemini y las prevalencias guardadas no se recalculan con los outputs de este encoder.
- La salida es de alta dimensionalidad (80.513 columnas): hay que gestionar memoria y usar `encode_iter` en corpus grandes.
- Los identificadores `feature_id` históricos son metadatos y **no** deben usarse como índices de columnas de activación; los índices válidos son `0..model.num_features-1`.

## Enlaces

- Hugging Face: https://huggingface.co/klpeng/uce-gemini-80k
- Página del autor sobre Universal Concept Encoders: https://kennypeng.me/uce
- Sustituto recomendado: https://huggingface.co/klpeng/uce-gemini
- Alternativa de pesos abiertos: https://huggingface.co/klpeng/uce-gemma
