# frankmorales2020/gpt-oss-20b-gov-mask-jepa-q8-gguf

## Resumen

`frankmorales2020/gpt-oss-20b-gov-mask-jepa-q8-gguf` es una variante cuantizada en GGUF del modelo base `openai/gpt-oss-20b` (20.917.725.638 parámetros), publicada por el usuario frankmorales2020. Sobre el modelo original se han incorporado unos adaptadores denominados `gov_mask`, entrenados con una pérdida auxiliar JEPA, que persiguen aprender tres tareas binarias sucesivas sin olvido catastrófico (catastrophic forgetting). El archivo GGUF empaqueta los pesos del modelo base (expertos en MXFP4 y el resto de tensores Q8_0, más el tokenizer) junto con los tensores extra `govmask.*`: cuatro adaptadores, tres cabezas de tarea y las máscaras de tarea.

El artefacto está pensado para experimentación en aprendizaje continuo y evaluación de olvido catastrófico, no para uso conversacional genérico: de hecho, el propio autor advierte que llama.cpp y Ollama no pueden cargar el archivo porque no disponen de grafo para los adaptadores y rechazan los tensores extra. La única vía de ejecución documentada es `gguf-xla`, que añade manualmente los adaptadores tras las capas 20 a 23 y aplica una LayerNorm sin parámetros y la cabeza de tarea sobre el último token.

La relevancia actual radica en el debate sobre cómo mantener capacidades aprendidas secuencialmente en modelos de 20B sin degradar las anteriores, y en la publicación de un pipeline reproducible (cuantización Q8 + adaptadores JEPA) con resultados certificados en AG News. La licencia es Apache 2.0 y el tamaño del repositorio es de 12,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-OSS con mezcla de expertos (expertos en MXFP4) + adaptadores `gov_mask` (LayerNorm sin affine -> proyección down -> GELU -> máscara de tarea -> proyección up, sumados al residual) en los últimos 4 bloques |
| Parametros totales | 20.917.725.638 (según metadatos del Hub); tamaño del repo 12,1 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en el ejemplo de inferencia se usa `max_seq_len=128` y `MAX_LEN=96` para la evaluación) |
| Tipos de cuantizacion | Expertos en MXFP4; resto de tensores base en Q8_0; adaptadores y cabezas `gov_mask` incluidos en el mismo GGUF |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un único archivo `gpt-oss-20b-mxfp4-q8-gov_mask_jepa.gguf`; no compatible con llama.cpp ni Ollama, requiere gguf-xla) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos cuyos expertos se almacenan en MXFP4 y el resto de tensores base en Q8_0 en este GGUF. Sobre ese base se añaden cuatro adaptadores `gov_mask` de 128 unidades por capa ("task-owned units"), aplicados en los últimos cuatro bloques (capas 20 a 23): para cada bloque, una LayerNorm sin parámetros, una proyección hacia abajo, GELU, una máscara de tarea seleccionable y una proyección hacia arriba que se suma al flujo residual. Tras el último bloque, el estado oculto final del último token pasa por una LayerNorm sin parámetros y por una de las tres cabezas de tarea (clasificación binaria). El checkpoint de origen corresponde a la semilla 125.

El entrenamiento se realizó con una pérdida auxiliar JEPA (el módulo JEPA no está incluido en el archivo GGUF). Las medias de cinco semillas reportadas por el autor para el método son 94,78 ± 0,18 con JEPA y 94,53 ± 0,24 sin JEPA. En tres tareas binarias de AG News (con la identidad de tarea proporcionada en tiempo de test), el checkpoint original en bf16 obtiene 98,05 / 91,05 / 95,35 (ACC 94,82, FGT 0,00) y esta variante Q8 GGUF ejecutada en `gguf-xla` obtiene 98,10 / 91,00 / 95,55 (ACC 94,88, FGT 0,00). El propio autor reconoce que una sonda lineal por tarea sobre características congeladas del base alcanza la misma precisión (94,78), de modo que AG News no demuestra una ganancia de los adaptadores ni de JEPA, sino que las tres tareas se aprenden sin olvido.

## Capacidades

- Clasificación binaria de textos en tres tareas sucesivas (World vs Sports, Business vs Sci/Tech, World vs Sci/Tech en AG News), seleccionando la máscara y la cabeza de tarea correspondientes.
- Aprendizaje continuo sin olvido catastrófico: el diseño de unidades por tarea y máscaras permite añadir tareas nuevas preservando las anteriores (FGT 0,00 en la evaluación reportada).
- Inferencia sobre el modelo base subyacente `openai/gpt-oss-20b` a través de `gguf-xla`, con el tokenizer incluido en el propio GGUF.
- Compatibilidad de endpoints declarada en los tags (`endpoints_compatible`, `conversational`), aunque el autor no documenta un uso conversacional directo para este artefacto.
- No se documentan en la información disponible capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento con etiquetas think específicas para esta variante.

## Casos de uso

- Investigación en aprendizaje continuo: replicar el flujo de tres tareas secuenciales sobre AG News y medir ACC y FGT con la semilla y el split del cuaderno de referencia, para comparar métodos de adaptación sin olvido.
- Evaluación del efecto de la cuantización: comparar este Q8 GGUF ejecutado en `gguf-xla` frente al checkpoint original en bf16 (94,88 frente a 94,82 de ACC), lo que permite estudiar la pérdida de precisión introducida por MXFP4/Q8_0.
- Estudio de la pérdida auxiliar JEPA: aunque el módulo JEPA no se incluye en el archivo, los adaptadores resultantes permiten reproducir la comparativa reportada entre entrenar con y sin JEPA (94,78 ± 0,18 frente a 94,53 ± 0,24 en cinco semillas).
- Integración en servicios compatibles con endpoints: los tags indican `endpoints_compatible` y el archivo incluye tokenizer, por lo que puede alojarse desde el Hub para pruebas remotas de clasificación.
- Experimentación con aceleradores alternativos: el pipeline `gguf-xla` está diseñado para ejecutar GGUF en GPU de Colab (extra `gguf-xla[gpu]`) y en TPU, según el primer artículo enlazado, lo que sirve para validar inferencia de modelos GGUF fuera de llama.cpp.
- Docencia y demostración de olvido catastrófico: el cuaderno de inferencia descarga el GGUF directamente del Hub, extrae los adaptadores y clasifica textos de noticias para las tareas A, B y C, lo que resulta apto para prácticas reproducibles.

## Benchmarks y rendimiento

Resultados reportados por el autor en AG News (3 tareas binarias, identidad de tarea dada en test):

| Modelo / ejecución | Task A | Task B | Task C (última) | ACC | FGT |
|---|---|---|---|---|---|
| Checkpoint original (bf16) | 98,05 | 91,05 | 95,35 | 94,82 | 0,00 |
| Este Q8 GGUF en gguf-xla | 98,10 | 91,00 | 95,55 | 94,88 | 0,00 |
| Sonda lineal sobre base congelado (referencia) | no disponible | no disponible | no disponible | 94,78 | no disponible |

Medias de cinco semillas del método: 94,78 ± 0,18 con JEPA y 94,53 ± 0,24 sin JEPA. Criterio de certificación del autor: precisión en la última tarea ≥ 85 y FGT ≤ 10; ambos checkpoints lo cumplen. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks del modelo base.

## Requisitos de hardware

- Tamaño del repositorio: 12,1 GB, dominado por el GGUF con expertos en MXFP4 y el resto en Q8_0; el espacio en disco debe contemplar además la copia base sin adaptadores que genera el script (`base-2d.gguf`).
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; por el tamaño del archivo (12,1 GB) se requiere al menos un dispositivo con ~12 GB libres para cargarlo completo en memoria.
- GPU recomendadas: el cuaderno usa un entorno de Colab con GPU (`gguf-xla[gpu]`); el primer artículo citado trata ejecución de GGUF en TPU. No se detallan modelos concretos como A100, H100 o RTX 4090.
- Opciones de despliegue: `gguf-xla` (GPU y TPU) con instalación desde `git+https://github.com/frank-morales2020/gguf-xla.git`; llama.cpp y Ollama no pueden cargar el archivo porque no tienen grafo para los adaptadores y rechazan los tensores extra. No hay soporte documentado para vLLM, TGI ni Ollama.
- Ajustes necesarios: los tensores escritos por `llama-quantize` arrastran dimensiones finales de tamaño 1, que deben eliminarse antes de cargar en `gguf-xla`; el script del autor crea una copia base sin los tensores `govmask.*`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gpt-oss-20b-gov-mask-jepa-q8-gguf) | 20.917.725.638 | no disponible | ACC 94,88 / FGT 0,00 en AG News (3 tareas, gguf-xla) | Apache 2.0 | GGUF en Hugging Face; solo gguf-xla |
| openai/gpt-oss-20b (base) | 20B (según metadatos del base) | no disponible | no disponible en esta ficha | Apache 2.0 (según base_model y licencia del derivado) | Disponible en Hugging Face |
| Checkpoint gov_mask original en bf16 | 20B + adaptadores | no disponible | ACC 94,82 / FGT 0,00 en AG News | Apache 2.0 | no disponible como enlace directo |
| Sonda lineal sobre base congelado | no aplica | no disponible | ACC 94,78 en AG News | no aplica | no aplica |

## Limitaciones y advertencias

- Incompatibilidad de despliegue: llama.cpp y Ollama rechazan el archivo por los tensores `govmask.*`; el único runtime documentado es `gguf-xla`.
- El módulo JEPA con el que se entrenaron los adaptadores no está incluido en el GGUF, por lo que no se puede reproducir el entrenamiento con la pérdida auxiliar a partir del archivo.
- Las ganancias de los adaptadores y de JEPA no están demostradas en el benchmark reportado: el propio autor indica que una sonda lineal sobre el base congelado obtiene la misma precisión (94,78), de modo que la única tarea evaluada es clasificación binaria sobre AG News.
- Riesgo de alucinación: no evaluado en la información disponible; el artefacto está orientado a clasificación y no se ha validado para generación abierta.
- Idiomas soportados: no disponibles; la evaluación se realiza sobre AG News, en inglés.
- Sesgos: no documentados en la model card; al no existir evaluación fuera de AG News, no hay evidencia de comportamiento en dominios distintos.
- Requisito técnico de forma tensorial: los tensores producidos por `llama-quantize` tienen dimensiones finales de tamaño 1 que hay que eliminar antes de usar `gguf-xla`; omitir este paso provoca errores de carga.
- Contexto operativo limitado en los ejemplos: `max_seq_len=128` y `MAX_LEN=96` en el script, lo que no valida usos con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones del modelo base subyacente deben verificarse en la ficha de `openai/gpt-oss-20b` antes de producción.
- El repositorio tiene 1.182 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026, por lo que carece de validación externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gpt-oss-20b-gov-mask-jepa-q8-gguf
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio gguf-xla: https://github.com/frank-morales2020/gguf-xla
- Artículo 1 (GGUF en TPU): https://medium.com/ai-simplified-in-plain-english/beyond-llama-cpp-running-gguf-models-on-a-tpu-d5f08e473135
- Artículo 2 (aprendizaje continuo sin olvido): https://medium.com/ai-simplified-in-plain-english/the-model-that-cannot-forget-a-20b-model-learns-three-tasks-and-keeps-all-of-them-b86668d3605b
- Archivo GGUF referenciado en el script: `gpt-oss-20b-mxfp4-q8-gov_mask_jepa.gguf` (dentro del repositorio anterior)
