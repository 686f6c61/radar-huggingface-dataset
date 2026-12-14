# Cyronius/Qwen4-35B-A3B-PLE25-GGUF

## Resumen

Qwen4-35B-A3B-PLE25-GGUF es una cuantización experimental publicada por el usuario Cyronius sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo nuevo ni de un ajuste fino: es una modificación del checkpoint GGUF de Unsloth (UD-Q4_K_M) en la que se sustituye el shard de embeddings n-gram por capa por una tabla reducida al 25 % de sus filas, junto con un índice de búsqueda compacto. No se aplicó entrenamiento alguno; el shard principal (atención, expertos enrutados, router y experto compartido) se mantiene intacto del original.

El objetivo del experimento es medir cuánto comportamiento del modelo se conserva cuando se asignan aproximadamente 3 GB a la tabla n-gram en lugar de 11,52 GB. El resultado es un ahorro de 8,62 GB en disco (de 35,18 GB a 26,56 GB para el conjunto de shards), a costa de un aumento de perplejidad en WikiText-2 de 9,542 a 10,548 y una caída en una prueba de tool calling BFCL v3 de 24/30 a 23/30.

La relevancia de esta ficha es doble: por un lado documenta una técnica de poda de tablas n-gram aplicada a un modelo Qwen4 con arquitectura MoE (35B totales, 3B activos según la nomenclatura A3B), y por otro advierte de que el checkpoint requiere un runtime parcheado de llama.cpp y una revisión fijada del shard original de Unsloth. Es, por tanto, material de investigación reproducible más que un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B); shard n-gram por capa reemplazado por tabla al 25 % |
| Parametros totales | 35B (nomenclatura del modelo base); pesos en metadatos del Hub: 5.120.072.448 |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `--ctx-size 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M (UD-Q4_K_M de Unsloth) con filas IQ4_NL en la tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos shards: principal + shard n-gram reemplazado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. La modificación de Cyronius no altera la atención, los expertos enrutados, el router ni el experto compartido: esos pesos provienen del shard principal de Unsloth. Lo que cambia es el shard de embeddings n-gram por capa, que en el original ocupa 11,52 GB y aquí se reduce a una tabla de 40.000.550 filas IQ4_NL con un índice de búsqueda compacto (2,90 GB).

El mecanismo de sustitución funciona así: el hash original selecciona un bucket, un bitmap mapea los buckets retenidos a su fila empaquetada y, si el bucket no existe, se devuelve la media de la cabeza correspondiente. La selección inicial de filas usó un recuento de aciertos equilibrado por dominio; la tabla final intercambió 30.937 filas por filas donantes encontradas en 120 prompts de calibración con esquemas de tool calling. Los bytes de las filas retenidas se verificaron contra la tabla original. No hubo entrenamiento, RLHF ni DPO: es puramente una poda con calibración.

La innovación técnica destacable es el propio esquema de poda con bitmap y fallback a la media de cabeza, además del parche de runtime que preserva el hash original y traduce su resultado antes de buscar la fila empaquetada. El checkpoint exige ese parche y una revisión fijada del shard de Unsloth (`00b08184c5b2e4e98cb4c306ac95f86375950aa4`) porque aguas arriba se han actualizado tensores draft desde que se copió el checkpoint fuente.

## Capacidades

- Generación de texto: es la tarea declarada en el pipeline (`text-generation`).
- Tool calling / function calling: la tabla n-gram se calibró específicamente con prompts de esquemas de herramientas, y la evaluación incluye BFCL v3.
- Razonamiento multi-paso con herramientas: el modelo base Qwen4-35B-A3B lo soporta; esta cuantización conserva el shard principal, por lo que hereda la capacidad, aunque con la degradación medida en la tabla n-gram.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Decodificación especulativa: el ejemplo de ejecución la desactiva explícitamente (`--spec-type none`), lo que sugiere que el parche de runtime no la soporta con este shard.

## Casos de uso

- Investigación sobre poda de tablas n-gram: el checkpoint sirve como punto de partida fijo para medir el efecto de recortes de expertos contra una tabla constante, tal como indica el autor. Es su uso principal y el más realista.
- Evaluación de robustez de tool calling bajo compresión: permite reproducir la comparación entre tabla completa (24/30 en BFCL v3) y tabla al 25 % (23/30) en un panel de 30 casos, útil para estudiar cuánto depende el modelo de los lookups n-gram.
- Despliegue con restricciones de almacenamiento: con 26,56 GB frente a 35,18 GB, encaja en entornos donde el tamaño de descarga o de disco es el cuello de botella, aceptando la pérdida de perplejidad documentada.
- Calibración de filas por dominio: el método de selección por recuento de aciertos y el intercambio de filas donantes desde prompts de herramientas es replicable para otros modelos con tablas n-gram, y este release documenta el procedimiento completo.
- Pruebas de integración con llama.cpp parcheado: sirve para validar el parche de runtime y el mecanismo de bitmap en pipelines internos antes de aplicarlo a otros checkpoints.
- Diagnóstico de fallos en tool calling: el autor documenta que sustituir 1.116 filas accedidas por los prompts de entrada recuperó los cuatro casos fallidos de un diagnóstico con el mismo presupuesto del 25 %, lo que convierte este checkpoint en banco de pruebas para estudiar qué filas importan en cada carga de trabajo.

## Benchmarks y rendimiento

| Configuración | WikiText-2 PPL ↓ | KL forward vs tabla completa ↓ |
|---|---:|---:|
| Tabla n-gram completa | 9,542 | 0 por definición |
| Tabla al 25 % (prompts de herramientas) | 10,548 | 0,312 |

| Prueba | Tabla completa | Tabla al 25 % |
|---|---:|---:|
| BFCL v3, panel pareado de 30 casos | 24/30 | 23/30 (2 ganancias, 3 pérdidas) |
| Panel de 10 casos con nombres de herramientas no vistos (tabla calibrada con prompts) | no disponible | 9/10 |
| Panel de 10 casos con nombres de herramientas no vistos (tabla solo por frecuencia) | no disponible | 8/10 |

| Modelo (ablación con tabla desactivada) | PPL WikiText con tabla | PPL WikiText sin tabla | Precisión de herramientas, con tabla → sin tabla |
|---|---:|---:|---:|
| Qwen3.8 Flash-Next | 2,40 | 4,80 (2,0×) | 36/40 → 39/40 (dentro de la variación observada) |
| Qwen4 35B-A3B | 7,12 | 36,57 (5,1×) | 80,5 % → 48,7 % en 600 casos BFCL |

El autor advierte de que las dos ablaciones usaron suites de herramientas, cuantizaciones y ajustes de evaluación distintos, por lo que una comparación equiparable requeriría una ejecución emparejada. Las mediciones de coding, multilingüe, multimodal, contexto largo y throughput quedan fuera de la evaluación publicada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El conjunto de shards ocupa 26,56 GB en disco; la memoria en tiempo de ejecución depende del contexto, del backend y de la colocación de la tabla, según el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del checkpoint, un despliegue completo en VRAM requeriría GPUs de 32 GB o más (A100 40 GB, H100, o varias consumer de 24 GB en paralelo), pero esto es una estimación a partir del tamaño de archivo, no un dato del autor.
- ¿Cabe en GPU consumer? No de forma holgada: 26,56 GB de pesos superan los 24 GB de una RTX 4090, por lo que haría falta offload a CPU/RAM o reparto entre varias GPUs.
- Opciones de despliegue: exclusivamente llama.cpp parcheado con `patch_runtime.py`, compilado en la revisión `0a069810e605f3d5486bfea489164dba46647614`, ejecutando `llama-server` con `--shard` apuntando al GGUF reemplazado y la variable `QWEN4_PLE_ROW_MASK` apuntando al índice `donor-tool-prompts-25.bits`. Requiere además el primer shard exacto de Unsloth en la revisión fijada. vLLM, TGI, Ollama y llama.cpp sin parche no están soportados según la información disponible.
- Latencia y throughput: no disponibles. El autor indica que dependen del contexto, el backend y la colocación de la tabla, y el ejemplo usa `--ctx-size 4096 --parallel 1 --spec-type none`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-PLE25 (este) | 35B totales / 3B activos | no disponible | 10,548 (tabla al 25 %) | 23/30 BFCL v3 | Apache 2.0 | GGUF split + runtime parcheado |
| Qwen4-35B-A3B (base, vía Unsloth UD-Q4_K_M) | 35B totales / 3B activos | no disponible | 9,542 (tabla completa) | 24/30 BFCL v3 | Apache 2.0 | GGUF estándar en llama.cpp |
| Qwen3.8 Flash-Next | no disponible (nomenclatura 131B-A6B en el enlace del autor) | no disponible | 2,40 con tabla / 4,80 sin tabla | 36/40 con tabla / 39/40 sin tabla | no disponible | no disponible |

La comparación con Qwen3.8 Flash-Next procede de una ablación separada del autor con tabla desactivada, no de este release, y usa suites de herramientas y cuantizaciones distintas; no es una comparación directa de rendimiento.

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantización con poda de tabla n-gram sin entrenamiento. Cualquier capacidad del modelo base que dependa de los lookups eliminados puede degradarse.
- Pérdida de calidad medida: PPL en WikiText-2 sube de 9,542 a 10,548 y KL forward de 0 a 0,312 frente a la tabla completa.
- Degradación en tool calling: 24/30 → 23/30 en el panel BFCL v3 de 30 casos, con dos ganancias y tres pérdidas; el panel es pequeño y no permite conclusiones amplias.
- Dependencia fuerte de la tabla n-gram: en la ablación del autor, desactivar la tabla lleva la PPL de 7,12 a 36,57 (5,1×) y la precisión de herramientas del 80,5 % al 48,7 % en 600 casos BFCL. Reemplazar cada lookup por la media de cabeza solo recupera hasta el 54,0 %, lo que indica que los lookups específicos importan.
- Requisito de runtime parcheado: sin `patch_runtime.py` y la revisión exacta de llama.cpp, el checkpoint no funciona. Tampoco funciona con el shard principal de Unsloth de otra revisión, porque aguas arriba cambiaron tensores draft.
- Restricciones de despliegue: decodificación especulativa desactivada en el ejemplo (`--spec-type none`); contexto de ejemplo de solo 4096 tokens; sin soporte documentado en vLLM, TGI u Ollama.
- Evaluación incompleta: no hay mediciones de coding, multilingüe, multimodal, contexto largo ni throughput. Los idiomas soportados no están declarados.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al heredar el modelo base, aplican los del original, pero no se cuantifican aquí.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la necesidad de parchear el runtime trasladan al usuario la responsabilidad de validar el comportamiento en su carga de trabajo.
- Verificación de integridad: el autor publica el SHA-256 del shard principal fuente (`e726deb276e49404c7f4c9f9b095755f658504fc7a2debd81c23f5...`, truncado en la model card); conviene comprobarlo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/Qwen4-35B-A3B-PLE25-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización fuente de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Leaderboard de BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
- Ablación de Qwen3.8 Flash-Next del autor: https://github.com/Cyronius/model-experiments/blob/main/qwen38-flash-next-ngram/qwen38-flash-next-131b-a6b.md#results
