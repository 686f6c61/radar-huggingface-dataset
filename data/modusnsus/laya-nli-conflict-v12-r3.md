# Modusnsus/laya-nli-conflict-v12-r3

## Resumen

laya-nli-conflict-v12-r3 es un modelo de clasificación de texto (NLI, inferencia de lenguaje natural) especializado en detección de conflictos de memoria, desarrollado por el usuario Modusnsus sobre el modelo base convaiinnovations/laya-multilingual. Con 321,9 millones de parámetros, es un fine-tune orientado a "decisiones tipadas" (typed decisions) dentro de un paradigma que el autor denomina "system-one", es decir, decisiones rápidas de un solo paso en lugar de razonamiento multi-etapa. El modelo clasifica pares de premisa e hipótesis para determinar relaciones de contradicción, compatibilidad o negación, con especial énfasis en casos de conflicto blando (soft-conflict) y conflictos de memoria.

La relevancia de este artefacto es limitada y muy específica: se trata de un archivo de investigación (research sibling archive), concretamente la ejecución r3 de un protocolo de tres ejecuciones (v12). Según la model card, la ejecución entregada oficialmente es r2, publicada bajo el identificador slow-stack/laya-nli-conflict-v12, y los pesos de este repositorio "nunca deben servirse". Por tanto, este modelo debe considerarse material de inspección de varianza entre ejecuciones, no un modelo listo para producción.

El modelo reporta métricas internas de validación (precisión de 0,907, ECE de 0,0190, 20/20 en casos reales antiguos, 10/10 en casos nuevos) y supera las 14 compuertas de aceptación del protocolo del autor. No obstante, no se dispone de información sobre benchmarks estándar de la comunidad (MMLU, HumanEval, etc.) ni sobre la composición exacta del corpus de entrenamiento más allá de las referencias a datasets en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de convaiinnovations/laya-multilingual); detalles internos no disponibles |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión completa; no se documentan GGUF ni otras) |
| Idiomas soportados | Multilingüe según el modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 643.835.524 bytes) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de convaiinnovations/laya-multilingual, un transformer de aproximadamente 322 millones de parámetros. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensiones de atención, tipo de tokenizador), por lo que esa información debe consultarse en el repositorio del modelo base. La tarea es de clasificación de texto: el modelo emite decisiones tipadas sobre pares de premisa e hipótesis, orientadas a la detección de conflictos de memoria y relaciones NLI.

El entrenamiento se realizó sobre el corpus v12 (Kaggle dataset v17), compuesto por 15.914 filas del corpus v11 más 36 filas adicionales de "negation-known lever", según la procedencia documentada en el dataset slow-stack/nli-conflict-train-lineage. Todo el contenido es sintético, sin datos personales ni de usuarios reales. El protocolo de evaluación incluye compuertas de aceptación sobre ejes como precisión de validación, ECE (error de calibración esperado), casos reales, negación, conflictos blandos, polaridad, banda de confianza, regla conformal adoptada y diagnóstico de sesgo. Se desconoce si hubo RLHF, DPO u otras fases de alineación; la model card no lo menciona. El archivo rl_agent_config.json contiene el umbral τ y la configuración asociada.

## Capacidades

- Clasificación NLI de pares premisa-hipótesis: determinación de relaciones de contradicción, compatibilidad y neutralidad.
- Detección de conflictos de memoria (memory conflict): identificación de inconsistencias entre información almacenada y nueva información.
- Manejo de negación: el protocolo evalúa explícitamente casos de negación (5 casos, con 4/5 acertados en esta ejecución).
- Decisiones tipadas (typed decisions): salida estructurada por categoría de relación, no texto libre.
- Modo "system-one": decisiones de un solo paso, sin cadena de razonamiento explícita.
- Capacidades multilingües heredadas del modelo base laya-multilingual; la lista concreta de idiomas no está documentada.
- Calibración de confianza: se reportan probabilidades por fila (val_probs.json) y una regla conformal adoptada con umbral τ.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Auditoría de varianza entre ejecuciones de entrenamiento: este repositorio existe precisamente para inspeccionar la variabilidad de la ejecución r3 frente a r2; se usaría cargando los pesos y comparando las probabilidades por fila (val_probs.json) con las de la ejecución entregada.
- Validación de pipelines de detección de contradicciones: el modelo puede emplearse como referencia para comprobar si un sistema de NLI en producción detecta conflictos de memoria en pares de frases, dado su entrenamiento específico en soft-conflict y negación.
- Investigación en calibración de clasificadores: con ECE de 0,0190 y una regla conformal documentada, sirve para estudiar técnicas de calibración y cobertura conformal en modelos pequeños.
- Detección de inconsistencias en bases de conocimiento sintéticas: aplicable a entornos de prueba donde se generan hechos sintéticos y se necesita verificar que no se contradicen entre sí.
- Evaluación de sesgos en clasificadores NLI: el diagnóstico de sesgo (13/14 en esta ejecución) permite usar el modelo como caso de estudio en auditorías de equidad.
- Reproducción de protocolos de aceptación multi-eje: útil para investigadores que quieran replicar el protocolo de 14 compuertas descrito en HANDOFF_NLI_V12.md sobre sus propios fine-tunes.
- No se recomienda su uso en producción: la model card indica explícitamente que sus pesos nunca deben servirse; para despliegue real debe usarse la ejecución r2.

## Benchmarks y rendimiento

Los únicos datos disponibles son las lecturas internas del protocolo del autor, no benchmarks estándar de la comunidad:

| Eje | Lectura r3 | Compuerta |
|---|---|---|
| Precisión validación principal / ECE | 0,907 / 0,0190 | mediana ≥ 0,896 |
| Casos reales antiguos (old-20) | 20/20 | mediana = 20, sin fallo repetido |
| Negación (negation-5) | 4/5 | mediana = 5, sin fallo repetido |
| Casos nuevos (new-10) | 10/10 | mediana = 10, sin fallo repetido |
| Errores en validación soft-conflict | 1/300 | ≤ 3 |
| Swap / polaridad ×2 / banda | PASS ×4 | todas las ejecuciones |
| Regla conformal adoptada | 33/47 @ 34,0% (s1) | ≥ 50% @ ≤ 35% |
| Diagnóstico de sesgo | 13/14 | ≥ 13/14 en ≥ 2/3 ejecuciones |
| Media-p familia compat (casos alta confianza) | 0,0814 (0) | mediana < 0,5, ≤ 1/ejecución |
| Media-p familia negación (casos baja confianza) | 0,7930 (1) | mediana ≥ 0,5, ≤ 1/ejecución |
| τ(noul) / automatización@5% (informe) | 1,1080 / 0,781 | auxiliar |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, SuperGLUE) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parámetros en fp32, los pesos ocupan aproximadamente 1,29 GB; en fp16, unos 0,64 GB. A ello hay que sumar el estado del optimizador si se reentrena (no aplica en inferencia) y la memoria de activaciones, que para clasificación de secuencias cortas es reducida.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para inferencia en fp16; una RTX 3060, RTX 4060 o superior es más que adecuada. Para lotes grandes, una A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 2060, RTX 3050 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del Hub. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI, aunque al ser un transformer estándar en safetensors debería poder convertirse a GGUF.
- Latencia y throughput: no disponibles. Por el tamaño (322M parámetros) se espera una latencia de milisegundos por par en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-nli-conflict-v12-r3 (este) | 321,9 M | No disponible | Clasificación NLI / conflicto de memoria | Apache 2.0 | Hugging Face (archivo de investigación) |
| slow-stack/laya-nli-conflict-v12 (r2) | No disponible | No disponible | Clasificación NLI / conflicto de memoria | No disponible en la información | Hugging Face (ejecución entregada) |
| convaiinnovations/laya-multilingual (base) | No disponible | No disponible | Modelo multilingüe base | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparables entre estas variantes ni con alternativas de la comunidad (por ejemplo, DeBERTa-v3 o XLM-R fine-tuneados para NLI), por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Los pesos de este repositorio nunca deben servirse en producción según la model card; la ejecución entregada es r2 (slow-stack/laya-nli-conflict-v12).
- El modelo está entrenado exclusivamente con datos sintéticos; su generalización a datos reales de usuario no está validada.
- La compuerta de negación no se cumple plenamente en esta ejecución (4/5 frente a la mediana de 5), lo que indica fragilidad en casos de negación.
- La regla conformal adoptada queda por debajo del objetivo (33/47 @ 34,0% frente a ≥ 50% @ ≤ 35%), lo que limita la cobertura garantizada en escenarios de automatización.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en pares ambiguos o fuera de distribución.
- No se documentan sesgos específicos más allá del diagnóstico interno (13/14); no hay auditoría externa publicada.
- La longitud de contexto no está documentada, lo que impide garantizar el comportamiento con pares largos.
- La lista de idiomas soportados no está disponible; el tag "multilingual" procede del modelo base y no está verificada para esta tarea.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la restricción del autor sobre no servir estos pesos debe respetarse como condición de uso del artefacto de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modusnsus/laya-nli-conflict-v12-r3
- Ejecución entregada (r2): https://huggingface.co/slow-stack/laya-nli-conflict-v12
- Protocolo de handoff: https://github.com/modusensus/laya/blob/main/kaggle_eval/HANDOFF_NLI_V12.md
- Dataset de linaje de entrenamiento: https://huggingface.co/datasets/slow-stack/nli-conflict-train-lineage
- Dataset de evaluación: https://huggingface.co/datasets/slow-stack/laya-nli-conflict-eval
- Colección de heads v12 y protocolo de tres ejecuciones: https://huggingface.co/collections/slow-stack/laya-nli-memory-conflict-heads-v12-and-three-run-protocol-6ac698ed9a92a16917804f5b
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
