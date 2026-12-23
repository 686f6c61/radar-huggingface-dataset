# itsalissonsilva/SecPaper-Selector-4B

## Resumen

SecPaper-Selector-4B es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por itsalissonsilva, que resuelve una tarea concreta de seleccion de evidencia dentro de un pipeline de recuperacion (RAG) aplicado a literatura cientifica de seguridad. Dada una pregunta de investigacion y un conjunto de extractos recuperados con identificadores, el modelo devuelve un objeto JSON con los IDs de los pasajes que respaldan la respuesta y un flag booleano `abstain` que indica si la evidencia es insuficiente.

El adaptador tiene como objetivo reducir las alucinaciones en respuestas sobre papers de seguridad: en lugar de generar una respuesta directamente, identifica que pasajes concretos sustentan la afirmacion, permitiendo que el sistema muestre al lector los extractos originales o se abstenga cuando no hay soporte. Segun la model card, alcanza un 95,5% de coincidencia exacta con los conjuntos de pasajes de referencia en un conjunto de test congelado de 156 casos, frente al 66,0% del mejor comparador sin ajuste.

El repositorio ocupa aproximadamente 0,1 GB e incluye los pesos convertidos a formato Hugging Face del adaptador PEFT, con licencia Apache 2.0 y soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; LoRA de atencion con rank 16 y alpha 32 |
| Parametros totales | No disponible (adaptador de ~57 MB en FP32 antes de la fusion QKV; el modelo base Qwen3.5-4B no se distribuye en este repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Limite de entrada de 16.000 tokens aplicado por el helper de inferencia; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se conservan en FP32; la cuantizacion del modelo base depende de Qwen3.5-4B) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT convertido a pesos Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de atencion aplicado sobre Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). El entrenamiento se realizo con Tinker usando rank 16, alpha 32, dos epocas fijas, tasa de aprendizaje 8e-5, tamano de batch 16 y semilla 2026110607, sin seleccion de checkpoint basada en el conjunto de test.

El conjunto de datos comprende 551 tareas de entrenamiento, 101 de validacion y 156 de test, con papers fuente (incluidos los distractores) disjuntos entre splits: 392, 79 y 117 papers respectivamente. Las plantillas de pregunta y los tipos de tarea si se repiten entre splits. Los textos fuente son metadatos descriptivos y abstracts de arXiv, no papers completos, y su reutilizacion sigue los terminos de la API de arXiv (CC0).

Una innovacion tecnica destacable es la fusion de las actualizaciones LoRA separadas de Q, K y V: se concatenan las matrices A y se block-diagonaliza B, triplicando el rank y alpha fusionados para preservar el escalado, sin compresion con perdida. Los 208 tensores FP32 del adaptador guardado se verificaron tras la carga, y el adaptador reproduce exactamente las 156 salidas nativas de Tinker en la configuracion HF medida.

## Capacidades

- Seleccion de evidencia: dado un conjunto de extractos con IDs y una pregunta, devuelve un JSON con la lista `evidence` de IDs seleccionados y un booleano `abstain`.
- Abstencion calibrada: cuando los extractos no sustentan la pregunta, devuelve `{"evidence": [], "abstain": true}`; en el test logra 49/49 abstenciones correctas.
- Salida estructurada JSON validada por el helper `EvidenceSelector`, que rechaza salidas truncadas y valida los IDs de pasaje.
- Procesamiento de entradas de hasta 16.000 tokens.
- Modo de pensamiento desactivado en la evaluacion (el modelo base Qwen3.5-4B soporta etiquetas think, pero se deshabilitaron para esta tarea).
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Revision sistematica de literatura de seguridad: el modelo selecciona que abstracts de un corpus recuperado respaldan una pregunta concreta (por ejemplo, que mecanismo protege datos almacenados), y el sistema muestra al revisor solo los extractos relevantes con sus IDs.
- Asistente de citas verificables: integrado tras un recuperador (BM25, embeddings o hibrido), el selector filtra pasajes antes de que un LLM generador redacte la respuesta, reduciendo citas erroneas al limitar la evidencia a pasajes seleccionados.
- Deteccion de preguntas sin soporte documental: en un chatbot de soporte a investigadores, cuando ningun extracto responde a la consulta, el flag `abstain` permite devolver una respuesta de "sin evidencia suficiente" en lugar de alucinar.
- Filtrado de distractores en pipelines RAG: con extractos de varios papers mezclados, el modelo descarta pasajes irrelevantes (por ejemplo, sobre latencia de red cuando la pregunta es sobre cifrado) antes de pasar el contexto al generador.
- Evaluacion de recuperadores: el selector puede usarse como juez para medir si los pasajes devueltos por un recuperador contienen la evidencia necesaria, comparando su salida con etiquetas de referencia.
- Clasificacion de evidencia en revision de articulos: en un flujo de cribado, el modelo asigna a cada pregunta de extraccion de datos los pasajes del paper que la sustentan, acelerando la extraccion manual posterior.
- Benchmark interno de calidad de evidencia: el repositorio incluye `benchmark/` con filas y predicciones, util para reproducir la comparativa frente a baselines como TF-IDF o modelos sin ajuste.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un cohorte de test congelado de 156 casos (107 respondibles, 49 de abstencion), con etiquetas sinteticas de pasajes:

| Condicion | Exactitud de conjunto exacto | Respondibles | Abstencion |
|---|---:|---:|---:|
| SecPaper-Selector-4B (pesos HF guardados) | 95,5% | 93,5% | 100,0% |
| Qwen3.5-4B sin ajuste (HF) | 48,7% | 28,0% | 93,9% |
| Qwen3.6-35B-A3B sin ajuste (Tinker) | 66,0% | 50,5% | 100,0% |
| GPT-OSS-20B sin ajuste, razonamiento bajo (Tinker) | 61,5% | 44,9% | 98,0% |
| Recuperador logistico TF-IDF entrenado (CPU) | 59,6% | 44,9% | 91,8% |
| Solapamiento lexico fijo | 26,9% | 39,3% | 0,0% |

Todas las condiciones reciben los mismos pasajes y la misma tarea. Se desactivo el pensamiento en las condiciones Qwen y se permitieron 160 tokens de salida; GPT-OSS uso razonamiento bajo y hasta 4.096 tokens. Los 156 outputs terminaron limpiamente. El cohorte es pequeno y los pasajes compartidos pueden inducir dependencia mas alla de los 103 grupos de anclaje usados en el bootstrap. Los umbrales de publicacion se fijaron antes del entrenamiento (90% de exactitud balanceada y 85% por categoria).

## Requisitos de hardware

- El adaptador pesa unos 57 MB en FP32; el requisito real de VRAM lo determina el modelo base Qwen/Qwen3.5-4B, que debe descargarse por separado.
- La evaluacion se realizo en una A100 de 80 GB con CUDA, BF16 y batch de 8; no se reportan mediciones en GPUs de consumo.
- Para un modelo base de 4B en BF16, la inferencia requiere aproximadamente 8-10 GB de VRAM, por lo que cabe en GPUs de consumo como RTX 4090 o RTX 3090; con cuantizacion a 4 bits el requisito baja a unos 3-4 GB, aunque no se han publicado mediciones especificas para este adaptador.
- Opciones de despliegue: el repositorio usa PEFT y un helper `EvidenceSelector` con `requirements.txt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; la model card solo indica que se permitieron 160 tokens de salida por caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud de conjunto exacto (test 156) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecPaper-Selector-4B | Adaptador LoRA sobre 4B | 16.000 tokens (limite del helper) | 95,5% | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3.5-4B sin ajuste | 4B | No disponible | 48,7% | No disponible en esta ficha | Hugging Face (base) |
| Qwen3.6-35B-A3B sin ajuste | 35B (MoE, A3B activos) | No disponible | 66,0% | No disponible en esta ficha | Tinker |
| GPT-OSS-20B sin ajuste | 20B | No disponible | 61,5% | No disponible en esta ficha | Tinker |
| TF-IDF logistic (CPU) | No aplica | No aplica | 59,6% | No disponible | Entrenado localmente |

La comparativa se limita a la tarea de seleccion de evidencia sobre el cohorte del autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Limitaciones y advertencias

- La evaluacion mide acuerdo con etiquetas sinteticas de pasajes, que pueden contener errores; la correccion cientifica de las respuestas y la implicacion verificada por revisores humanos quedaron fuera de la evaluacion.
- El cohorte de test es pequeno (156 casos) y los pasajes compartidos pueden inducir dependencia entre casos mas alla de los 103 grupos de anclaje del bootstrap.
- Solo soporta ingles y textos fuente limitados a metadatos y abstracts de arXiv, no papers completos.
- El modelo no responde preguntas: solo selecciona pasajes; la respuesta final debe generarla otro componente o un lector humano.
- Riesgo de alucinacion en los IDs seleccionados si el helper no valida la salida; la model card recomienda revisar el texto seleccionado antes de tratarlo como cita verificada.
- Los baselines de CPU y GPT-OSS se anadieron despues de ver el resultado nativo del candidato, aunque el candidato, las etiquetas y el umbral quedaron fijos.
- El ahorro de coste entre proveedores quedo fuera de la afirmacion de calidad; la liberacion se cualifico por las comparaciones de exactitud.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe descargarse por separado y sus terminos propios no se detallan en esta ficha.
- No se han publicado mediciones de latencia, throughput ni requisitos de VRAM especificos del adaptador en GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/itsalissonsilva/SecPaper-Selector-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Terminos de la API de arXiv: https://info.arxiv.org/help/api/tou.html
- Repositorio de evaluacion y reproduccion: incluido en el propio repo (`evaluation.json`, `benchmark/`, `reproduce/`, `conversion.json`)
