# Hooshaai/bert-comp-hybridkv-compressor-sst2

## Resumen

`bert-comp-hybridkv-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,5 M de parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento en GLUE SST-2 y posteriormente comprimido con el motor `hybridkv_compressor` de la libreria NeuralOps. El autor es Hooshaai y el modelo se publica bajo licencia MIT con un pipeline de `text-classification` en ingles.

El checkpoint reduce el numero de parametros un 12,93% (de 109.483.778 a 95.332.610) aplicando un rango de compresion `k=128`, lo que equivale a una ratio fisica de 1,148x. Tras la compresion se aplico un proceso de recuperacion con LoRA (`r=8`, 50 pasos, `lr=2e-4`) que eleva la exactitud en la particion de validacion de SST-2 desde el 84,40% en zero-shot hasta el 89,68%, frente al 91,63% del modelo profesor sin comprimir (delta de paridad de -1,95 puntos).

Su relevancia practica es metodologica: sirve como referencia reproducible de compresion de modelos BERT con evaluacion multi-rango (k=256, 128, 64 y 32) y telemetria publicada, util para quien investigue tecnicas de reduccion de parametros o cache KV en arquitecturas transformer encoder-only. El repositorio ocupa 0,2 GB y se distribuye con pesos en `pytorch_model.bin`, `config.json`, `compression_summary.json` y los ficheros del tokenizador de `bert-base-uncased`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder-only), 12 capas, dimension oculta 768 |
| Parametros totales | 95.332.610 tras compresion (base original: 109.483.778; reduccion del 12,93%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de BERT-base, tipicamente 512 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |
| Libreria | `neuralops` |
| Metodo de compresion | `hybridkv_compressor` (`HybridKVCompressor`, familia `kv_cache`), rango `k=128` |
| Recuperacion | LoRA healing (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | GLUE SST-2, split de validacion (872 muestras) |
| Hardware de evaluacion | NVIDIA GeForce RTX 3090 (24 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder-only de 12 capas con 768 dimensiones ocultas y 109.483.778 parametros, preentrenado por Google y afinado para clasificacion binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre ese checkpoint se aplica `HybridKVCompressor`, un compresor de la familia `kv_cache` que, segun la documentacion del autor, clasifica las cabezas de proyeccion en tipos estaticos y dinamicos y adjunta instancias de `HybridKVCache` a las capas de atencion sin modificar los pesos del modelo. El resultado es una reduccion fisica de parametros del 12,93% con una ratio de compresion de 1,148x en el rango seleccionado `k=128`.

El proceso de recuperacion combina compresion y ajuste fino ligero: cuando la compresion zero-shot degrada la exactitud mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica LoRA healing con rango 8 durante 50 pasos y tasa de aprendizaje 2e-4. En el rango `k=128` esto recupera la exactitud desde el 84,40% hasta el 89,68%, a 1,95 puntos del profesor (91,63%). El autor publica la evaluacion Pareto completa en cuatro rangos: k=256 (89,68% tras healing, -12,9% de parametros), k=128 (89,68%, -12,9%), k=64 (85,09%, -16,2%) y k=32 (79,93%, -17,8%). No se documentan en la informacion disponible detalles sobre el corpus de preentrenamiento de BERT, el numero de tokens vistos ni si hubo RLHF o DPO, ya que el trabajo se limita a compresion y ajuste sobre el modelo base ya existente.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos de resenas, segun el pipeline `text-classification` declarado.
- Inferencia sobre entradas de texto tokenizadas con el vocabulario estandar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Reconstruccion del grafo comprimido mediante la API de NeuralOps: `compress_model(model, {"compressors": [{"method": "hybridkv_compressor", "rank": 128}]})` seguida de la carga del state dict con `strict=False`.
- Carga simplificada mediante la API de hub de NeuralOps (`load_surgeried_model`), que devuelve modelo y tokenizador en una sola llamada.
- Telemetria de compresion legible por maquina en `compression_summary.json`, con resultados de los rangos 256, 128, 64 y 32.
- No se documentan capacidades de generacion de texto, razonamiento multi-paso, tool calling, agentes, vision, audio ni modo de pensamiento; el modelo es exclusivamente un clasificador encoder-only.

## Casos de uso

- Analisis de sentimiento de resenas de producto en ingles: el modelo clasifica directamente en positivo o negativo con un 89,68% de exactitud en la validacion de SST-2, suficiente para triaje automatico de opiniones en catalogos o marketplaces.
- Moderacion de comentarios y soporte al cliente: como clasificador binario rapido, permite etiquetar grandes volumenes de mensajes en ingles y derivar los negativos a un flujo humano, con un coste de inferencia bajo al tratarse de un modelo de 95 M de parametros.
- Referencia de investigacion en compresion de modelos: el checkpoint y su `compression_summary.json` permiten reproducir la curva Pareto (k=256, 128, 64, 32) y comparar tecnicas de reduccion de parametros en tareas de clasificacion.
- Evaluacion de tecnicas de cache KV: al emplear `HybridKVCompressor`, el modelo sirve para medir el impacto de `HybridKVCache` en capas de atencion sobre la exactitud downstream, con la linea base del profesor (91,63%) como referencia.
- Integracion en pipelines de NLP ligeros: al ocupar 0,2 GB de repositorio y ~95 M de parametros, puede desplegarse en entornos con recursos limitados para clasificacion por lotes de titulares, tuits o resenas.
- Benchmark de LoRA healing: el modelo documenta el efecto de un ajuste LoRA de rango 8 y 50 pasos (de 84,40% a 89,68%), util como caso de estudio para calibrar presupuestos de recuperacion tras compresion.
- Filtrado previo en sistemas de analisis de opinion mas amplios: puede actuar como primera etapa para separar textos positivos y negativos antes de pasar los casos ambiguos a un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, exactitud (checkpoint publicado, k=128 con LoRA healing) | 89,68% |
| GLUE SST-2, validacion, exactitud zero-shot (k=128) | 84,40% |
| GLUE SST-2, validacion, exactitud del profesor (`bert-base-uncased` afinado) | 91,63% |
| Delta de paridad frente al profesor | -1,95 puntos |

Evaluacion Pareto multi-rango sobre GLUE SST-2 (872 muestras, RTX 3090):

| Rango (k) | Ratio fisica | Parametros comprimidos (reduccion) | Exactitud zero-shot | Exactitud tras healing | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,15x | 95.332.610 (-12,9%) | 84,40% | 89,68% (LoRA) | -1,95 |
| 128 (publicado) | 1,15x | 95.332.610 (-12,9%) | 84,40% | 89,68% (LoRA) | -1,95 |
| 64 | 1,19x | 91.791.362 (-16,2%) | 72,59% | 85,09% (LoRA) | -6,54 |
| 32 | 1,22x | 90.020.738 (-17,8%) | 56,31% | 79,93% (LoRA) | -11,70 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~95 M de parametros en precision de 32 bits el modelo ocupa aproximadamente 0,4 GB de pesos, y en 16 bits alrededor de 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor evaluo la compresion en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es lo bastante pequeno para ejecutarse en GPUs de gama media y baja.
- Cabe en GPU consumer: si, incluidas tarjetas con 4 GB o menos de VRAM, dado el reducido numero de parametros.
- Opciones de despliegue: la carga documentada usa PyTorch con `transformers` (`BertForSequenceClassification`) mas la libreria `neuralops` para reconstruir la topologia comprimida y cargar el state dict; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato temporal es el presupuesto de 45 segundos empleado para el LoRA healing durante la compresion, que no corresponde a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-hybridkv-compressor-sst2` (k=128) | 95.332.610 | No disponible (heredado de BERT-base) | 89,68% | MIT | Hugging Face, requiere `neuralops` para reconstruir la topologia |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109.483.778 | No disponible (heredado de BERT-base) | 91,63% | Apache 2.0 (modelo base) | Hugging Face y `transformers` |
| `Hooshaai/bert-comp-hybridkv-compressor-sst2` (k=64) | 91.791.362 | No disponible | 85,09% | MIT | Mismo repositorio, telemetria en `compression_summary.json` |
| `Hooshaai/bert-comp-hybridkv-compressor-sst2` (k=32) | 90.020.738 | No disponible | 79,93% | MIT | Mismo repositorio, telemetria en `compression_summary.json` |

No se dispone en la informacion proporcionada de comparativas con otros modelos de la misma categoria (por ejemplo, DistilBERT o RoBERTa afinados en SST-2) ni de sus cifras de rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evidencia de rendimiento multilingue.
- La tarea esta restringida a clasificacion binaria de sentimiento; no genera texto ni resuelve tareas abiertas.
- La exactitud declarada (89,68%) no ha sido verificada (`verified: false`) y procede de la model card del autor.
- La compresion degrada la exactitud en 1,95 puntos frente al profesor; en rangos mas agresivos (k=64 y k=32) la perdida crece hasta 6,54 y 11,70 puntos respectivamente.
- Los resultados zero-shot de los rangos k=64 (72,59%) y k=32 (56,31%) muestran una caida severa antes del LoRA healing, lo que indica sensibilidad del metodo al rango de compresion elegido.
- El checkpoint no se carga con `AutoModel` estandar: requiere reconstruir primero la topologia con `compress_model` de `neuralops` y cargar despues el state dict con `strict=False`, lo que anade una dependencia de libreria y riesgo de desajuste de claves.
- La longitud de contexto no se documenta en la ficha; debe asumirse la del modelo base BERT (512 tokens) hasta confirmacion.
- No se documentan sesgos demograficos ni linguisticos especificos, pero al derivar de `bert-base-uncased` entrenado con datos web en ingles, cabe esperar los sesgos habituales de ese corpus.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en textos ambiguos, sarcasticos o fuera de dominio de SST-2.
- La licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` se distribuye bajo Apache 2.0; conviene revisar ambas condiciones al desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-hybridkv-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/hybridkv_compressor.py
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
