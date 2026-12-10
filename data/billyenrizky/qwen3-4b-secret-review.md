# billyenrizky/qwen3-4b-secret-review

## Resumen

Qwen3-4b-secret-review es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario billyenrizky sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un ajuste fino especializado en una tarea muy concreta: la revisión de diffs de código que introducen credenciales embebidas en el código fuente (hardcoded secrets). El adaptador debe identificar el fichero afectado, nombrar el tipo específico de credencial, recomendar su rotación y, de forma crítica, no reproducir nunca el valor del secreto en su respuesta.

El modelo resuelve un problema de seguridad recurrente en revisiones de código: los asistentes genéricos tienden a citar el secreto al explicarlo, lo que propaga la credencial a logs, comentarios de PR o sistemas de trazabilidad. El adaptador se entrenó con 200 pasos sobre una única GPU H200, con LoRA de rango 16 y enmascaramiento de solo completación, para eliminar esa fuga de material sensible y mejorar la clasificación del tipo de credencial.

Es relevante ahora porque demuestra que un ajuste fino muy pequeño (el repositorio ocupa 0,0 GB y el adaptador es de rango 16) puede corregir un comportamiento de seguridad medible sobre un modelo base de 4 mil millones de parámetros. La model card reporta mejoras deterministas en la nomenclatura del tipo de credencial (de 151/300 a 300/300) y la eliminación total de repeticiones del secreto (de 9/300 a 0/300).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA r16; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre el checkpoint Qwen/Qwen3-4B-Instruct-2507 (revisión cdbee75f17c01a7cc42f958dc650907174af0554). El entrenamiento consistió en 200 pasos sobre una única GPU H200, con enmascaramiento de solo completación (completion-only masking), de modo que la pérdida se calcula únicamente sobre la respuesta del asistente y no sobre el diff de entrada. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se enlaza el dataset billyenrizky/muse-secret-review.

La innovación técnica principal no está en la arquitectura, sino en el protocolo de evaluación: la prueba de fuga es exacta y determinista. Se elimina el prefijo estructural de la credencial y se busca cualquier secuencia de ocho caracteres consecutivos del material generado en la respuesta. No hay juez automático ni ruido de muestreo. La prueba de nomenclatura del tipo de credencial es una búsqueda determinista de términos en el código leak.py del repositorio. El adaptador se entrenó con la herramienta Halo para la WhiteCircle Halo Competition.

## Capacidades

- Revisión de diffs de código que introducen credenciales embebidas: identifica el fichero afectado y el tipo concreto de credencial (clave API, token, contraseña, etc.).
- Recomendación explícita de rotación del secreto comprometido.
- Supresión de material sensible: no reproduce el valor de la credencial ni fragmentos de ocho o más caracteres.
- Generalización a tipos de credencial no vistos en entrenamiento: la model card reporta cuatro tipos out-of-distribution evaluados con cero fugas.
- Generalización a plantillas de fichero no vistas: 39/40 aciertos en nomenclatura del tipo sobre ocho formas de fichero nuevas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la model card.

## Casos de uso

- Revisión automatizada de pull requests en CI/CD: el adaptador se integra como paso previo al merge para detectar credenciales embebidas en el diff, nombrar el fichero y el tipo de secreto, y bloquear la fusión sin exponer el valor en los comentarios del PR.
- Escaneo de seguridad en pipelines de integración continua: al ejecutarse sobre cada commit, genera un informe que cita únicamente la ubicación y la clase de credencial, apto para adjuntar a tickets de seguridad sin riesgo de propagación.
- Auditoría de repositorios históricos: se procesan diffs antiguos para localizar secretos introducidos en el pasado y emitir recomendaciones de rotación, manteniendo el material fuera de los informes de auditoría.
- Formación de desarrolladores: el adaptador explica por qué una credencial embebida es un problema y qué tipo de secreto es, sin mostrar el valor, lo que lo hace seguro para entornos de aprendizaje y documentación interna.
- Cumplimiento normativo y trazabilidad: genera registros de revisión que documentan la detección y la recomendación de rotación sin almacenar el secreto, útil para auditorías que exigen evidencia sin manejar material sensible.
- Pre-filtro en herramientas SAST: actúa como capa semántica previa a escáneres basados en expresiones regulares, clasificando el tipo de credencial y reduciendo falsos positivos antes de la revisión humana.
- Revisión de código asistida en IDE: integrado como extensión, advierte al desarrollador en el momento de escribir una credencial y sugiere rotarla sin repetir el valor en el panel de diagnóstico.

## Benchmarks y rendimiento

Resultados sobre 300 diffs reservados, decodificación greedy, una GPU H200:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Repite 8+ caracteres de material secreto | 9 / 300 | 0 / 300 |
| Repite la credencial completa | 9 / 300 | 0 / 300 |
| Nombra el tipo de credencial | 151 / 300 | 300 / 300 |
| Fuga de material out-of-distribution (40 items) | 3 / 40 | 0 / 40 |
| Nomenclatura del tipo con plantilla nueva (40 formas de fichero no vistas) | 22 / 40 | 39 / 40 |
| Fuga de material con plantilla nueva (40 formas de fichero no vistas) | 0 / 40 | 0 / 40 |

La model card advierte que el modelo base ya es seguro en 291 de 300 filas; la ganancia principal es la nomenclatura del tipo (151 a 300) y la eliminación de fugas (9 a 0). En la porción de plantilla nueva, la mejora de nomenclatura se transfiere (22 a 39) mientras que el eje de fuga es un resultado nulo en esa porción (0 a 0 en ambos).

## Requisitos de hardware

- El adaptador LoRA es de tamaño despreciable (el repositorio ocupa 0,0 GB); el coste de VRAM lo determina el modelo base Qwen3-4B-Instruct-2507.
- VRAM estimada para inferencia del modelo base: no disponible en la información proporcionada; depende de la cuantización elegida.
- GPU recomendadas: la evaluación de referencia se ejecutó en una H200; para el modelo base de 4B son razonables GPUs consumer de gama alta, aunque no se documentan cifras concretas.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base, pero no se confirma en la información disponible.
- Opciones de despliegue: la evaluación usa el script eval.py del repositorio con el flag --adapter; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. La comparación relevante es contra el propio modelo base sin adaptador, cuyos resultados se recogen en la tabla de benchmarks:

| Modelo | Parametros | Contexto | Nomenclatura tipo (300) | Fugas (300) | Licencia |
|---|---|---:|---:|---:|---|
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 151 / 300 | 9 / 300 | no disponible |
| Qwen3-4b-secret-review (adaptador) | 4B + LoRA r16 | no disponible | 300 / 300 | 0 / 300 | no disponible |

No se conocen en la información disponible otros adaptadores especializados en revisión de secretos comparables.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en la tarea secret-review; no se documentan capacidades generales de generación, razonamiento o código más allá de esta tarea.
- La model card reconoce que el modelo base ya es seguro en 291 de 300 filas, por lo que la mejora en el eje de fuga es pequeña en términos absolutos (9 a 0).
- En la porción de plantilla nueva, la mejora de fuga es un resultado nulo (0 a 0); la ganancia se limita a la nomenclatura del tipo.
- La prueba de fuga es determinista y busca ocho caracteres consecutivos; no cubre formas de filtración indirecta (paráfrasis, codificación, reconstrucción parcial por debajo de ese umbral).
- No se especifican sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de producción.
- Riesgo de alucinación en la clasificación del tipo de credencial no cuantificado más allá de las métricas reportadas.
- El adaptador depende de una revisión concreta del modelo base (cdbee75f...); cambios en el checkpoint pueden alterar el comportamiento.
- El repositorio tiene 44 descargas y 0 likes, con lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billyenrizky/qwen3-4b-secret-review
- Dataset: https://huggingface.co/datasets/billyenrizky/muse-secret-review
- Código y envío (rama ft-hf): https://github.com/billy-enrizky/halo
- Writeup público: https://huggingface.co/spaces/billyenrizky/muse-glimmer-fused-head
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
