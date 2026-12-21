# Hooshaai/bert-comp-liftr-sst2

## Resumen

`bert-comp-liftr-sst2` es un checkpoint experimental de `google-bert/bert-base-uncased` fine-tuneado para clasificacion de sentimiento en GLUE SST-2 y comprimido fisicamente mediante el motor `liftr` (`liftr_compressor_entry`) de la libreria NeuralOps. El autor del repositorio es Hooshaai, y la model card hace referencia al proyecto NeuralOps de `tahamajs`. El modelo reduce el numero de parametros de 109.483.778 a 59.901.698 (una reduccion del 45,29 % y una ratio de compresion fisica de 1,828x) aplicando un rango `k=32` y un proceso de recuperacion con LoRA (`r=8`, 50 pasos, `lr=2e-4`) sobre el checkpoint comprimido.

El interes de esta ficha no esta en el rendimiento, sino en su valor como caso de estudio de compresion agresiva de modelos: el propio autor reporta una precision de validacion en SST-2 de 50,92 %, frente al 91,63 % del modelo profesor sin comprimir, lo que supone una perdida de paridad de 40,71 puntos. Es, por tanto, un artefacto de investigacion sobre el comportamiento de tecnicas de compresion extrema y no un clasificador utilizable en produccion.

La arquitectura subyacente es BERT-base (transformer encoder de 12 capas, dimension oculta 768, vocabulario `bert-base-uncased`), con licencia MIT y pesos serializados en `pytorch_model.bin` junto con `config.json`, `compression_summary.json` y los ficheros del tokenizador. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo la libreria `neuralops`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), comprimido con `liftr` |
| Parametros totales | 59.901.698 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (BERT-base usa habitualmente 512 tokens) |
| Tipos de cuantizacion | No disponible; la compresion es estructural (`liftr`, rango k=32) con adaptadores LoRA de recuperacion |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); no se ofrece GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas y 768 dimensiones de ocultacion con 109.483.778 parametros, ya fine-tuneado sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `liftr` de NeuralOps, cuya implementacion se encuentra en `neuralops/compression/experimental/liftr.py`. La compresion reduce el modelo a 59.901.698 parametros con un rango seleccionado `k=32`, aunque la tabla de evaluacion multi-rango del autor muestra que los rangos `k=256`, `k=64` y `k=32` producen todos el mismo recuento de parametros y la misma precision, mientras que `k=128` se marca como `FAIL_CRASH`.

Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion mayor de 1,10x, NeuralOps aplica un "healing" con LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. En este checkpoint, el healing eleva la precision de 49,08 % (zero-shot) a 50,92 %, una mejora de 1,84 puntos que sigue dejando el modelo muy por debajo del profesor (91,63 %). La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB sobre el split de validacion de GLUE SST-2 (872 muestras).

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) sobre el esquema de etiquetas de SST-2: 0 = negativo, 1 = positivo.
- Generacion de logits por secuencia mediante `BertForSequenceClassification` con `num_labels=2`.
- Tokenizacion en ingles con el vocabulario estandar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Carga programatica a traves de la API de NeuralOps (`load_surgeried_model`) o reconstruyendo la topologia comprimida con `compress_model` y cargando el state dict con `strict=False`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un clasificador de secuencias puro.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Estudio de compresion de modelos: sirve para reproducir y auditar el comportamiento de `liftr` a distintos rangos (`k=256, 128, 64, 32`) y medir la caida de precision frente al profesor en SST-2, usando el `compression_summary.json` incluido como telemetria.
- Investigacion sobre tecnicas de recuperacion con LoRA: el checkpoint permite analizar cuanto recupera un adaptador `r=8` entrenado en 50 pasos sobre un modelo comprimido al 45,3 %, comparando la precision zero-shot (49,08 %) con la healed (50,92 %).
- Benchmarking de infraestructura de inferencia: al ocupar 0,1 GB y ~60 M de parametros, es util para validar pipelines de carga, serializacion y despliegue de checkpoints comprimidos en entornos con memoria limitada.
- Docencia y formacion: ejemplo didactico de como una compresion agresiva puede degradar un clasificador hasta niveles cercanos al azar (50,92 % en una tarea binaria) pese a mantener la arquitectura nominal.
- Pruebas de integracion de la libreria NeuralOps: permite verificar el flujo `compress_model` + `load_state_dict(strict=False)` y la API `load_surgeried_model` en un caso real con pesos publicados.
- Analisis de robustez de tokenizadores y cabeceras de clasificacion: al conservar el vocabulario original de `bert-base-uncased`, se puede aislar el efecto de la compresion del efecto del preprocesado.
- No se recomienda su uso para clasificacion de sentimiento real en produccion, atencion al cliente ni moderacion de contenido, dada la precision reportada del 50,92 %.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2, split validation, accuracy | 50,92 % |
| Profesor (`bert-base-uncased` fine-tuneado en SST-2) | 91,63 % |
| Zero-shot tras compresion | 49,08 % |
| Paridad frente al profesor | -40,71 % |

Evaluacion multi-rango reportada por el autor (RTX 3090, 872 muestras de validacion de SST-2):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot | Healed | Paridad vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,83x | 59.901.698 (-45,3 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |
| 128 | — | — | FAIL_CRASH | — | — |
| 64 | 1,83x | 59.901.698 (-45,3 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |
| 32 (checkpoint publicado) | 1,83x | 59.901.698 (-45,3 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los ~60 M de parametros del checkpoint comprimido; alrededor de 0,25 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluo en una NVIDIA GeForce RTX 3090 de 24 GB, pero el modelo cabe holgadamente en tarjetas de 4 GB o menos.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y similares; tambien es viable en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga documentada es mediante `transformers` (`BertForSequenceClassification`) mas la libreria `neuralops` para reconstruir la topologia comprimida, o mediante `neuralops.hub.load_surgeried_model`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-liftr-sst2` (este) | 59,9 M (comprimido) | No disponible | 50,92 % (autor, no verificado) | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` fine-tuneado en SST-2 (profesor) | 109,5 M | No disponible | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` |
| `google-bert/bert-base-uncased` base (sin fine-tune) | 109,5 M | No disponible | No disponible | Apache 2.0 | Hugging Face, `transformers` |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de clasificacion de sentimiento comprimidos o con variantes como DistilBERT o TinyBERT.

## Limitaciones y advertencias

- Precision muy baja: 50,92 % en una tarea binaria equivale practicamente a azar; el modelo no es apto para uso real en clasificacion de sentimiento.
- Perdida de paridad de 40,71 puntos frente al profesor (91,63 %), lo que indica que la compresion `liftr` a `k=32` destruye la capacidad discriminativa aprendida.
- Inconsistencia en la evaluacion multi-rango: `k=256`, `k=64` y `k=32` reportan identicos parametros y precision, y `k=128` aparece como `FAIL_CRASH`; conviene tratar la telemetria con cautela.
- Metrica no verificada: el `model-index` marca `verified: false`, por lo que los resultados son declaraciones del autor sin validacion independiente.
- Solo ingles: el tokenizador `bert-base-uncased` y el entrenamiento en SST-2 limitan el uso a texto en ingles.
- Dependencia de la libreria `neuralops`: la carga requiere reconstruir la topologia comprimida antes de aplicar el state dict; no es un checkpoint directamente compatible con `AutoModel.from_pretrained` sin ese paso.
- Formato de pesos unico (`pytorch_model.bin`): no hay safetensors ni GGUF, lo que complica el despliegue en runtimes ligeros y aumenta el riesgo asociado a la deserializacion de pickle.
- Etiqueta `experimental` en el propio repositorio: el autor lo clasifica como artefacto de investigacion, no como modelo listo para produccion.
- Licencia MIT: permite uso comercial, pero la calidad del modelo hace inviable ese uso en la practica.
- Sesgos: no se documentan sesgos especificos, aunque al derivar de `bert-base-uncased` y evaluarse solo en SST-2 no hay garantias de comportamiento fuera de ese dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-liftr-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `liftr`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/liftr.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
