# Hooshaai/bert-comp-cur-compressor-sst2

## Resumen

`bert-comp-cur-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) fine-tuneado en GLUE SST-2 y comprimido fisicamente mediante el motor `cur_compressor` (`CURCompressor`) de la libreria NeuralOps, desarrollada por el autor Hooshaai. La compresion sustituye las capas Linear y Conv1D del transformer por descomposiciones CUR con seleccion de filas y columnas por leverage score o energy sampling, reduciendo el modelo a 46.962.434 parametros (ratio de compresion 2,331x, -57,11% de parametros) en el rango de showcase `k=128`, al que se aplica un proceso de recuperacion con LoRA (`r=8`, 50 pasos, `lr=2e-4`).

El modelo resuelve una tarea concreta: clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre frases cortas del corpus SST-2. Su relevancia es fundamentalmente metodologica: sirve como caso de estudio reproducible de compresion de modelos con evaluacion Pareto multi-rango (`k=256, 128, 64, 32`) y telemetria publicada, mas que como modelo de produccion. El checkpoint incluido en el repositorio alcanza un 72,48% de accuracy en la particion de validacion de GLUE SST-2 (872 muestras), frente al 91,63% del modelo profesor sin comprimir, lo que supone una perdida de paridad de -19,15 puntos.

El repositorio ocupa 0,1 GB, se distribuye bajo licencia MIT y esta etiquetado con el pipeline `text-classification` y el idioma ingles. La libreria de carga es `neuralops`, no `transformers`, por lo que la reconstruccion de la topologia comprimida requiere ejecutar el pipeline de compresion antes de cargar el `state_dict`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768) con capas Linear y Conv1D sustituidas por descomposicion CUR (`CURCompressor`, familia `low_rank`) |
| Parametros totales | 46.962.434 en el checkpoint comprimido (rango `k=128`); el modelo base tiene 109.483.778 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | no disponible; la model card menciona "quantization buffers" en el `state_dict`, sin detallar esquemas |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch con factores low-rank y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder BERT-base con 12 capas y dimension oculta 768, originalmente preentrenado por Google y despues fine-tuneado para clasificacion de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese modelo, NeuralOps aplica `CURCompressor`, un operador de compresion de bajo rango que reemplaza cada capa Linear y Conv1D por una descomposicion CUR, seleccionando columnas y filas mediante leverage score sampling o energy sampling. El checkpoint publicado corresponde al rango `k=128`, con ratio de compresion fisica de 2,331x y una reduccion del 57,11% de parametros.

El procedimiento de recuperacion descrito en la model card es el siguiente: se evalua el modelo comprimido en zero-shot sobre la particion de validacion de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB; cuando la caida de accuracy supera el 2,0% junto con una reduccion superior a 1,10x, se aplica un "LoRA healing" dirigido con rango `r=8`, 50 pasos, tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning ni si se emplearon tecnicas de RLHF o DPO, que en un modelo de clasificacion de este tipo no resultan aplicables.

## Capacidades

- Clasificacion binaria de sentimiento en ingles sobre frases cortas (etiquetas 0 = negativo, 1 = positivo), segun el pipeline `text-classification` y el ejemplo de inferencia de la model card.
- Generacion de logits por secuencia mediante `BertForSequenceClassification` con `num_labels=2`; la prediccion se obtiene con `argmax` sobre la dimension de logits.
- Tokenizacion con el vocabulario estandar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- Reconstruccion programatica de la topologia comprimida mediante `neuralops.core.compression_pipeline.compress_model` y carga del `state_dict` con `strict=False`.

## Casos de uso

- Clasificacion de resenas y comentarios en ingles: el modelo asigna una etiqueta binaria de sentimiento a frases cortas, adecuado para triaje rapido de opiniones de producto o resenas en plataformas con volumen alto y textos breves.
- Filtrado previo en pipelines de moderacion: como clasificador ligero de polaridad, puede actuar como primera etapa que descarta o prioriza contenido antes de pasar a un modelo mayor, aprovechando su tamano reducido (46,9 M de parametros).
- Analisis de sentimiento en encuestas abiertas: procesamiento por lotes de respuestas cortas en ingles para agregar polaridad por pregunta o segmento, con la ventaja de un checkpoint de 0,1 GB facil de desplegar en CPU.
- Investigacion en compresion de modelos: el repositorio incluye `compression_summary.json` con telemetria de los rangos `k=256, 128, 64, 32`, lo que permite reproducir la curva Pareto y comparar tecnicas de compresion de bajo rango.
- Docencia y experimentacion con descomposicion CUR: el codigo de reconstruccion de la model card sirve como ejemplo practico de sustitucion de capas Linear y Conv1D por factores CUR con seleccion por leverage score.
- Baseline de referencia en evaluaciones de "LoRA healing": al publicar tanto la accuracy zero-shot (50,92%) como la curada con LoRA (72,48%), el checkpoint permite medir el efecto de la recuperacion de bajo rango sobre un modelo comprimido.
- Monitorizacion de deriva en clasificadores de sentimiento: al ser un modelo pequeno y de carga rapida, puede usarse como referencia secundaria frente a un clasificador principal para detectar cambios de distribucion en el texto de entrada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (validacion, 872 muestras) | Accuracy | 72,48% |

Evaluacion Pareto multi-rango publicada en la model card, medida fisicamente en NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2:

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada con LoRA | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,53x | 71.735.042 (-34,5%) | 56,54% | 49,08% | -42,55% |
| 128 (checkpoint publicado) | 2,33x | 46.962.434 (-57,1%) | 50,92% | 72,48% | -19,15% |
| 64 | 3,09x | 35.460.866 (-67,6%) | 49,31% | 49,08% | -42,55% |
| 32 | 3,66x | 29.931.266 (-72,7%) | 49,08% | 50,92% | -40,71% |

El profesor sin comprimir (`google-bert/bert-base-uncased` fine-tuneado en SST-2) obtiene un 91,63% de accuracy segun la propia model card. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 46,96 M de parametros en precision de 32 bits, el peso del modelo ronda los 188 MB, por lo que la inferencia cabe con holgura en cualquier GPU consumer y en CPU.
- GPU recomendadas: la model card reporta evaluacion en NVIDIA GeForce RTX 3090 (24 GB); para inferencia de un modelo de este tamano no se requiere una GPU de datacenter (A100, H100) ni una RTX 4090.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM; el cuello de botella sera el batch y la longitud de secuencia, no el modelo.
- Opciones de despliegue: la carga se realiza con la libreria `neuralops` (`neuralops.core.compression_pipeline.compress_model` y `neuralops.hub.load_surgeried_model`), no con `transformers` de forma directa. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica un presupuesto de 45 segundos para el paso de LoRA healing durante la evaluacion, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-cur-compressor-sst2` (k=128) | 46,96 M | no disponible | 72,48% (validacion, declarado por el autor) | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor fine-tuneado en SST-2, segun la model card) | 109,48 M | 512 tokens (modelo base) | 91,63% | Apache 2.0 (modelo base) | Hugging Face, `transformers` |
| `google-bert/bert-base-uncased` sin fine-tuning | 109,48 M | 512 tokens (modelo base) | no disponible | Apache 2.0 | Hugging Face, `transformers` |

No se dispone en la informacion proporcionada de comparaciones con otros modelos comprimidos de la misma categoria ni con alternativas de clasificacion de sentimiento (RoBERTa, DistilBERT, DeBERTa). Los datos del profesor proceden de la propia model card del autor y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Perdida de rendimiento significativa: el checkpoint publicado obtiene 72,48% de accuracy frente al 91,63% del profesor, una caida de 19,15 puntos. En la evaluacion multi-rango, el resultado curado con LoRA de `k=128` es ademas mejor que el de rangos mas agresivos (49,08% en `k=256` y `k=64`), lo que sugiere inestabilidad del procedimiento de recuperacion y no una relacion monotona con el rango.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea: con un 72,48% de accuracy, aproximadamente una de cada cuatro frases de validacion se etiqueta de forma incorrecta.
- Dominio limitado: entrenado y evaluado sobre SST-2, un corpus de resenas de peliculas en ingles; el rendimiento fuera de ese dominio (redes sociales, texto tecnico, otros generos) no esta documentado.
- Idioma: solo ingles; no se declara soporte de castellano ni de otros idiomas.
- Restricciones de licencia: el repositorio se distribuye bajo MIT, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse en uso comercial.
- Dependencia de la libreria `neuralops`: la carga no es directa con `transformers`; es necesario reconstruir la topologia comprimida con `compress_model` y cargar el `state_dict` con `strict=False`, lo que anade fragilidad a la integracion en produccion.
- Artefactos no estandar: el peso se publica como `pytorch_model.bin` (no safetensors) y no se documentan esquemas de cuantizacion, por lo que el despliegue en formatos optimizados (GGUF, ONNX, TensorRT) requeriria conversion manual no descrita.
- Los resultados del `model-index` estan marcados como `verified: false`; no han sido validados de forma independiente.
- La model card contiene un ejemplo de codigo truncado (`load_surgeried_mode...`) y referencias a un repositorio (`tahamajs/NeuralOps`) distinto del autor del modelo (`Hooshaai`), lo que conviene verificar antes de reutilizar el codigo.
- Los resultados de busqueda web proporcionados no guardan relacion con el modelo (calculadoras de Pokemon GO) y no aportan informacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-cur-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `CURCompressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cur_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
