# igorls/Muse-Glimmer-1.5-30B-NVFP4-NInfer

## Resumen

Muse Glimmer 1.5 30B NVFP4 NInfer es un paquete de conversion comunitaria del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs, preparado por el usuario igorls para su ejecucion local en GPUs NVIDIA Blackwell mediante el motor de inferencia NInfer. El artefacto empaqueta en un unico fichero `.ninfer` (formato NInfer v3) el modelo de texto, el codificador de imagen y video, el tokenizador, la plantilla de chat, los ajustes de generacion y un asistente DFlash2 para decodificacion especulativa.

El modelo base emplea pesos cuantizados en NVFP4 (con matrices en MXFP8 y BF16 en el modulo de vision) y esta disenado para inferencia multimodal image-text-to-text con soporte de razonamiento configurable (`low`, `medium`, `high`, `xhigh`) y uso de herramientas. Su relevancia actual radica en que permite desplegar un modelo de 30B multimillonario en una estacion de trabajo Blackwell de 96 GB, con un peso en disco de 17,98 GiB y un consumo de almacenamiento en tiempo de ejecucion de aproximadamente 1,27 GiB segun las pruebas del autor.

La licencia es Apache 2.0. El repositorio tiene 5 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con codificador de vision y asistente DFlash2 para decodificacion especulativa; detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo); desglose no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecucion usa `--max-context 4096` |
| Tipos de cuantizacion | NVFP4 (MLP con activaciones calibradas), MXFP8 y BF16 en vision; KV en BF16 (global y sliding) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (fichero unico `.ninfer`, 19.300.512.256 bytes / 17,98 GiB) |

## Arquitectura y entrenamiento

La model card describe el artefacto como una conversion comunitaria del modelo `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (texto, vision y frontend) y su asistente `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` (DFlash2). La receta del convertidor `muse_glimmer_1_5_30b` combina `text,vision,dflash2`: empaqueta los valores cuantizados y las escalas entrenadas en layouts de NInfer, fusiona proyecciones compatibles y anade 64 filas de ceros para alineacion de vocabulario. El muestreo cubre los 202.048 IDs originales. El MLP objetivo usa activaciones NVFP4 calibradas; el modulo de vision incluye matrices MXFP8, NVFP4 y BF16.

No se realizo ajuste fino ni recalibracion durante la conversion. La validacion de la conversion comprobo que coincidian los codigos originales, las escalas de bloque y los multiplicadores en 754 matrices cuantizadas y 156 entradas de activacion calibradas. El motor requiere soporte nativo de `MuseGlimmerForConditionalGeneration` en NInfer, con compilacion desde una revision concreta del repositorio (ver enlaces). Se mencionan dos contribuciones al motor: soporte nativo de Muse (PR 105) y una correccion de seleccion de herramientas (PR 106). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multimodal (entrada image-text-to-text).
- Procesamiento de imagenes y video mediante codificador de vision integrado.
- Razonamiento configurable con niveles `low`, `medium`, `high` y `xhigh`; se puede desactivar con `enable_thinking:false`.
- Uso de herramientas (tool calling) y seleccion automatica de herramientas; la model card advierte que la seleccion automatica puede omitir una consulta y recomienda exigir la herramienta relevante cuando se necesiten datos en vivo.
- Salida estructurada (structured output) verificada en las pruebas del autor.
- Decodificacion especulativa mediante el asistente DFlash2 con ventana de borrador configurable (7 tokens en el ejemplo).
- Compatibilidad con plantilla de chat y ajustes de generacion incluidos en el propio fichero.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes junto a texto, por lo que puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos de producto; el contexto de ejecucion de ejemplo es de 4.096 tokens, suficiente para hilos cortos.
- Asistentes de escritorio con razonamiento controlado: usando `reasoning_effort: "medium"` y `max_tokens` acotado, el modelo resulta adecuado para tareas interactivas donde se quiere equilibrar calidad y latencia, y se puede desactivar el razonamiento con `enable_thinking:false` para respuestas directas.
- Analisis de video e imagen en local: el codificador de vision integrado permite procesar fotogramas o imagenes sin depender de servicios externos, con un presupuesto de memoria configurable (`--vision-memory-budget 256MiB` en el ejemplo).
- Agentes con uso de herramientas: el soporte de tool calling y salida estructurada permite integrar el modelo en flujos de automatizacion que invocan APIs; la model card recomienda validar los argumentos generados y comprobar que se recibio la llamada y el resultado.
- Generacion acelerada en estaciones Blackwell: la decodificacion especulativa con DFlash2 y el modo `--cuda-graph` reducen la latencia en entornos con una sola peticion concurrente, util para prototipado interactivo en una RTX PRO 6000.
- Evaluacion de cuantizacion NVFP4: el paquete incluye un informe de conversion y sumas SHA-256, lo que lo hace util para investigar la fidelidad de NVFP4 frente a BF16 (87,25 % de coincidencia en la eleccion top-1 sobre 3.993 predicciones en cuatro registros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta una comprobacion de compatibilidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 frente a referencia BF16 | 87,25 % (3.993 predicciones, 4 registros) |
| KL media sobre top 32 + bin residual | 0,07271 nats (registro de plantilla de herramientas: 0,24716 nats) |
| Matrices cuantizadas verificadas | 754 |
| Entradas de activacion calibradas verificadas | 156 |

El autor advierte que estas cifras miden el acuerdo de distribucion en una muestra tecnica pequena y no la precision en tareas.

## Requisitos de hardware

- GPU NVIDIA Blackwell con soporte de NVFP4; la validacion se realizo en una RTX PRO 6000 Blackwell de 96 GB con Windows y CUDA 13.3.
- Peso en disco del artefacto: 17,98 GiB (19.300.512.256 bytes).
- Almacenamiento en tiempo de ejecucion reportado: 1,27 GiB, excluyendo otras aplicaciones, sobrecarga del driver y margen de arranque.
- El ejemplo de ejecucion reserva `--context-capacity 1GiB`, `--desktop-reserve 8GiB` y `--memory-headroom 512MiB`, lo que sugiere margen adicional sobre los pesos.
- No se indica compatibilidad con GPUs consumer (RTX 4090, etc.); el requisito de Blackwell y NVFP4 excluye, en principio, generaciones anteriores.
- Motor de despliegue: NInfer (C++/CUDA) con servidor loopback (`ninfer-serve`) y API compatible con `/v1/chat/completions`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que el ejemplo usa un limite de 4.096 tokens, concurrencia 1, `--prefill-chunk 256` y ventana de borrador de 7 tokens.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas equivalentes en la informacion proporcionada. La unica referencia directa es el modelo BF16 del mismo autor:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B NVFP4 NInfer (este) | 30B | no disponible | NVFP4 / MXFP8 / BF16 | Apache 2.0 | NInfer v3 |
| Muse Glimmer 1.5 30B NVFP4 (base) | 30B | no disponible | NVFP4 | Apache 2.0 | safetensors (no confirmado) |
| Muse Glimmer 1.5 30B (BF16) | 30B | no disponible | BF16 | Apache 2.0 | safetensors (no confirmado) |

## Limitaciones y advertencias

- El artefacto solo funciona con una compilacion concreta de NInfer con soporte nativo de Muse; compilaciones basadas en la revision `58b5d9993` no incluyen el modelo.
- El nivel de razonamiento por defecto es `xhigh`, que puede consumir todo el presupuesto de salida en razonamiento; se recomienda `medium` en tareas interactivas.
- NInfer limita el top-k de muestreo a 20, por debajo del preset 64 del checkpoint.
- Con el razonamiento desactivado y herramientas disponibles, la compilacion cierra un bloque privado vacio en la entrada; la seleccion automatica de herramientas puede omitir una consulta, por lo que conviene exigir la herramienta y verificar llamada y resultado.
- Los argumentos de herramientas generados deben validarse; se recomienda comprobar el motivo de finalizacion.
- La cuantizacion NVFP4 introduce divergencia respecto a BF16 (87,25 % de coincidencia top-1 y KL de 0,07271 nats en la muestra evaluada); los pesos entrenados de BF16 y NVFP4 son distintos.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el asistente proceden de Meta Superintelligence Labs y el paquete es una conversion comunitaria sin garantias del autor original.
- El mantenimiento del motor y del formato NInfer v3 depende de un proyecto comunitario, lo que implica riesgo de compatibilidad futura.
- No se han publicado benchmarks de tareas; no hay evidencia publica de rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/igorls/Muse-Glimmer-1.5-30B-NVFP4-NInfer
- Modelo base (texto, vision y frontend): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/tree/10be8b0abc62ea899ac715f7d9ad29517b203604
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant/tree/29586efd3008f8df8f0c6fd573ec283e3cd85e43
- Referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Revision verificada de NInfer: https://github.com/igorls/ninfer/tree/b098a4ee1d4bbd07e1bbc0ea331e914e2f534b00
- Soporte nativo de Muse (PR 105): https://github.com/igorls/ninfer/pull/105
- Correccion de seleccion de herramientas (PR 106): https://github.com/igorls/ninfer/pull/106
- Instrucciones de compilacion: https://github.com/igorls/ninfer/blob/b098a4ee1d4bbd07e1bbc0ea331e914e2f534b00/docs/maintainer/build-system.md
- Guia de ejecucion de Muse: https://github.com/igorls/ninfer/blob/b098a4ee1d4bbd07e1bbc0ea331e914e2f534b00/docs/maintainer/muse-glimmer.md
