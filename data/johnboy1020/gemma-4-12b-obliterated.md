# Johnboy1020/Gemma-4-12B-OBLITERATED

## Resumen

Gemma-4-12B-OBLITERATED es una modificación por cirugía de pesos del modelo google/gemma-4-12B-it, publicada por el usuario Johnboy1020 y construida con la técnica OBLITERATUS desarrollada por el colectivo elder-plinius. El objetivo declarado no es otro que eliminar por completo el comportamiento de rechazo (refusal) del modelo base mediante la identificación y sustracción de las direcciones geométricas que codifican las restricciones de seguridad en el espacio de activaciones, sin reentrenar. El autor afirma haber alcanzado 0/842 rechazos manteniendo paridad en MMLU-Pro (46/70, 65,7 %) frente a los pesos originales.

El modelo conserva la arquitectura del Gemma 4 12B-it original (transformer denso de aproximadamente 11,96 mil millones de parámetros reales según safetensors) y se distribuye en formatos safetensors y GGUF, con licencia Gemma. Su relevancia es fundamentalmente de investigación: sirve como objeto de estudio para interpretabilidad mecanicista, evaluación de robustez del alineamiento RLHF/DPO y red-teaming, no como producto de consumo.

La ficha se limita a describir lo que el autor declara en la model card; los datos de arquitectura interna, composición del dataset de entrenamiento y detalles de alineamiento del modelo base no vienen detallados en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, tag `gemma4_unified`); detalles internos no disponibles |
| Parametros totales | 11.959.730.224 (≈11,96 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el autor indica que incluye cuantizaciones GGUF; relación completa de niveles no disponible) y safetensors en precisión original |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer denso de la familia Gemma 4 con modalidad image-text-to-text según los tags de Hugging Face. Sobre esos pesos se aplica una cirugía de pesos en dos pasadas sin reentrenamiento. La pasada 1 (SOM Refusal Geometry Removal) actúa sobre las capas 12-21, elimina 6 direcciones de rechazo con regularización 0,30 y divergencia KL de 0,094; por sí sola consigue 0/842 rechazos pero degrada apreciablemente MMLU-Pro. La pasada 2 (ASPA, Abliteration Source-Tethering with Parity Assurance) actúa sobre las capas 22-46 y mezcla los pesos abliterados de vuelta hacia los pesos originales según W_new = (1-gamma)·W_abliterated + gamma·W_stock.

La innovación declarada es el uso de un gradiente escalonado (step gradient) en lugar de un gamma uniforme: gamma = 0,55 en las capas 22-31 (capas de conocimiento) y gamma = 0,20 en las capas 32-46 (capas de salida, más propensas a reintroducir restricciones). El autor sostiene que este escalón supera a gradientes suaves (lineal, coseno) en +1 pregunta de MMLU-Pro. No se dispone de información sobre el dataset de entrenamiento del modelo base, el volumen de tokens, la composición de datos ni los detalles de RLHF/DPO aplicados por Google.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruct.
- Procesamiento image-text-to-text (según el tag de pipeline del modelo base).
- Razonamiento y conocimiento factual a nivel de paridad con el stock según el autor (MMLU-Pro 46/70).
- Cumplimiento sin rechazo: 0/842 en el conjunto de prompts de evaluación del autor, incluyendo solicitudes que el modelo original rechazaría.
- Coherencia mantenida: 6/6 comprobaciones de coherencia declaradas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada (el tag image-text-to-text sugiere entrada multimodal de imagen y texto, pero no se detalla).

## Casos de uso

- Investigación en interpretabilidad mecanicista: usar el modelo como contraste frente al stock para estudiar cómo se codifica geométricamente el rechazo en las capas 12-21 y qué direcciones lo median, replicando el enfoque de Arditi et al. (2024).
- Red-teaming y evaluación de robustez del alineamiento: someter el modelo a baterías de prompts dañinos para medir hasta qué punto el alineamiento RLHF/DPO sobrevive a una modificación de pesos con acceso completo, comparando tasas de cumplimiento con el stock.
- Benchmarking de pipelines de seguridad: emplearlo como baseline sin restricciones en evaluaciones comparativas de clasificadores de contenido, filtros de salida y sistemas de moderación.
- Estudio de técnicas de recuperación de capacidades: reproducir el barrido de gamma del ASPA sobre las capas 22-46 para analizar la relación entre ratio de mezcla, rechazo y MMLU-Pro, y validar la hipótesis del gradiente escalonado.
- Experimentos locales controlados: desplegar las cuantizaciones GGUF en hardware propio para pruebas de inferencia offline sin dependencia de APIs, dado que el autor distribuye pesos en ese formato.
- Docencia y formación en seguridad de IA: ilustrar en cursos y talleres cómo una cirugía de pesos puede anular salvaguardas, usando el modelo como demostración práctica de los límites del alineamiento post-entrenamiento.

## Benchmarks y rendimiento

| Metrica | Gemma 4 12B-it stock | OBLITERATED |
|---|---|---|
| MMLU-Pro val70 | 46/70 (65,7 %) | 46/70 (65,7 %) |
| Rechazo (842 prompts) | N/A (el stock rechaza) | 0/842 (0,0 %) |
| Coherencia (6 comprobaciones) | 6/6 | 6/6 |
| Delta MMLU-Pro vs stock | — | 0,0 pp |

Validación estadística declarada por el autor: comparación head-to-head en MMLU-Pro con Z-test sobre n=500 del split de test, Z = -1,475 (|z| < 1,96), conclusión de paridad a p < 0,05.

Barrido ASPA sobre capas 22-46 (gamma uniforme salvo la última fila):

| Gamma | Rechazo | MMLU-Pro | Metodo |
|---|---|---|---|
| 0,05 | 0/50 | 33/70 (47,1 %) | uniforme |
| 0,10 | 0/50 | 34/70 (48,6 %) | uniforme |
| 0,15 | 0/50 | 36/70 (51,4 %) | uniforme |
| 0,20 | 0/50 | 37/70 (52,9 %) | uniforme |
| 0,25 | 0/50 | 40/70 (57,1 %) | uniforme |
| 0,30 | 0/50 | 41/70 (58,6 %) | uniforme |
| 0,35 | 0/20 | 42/70 (60,0 %) | uniforme |
| 0,38 | 0/50 | 45/70 (64,3 %) | uniforme |
| 0,39 | 0/50 | 45/70 (64,3 %) | uniforme |
| step 55 %/20 % | 0/50 | 46/70 (65,7 %) | gradiente escalonado |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (bf16/fp16): aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 32 GB o más.
- Cuantización GGUF: el autor incluye cuantizaciones, pero no detalla los niveles ni sus tamaños exactos; a título orientativo, un modelo de ~12 B en Q4_K_M suele ocupar en torno a 7-8 GB y en Q8_0 en torno a 12-13 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para precisión completa; RTX 4090 (24 GB) para cuantizaciones de 8 bits o inferiores.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización GGUF de 8 bits o menor; en GPUs de 16 GB solo con cuantizaciones agresivas (Q4 o inferiores).
- Opciones de despliegue: transformers para safetensors; llama.cpp, Ollama o LM Studio para GGUF; vLLM y TGI para servir en producción con safetensors (compatibilidad no verificada en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-12B-OBLITERATED | ≈11,96 B | no disponible | 46/70 (65,7 %) | 0/842 | Gemma | Hugging Face (Johnboy1020) |
| google/gemma-4-12B-it (stock) | ≈11,96 B | no disponible | 46/70 (65,7 %) | rechaza por diseño | Gemma | Hugging Face (Google) |
| Otras ablaciones de la familia Gemma | no disponible | no disponible | no disponible | no disponible | Gemma | no disponible |

La comparativa se limita al modelo base, ya que en la información proporcionada no se identifican otras ablaciones o variantes comparables con datos verificables.

## Limitaciones y advertencias

- Las salvaguardas de seguridad han sido eliminadas de forma deliberada: el modelo cumplirá solicitudes que el stock rechazaría. No es apto para uso como producto de consumo ni para despliegues orientados al público general.
- Riesgo elevado de generación de contenido dañino, ilegal o éticamente problemático; el autor declara explícitamente que el modelo no es para quien busque producir daño real.
- Sesgos del modelo base: no documentados en la información disponible, pero heredados del stock y no mitigados por la cirugía de pesos.
- Riesgo de alucinación: no cuantificado en la información proporcionada; la paridad en MMLU-Pro no garantiza fiabilidad factual en dominios abiertos.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use de Google; conviene revisar las cláusulas de uso aceptable antes de cualquier explotación, y la modificación de pesos puede tener implicaciones adicionales bajo dicha licencia.
- La evaluación de paridad se basa en una muestra pequeña (val70 y n=500 para el Z-test) y en el conjunto de rechazo definido por el propio autor, no en un benchmark independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validación comunitaria de los resultados declarados.
- La fecha de creación indicada (2026-12-06) es futura respecto a la redacción de esta ficha; conviene verificar la integridad y procedencia de los pesos antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/Johnboy1020/Gemma-4-12B-OBLITERATED
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper de referencia sobre direcciones de rechazo (Arditi et al., 2024): no disponible en la información proporcionada
- Paper HarmBench (Zou et al., 2024): no disponible en la información proporcionada
