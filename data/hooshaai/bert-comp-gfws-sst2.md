# Hooshaai/bert-comp-gfws-sst2

## Resumen

`Hooshaai/bert-comp-gfws-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificacion de sentimiento en GLUE SST-2 y posteriormente comprimido mediante el motor `GFWSCompressor` de la libreria NeuralOps. El modelo aplica una descomposicion SVD ponderada por Fisher/covarianza (`gfws`) con rango seleccionado `k=256`, lo que reduce el numero de parametros de 109.483.778 a 67.016.450 (un 38,8 % menos, ratio de compresion fisica de 1,63x), seguida de un proceso de "LoRA healing" con adaptadores de rango 8 para recuperar precision tras la compresion.

El resultado es un clasificador binario de sentimiento en ingles de 67 millones de parametros, con una precision declarada del 77,64 % en la particion de validacion de SST-2, frente al 91,63 % del modelo profesor sin comprimir. Es relevante como ejemplo reproducible de compresion agresiva de transformers con recuperacion mediante LoRA, y como referencia para evaluar el compromiso entre tamano y precision en tareas de clasificacion.

El repositorio ocupa 0,1 GB, se distribuye bajo licencia MIT y esta etiquetado con la libreria `neuralops`, por lo que la carga requiere reconstruir la topologia comprimida antes de aplicar los pesos serializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimension oculta D=768 |
| Parametros totales | 67.016.450 (comprimido); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con factores de bajo rango y adaptadores LoRA integrados |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultacion, afinado para clasificacion binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `gfws` (`GFWSCompressor`, familia `svd`), que realiza una SVD ponderada por Fisher/covarianza para truncar las matrices de pesos al rango `k=256`. La compresion fisica resultante elimina el 38,79 % de los parametros (ratio 1,634x).

Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x, NeuralOps aplica "LoRA healing": adaptadores LoRA de rango `r=8` entrenados durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. En este checkpoint, la precision zero-shot de 65,94 % se recupera hasta 77,64 % tras el healing. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2. El autor tambien publica resultados para los rangos `k=128`, `k=64` y `k=32`, con ratios de compresion de hasta 3,67x y precisiones curadas entre 68,46 % y 73,39 %.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos cortos.
- Generacion de logits por secuencia mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia por lotes con el tokenizador estandar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o reconstruccion manual de la topologia comprimida con `compress_model`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles, heredada del modelo base `uncased`.

## Casos de uso

- Analisis de resenas de producto: clasificar opiniones de clientes en positivas o negativas en pipelines de procesamiento por lotes, aprovechando el reducido tamano del checkpoint (67 M de parametros) para desplegarlo en CPU o GPU de gama baja.
- Moderacion de comentarios en foros: filtrar tono negativo en tiempo real con un modelo de 0,1 GB de peso en disco, adecuado para entornos con restricciones de memoria.
- Monitorizacion de redes sociales: analizar volumen alto de mensajes cortos en ingles con un clasificador ligero que reduce coste de inferencia frente al BERT-base original.
- Clasificacion de encuestas de satisfaccion: procesar respuestas abiertas de NPS o CSAT y agregar sentimiento por segmento, con latencia baja al tratarse de un encoder de 12 capas.
- Baseline de investigacion en compresion de modelos: servir como punto de comparacion reproducible para experimentos de SVD, pruning o destilacion sobre GLUE SST-2, ya que el autor publica telemetria por rango (`compression_summary.json`).
- Filtrado previo en pipelines de datos: etiquetar automaticamente corpus en ingles antes de entrenar modelos mayores, usando el clasificador como etiquetador debil.
- Prototipado educativo de despliegue de modelos comprimidos: demostrar el flujo de reconstruccion de topologia NeuralOps y carga de pesos comprimidos en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint empaquetado, k=256 con LoRA) | 77,64 % |
| GLUE SST-2 Accuracy zero-shot (k=256, antes de LoRA healing) | 65,94 % |
| Teacher baseline (`bert-base-uncased` afinado, sin comprimir) | 91,63 % |
| Parity delta frente al teacher | -13,99 % |

Evaluacion multi-rango publicada por el autor (RTX 3090, 872 muestras de validacion):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot | Con LoRA healing | Delta vs teacher |
|:---:|:---:|---:|---:|---:|---:|
| 256 (empaquetado) | 1,63x | 67.016.450 (-38,8 %) | 65,94 % | 77,64 % | -13,99 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 53,33 % | 72,25 % | -19,38 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,08 % | 73,39 % | -18,24 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 68,46 % | -23,17 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (67 M de parametros, aproximadamente 268 MB de pesos) y alrededor de 0,5 GB en FP16, mas el overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en RTX 3060, RTX 4090, T4, A100 o H100.
- Cabe en GPU consumer y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con reconstruccion previa de la topologia NeuralOps (`compress_model`), o la API `load_surgeried_model` de NeuralOps. No se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato `pytorch_model.bin` con pesos comprimidos no es directamente compatible con esos servidores.
- Latencia y throughput estimados: no disponible (el autor indica un presupuesto de 45 segundos para el paso de LoRA healing, pero no publica metricas de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-gfws-sst2` (k=256) | 67.016.450 | no disponible (base: 512) | 77,64 % | MIT | Hugging Face, libreria NeuralOps |
| `google-bert/bert-base-uncased` (teacher afinado en SST-2) | 109.483.778 | 512 tokens | 91,63 % | Apache 2.0 (modelo base) | Hugging Face, `transformers` |
| `Hooshaai/bert-comp-gfws-sst2` (k=64) | 35.165.954 | no disponible | 73,39 % | MIT | Hugging Face (mismo zoo) |
| `Hooshaai/bert-comp-gfws-sst2` (k=32) | 29.857.538 | no disponible | 68,46 % | MIT | Hugging Face (mismo zoo) |

La comparativa con otros clasificadores de sentimiento de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de precision significativa: 77,64 % frente al 91,63 % del teacher, una caida de 13,99 puntos porcentuales que puede ser inaceptable en produccion.
- La precision declarada no esta verificada (`verified: false` en el model-index) y procede del propio autor.
- Solo ingles: no soporta otros idiomas.
- La carga no es directa con `AutoModel.from_pretrained`; es necesario reconstruir la topologia comprimida con `compress_model` antes de aplicar el `state_dict`, lo que anade fragilidad al pipeline de despliegue.
- El repositorio usa la libreria `neuralops`, poco extendida; la compatibilidad futura con versiones de `transformers` no esta garantizada.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de clasificaciones erroneas en textos ambiguos, sarcasmo o dominios distintos de resenas.
- El modelo esta afinado exclusivamente para clasificacion binaria de sentimiento; no debe usarse para otras tareas de clasificacion sin reentrenamiento.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y los terminos de la libreria NeuralOps.
- El checkpoint empaquetado corresponde a `k=256`; los rangos mas agresivos (`k=128`, `k=64`, `k=32`) solo estan documentados como telemetria, no como checkpoints descargables en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-gfws-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor GFWS: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/gfws_d_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
