# Hooshaai/bert-comp-compot-compressor-sst2

## Resumen

`Hooshaai/bert-comp-compot-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y comprimido fisicamente con el motor `compot_compressor` (`compot_compressor_factory`, familia `low_rank`) de la libreria NeuralOps, desarrollada por el autor `Hooshaai` (el codigo enlazado apunta al repositorio GitHub `tahamajs/NeuralOps`). Tras la compresion se aplica un proceso de recuperacion de precision mediante LoRA ("lora-healing"). El checkpoint serializado corresponde al rango Pareto `k=64`, que reduce los parametros a 41.064.194 (-62,49%) y aplica una compresion fisica de 2,666x.

El problema que aborda es la reduccion del coste de despliegue de clasificadores de sentimiento sin reentrenar desde cero: parte de un profesor BERT-base-uncased con 91,63% de accuracy en SST-2, lo comprime a bajo rango y recupera parte de la perdida con un ajuste LoRA corto (r=8, 50 pasos, lr=2e-4). El resultado final es 76,15% de accuracy en la particion de validacion de SST-2, es decir, 15,48 puntos por debajo del profesor.

Su relevancia es fundamentalmente investigadora: documenta una evaluacion completa del compromiso entre ratio de compresion y precision en cuatro rangos (k=256, 128, 64 y 32) sobre una RTX 3090, empaqueta la telemetria de compresion junto con los pesos y expone un caso de estudio reproducible de cuantos parametros se pueden eliminar antes de que la precision se desplome en una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base-uncased (transformer encoder), comprimida a bajo rango con `compot_compressor` |
| Parametros totales | 41.064.194 (checkpoint comprimido); 109.483.778 en el modelo base |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT usa 512 tokens) |
| Tipos de cuantizacion | no disponible; la compresion es de bajo rango (rango k=64), no de cuantizacion entera |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict PyTorch serializado) |
| Tarea / pipeline | text-classification (clasificacion de sentimiento binaria) |
| Modelo base | google-bert/bert-base-uncased |
| Ratio de compresion fisica | 2,666x (-62,49% de parametros) |
| Rango showcase | k=64, con LoRA healing aplicado |
| Libreria | neuralops |
| Tamano del repo | 0,1 GB |
| Peso de los artefactos | 78,4 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder BERT-base-uncased de 12 capas y dimension 768, afinado para clasificacion de sentencias de dos clases sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `compot_compressor` (implementado en `neuralops/compression/low_rank/compot_compressor.py`), que factoriza las matrices en bajo rango y produce un modelo reducido a 41.064.194 parametros en el rango k=64, con un ratio de compresion fisica de 2,666x.

El proceso sigue un patron de evaluacion Pareto en cuatro rangos: k=256 (90.609.410 parametros, -17,2%), k=128 (57.579.266, -47,4%), k=64 (41.064.194, -62,5%) y k=32 (38.704.898, -64,6%). Segun la model card, cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos porcentuales con una reduccion superior a 1,10x, NeuralOps aplica LoRA healing dirigido con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos. En el rango k=64 este ajuste eleva la accuracy zero-shot del 50,92% al 76,15%, un salto de 25,23 puntos. Los artefactos incluyen `pytorch_model.bin` con los factores de bajo rango y los adaptadores LoRA integrados, `config.json` con `compression_method: "compot_compressor"` y `compression_rank: 64`, y `compression_summary.json` con la telemetria de los cuatro rangos.

## Capacidades

- Clasificacion de sentimiento binaria en textos en ingles (etiquetas 0=negativo, 1=positivo) sobre el esquema SST-2.
- Inferencia con la API estandar de Hugging Face Transformers volviendo a construir la topologia comprimida con `neuralops` y cargando despues el state dict.
- Carga en una linea mediante la API de hub de NeuralOps (`load_surgeried_model`).
- Tokenizacion con el vocabulario estandar de `bert-base-uncased` (vocab.txt, tokenizer.json, tokenizer_config.json).
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, capacidades multimodales ni soporte multilingue mas alla del ingles.
- Telemetria de compresion legible por maquina para reproducir el analisis Pareto en los rangos k=256, 128, 64 y 32.

## Casos de uso

- Analisis de resenas de producto en ingles: clasificar polaridad positiva o negativa en lotes grandes donde el coste por inferencia importa; el modelo de 41 millones de parametros cabe holgadamente en una GPU de gama media.
- Filtrado previo de menciones en redes sociales: primera pasada de clasificacion de sentimiento sobre flujos masivos, reservando un modelo a mayor escala para los casos de baja confianza.
- Reproduccion de experimentos de compresion Pareto: el `compression_summary.json` permite validar que rango (k=256, 128, 64 o 32) conviene para un presupuesto de parametros dado.
- Investigacion en tecnicas de recuperacion LoRA: comparar el efecto de `r=8`, 50 pasos y lr=2e-4 frente a alternativas en una tarea de referencia estandarizada.
- Despliegue en entornos restringidos: el repositorio ocupa 0,1 GB y los artefactos pesan 78,4 MB, lo que facilita la distribucion en contenedores pequenos o nodos edge.
- Docencia y formacion sobre compresion de modelos: el codigo de ejemplo con `compress_model` y `load_state_dict(strict=False)` documenta de forma completa el ciclo de compresion, carga y evaluacion.
- Linea base de comparacion en benchmarks de clasificacion de sentimiento: permite cuantificar cuanto se pierde por comprimir frente a un BERT-base sin comprimir.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Modelo / rango | Ratio fisico | Parametros (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor (91,63%) |
|---|---|---|---|---|---|
| Profesor BERT-base SST-2 | 1,00x | 109.483.778 | - | 91,63% | 0,00% |
| k=256 | 1,21x | 90.609.410 (-17,2%) | 83,14% | 61,58% | -30,05% |
| k=128 | 1,90x | 57.579.266 (-47,4%) | 53,90% | 50,92% | -40,71% |
| k=64 (checkpoint publicado) | 2,67x | 41.064.194 (-62,5%) | 50,92% | 76,15% | -15,48% |
| k=32 | 2,83x | 38.704.898 (-64,6%) | 50,92% | 71,67% | -19,96% |

Evaluacion realizada fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras). El valor publicado en el model-index es accuracy 76,15 en GLUE SST-2, split validation, con `verified: false`. No hay datos de MMLU, HumanEval ni GSM8K, puesto que el modelo no es generativo.

## Requisitos de hardware

- Inferencia en fp32: el checkpoint comprimido tiene 41.064.194 parametros, unos 164 MB de pesos, mas el activacion de un transformer de 12 capas y 768 dimensiones; cabe con holgura en cualquier GPU con 4 GB o mas de VRAM.
- GPU recomendadas: RTX 3090 (la usada por el autor), RTX 4090, A100 o H100 para inferencia en lote; una GPU de gama media como RTX 3060 o T4 es suficiente para clasificacion en produccion.
- Cabe en GPU de consumo: si, desde GPUs de 4 GB de VRAM en adelante, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: requiere la libreria `neuralops` para reconstruir la topologia comprimida antes de cargar el state dict; la API estandar de Transformers no puede cargar este checkpoint por si sola. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un clasificador encoder.
- Latencia y throughput: no disponible; no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/bert-comp-compot-compressor-sst2 (k=64) | 41,06 M | no disponible en la informacion proporcionada | 76,15% | MIT | Hugging Face, libreria neuralops |
| google-bert/bert-base-uncased (afinado SST-2, profesor de referencia) | 109,48 M | 512 tokens | 91,63% (segun el autor) | Apache 2.0 en el modelo base | Hugging Face, Transformers |
| BERT comprimido k=128 del mismo zoo | 57,58 M | no disponible | 50,92% con LoRA | MIT | Solo telemetria en la model card |
| BERT comprimido k=256 del mismo zoo | 90,61 M | no disponible | 61,58% con LoRA | MIT | Solo telemetria en la model card |

No se han identificado en la informacion proporcionada otros modelos de terceros directamente comparables en la misma categoria (BERT comprimido con recuperacion LoRA sobre SST-2); los unicos puntos de referencia son el profesor y los demas rangos del mismo zoo.

## Limitaciones y advertencias

- Precision muy inferior al profesor: 76,15% frente a 91,63%, una perdida de 15,48 puntos porcentuales en SST-2 que lo hace inadecuado para produccion sin validacion propia.
- El resultado del model-index esta marcado como `verified: false`; la accuracy de 76,15% es declarada por el autor y no ha sido verificada de forma independiente.
- Solo coincide en dominios de sentimiento en ingles: no hay evidencia de generalizacion a otras tareas de clasificacion, otros idiomas ni textos fuera de la distribucion de SST-2.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas con alta confianza; se recomienda calibrar o aplicar umbrales de confianza.
- No se documentan sesgos demograficos ni linguisticos del checkpoint; hereda los del modelo base `bert-base-uncased` y del conjunto GLUE SST-2.
- Requiere la libreria `neuralops` y una reconstruccion manual de la topologia comprimida (`compress_model` con `{"method": "compot_compressor", "rank": 64}` y `load_state_dict(strict=False)`); no es un checkpoint plug-and-play en Transformers.
- El resultado del LoRA healing es no monotono entre rangos (k=256 cae a 61,58% mientras k=64 llega a 76,15%), lo que sugiere que el ajuste de recuperacion es sensible a la configuracion y no esta garantizado.
- La licencia MIT es permisiva y permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0) que conviene revisar al distribuirlo.
- Repositorio con solo 40 descargas y 0 likes: no hay evidencia comunitaria de robustez en produccion.
- La model card menciona el repositorio `tahamajs/bert-comp-compot-compressor-sst2` mientras el ID publicado es `Hooshaai/bert-comp-compot-compressor-sst2`; los ejemplos de codigo deben ajustarse al ID real.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-compot-compressor-sst2
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/compot_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
