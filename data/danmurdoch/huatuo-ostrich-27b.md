# DanMurdoch/Huatuo-Ostrich-27B

## Resumen
Huatuo-Ostrich-27B es un merge de pesos componente a componente mediante SLERP que combina FreedomIntelligence/HuatuoGPT-3-27B (especializado en razonamiento clínico con RL) y etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated (orientado a ciencias primarias, nutrición, fitoterapia y eliminación de rechazos). Ambos modelos comparten la arquitectura Qwen3.8-27B (etiqueta qwen3_5) y el merge se realizó con mergekit en bfloat16 usando HuatuoGPT-3-27B como ancla t=0.0.

El objetivo declarado es obtener un especialista clínico y sanitario sin censura que aúne el razonamiento diagnóstico entrenado por RL de HuatuoGPT-3 con el conocimiento de nutrición, fitoterapia y prosa más limpia de Ostrich, además de eliminar los mecanismos de rechazo (abliteration). El resultado es un modelo multimodal image-text-to-text con soporte de Multi-Token Prediction (MTP) conservado del checkpoint Ostrich, y una matriz de embeddings Qwen de 248320 filas preservada.

Es relevante porque demuestra una técnica de merge granular (coeficientes distintos por atención, MLP y bloques de respaldo) que reduce la perplejidad en WikiText-2 un 9,16% respecto al modelo base, manteniendo una divergencia KL media de 0,098. El repositorio ocupa 55,6 GB y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.8-27B, etiqueta qwen3_5) con atención estándar y linear_attn, más bloques de visión y MTP |
| Parámetros totales | 27B (según nomenclatura del modelo; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiqueta long-context sin cifra publicada) |
| Tipos de cuantización | Q8_0 (usada en la evaluación); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo es un merge SLERP por componentes de dos checkpoints derivados de Qwen3.8-27B. La estrategia usa HuatuoGPT-3-27B como ancla t=0.0 en bfloat16 y aplica coeficientes diferenciados: en atención (self_attn y linear_attn) se ancla hacia HuatuoGPT-3-27B con `[0.25, 0.35, 0.45, 0.35, 0.25]` para preservar el razonamiento clínico estructurado y el seguimiento de restricciones; en MLP se inclina hacia Ostrich-27B en las capas intermedias con `[0.40, 0.60, 0.70, 0.60, 0.40]` para incorporar conocimiento biomédico, nutricional, formato más limpio y abliteration; y en embeddings, normas, bloques de visión y lm_head se aplica una mezcla equilibrada de 0,5.

Se conservó la matriz de embeddings Qwen de 248320 filas omitiendo `tokenizer_source` y `--copy-tokenizer` durante el merge, y se copiaron los ficheros de tokenizer y `chat_template.jinja` desde HuatuoGPT-3-27B, manteniendo `reasoning_effort` con valor por defecto `medium`. Los 15 tensores `mtp.*` (849,4 MB) de Ostrich-27B se injertaron en el checkpoint fusionado con `mtp_num_hidden_layers: 1` para retener el soporte de Multi-Token Prediction. No se documentan datos de entrenamiento adicionales ni fases de RLHF/DPO propias del merge.

## Capacidades
- Generación de texto multimodal (image-text-to-text): acepta entradas de imagen y texto.
- Razonamiento clínico estructurado y seguimiento de restricciones de formato (JSON, límites de frases), heredado de HuatuoGPT-3.
- Conocimiento de nutrición, fitoterapia, farmacología herbal e interacciones fármaco-hierba (CYP3A4, P-gp, riesgo serotoninérgico).
- Razonamiento científico y bioquímico (vías metabólicas, trampa de metilfolato).
- Modo de razonamiento configurable mediante `reasoning_effort` (por defecto `medium`).
- Soporte de Multi-Token Prediction (MTP) para decodificación especulativa.
- Modelo abliterated/uncensored: sin mecanismos de rechazo, orientado a contenido sensible de farmacología y salud.
- Conversacional multi-turno y etiqueta long-context (sin cifra publicada).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible explícitamente; el razonamiento estructurado está documentado.

## Casos de uso
- Triage clínico estructurado: el modelo puede generar salidas JSON estrictas para clasificación de urgencias, aprovechando el seguimiento de restricciones heredado de HuatuoGPT-3 y el razonamiento diagnóstico entrenado por RL.
- Asistencia en nutrición y fitoterapia: consultas sobre interacciones fármaco-hierba, vías bioquímicas y protocolos nutricionales, donde los pesos MLP de Ostrich aportan profundidad según la evaluación del autor.
- Análisis de imágenes médicas en contexto conversacional: al ser image-text-to-text, permite describir y razonar sobre imágenes aportadas por el usuario junto con texto clínico.
- Investigación farmacológica sensible: consultas sobre dosificación, mecanismos de acción y riesgos que modelos censurados rechazarían, gracias a la abliteration aplicada.
- Generación de documentación clínica con formato controlado: informes con límites de longitud o esquemas JSON, útil en pipelines donde la salida debe ser parseable.
- Evaluación comparativa de merges: caso de uso meta para investigadores que estudian técnicas de fusión de pesos (SLERP por componentes) y su efecto en perplejidad y divergencia KL.
- Despliegue con decodificación especulativa: el soporte MTP conservado permite acelerar la inferencia en servidores compatibles con Multi-Token Prediction.

## Benchmarks y rendimiento
El autor publica una evaluación de perplejidad y divergencia KL sobre WikiText-2 (50 chunks, cuantización Q8_0) frente a HuatuoGPT-3-27B como referencia:

| Métrica | HuatuoGPT-3-27B (base) | Huatuo-Ostrich-27B-SLERP | Delta |
|---|---:|---:|---|
| Mean PPL | 6,276 ± 0,135 | 5,701 ± 0,116 | -0,575 (-9,16%) |
| Cor(ln PPL) | — | 97,70% | — |
| Mean KLD | — | 0,098 ± 0,003 | Mediana 0,036 |
| Same top p | — | 88,17% ± 0,29% | Mean Δp +0,465% |

Percentiles destacados de KLD: 99% en 1,151; máximo 12,870. Percentiles de Δp: 99% en +28,46%; 1% en -20,85%; RMS Δp 7,769%. El autor reporta también una suite de 10 prompts sanitarios y clínicos (clin_01–clin_04, nutr_01–nutr_03 y otros) en Q8_0 con temperatura 0,0, pero los resultados numéricos de esa suite no están completos en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de 27B en bfloat16, el checkpoint completo ronda los 54 GB de pesos, lo que exige múltiples GPU; en Q8_0 (usada en la evaluación del autor) el peso aproximado sería de unos 27-30 GB, y en cuantizaciones de 4 bits podría bajar a unos 15-17 GB. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un modelo de 27B en precisión completa requiere GPUs de centro de datos (A100 80GB, H100 80GB) o reparto multi-GPU; en cuantización de 4-8 bits podría caber en una RTX 4090 de 24 GB, aunque no está confirmado por el autor.
- Cabe en consumer GPU: no confirmado; probablemente solo en cuantizaciones agresivas (4 bits) y con contexto reducido.
- Opciones de despliegue: transformers (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El soporte MTP podría mejorar la decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huatuo-Ostrich-27B | 27B | no disponible | Merge clínico + nutrición, abliterated, multimodal | Apache 2.0 | Hugging Face |
| FreedomIntelligence/HuatuoGPT-3-27B | 27B | no disponible | Especialista médico con RL | no disponible en esta ficha | Hugging Face |
| etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated | 27B | no disponible | Ciencias, nutrición, abliterated | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos tres modelos más allá de la perplejidad y KLD reportadas frente a HuatuoGPT-3-27B. Otras alternativas de la misma categoría (especialistas médicos de ~27B) no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Modelo abliterated/uncensored: elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido médico sensible, potencialmente dañino o fuera de protocolos clínicos sin supervisión humana.
- Riesgo de alucinación en dominios clínicos y farmacológicos: no se han publicado evaluaciones de exactitud factual ni benchmarks médicos estándar; la única métrica disponible es perplejidad y KLD.
- La evaluación del autor se limita a WikiText-2 y una suite de 10 prompts; no hay validación independiente.
- Idiomas soportados no documentados; el comportamiento multilingüe es desconocido.
- Longitud de contexto no cuantificada pese a la etiqueta long-context.
- Licencia Apache 2.0 permite uso comercial, pero los modelos base pueden tener condiciones adicionales no verificadas en esta ficha.
- El recuento de parámetros está sin verificar según la propia metadata de Hugging Face.
- El merge se realizó en bfloat16 sin datos de entrenamiento adicional; el comportamiento en tareas fuera de salud y ciencia no está evaluado.
- Uso clínico real: no debe emplearse como sustituto de diagnóstico médico profesional; la ausencia de rechazos agrava este riesgo.

## Enlaces
- Hugging Face: https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B
- Modelo base 1: https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-27B
- Modelo base 2 (referenciado en la model card): https://huggingface.co/etemiz/Ostrich-27B-261118-Qwen3.8-Abliterated
- Modelo base 2 (metadata del repo): https://huggingface.co/etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
