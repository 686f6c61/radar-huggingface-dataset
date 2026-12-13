# Modusnsus/laya-nli-conflict-v12

## Resumen

laya-nli-conflict-v12 es una cabeza de decisión (decision head) de tipo clasificación de texto construida sobre el modelo base `convaiinnovations/laya-multilingual`. Su tarea es responder a una única pregunta binaria sobre un par de memorias: si la información nueva que aporta el usuario entra en conflicto con un hecho, preferencia o restricción ya almacenada, en cuyo caso la memoria antigua debe actualizarse, o si por el contrario es compatible (consistente o irrelevante). Está pensada para integrarse en plugins de memoria de asistentes conversacionales que necesitan decidir de forma fiable cuándo sobrescribir el estado almacenado del usuario.

El modelo se distribuye con licencia Apache 2.0, tiene 321.908.998 parámetros totales en formato safetensors y un repositorio de 0,7 GB. Es un ajuste fino (fine-tune) del modelo base multilingüe de ConvAI Innovations, orientado a un uso muy específico: la clasificación de conflictos de memoria con etiquetas personalizadas `{"false": "兼容", "true": "冲突"}` y una formulación de pregunta de tipo "noul".

Su relevancia actual radica en el rigor metodológico con el que se ha publicado: los pesos corresponden al run r2 de un protocolo de entrenamiento preregistrado de n=3 runs de igual estatus, con 14 ejes de validación (gates) que, según el autor, se superaron en su totalidad. Es la primera ronda del proyecto que supera el protocolo completo, y los otros dos runs se publican como archivos hermanos sin modificar para permitir la auditoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de `convaiinnovations/laya-multilingual`), cabeza de clasificación de texto |
| Parámetros totales | 321.908.998 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (el modelo base es multilingüe, pero la model card no detalla la cobertura) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 643.835.524 bytes) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del transformer multilingüe `convaiinnovations/laya-multilingual`, al que se añade una cabeza de clasificación binaria para la tarea de conflicto de memoria. El entrenamiento siguió una receta de entropía cruzada pura (pure-CE), sin que la model card mencione fases de RLHF o DPO. El corpus de entrenamiento es el dataset de Kaggle v17, con 15.950 filas: las 15.914 de la versión v11 trasladadas literalmente más 36 filas de palanca (lever rows) de conflicto con negación conocida repartidas en 6 dominios. Los datos derivan de MultiNLI y de los conjuntos `slow-stack/nli-conflict-pairs` y `slow-stack/nli-conflict-train-lineage`.

La innovación metodológica principal no está en la arquitectura sino en el protocolo de publicación: tres runs de igual estatus (r1, r2, r3) con el mismo kernel, corpus y receta, sin selección ni sustitución para el gating. Se definieron 14 ejes de validación con umbrales congelados desde la versión v9, incluyendo instrumentos de tasa de familia (familia "compat" de 9 casos con gold=false y familia "negación" de 8 casos con gold=true) que solo se usan en evaluación y nunca en entrenamiento. La selección de r2 como pesos servidos se justifica por un criterio objetivo preestablecido: es el único run con las tres baterías de aceptación a plena puntuación (old-20 20/20, negation-5 5/5, new-10 10/10). El autor documenta una auditoría de fugas (`leak_audit` 0/35) que garantiza que los 35 casos de aceptación no tienen intersección literal ni a nivel de campo con ningún corpus de entrenamiento desde la v6.

## Capacidades

- Clasificación binaria de conflicto entre una memoria nueva y una memoria conocida, con etiquetas personalizadas `false` (compatible) y `true` (conflicto).
- Decisión tipada (typed decisions) orientada a plugins de memoria que deben actualizar hechos, preferencias y restricciones del usuario.
- Calibración de probabilidades medida con ECE (Expected Calibration Error) de 0,0209 en el conjunto de validación principal, lo que permite usar umbrales de confianza en producción.
- Manejo específico de casos de negación: la familia de negación obtiene una tasa media de probabilidad de conflicto de 0,8022 en r2.
- Soporte multilingüe heredado del modelo base (cobertura exacta no disponible).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso; es exclusivamente una cabeza de clasificación.

## Casos de uso

- Actualización de memoria de usuario en asistentes conversacionales: ante cada nuevo turno, el modelo clasifica si lo que dice el usuario contradice un hecho almacenado (por ejemplo, un cambio de ciudad de residencia) y dispara la sobrescritura del registro antiguo solo cuando la probabilidad de conflicto supera el umbral calibrado.
- Gestión de preferencias persistentes: si el usuario afirma primero "prefiero respuestas breves" y luego "dame todos los detalles", el modelo detecta el conflicto y permite al plugin sustituir la preferencia anterior en lugar de acumular estados contradictorios.
- Control de restricciones y políticas del usuario: permite decidir si una nueva instrucción ("no me escribas nunca por la noche") invalida una restricción previa ("avísame cada mañana"), evitando que el asistente mantenga condiciones mutuamente excluyentes.
- Filtrado previo en pipelines RAG con memoria: antes de recuperar documentos o hechos del almacén vectorial, el modelo descarta o marca las entradas que el usuario acaba de contradecir, reduciendo respuestas incoherentes con el estado actual.
- Deduplicación semántica de perfiles: en sistemas con múltiples fuentes de memoria (chat, formularios, integraciones), el modelo identifica pares conflictivos y prioriza la fuente más reciente según la política del producto.
- Evaluación de calidad de memorias en investigación: al estar publicado con tres runs y un protocolo preregistrado, sirve como referencia reproducible para estudiar calibración y estabilidad de cabezas de decisión en tareas NLI aplicadas a memoria.
- Moderación de coherencia en agentes de larga duración: el modelo puede actuar como guardián que detecta cuándo el estado interno del agente entra en contradicción con las declaraciones recientes del usuario antes de ejecutar una acción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Tarea / métrica | Conjunto | r1 | r2 (publicado) | r3 | Umbral (gate) |
|---|---|---|---|---|---|
| Exactitud en validación principal | Pares de memoria derivados de MultiNLI (val congelada de 1000 pares) | 0,904 | 0,903 | 0,907 | Mediana ≥ 0,896 (PASS) |
| ECE en validación principal | Igual | 0,0207 | 0,0209 | 0,0190 | Solo reporte |
| Casos reales old-20 | Batería de aceptación | 19 | 20 | 20 | Mediana = 20 (PASS) |
| Negation-5 | Batería de aceptación | 5 | 5 | 4 | Mediana = 5 (PASS) |
| New-10 | Batería de aceptación | 10 | 10 | 10 | Mediana = 10 (PASS) |
| Errores en val_soft de conflicto suave | Evaluación interna | 2 | 1 | 1 | ≤ 3 (PASS) |
| Regla conformal adoptada | Evaluación interna | 36/50 @ 34,2 % | 34/50 @ 33,4 % | 33/47 @ 34,0 % | ≥ 50 % @ ≤ 35 % (PASS) |
| Sesgo diag | Evaluación interna | 13/14 | 13/14 | 13/14 | ≥ 13/14 en ≥ 2/3 runs (PASS) |
| Tasa de familia compat (media de p_conflict) | 9 casos, gold=false | 0,0806 | 0,0919 | 0,0814 | Mediana < 0,5 y ≤ 1 caso con p ≥ 0,9 por run (PASS) |
| Tasa de familia negación (media de p_conflict) | 8 casos, gold=true | 0,7872 | 0,8022 | 0,7930 | Mediana ≥ 0,5 y ≤ 1 caso con p < 0,5 por run (PASS) |
| Automatización @ 5 % (auxiliar, no gating) | Evaluación interna | 0,814 | 0,781 | 0,781 | No aplica |

La banda de varianza con la misma configuración es de 0,903 a 0,907 en validación principal. Los flips en los bordes finos de aceptación son de un solo run y nunca se repiten entre runs.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parámetros en fp32 se necesitan aproximadamente 1,3 GB solo para pesos, más activaciones y overhead; en fp16/bf16 baja a unos 0,65 GB de pesos. Una estimación práctica de 2 a 3 GB de VRAM para fp16 con batch moderado es razonable, aunque el autor no publica cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede alojar el modelo en fp16; para despliegues con concurrencia se recomiendan tarjetas de datacenter como A100, H100 o L40S, aunque el tamaño no las hace imprescindibles.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes, incluso en fp32.
- Opciones de despliegue: al ser un modelo de `transformers` con `pipeline_tag: text-classification`, es compatible con Hugging Face Inference Endpoints (`endpoints_compatible`), TGI y despliegue directo con la librería `transformers`. No se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación se limita a características estructurales:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-nli-conflict-v12 | 321,9 M | No disponible | Clasificación de conflicto de memoria | Apache 2.0 | Hugging Face |
| slow-stack/laya-nli-memory-conflict (v4) | No disponible | No disponible | Igual tarea (versión anterior, sustituida por v12) | No disponible | Hugging Face |
| convaiinnovations/laya-multilingual | No disponible | No disponible | Modelo base multilingüe | No disponible | Hugging Face |

No se conocen otros modelos públicos especializados en la decisión de conflicto de memoria con protocolo preregistrado y calibración reportada, por lo que no es posible una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- El modelo resuelve una única pregunta binaria sobre pares de memoria; no genera texto ni razona de forma abierta, por lo que no debe emplearse fuera de su tarea de clasificación.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La cobertura de idiomas no está documentada, aunque el modelo base sea multilingüe; conviene validar el comportamiento en castellano antes de producción.
- La longitud de contexto no está especificada, lo que limita la planificación de pares de memoria largos o con mucho historial.
- Riesgo de alucinación bajo en tanto que es un clasificador, pero persiste el riesgo de falsos positivos de conflicto (sobrescribir memoria válida) y falsos negativos (mantener memoria obsoleta); el ECE de 0,0209 ayuda a fijar umbrales, pero debe calibrarse sobre datos propios.
- Sesgos conocidos: no se documentan análisis de sesgo demográfico o cultural; el entrenamiento se apoya en MultiNLI, con los sesgos propios de ese corpus.
- La decisión de publicar r2 frente a r1 y r3 se basa en un criterio preestablecido, pero la varianza entre runs (0,903 a 0,907 en exactitud) implica que el rendimiento en producción puede desviarse ligeramente de las cifras reportadas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y atribución correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modusnsus/laya-nli-conflict-v12
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Versión anterior sustituida (v4): https://huggingface.co/slow-stack/laya-nli-memory-conflict
- Run r1 del protocolo v12: https://huggingface.co/slow-stack/laya-nli-conflict-v12-r1
- Run r3 del protocolo v12: https://huggingface.co/slow-stack/laya-nli-conflict-v12-r3
- Documento de protocolo HANDOFF_NLI_V12.md: https://github.com/modusensus/laya/blob/main/kaggle_eval/HANDOFF_NLI_V12.md
- Repositorio del proyecto en GitHub: https://github.com/modusensus/laya
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset de pares de conflicto: https://huggingface.co/datasets/slow-stack/nli-conflict-pairs
- Dataset de linaje de entrenamiento: https://huggingface.co/datasets/slow-stack/nli-conflict-train-lineage
- Dataset de evaluación: https://huggingface.co/datasets/slow-stack/laya-nli-conflict-eval
