# Modusnsus/laya-nli-conflict-v12-r1

## Resumen

laya-nli-conflict-v12-r1 es un modelo de clasificación de texto (inferencia de relación entre premisa e hipótesis, NLI) afinado a partir de convaiinnovations/laya-multilingual, un transformer encoder de aproximadamente 322 millones de parámetros. Lo desarrolla el autor Modusnsus y su propósito específico es la detección de conflictos de memoria: determinar si una afirmación nueva contradice, es compatible o es neutra respecto a una información previa almacenada. Está etiquetado dentro de la familia "laya" y del paradigma "system-one" con "typed-decisions", es decir, decisiones tipadas de baja latencia frente a cadenas de razonamiento largas.

El modelo forma parte de un protocolo experimental de tres ejecuciones (v12). Esta ficha corresponde a la ejecución r1, que el propio autor describe como archivo de investigación y no como la cabeza entregada: la versión destinada a servicio es r2 (slow-stack/laya-nli-conflict-v12). Las etiquetas de la model card indican que las 14 dimensiones de aceptación (gate axes) se superaron en esta ejecución, con una precisión de validación de 0,904 y un ECE de 0,0207, lo que sitúa al modelo en un régimen de clasificación calibrada.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para estudiar la varianza entre ejecuciones de un mismo pipeline de afinado y para inspeccionar el comportamiento en casos de conflicto blando, negación y polaridad. No está pensado para despliegue en producción, y el autor lo declara explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de convaiinnovations/laya-multilingual); detalles internos no disponibles |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (la model card incluye la etiqueta "multilingual" sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 643.835.524 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base convaiinnovations/laya-multilingual, del que no se detallan en la información disponible ni el número de capas, ni la dimensión oculta, ni el mecanismo de atención. Sobre esa base se aplica un afinado supervisado para una tarea de clasificación de tres vías orientada a NLI y conflicto de memoria, con cabecera de decisión tipada ("typed-decisions") y umbral de conformidad (τ) almacenado en rl_agent_config.json.

El corpus de entrenamiento es el v12 (Kaggle dataset v17), compuesto por las 15.914 filas del corpus v11 más 36 filas de "negation-known lever", según la model card. Todo el contenido es sintético, sin datos personales ni de usuarios reales. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; dado que es un clasificador, lo probable es un entrenamiento supervisado con función de pérdida de entropía cruzada, pero no se confirma. Sí se documenta un protocolo de evaluación con conjuntos de validación (old-20, negation-5, new-10, soft-conflict) y métricas de calibración (ECE, regla conformal), lo que indica un énfasis en la fiabilidad probabilística más que en el rendimiento bruto.

## Capacidades

- Clasificación NLI: determina la relación entre una premisa y una hipótesis (contradicción, compatibilidad o neutralidad).
- Detección de conflictos de memoria: identifica cuándo una información nueva entra en conflicto con la almacenada previamente.
- Manejo de negación: validado en el conjunto negation-5 con 5/5 aciertos en esta ejecución.
- Robustez ante conflictos blandos: 2 errores sobre 300 casos en el conjunto soft-conflict.
- Decisiones tipadas con umbral de conformidad: aplica una regla conformal adoptada (36/50 al 34,2 % en esta ejecución).
- Capacidad multilingüe declarada por etiqueta, sin listado de idiomas verificado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; es un clasificador, no un generador.

## Casos de uso

- Detección de contradicciones en bases de conocimiento: integrar el modelo como filtro que compare cada nueva entrada con el contenido ya almacenado y marque conflictos antes de la consolidación, aprovechando su calibración (ECE 0,0207) para fijar umbrales de revisión manual.
- Control de consistencia en sistemas de memoria de agentes conversacionales: verificar que la información que un agente recupera o escribe no contradice hechos previos de la sesión, usando el umbral conformal para decidir cuándo escalar a revisión.
- Auditoría de resúmenes y respuestas generadas: comprobar si una respuesta generada por otro modelo contradice la fuente original, como paso de verificación en pipelines de control de calidad.
- Investigación sobre calibración y varianza entre ejecuciones: el repositorio conserva los pesos sin modificar y publica las probabilidades de validación (val_probs.json), lo que permite reproducir el análisis de estabilidad del pipeline.
- Filtrado de datos de entrenamiento: detectar pares premisa-hipótesis contradictorios o inconsistentes en corpus sintéticos antes de incorporarlos a un conjunto de entrenamiento mayor.
- Evaluación comparativa de cabeceras NLI: servir como referencia de ejecución (r1) frente a la cabeza entregada (r2) en estudios de selección de modelos por criterios de aceptación múltiples.
- Prototipado de moderación factual en dominios acotados: marcar afirmaciones que contradicen una base de hechos curada, siempre con supervisión humana dado el estado de investigación del checkpoint.

## Benchmarks y rendimiento

Resultados publicados en la model card para esta ejecución (r1):

| Métrica | Valor r1 | Umbral de aceptación |
|---|---|---|
| Precisión de validación principal / ECE | 0,904 / 0,0207 | mediana ≥ 0,896 |
| Casos reales old-20 | 19/20 | mediana = 20, sin fallo repetido |
| Negación (negation-5) | 5/5 | mediana = 5, sin fallo repetido |
| Conjunto nuevo (new-10) | 10/10 | mediana = 10, sin fallo repetido |
| Errores en validación soft-conflict | 2/300 | ≤ 3 |
| Intercambio, polaridad ×2 y banda | PASS ×4 | todas las ejecuciones |
| Regla conformal adoptada | 36/50 al 34,2 % (s1) | ≥ 50 % al ≤ 35 % |
| Diagnóstico de sesgo | 13/14 | ≥ 13/14 en ≥ 2/3 ejecuciones |
| Media-p familia compat (casos de alta confianza) | 0,0806 (0) | mediana < 0,5, ≤ 1 por ejecución |
| Media-p familia negación (casos de baja confianza) | 0,7872 (1) | mediana ≥ 0,5, ≤ 1 por ejecución |
| τ(noul) / automatización al 5 % | 1,0887 / 0,814 | auxiliar |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con un clasificador especializado.

## Requisitos de hardware

- VRAM estimada: en fp32, los 321,9 millones de parámetros ocupan aproximadamente 1,29 GB de pesos; en fp16, unos 0,64 GB. Con activaciones y overhead de inferencia, el consumo realista se sitúa entre 2 y 3 GB en fp32 y entre 1,5 y 2 GB en fp16 para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso sin problemas. Para lotes grandes o evaluación masiva, una A10, L4 o A100 ofrecen mayor throughput.
- Cabe holgadamente en GPU de consumo: sí, en prácticamente cualquier tarjeta moderna con 4 GB o más.
- Opciones de despliegue: transformers con PyTorch (ruta nativa, dado library_name: transformers), exportación a ONNX Runtime para inferencia CPU, y empaquetado en un servidor HTTP propio. No se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama, y al ser un encoder de clasificación no es el camino habitual.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas de la misma categoría (clasificadores NLI multilingües de tamaño similar, como los basados en mDeBERTa o XLM-R). La siguiente tabla recoge únicamente lo que se puede afirmar con la información disponible:

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| laya-nli-conflict-v12-r1 | 321,9 M | no disponible | Apache 2.0 | Archivo de investigación, no para servicio |
| laya-nli-conflict-v12 (r2) | no disponible | no disponible | no disponible | Cabeza entregada del protocolo v12 |
| convaiinnovations/laya-multilingual | no disponible | no disponible | no disponible | Modelo base del afinado |

## Limitaciones y advertencias

- El autor declara explícitamente que estos pesos no deben servirse: es un archivo de investigación conservado para inspección de varianza, no la cabeza entregada.
- El modelo es un clasificador de tres vías; no genera texto y no debe usarse como modelo conversacional.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí riesgo de clasificación errónea en casos límite: la propia model card reporta 2 errores en 300 casos de conflicto blando y un fallo en old-20.
- La regla conformal adoptada no alcanza el objetivo en esta ejecución (36/50 al 34,2 % frente al ≥ 50 % al ≤ 35 % exigido), lo que limita la automatización con garantías en este checkpoint concreto.
- Sesgos conocidos: no se documentan sesgos específicos; el diagnóstico de sesgo interno reporta 13/14, pero no se detalla su metodología ni su alcance.
- Idiomas: la etiqueta "multilingual" no va acompañada de un listado verificado de idiomas ni de evaluaciones por idioma.
- Datos sintéticos: todo el corpus es sintético, por lo que el comportamiento en dominios reales puede diferir del reportado.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación del checkpoint y la advertencia del autor desaconsejan su uso en producción sin validación propia.
- Longitud de contexto y requisitos de tokenización no documentados, lo que impide garantizar el comportamiento en entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modusnsus/laya-nli-conflict-v12-r1
- Cabeza entregada (r2): https://huggingface.co/slow-stack/laya-nli-conflict-v12
- Protocolo de evaluación v12: https://github.com/modusensus/laya/blob/main/kaggle_eval/HANDOFF_NLI_V12.md
- Dataset de linaje de entrenamiento: https://huggingface.co/datasets/slow-stack/nli-conflict-train-lineage
- Dataset de evaluación: https://huggingface.co/datasets/slow-stack/laya-nli-conflict-eval
- Colección de cabeceras v12 y protocolo de tres ejecuciones: https://huggingface.co/collections/slow-stack/laya-nli-memory-conflict-heads-v12-and-three-run-protocol-6ac698ed9a92a16917804f5b
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
