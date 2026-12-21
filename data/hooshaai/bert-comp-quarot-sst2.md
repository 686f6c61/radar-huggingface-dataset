# Hooshaai/bert-comp-quarot-sst2

## Resumen

`bert-comp-quarot-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) ajustado a la tarea de clasificacion de sentimiento GLUE SST-2 y procesado con el motor de compresion `quarot` (`QuaRotCompressor`) de la libreria NeuralOps, desarrollada por el autor Hooshaai. El objetivo del proyecto es evaluar compresores y tecnicas de recuperacion LoRA sobre modelos BERT en una tarea downstream concreta, publicando el checkpoint serializado con el rango seleccionado por Pareto (`k=32`).

La relevancia de este repositorio es metodologica mas que de rendimiento: documenta una evaluacion multi-rango (`k=256, 128, 64, 32`) en la que el modelo final conserva exactamente el rendimiento del profesor (91,63 % de accuracy en la validacion de SST-2) pero sin reducir parametros (ratio de compresion fisica 1,00x, 0,0 % de ahorro). Es decir, sirve como referencia de linea base y como ejemplo reproducible de un pipeline de cuantizacion con pre-rotacion Walsh-Hadamard aleatorizada, no como un modelo comprimido util en produccion.

El modelo es solo de texto, en ingles, con licencia MIT, y se distribuye como `pytorch_model.bin` (208,9 MB) junto con `config.json`, `compression_summary.json` y los assets del tokenizador `bert-base-uncased`. No esta disponible en formatos GGUF, ONNX ni safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768, cabeza de clasificacion de 2 clases |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base `bert-base-uncased` admite hasta 512 tokens) |
| Tipos de cuantizacion | QuaRot (4-bit / FP8 con pre-rotacion Walsh-Hadamard aleatorizada); en el checkpoint publicado el ratio fisico es 1,00x, por lo que no hay reduccion efectiva de parametros |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict PyTorch serializado); no hay safetensors ni GGUF |
| Libreria | `neuralops` |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | `nyu-mll/glue`, configuracion `sst2`, split `validation` (872 muestras) |
| Tamano del repositorio | 0,2 GB |
| Rank de compresion publicado | k=32 (showcase), sin LoRA healing aplicado (`LoRA Recovery Applied: False`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 109.483.778 parametros y dimension oculta 768, afinado para clasificacion de secuencias con `num_labels=2` sobre GLUE SST-2. Sobre esa base se aplica el compresor `quarot` (`QuaRotCompressor`, familia `quantization`, implementado en `neuralops/compression/quantization/quarot.py`), que segun la model card corresponde a una cuantizacion de 4 bits / FP8 con pre-rotacion Walsh-Hadamard aleatorizada.

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de SST-2. El pipeline de NeuralOps aplica LoRA healing (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x. En el rango publicado (`k=32`) no fue necesario: la accuracy zero-shot ya igualaba al profesor (91,63 %) y el ratio fisico fue 1,00x. El rango `k=256` fallo con `FAIL_CRASH` y los rangos `k=128`, `k=64` y `k=32` dieron identicos resultados sin reduccion de parametros.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se empleo RLHF o DPO (en una tarea de clasificacion de sentimiento no seria esperable). Tampoco se documenta ninguna innovacion de decodificacion (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Clasificacion de texto binaria de sentimiento (positivo/negativo) en ingles, con salida de logits de 2 clases (`0=Negative`, `1=Positive`).
- Inferencia de una sola pasada encoder bidireccional; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue: no; solo ingles (`language: en`).
- No dispone de modo thinking, vision ni audio.
- El checkpoint requiere reconstruir la topologia comprimida con `compress_model(..., {"compressors": [{"method": "quarot", "rank": 32}]})` antes de cargar el state dict con `strict=False`, o usar el helper `load_surgeried_model` de `neuralops.hub`.

## Casos de uso

- Clasificacion de sentimiento en resenas y comentarios en ingles: el modelo devuelve logits de 2 clases directamente utilizables con `argmax`; es adecuado para lotes de texto corto en pipelines de analisis de opinion.
- Filtrado de contenido y moderacion basica: como clasificador binario rapido sobre textos en ingles, puede actuar como primera etapa de un pipeline de moderacion antes de modelos mas costosos.
- Etiquetado de datos a escala: con 109 M de parametros y una pasada encoder, puede pre-etiquetar grandes volumenes de texto en ingles para construir datasets de entrenamiento supervisado.
- Linea base reproducible para investigacion en compresion: el repositorio incluye `compression_summary.json` con la telemetria de los rangos `k=256, 128, 64, 32`, lo que permite comparar nuevos compresores contra un punto de paridad exacta con el profesor (91,63 %).
- Validacion de pipelines de cuantizacion en CI: el script de carga con `compress_model` y `load_state_dict(strict=False)` sirve para comprobar que una version de NeuralOps reconstruye correctamente el checkpoint y mantiene la accuracy en SST-2.
- Analisis de resenas de producto o soporte al cliente en ingles: clasificacion de quejas frente a comentarios positivos en un flujo batch, con la salvedad de que el modelo no genera respuestas ni mantiene conversaciones multi-turno.
- Docencia y experimentacion con LoRA healing: el codigo de la model card muestra el flujo completo (compresion, evaluacion zero-shot, healing condicional), util para reproducir el metodo en otros modelos BERT.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 91,63 |

Evaluacion multi-rango reportada por el autor en RTX 3090 (24 GB), 872 muestras de validacion:

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | — | — | FAIL_CRASH | — | — |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109.483.778 parametros en FP32 el peso ronda los 438 MB y en FP16 unos 219 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: el autor evaluo en una NVIDIA GeForce RTX 3090 (24 GB); para inferencia basta una GPU consumer de gama media o incluso CPU.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: la model card solo documenta carga mediante `neuralops` (`load_surgeried_model`) o mediante `transformers` (`BertForSequenceClassification`) reconstruyendo antes la topologia con `compress_model` y cargando el state dict con `strict=False`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF ni safetensors estandar no hay despliegue directo con esas herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato de coste temporal es el presupuesto de 45 s para el LoRA healing de 50 pasos durante la evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-quarot-sst2` | 109.483.778 | no disponible (base BERT: 512 tokens) | 91,63 (validation, declarado por el autor) | MIT | Hugging Face, formato `pytorch_model.bin` |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 tokens | 91,63 segun la model card (linea base del autor) | Apache 2.0 | Hugging Face, safetensors y PyTorch |
| `textattack/bert-base-uncased-SST-2` | ~109 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y tarea porque no se han proporcionado datos de benchmarks de alternativas. El checkpoint de NeuralOps no ofrece ventaja de tamano frente al profesor (ratio 1,00x) y anade una dependencia de la libreria `neuralops` para reconstruir la topologia antes de cargar los pesos.

## Limitaciones y advertencias

- El checkpoint no logra ninguna reduccion fisica de parametros (1,00x, -0,0 %): no aporta ahorro de memoria ni de computo respecto a `bert-base-uncased`.
- La accuracy de 91,63 % esta marcada como `verified: false` en el `model-index`; es un dato declarado por el autor y no verificado de forma independiente.
- El rango `k=256` fallo con `FAIL_CRASH`, lo que indica que el pipeline de compresion no es estable en todos los rangos evaluados.
- Solo soporta ingles y una unica tarea (clasificacion binaria de sentimiento); no es un modelo generativo ni multilingue.
- La carga requiere reconstruir la arquitectura comprimida con `neuralops` y usar `load_state_dict(..., strict=False)`, lo que puede ocultar discrepancias entre pesos y topologia si la version de la libreria cambia.
- No hay pesos en safetensors ni GGUF, lo que complica la integracion con ecosistemas estandar de despliegue.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios distintos de resenas (por ejemplo, sarcasmo, texto tecnico o dominios muy alejados de SST-2).
- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de `bert-base-uncased` y ajustarse solo en SST-2, hereda los sesgos del corpus de origen y del dataset de resenas.
- Licencia MIT: permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia Apache 2.0 que conviene revisar.
- La model card incluye ejemplos con el identificador `tahamajs/bert-comp-quarot-sst2`, distinto del ID publicado `Hooshaai/bert-comp-quarot-sst2`; hay que sustituir el `repo_id` en los scripts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-quarot-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor QuaRot: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/quarot.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
