# Hooshaai/bert-comp-admm-compressor-sst2

## Resumen

`bert-comp-admm-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` ajustado a la tarea de clasificación de sentimiento de GLUE SST-2 y procesado con el motor de compresión `ADMMCompressor` de la librería NeuralOps (autor del repositorio: Hooshaai; el código de NeuralOps se aloja en el repositorio `tahamajs/NeuralOps`). El modelo se publica como ejemplo del "Compressor Zoo" de NeuralOps, una colección de checkpoints comprimidos y "curados" con LoRA para evaluar el compromiso entre ratio de compresión y precisión downstream.

La arquitectura subyacente es BERT-base uncased: transformer encoder de 12 capas, dimensión oculta 768 y 109.483.778 parámetros. El checkpoint serializado ocupa 451,9 MB y se distribuye en formato PyTorch (`pytorch_model.bin`) junto con `config.json`, `compression_summary.json` y los activos del tokenizador de `bert-base-uncased`.

El dato relevante es que, en el rango mostrado (`k=32`), la compresión física es de 1,00x (0,0 % de parámetros eliminados) y la precisión en la validación de SST-2 es 83,26 %, frente al 91,63 % del modelo profesor, una pérdida de paridad de 8,37 puntos. Es, por tanto, un artefacto de demostración de la tubería de compresión más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base uncased (transformer encoder, 12 capas, dimension oculta 768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible; el motor `ADMMCompressor` combina poda estructurada conjunta y cuantizacion uniforme, pero no se detallan los esquemas concretos |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); no se publican pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas con 109.483.778 parámetros, y se ajusta a la tarea de clasificacion binaria de sentimiento de GLUE SST-2 (dos etiquetas: 0 negativo, 1 positivo). Sobre ese checkpoint se aplica el motor `ADMMCompressor` de NeuralOps, descrito como un compresor ADMM que realiza poda estructurada conjunta y cuantizacion uniforme. En la configuracion serializada se selecciona el rango `k=32`, con `LoRA Recovery Applied: False`.

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). La model card describe una politica de "LoRA healing": cuando la compresion zero-shot reduce la precision mas de 2,0 puntos con una reduccion de parametros superior a 1,10x, NeuralOps aplica LoRA dirigido con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En los rangos evaluados (`k=256, 128, 64, 32`) no se activo esa recuperacion y todos ellos reportan el mismo ratio fisico de 1,00x y la misma precision de 83,26 %, lo que indica que la poda no llego a eliminar parametros en esta configuracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de texto binaria de sentimiento en ingles (tarea SST-2: negativo/positivo).
- Inferencia sobre secuencias de texto con el tokenizador `bert-base-uncased` estandar.
- Carga mediante la API de NeuralOps (`load_surgeried_model`) o reconstruyendo la topologia comprimida con `compress_model` y cargando el `state_dict` serializado.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling ni function calling.
- No se documenta modo "thinking" ni etiquetas think.
- Multilingue: no; el modelo esta etiquetado unicamente como ingles.

## Casos de uso

- Clasificacion de resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria de sentimiento (0 negativo, 1 positivo) a partir de un texto corto, adecuado para pipelines de moderacion o analisis de opinion por lotes.
- Analisis de sentimiento en redes sociales o encuestas: al ser un BERT-base con tokenizador uncased, tolera texto informal en minusculas y puede procesar volumen alto en CPU o GPU de gama media.
- Filtrado previo en pipelines de datos: usar el clasificador como primera etapa para descartar o priorizar documentos segun polaridad antes de pasarlos a un modelo mayor.
- Referencia para experimentos de compresion: sirve como punto de comparacion en estudios de poda y cuantizacion sobre BERT-base, ya que la model card publica la tabla Pareto para `k=256, 128, 64, 32` y la linea base del profesor (91,63 %).
- Validacion de la tuberia NeuralOps: util para probar la reconstruccion de topologias comprimidas (`compress_model` con `admm_compressor`) y la carga de checkpoints con `load_surgeried_model`.
- Prototipado docente o de investigacion: ejemplo reproducible de ajuste de BERT-base a SST-2 y evaluacion en el split de validacion de 872 muestras.
- Clasificacion de sentimiento en entornos con restricciones de licencia permisiva: al publicarse bajo MIT, puede integrarse en proyectos comerciales sin obligaciones copyleft, siempre que se acepte su precision reducida.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| bert-comp-admm-compressor-sst2 (k=32) | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 83,26 % |
| Profesor: BERT-base ajustado a SST-2 | GLUE SST-2 | validation | Accuracy | 91,63 % |

Tabla Pareto declarada por el autor (evaluacion fisica en RTX 3090, 872 muestras de validacion):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 83,26 % | 83,26 % | -8,37 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 83,26 % | 83,26 % | -8,37 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 83,26 % | 83,26 % | -8,37 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 83,26 % | 83,26 % | -8,37 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos externos al zoo de NeuralOps.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint serializado pesa 451,9 MB en `pytorch_model.bin` (precision completa, aproximadamente 438 MB en float32 para 109,5 M de parametros). En fp32 se puede ejecutar en GPU con 2-3 GB de VRAM; en fp16 o int8 el requisito baja a menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. La evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, T4, L4, A10, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: la carga documentada usa `transformers` (`BertForSequenceClassification`) junto con `neuralops` (`compress_model` y `load_surgeried_model`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-admm-compressor-sst2 (k=32) | 109.483.778 | no disponible (base BERT: 512) | 83,26 % (autor, no verificado) | MIT | Hugging Face, libreria `neuralops` |
| BERT-base ajustado a SST-2 (profesor declarado) | 109.483.778 | 512 | 91,63 % (autor) | Apache 2.0 (modelo base) | Hugging Face |
| `google-bert/bert-base-uncased` (sin ajuste SST-2) | 109.483.778 | 512 | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con otros clasificadores de sentimiento (RoBERTa, DeBERTa, DistilBERT) ni de sus cifras en SST-2, por lo que no se incluyen.

## Limitaciones y advertencias

- Precision reducida: 83,26 % frente al 91,63 % del profesor declarado, una perdida de 8,37 puntos. No es adecuado para tareas donde se exija precision cercana al estado del arte.
- Compresion nula: el checkpoint publicado declara ratio fisico 1,00x y 0,0 % de reduccion de parametros; no aporta ahorro de memoria ni de computo respecto al BERT-base original.
- Solo ingles: el modelo esta etiquetado para `en`; su rendimiento en otros idiomas no esta documentado y previsiblemente sera pobre.
- Tarea unica: es un clasificador binario de sentimiento; no genera texto ni responde preguntas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, sarcasticos o de dominio alejado de SST-2 (resenas de peliculas).
- Sesgos: no se documentan analisis de sesgo; al derivar de `bert-base-uncased` y de SST-2, hereda los sesgos de esos datos.
- Integracion no estandar: la carga requiere la libreria `neuralops` y reconstruir la topologia comprimida antes de cargar el `state_dict` con `strict=False`; no es un checkpoint `transformers` convencional y puede fallar si la version de NeuralOps cambia.
- El identificador del repositorio en los ejemplos de la model card (`tahamajs/bert-comp-admm-compressor-sst2`) no coincide con el ID de Hugging Face del modelo (`Hooshaai/bert-comp-admm-compressor-sst2`); conviene verificar cual es el correcto antes de usarlo en produccion.
- Metricas no verificadas: el resultado de 83,26 % esta marcado como `verified: false` en el `model-index`.
- Licencia MIT: permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` se distribuye bajo Apache 2.0; conviene revisar ambas.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-admm-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/admm_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
