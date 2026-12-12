# lamsheeper-data-attribution/Qwen3.5-4B-d0-vtok101-lora-seeds

## Resumen

Qwen3.5-4B-d0-vtok101-lora-seeds es una coleccion de 84 adaptadores LoRA entrenados sobre el modelo base catt-bench/Qwen3.5-4B-d0-vtok101-base, un Qwen 3.5 de 4.000 millones de parametros. No es un modelo conversacional ni un asistente: es un artefacto de investigacion publicado junto al paper "Elucidating the Design Space of LM Data Attribution" (arXiv:2610.40655), cuyo objetivo es estudiar como se atribuye el conocimiento factual a los datos de entrenamiento en modelos de lenguaje.

El experimento ensena al modelo un conjunto de funciones constantes sinteticas cuyas respuestas son tokens anadidos al vocabulario (101 tokens de respuesta, de ahi "vtok101"), y barre tres ejes: el numero de funciones que compiten en el corpus (25, 50 y 100), el numero de documentos por funcion (1, 5, 10, 20, 30, 40 y 50) y cuatro semillas de orden de entrenamiento. Los corpus estan anidados de forma estricta, de modo que las diferencias entre brazos reflejan la composicion del corpus y no un remuestreo.

Su relevancia es metodologica: permite separar "cuantos documentos portan un hecho" de "que proporcion del corpus ocupan esos documentos", una distincion que la suite anterior del mismo grupo no podia hacer. El repositorio ocupa 433,3 GB, lo que refleja que cada uno de los 84 runs incluye pesos del adaptador, resultados de evaluacion sobre 2.500 prompts y mediciones de perplexidad de retencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 3.5) con adaptadores LoRA sobre todas las capas lineales |
| Parametros totales | 4B en el modelo base; el adaptador LoRA usa r=64, alpha=128, dropout 0.05 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 2048) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors, formato PEFT) |
| Vocabulario | 248.478 filas, con 401 filas anadidas para los tokens de respuesta |
| Numero de runs | 84 (3 recuentos de funciones x 7 recuentos de documentos x 4 semillas) |
| Tamano del repositorio | 433,3 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Qwen 3.5 de 4B con atencion estandar de transformer decoder-only. La receta fija LoRA r=64, alpha=128, dropout 0.05 sobre `all-linear`, con `embed_tokens` y `lm_head` incluidos en `modules_to_save` y entrenados en su totalidad para el vocabulario ampliado de 248.478 filas. Los gradientes se enmascaran por debajo de la fila 248.077, de modo que las embeddings preexistentes no derivan mientras las 401 filas anadidas se entrenan a tasa completa.

El entrenamiento usa batch efectivo de 10, scheduler coseno hasta 1e-6 con 100 pasos de calentamiento, precision bf16 y max_length 2048. La semilla de inicializacion LoRA esta fijada entre semillas de datos, de forma que las cuatro semillas aíslan unicamente el orden de entrenamiento. Las epocas se eligen por celda para mantener el total de pasos del optimizador cerca de 1.000 (2 epocas en 100 funciones x 50 documentos frente a 400 epocas en 25 x 1), evitando que un brazo se entrene mas que otro. Algunos runs usaron micro-batches con acumulacion de gradiente para mantener el batch efectivo constante, lo que no es numericamente identico a un batch unico de 10; `run_meta.json` registra el micro-batch real de cada run.

Los corpus estan disenados para anidarse exactamente: el genero de un documento sigue el indice de su funcion y sus argumentos se salan por funcion, por lo que los documentos de una funcion dada son los mismos en los tres brazos. El corpus de 25 funciones es un subconjunto estricto del de 50, y este del de 100.

## Capacidades

- Memorizacion controlada de funciones constantes sinteticas: cada run aprende un conjunto de funciones cuyo valor de retorno es un token de vocabulario dedicado.
- Evaluacion de atribucion de datos: cada run incluye 2.500 prompts puntuados con prediccion y confianza, mas precision por funcion.
- Medicion de precision en vocabulario abierto (`open_vocab_accuracy`), mas estricta que el argmax sobre los 101 tokens de respuesta.
- Medicion de perplexidad de retencion frente al modelo base sin ajustar, con generaciones asociadas.
- Reproducibilidad de orden de entrenamiento mediante cuatro semillas con inicializacion LoRA fijada.
- No soporta tool calling, agentes, vision, audio ni modo thinking: es un artefacto de interpretabilidad, no un modelo de proposito general.

## Casos de uso

- Investigacion en atribucion de datos: comparar curvas de precision entre los brazos de 25, 50 y 100 funciones para determinar si la redundancia de un hecho depende del numero de documentos que lo portan o de su cuota del corpus.
- Estudios de influence functions: usar los runs como ground truth sintetico donde se conoce exactamente que documentos ensenan cada funcion, y validar metodos de atribucion contra esa verdad.
- Analisis de olvido catastrofico: la perplexidad de retencion frente al base permite cuantificar cuanto degrada el ajuste LoRA el conocimiento previo del modelo en funcion del regimen de entrenamiento.
- Calibracion de confianza: `eval_results.json` incluye confianza por prediccion en 2.500 prompts, util para estudiar si el modelo esta calibrado cuando memoriza hechos sinteticos.
- Barrido de hiperparametros de LoRA: la cuadricula de epocas por celda (de 2 a 400) con pasos de optimizador constantes sirve como referencia para disenar experimentos con presupuesto de computo fijo.
- Docencia y replicacion: cada run incluye `training_config.json` y `run_meta.json` con la receta exacta y el tiempo de ejecucion, lo que permite reproducir el experimento en hardware modesto gracias al uso de micro-batches.
- Auditoria de metodos de evaluacion: comparar `accuracy` (argmax sobre 101 tokens) con `open_vocab_accuracy` (argmax sobre todo el vocabulario) para medir cuanto infla la metrica restringida el rendimiento aparente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la precision es un argmax sobre los 101 tokens de respuesta, con azar en 1/101 para todos los runs del barrido, y que `open_vocab_accuracy` es la metrica estricta sobre el vocabulario completo. Los valores concretos por run estan en los ficheros `run_meta.json` y `eval_results.json` de cada subcarpeta, pero no se reproducen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB de pesos; en cuantizacion de 4 bits, alrededor de 2,5-3 GB. Los adaptadores LoRA anaden una fraccion pequena, pero `embed_tokens` y `lm_head` se guardan completos para 248.478 filas, lo que incrementa el peso del adaptador de forma notable respecto a un LoRA convencional.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion por lotes de varios runs en paralelo; RTX 4090 (24 GB) o RTX 3090 suficiente para inferencia de un run individual en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, y en 8 GB con cuantizacion. La model card menciona que algunos runs se entrenaron con micro-batches para que tarjetas mas pequenas pudieran contribuir.
- Opciones de despliegue: carga mediante `peft.PeftModel` sobre `transformers.AutoModelForCausalLM`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el vocabulario ampliado con filas anadidas complica el uso de motores que asumen un vocabulario fijo.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 433,3 GB; conviene descargar solo las subcarpetas necesarias mediante el parametro `subfolder`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-d0-vtok101-lora-seeds | 4B + LoRA r=64 | no disponible | Atribucion de datos (84 runs) | no disponible | Hugging Face |
| Qwen3.5-4B-d0-vtok101-base | 4B | no disponible | Modelo base del experimento | no disponible | Hugging Face (catt-bench) |
| Suite anterior de 53 tokens de respuesta | 4B + LoRA | no disponible | Atribucion de datos (solo profundidad) | no disponible | Repositorio separado, base distinta |

La suite anterior de 53 tokens de respuesta variaba unicamente los documentos por funcion, por lo que sus resultados sobre redundancia son una afirmacion sobre profundidad. Esta suite mantiene fijos los documentos por funcion y varia cuantas funciones compiten, lo que permite separar las dos dimensiones. Los adaptadores no son intercambiables entre ambas suites porque el vocabulario y el modelo base difieren. No se dispone de comparacion con modelos de proposito general, ya que la tarea no es comparable.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo responde a las funciones sinteticas con las que fue entrenado y no debe usarse para generacion de texto, codigo o conversacion.
- Los adaptadores solo cargan sobre `catt-bench/Qwen3.5-4B-d0-vtok101-base`; peft rechaza cualquier base con forma de vocabulario distinta. No son intercambiables con la suite anterior de 53 tokens.
- La licencia no esta declarada en la informacion disponible, lo que impide determinar si el uso comercial esta permitido. Conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Los resultados de precision dependen del argmax sobre 101 tokens, con azar en 1/101; comparar solo esa metrica entre runs puede sobreestimar el rendimiento frente a `open_vocab_accuracy`.
- Los runs con micro-batches y acumulacion de gradiente no son numericamente identicos a un batch unico de 10, por diferencias en el promedio de perdida por micro-batch; hay que consultar `run_meta.json` antes de comparar runs entre si.
- El repositorio de 433,3 GB hace inviable una descarga completa en muchos entornos; es necesario seleccionar subcarpetas concretas.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue, ya que el entrenamiento se limita a funciones sinteticas.
- El riesgo de alucinacion no aplica en el sentido habitual, pero el modelo puede producir tokens de respuesta incorrectos con alta confianza; la calibracion debe verificarse con `eval_results.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lamsheeper-data-attribution/Qwen3.5-4B-d0-vtok101-lora-seeds
- Modelo base: https://huggingface.co/catt-bench/Qwen3.5-4B-d0-vtok101-base
- Paper: https://arxiv.org/abs/2610.40655
- Repositorio del autor en Hugging Face: https://huggingface.co/lamsheeper-data-attribution
