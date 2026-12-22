# GrimSqueaker/ProteinJEPA-ESM2-35M-continued-MLM-JEPA

## Resumen

ProteinJEPA-ESM2-35M-continued-MLM-JEPA es un modelo de lenguaje de proteínas derivado de ESM2 35M (facebook/esm2_t12_35M_UR50D) mediante preentrenamiento continuado sobre UniRef50 durante 67.000 actualizaciones (semilla 42). Lo desarrolla GrimSqueaker como parte del proyecto ProteinJEPA, asociado a un artículo aceptado en ICLR 2027 (preprint arXiv:2605.07554). El modelo combina el objetivo clásico de masked language modeling (MLM) con un objetivo JEPA (Joint Embedding Predictive Architecture): además de predecir aminoácidos enmascarados en el 15% de las posiciones, la capa final predice el estado oculto de la capa 6 de un profesor de 12 capas que observa la secuencia sin enmascarar y cuyos pesos siguen una media móvil del estudiante.

Con 33,5 millones de parámetros y una arquitectura transformer de 12 capas con embeddings de residuo de 480 dimensiones, el modelo está pensado para extraer representaciones de proteínas y para tareas de fill-mask sobre secuencias de aminoácidos. Su relevancia radica en que el objetivo JEPA mejora la calidad de las representaciones: en SCOPe-40 recall@1 alcanza un 41,2%, frente al 36,8% de una ejecución más larga solo con MLM, lo que indica que la predicción en espacio latente complementa el entrenamiento de modelos de lenguaje de proteínas. El checkpoint se publica con licencia MIT y en formato safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM2 (12 capas, embeddings de residuo de 480 dimensiones) con objetivo dual MLM + JEPA |
| Parametros totales | 33.501.538 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de secuencias de proteínas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de ESM2 35M (esm2_t12_35M_UR50D), un transformer de 12 capas con representaciones de residuo de 480 dimensiones y aproximadamente 33,5 millones de parámetros. El preentrenamiento continuado se realizó sobre UniRef50 durante 67.000 actualizaciones con semilla 42. El objetivo principal es MLM: se enmascara el 15% de las posiciones y el modelo predice los aminoácidos correspondientes. De forma complementaria, el objetivo JEPA hace que la capa final prediga el estado oculto de la capa 6 de un profesor de 12 capas que ve la secuencia sin enmascarar; los pesos del profesor se actualizan como media móvil (EMA) de los del estudiante. Esta combinación de predicción en espacio latente con MLM es la innovación técnica central del trabajo y se evalúa mediante tareas de recuperación de familias proteicas (SCOPe-40 recall@1). No se documentan detalles sobre composición exacta del dataset, uso de RLHF/DPO ni técnicas de decodificación especulativa.

## Capacidades

- Masked language modeling sobre secuencias de aminoácidos (pipeline fill-mask).
- Extracción de embeddings de residuo (480 dimensiones) y de proteína completa mediante pooling (el ejemplo de la model card promedia los estados de la última capa).
- Representaciones útiles para recuperación y clasificación de familias proteicas: 41,2% de recall@1 en SCOPe-40.
- Predicción en espacio latente (JEPA) como señal auxiliar de entrenamiento; no se documenta una interfaz separada de inferencia para el objetivo JEPA.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- No se documenta soporte multilingüe en el sentido de lenguajes naturales; el dominio son secuencias de proteínas.

## Casos de uso

- Anotación de variantes en proteínas: dado un alineamiento con posiciones enmascaradas, el modelo puede predecir el aminoácido más probable en cada posición mediante fill-mask, útil para priorizar mutaciones candidatas en estudios de ingeniería de proteínas.
- Recuperación de familias proteicas: extrayendo el embedding medio de los residuos de la última capa se pueden construir índices vectoriales para buscar proteínas de la misma familia (recall@1 del 41,2% en SCOPe-40), aplicable a pipelines de anotación funcional.
- Clasificación de secuencias con modelos ligeros: los embeddings de 480 dimensiones sirven como entrada a clasificadores lineales o MLP para tareas como localización subcelular o predicción de estructura secundaria, con coste de inferencia bajo (33,5M de parámetros).
- Filtrado de candidatos en diseño de proteínas: en un pipeline generativo, el modelo puede puntuar secuencias generadas mediante la log-verosimilitud de MLM para descartar candidatos poco plausibles antes de validación experimental.
- Búsqueda de homólogos en bases de datos: los embeddings permiten construir índices aproximados (FAISS, HNSW) para recuperación rápida de secuencias similares en corpus grandes, complementando BLAST.
- Experimentos de investigación en representaciones: el checkpoint sirve como punto de partida para estudiar el efecto de objetivos JEPA frente a MLM puro, o para continuar el preentrenamiento en datasets específicos de un dominio proteico concreto.
- Prototipado en entornos con recursos limitados: al tener 33,5M de parámetros y un repo de 0,1 GB, puede ejecutarse en CPU o en GPU de consumo para validar ideas antes de escalar a modelos mayores de la familia ESM2.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia comparada |
|---|---|---|
| SCOPe-40 recall@1 | 41,2% | 36,8% (ejecución más larga solo con MLM) |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no son aplicables a un modelo de proteínas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,13 GB solo para pesos (33,5M × 4 bytes), más activaciones; en fp16/bf16 alrededor de 0,07 GB de pesos. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100. Funciona en CPU para inferencia de secuencias cortas.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4090 o incluso GPUs integradas para lotes pequeños.
- Opciones de despliegue: transformers (probado con Transformers 5.5.0 según la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de proteínas con pipeline fill-mask no es directamente compatible con servidores de chat estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinJEPA-ESM2-35M-continued-MLM-JEPA | 33,5M | No disponible | SCOPe-40 recall@1 41,2% | MIT | Hugging Face |
| ESM2 35M (facebook/esm2_t12_35M_UR50D) | ~35M | No disponible | No disponible en esta ficha | MIT (según modelo base) | Hugging Face |
| Ejecución MLM-only más larga (referencia del paper) | ~35M | No disponible | SCOPe-40 recall@1 36,8% | No disponible | No disponible como checkpoint separado en la información |

No se dispone de datos de otros modelos comparables de la misma categoría (modelos de lenguaje de proteínas de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en el sentido de predicciones de aminoácidos plausibles pero incorrectas: el modelo es un MLM y no un oráculo funcional; sus predicciones deben validarse experimentalmente o con herramientas complementarias.
- Sesgos derivados del corpus de entrenamiento (UniRef50): la cobertura taxonómica y de familias proteicas está limitada por la composición de esa base de datos; familias poco representadas pueden obtener peores representaciones.
- Longitud de contexto no documentada: no se especifica el máximo de residuos soportado, lo que limita el uso en proteínas largas sin consultar la configuración del tokenizador/modelo base.
- Licencia MIT: permite uso comercial, pero el modelo base es ESM2 de Meta; conviene verificar las condiciones del modelo base si se redistribuye.
- Modelo pequeño (33,5M de parámetros): su rendimiento en tareas downstream será inferior al de modelos ESM2 de mayor tamaño (650M, 3B) en la mayoría de aplicaciones.
- No es un modelo de lenguaje natural: no debe usarse para generación de texto, código ni conversación.
- El checkpoint es un experimento de investigación (0 descargas, 0 likes en el momento de la consulta); no hay evidencia de validación en producción.
- La model card indica que se probó con Transformers 5.5.0; versiones anteriores pueden requerir ajustes.

## Enlaces

- Hugging Face: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESM2-35M-continued-MLM-JEPA
- Modelo base ESM2 35M: https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Paper ICLR 2027 (OpenReview): https://openreview.net/forum?id=Y5mutDGK8R
- Preprint arXiv: https://arxiv.org/abs/2605.07554
- Colección ProteinJEPA: https://huggingface.co/collections/GrimSqueaker/proteinjepa-6b2a6a8332507f1fad7f201d
