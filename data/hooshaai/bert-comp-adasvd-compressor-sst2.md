# Hooshaai/bert-comp-adasvd-compressor-sst2

## Resumen

`bert-comp-adasvd-compressor-sst2` es un checkpoint de clasificacion de sentimiento en ingles obtenido al comprimir `google-bert/bert-base-uncased` (afinado previamente sobre GLUE SST-2) mediante el compresor `AdaSVDCompressor` de la libreria NeuralOps. El autor del repositorio en Hugging Face es Hooshaai, y la model card hace referencia al proyecto NeuralOps (usuario `tahamajs` en GitHub). El modelo resuelve una tarea muy concreta: clasificacion binaria de sentimiento (positivo/negativo) sobre texto en ingles, con un checkpoint fisicamente reducido.

La arquitectura subyacente es BERT-base (transformer encoder de 12 capas y dimension oculta 768, 109.483.778 parametros en el modelo original) con una cabeza de clasificacion de dos clases. La compresion se aplica en rango `k=32`, lo que reduce el numero de parametros a 102.401.663 (-6,47 %, ratio de compresion fisica 1,069x). El checkpoint serializado ocupa aproximadamente 195,4 MB y el repositorio completo 0,2 GB.

Su relevancia es principalmente metodologica: sirve como ejemplo reproducible de compresion SVD adaptativa con absorcion de sesgo y evaluacion multi-rango (k=256, 128, 64 y 32) sobre un benchmark estandar. No es un modelo de proposito general, sino una pieza de banco de pruebas para tecnicas de compresion de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768) con cabeza de clasificacion binaria |
| Parametros totales | 102.401.663 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 segun el estado guardado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch); no se distribuye GGUF ni safetensors |
| Metodo de compresion | `adasvd_compressor` (AdaSVDCompressor), rango k=32 |
| Ratio de compresion | 1,069x (-6,47 % de parametros) |
| Tamano del repositorio | 0,2 GB |
| Libreria | neuralops |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas con 109.483.778 parametros y dimension oculta 768, afinado sobre la tarea SST-2 de GLUE (clasificacion binaria de sentimiento). Sobre ese punto de partida se aplica el operador `AdaSVDCompressor`, descrito en la model card como un SVD adaptativo con blanqueado de activaciones, ALS ponderado a dos lados y absorcion de sesgo por desplazamiento de media. La compresion se realiza en rango `k=32`, seleccionado por un criterio de Pareto entre ratio de compresion y precision.

La evaluacion se hizo fisicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) con el split de validacion de GLUE SST-2 (872 muestras). La model card documenta que, cuando la compresion zero-shot degrada la precision en mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos. En el rango k=32 finalmente empaquetado, el LoRA healing no se aplico (`LoRA Recovery Applied: False`), por lo que la precision final coincide con la zero-shot.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (salida de dos clases: 0 = negativo, 1 = positivo).
- Procesamiento de texto con el tokenizador estandar `bert-base-uncased` (vocabulario WordPiece en minusculas).
- No soporta generacion de texto, razonamiento multi-paso, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles; no hay soporte declarado para otros idiomas.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas cortas en ingles en positivo o negativo con una precision declarada del 88,88 % en SST-2, suficiente para monitorizacion de opiniones a escala en catalogos de comercio electronico.
- Moderacion de comentarios en foros en ingles: permite etiquetar rapidamente el tono de mensajes de usuario para priorizar revision humana, con un coste de inferencia bajo al tratarse de un BERT-base comprimido.
- Clasificacion de tickets de soporte por polaridad: se puede usar como primera capa de triaje para detectar clientes insatisfechos y enrutar las conversaciones a un equipo especializado.
- Investigacion en compresion de modelos: el checkpoint sirve como referencia reproducible para comparar tecnicas de SVD adaptativa frente a poda o cuantizacion sobre un benchmark conocido (GLUE SST-2).
- Validacion de pipelines de despliegue: al ser un modelo pequeno y con licencia MIT, es util para probar integraciones con servidores de inferencia (TorchServe, FastAPI, ONNX Runtime) antes de pasar a modelos mayores.
- Benchmarking de latencia en hardware consumer: con 102 millones de parametros cabe en GPUs de gama media y permite medir throughput en entornos de desarrollo sin acceso a A100/H100.
- Filtrado de datos en pipelines de entrenamiento: puede etiquetar grandes volumenes de texto en ingles por sentimiento para construir conjuntos de datos balanceados o limpiar corpus antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| Accuracy | GLUE SST-2 (validation) | 88,88 % |

Evaluacion multi-rango documentada en la model card (RTX 3090, 872 muestras de validacion):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA healing | Diferencia vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,11x | 98.978.371 (-9,6 %) | 88,99 % | 82,68 % | -8,95 % |
| 128 | 1,22x | 90.074.530 (-17,7 %) | 86,70 % | 84,06 % | -7,57 % |
| 64 | 1,27x | 86.120.982 (-21,3 %) | 81,31 % | 83,03 % | -8,60 % |
| 32 (empaquetado) | 1,07x | 102.401.663 (-6,5 %) | 88,88 % | 88,88 % | -2,75 % |

El profesor de referencia (BERT-base afinado en SST-2) obtiene 91,63 % de accuracy. El checkpoint empaquetado en k=32 pierde 2,75 puntos porcentuales respecto al profesor con una reduccion de parametros del 6,5 %.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en float32 (102 millones de parametros) y en torno a 0,2-0,4 GB en float16; el checkpoint serializado ocupa 195,4 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluo sobre NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060 o incluso GTX 1660.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al distribuirse como `pytorch_model.bin` con topologia comprimida de NeuralOps, la carga requiere reconstruir primero el modelo con `compress_model` y luego cargar el state dict con `strict=False`. No hay soporte directo para llama.cpp, Ollama, vLLM ni TGI en la informacion proporcionada; el despliegue documentado es mediante PyTorch y la API `load_surgeried_model` de NeuralOps.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Formato |
|---|---|---|---|---|---|
| `bert-comp-adasvd-compressor-sst2` (k=32) | 102,4 M | no disponible (base: 512) | 88,88 % | MIT | PyTorch (`pytorch_model.bin`) |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109,5 M | 512 | 91,63 % (segun el autor) | Apache 2.0 | safetensors / PyTorch |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion | Apache 2.0 | safetensors / PyTorch |
| `roberta-base` afinado en SST-2 | 125 M | 512 | no disponible en la informacion | MIT | safetensors / PyTorch |

La comparativa se limita a modelos de la misma categoria (encoders BERT de ~100 M de parametros para clasificacion de sentimiento). Los datos de los modelos alternativos no estaban en la informacion proporcionada, por lo que se indican como no disponibles.

## Limitaciones y advertencias

- El modelo solo clasifica sentimiento binario en ingles; no es un modelo de proposito general y no debe usarse para generacion, razonamiento ni otras tareas.
- Riesgo de alucinacion no aplica en el sentido habitual (es un clasificador), pero si existe riesgo de clasificaciones erroneas en textos sarcasticos, ironicos o con negaciones complejas.
- La precision declarada (88,88 %) es inferior a la del profesor (91,63 %); en produccion hay que asumir una perdida de 2,75 puntos porcentuales respecto al modelo sin comprimir.
- Los resultados de benchmark estan marcados como no verificados (`verified: false`) en el `model-index`; conviene reproducirlos antes de usarlos como referencia.
- La carga del modelo requiere la libreria NeuralOps y reconstruir la topologia comprimida antes de aplicar el state dict; no es un checkpoint estandar cargable directamente con `AutoModelForSequenceClassification.from_pretrained`.
- La model card menciona el repositorio `tahamajs/bert-comp-adasvd-compressor-sst2` en los ejemplos de codigo, mientras que el ID del repositorio en Hugging Face es `Hooshaai/bert-comp-adasvd-compressor-sst2`; hay que verificar cual es el identificador correcto antes de descargar.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y del proyecto NeuralOps antes de redistribuir.
- No hay informacion sobre sesgos demograficos ni sobre el dataset de afinado mas alla de GLUE SST-2; SST-2 proviene de resenas de peliculas y puede no generalizar bien a otros dominios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-adasvd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor AdaSVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/adasvd_compressor.py
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
