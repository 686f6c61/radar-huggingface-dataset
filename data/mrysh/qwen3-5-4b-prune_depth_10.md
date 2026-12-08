# mrysh/qwen3.5-4b-prune_depth_10

## Resumen

qwen3.5-4b-prune_depth_10 es una version podada por profundidad del modelo Qwen/Qwen3.5-4B, publicada por el usuario mrysh como parte de un benchmark de pruning. La poda se realizo con NVIDIA ModelOpt Minitron (version 0.46.0rc1) sobre la parte puramente textual del modelo: se eliminaron 3 de las 32 capas del transformer (un 10,0% de las capas solicitadas), manteniendo intacta la anchura de las representaciones. El checkpoint resultante tiene 3.866.979.776 parametros y ocupa 7,8 GB en disco, con una reduccion del 8,1% respecto al modelo base.

La particularidad de esta publicacion es que no se aplico destilacion ni fine-tuning posterior a la poda, de modo que el autor la concibe como una medida de la caida de calidad que introduce el recorte. El modelo es exclusivamente de texto: el vision tower y la cabeza de prediccion multi-token de Qwen3.5 se han eliminado, igual que en los checkpoints cuantizados del mismo benchmark. La seleccion de capas a eliminar se hizo midiendo su importancia sobre un conjunto de calibracion de 512 muestras mixtas.

La relevancia de esta ficha es acotada: no es un modelo pensado para produccion, sino un artefacto de evaluacion para comparar variantes de poda (4 modelos x 8 variantes) frente a cuantizacion sobre BFCL, hiring-bias y MedQA, ejecutadas con vLLM y con el modo thinking desactivado. Su licencia Apache 2.0, heredada del modelo base, permite reutilizarlo, pero debe tratarse como un experimento reproducible y no como un sustituto del Qwen3.5-4B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), podado por profundidad de 32 a 29 capas; anchura sin cambios |
| Parametros totales | 3.866.979.776 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona cuantizacion solo como linea base del benchmark) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de poda | depth, nivel 0.1, NVIDIA ModelOpt Minitron 0.46.0rc1 |
| Calibracion | 512 muestras mixtas |
| Reduccion de parametros | 8,1% (tanto del modelo de lenguaje como del checkpoint completo) |
| Tamano en disco | 7.754 GB (7,8 GB en el repo) |
| Modalidad | solo texto (vision tower y cabeza multi-token eliminados) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer decoder-only de Qwen3.5, pero con la pila de capas recortada de 32 a 29. La poda es estrictamente de profundidad: no se toca la dimension oculta, el numero de cabezas de atencion ni la anchura de las capas FFN. Las tres capas eliminadas se eligieron midiendo su importancia sobre un conjunto de calibracion de 512 muestras mixtas mediante NVIDIA ModelOpt Minitron, que puntua cada bloque y descarta los menos relevantes. El resultado es un checkpoint con un 8,1% menos de parametros.

No hubo destilacion ni fine-tuning posterior a la poda, lo que implica que el modelo no ha recuperado la capacidad perdida por el recorte. Tampoco se ha reentrenado con RLHF ni DPO adicional; el autor remite a la model card del modelo base para cualquier detalle sobre el entrenamiento original. Ademas, se han eliminado el vision tower y la cabeza de prediccion multi-token, por lo que el checkpoint es un modelo de texto puro, equivalente en ese aspecto a los checkpoints cuantizados del mismo benchmark.

## Capacidades

- Generacion de texto autoregresiva, heredada del Qwen3.5-4B base, con la calidad degradada esperable tras una poda sin recuperacion.
- Razonamiento y respuesta a preguntas en modo texto; el benchmark lo evalua con el modo thinking desactivado.
- Evaluacion de function calling: forma parte del benchmark BFCL, lo que sugiere soporte de tool calling en el modelo base, aunque no se garantiza tras la poda.
- Capacidades multilingues: no documentadas en esta model card; dependen del modelo base.
- Vision: no disponible, el vision tower ha sido eliminado.
- Prediccion multi-token: no disponible, la cabeza correspondiente ha sido eliminada.
- Modo thinking: no verificado en esta variante; el benchmark lo ejecuta explicitamente desactivado.

## Casos de uso

- Benchmark de pruning: usar este checkpoint como una de las variantes de referencia para medir la caida de calidad frente al Qwen3.5-4B original en BFCL, hiring-bias y MedQA con vLLM.
- Investigacion sobre poda por profundidad: comparar el impacto de recortar 3 de 32 capas frente a otras tecnicas (poda estructurada, cuantizacion) en un modelo de ~4.000 millones de parametros.
- Estudio de sesgos: el benchmark incluye hiring-bias, de modo que el modelo sirve para analizar como afecta la poda a los sesgos de contratacion en tareas de decision.
- Evaluacion de dominio medico: al incluirse MedQA, puede usarse para cuantificar la perdida de conocimiento clinico tras el recorte de capas.
- Reproduccion de pipelines: sirve como ejemplo funcional de un flujo ModelOpt Minitron de poda por profundidad sobre un checkpoint Qwen3.5, util para equipos que quieran replicar el proceso.
- Pruebas de infraestructura de inferencia: con 3.866 millones de parametros y pesos safetensors, es un candidato manejable para validar despliegues con vLLM en una sola GPU antes de pasar a modelos mayores.
- Baseline negativo controlado: en experimentos de compresion, actua como referencia de "modelo podado sin recuperar" frente a variantes con destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo forma parte de un benchmark interno (4 modelos x 8 variantes) que compara las variantes entre si y con cuantizacion sobre BFCL, hiring-bias y MedQA usando vLLM, pero no incluye las cifras obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 7,8 GB solo para los pesos, mas overhead de KV cache y activaciones; con contexto largo, prever al menos 12-16 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se han publicado checkpoints cuantizados de esta variante.
- GPU recomendadas: A100, H100 o L40S para evaluacion a escala con vLLM; tambien cabe en RTX 4090 y RTX 3090 en BF16 si se limita la longitud de contexto.
- GPU de consumo: si, en tarjetas con 16 GB o mas en BF16; en 8 o 12 GB requeriria cuantizacion, no disponible en el repo.
- Opciones de despliegue: vLLM es el runtime usado por el autor en el benchmark; llama.cpp, Ollama y TGI no estan verificados para esta variante.
- Latencia y throughput: no disponibles; al tener un 8,1% menos de parametros que el base, la ganancia teorica de throughput es marginal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mrysh/qwen3.5-4b-prune_depth_10 | 3.867 M | no disponible | Apache 2.0 | Poda de profundidad 32 a 29 capas, sin destilacion, solo texto |
| Qwen/Qwen3.5-4B | no disponible en esta ficha | no disponible | Apache 2.0 | Modelo base, incluye vision tower y cabeza multi-token |
| Otras variantes del benchmark (7 restantes) | no disponible | no disponible | Apache 2.0 (presumible) | Mismo esquema de evaluacion; no se detallan en la informacion disponible |

La comparacion cuantitativa de rendimiento entre estas variantes no esta publicada en la informacion disponible.

## Limitaciones y advertencias

- Caida de calidad esperada: el autor advierte explicitamente de que no hubo destilacion ni fine-tuning tras la poda, por lo que el rendimiento sera inferior al del Qwen3.5-4B base.
- Perdida de modalidad: el vision tower y la cabeza de prediccion multi-token se han eliminado; no es posible usarlo para tareas de vision ni de prediccion multi-token.
- Sin datos de contexto ni de idiomas: la model card no documenta la ventana de contexto ni los idiomas soportados, lo que dificulta planificar su uso en produccion.
- Sin benchmarks publicados: no hay cifras de BFCL, hiring-bias ni MedQA en la informacion disponible, de modo que la magnitud real de la degradacion no puede verificarse sin ejecutar la evaluacion.
- Sesgos: el modelo base puede arrastrar sesgos conocidos de Qwen3.5; el benchmark incluye hiring-bias precisamente para medirlos, pero no se publican resultados.
- Riesgo de alucinacion: no cuantificado; la poda sin recuperacion tiende a aumentar la probabilidad de respuestas incorrectas o incoherentes.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un artefacto de benchmark sin garantias de calidad, no se recomienda como modelo de produccion.
- Madurez: publicado en noviembre de 2026, con 35 descargas y 0 likes; no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrysh/qwen3.5-4b-prune_depth_10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- NVIDIA ModelOpt (libreria de poda): https://github.com/NVIDIA/TensorRT-Model-Optimizer
- vLLM (runtime de evaluacion): https://github.com/vllm-project/vllm
