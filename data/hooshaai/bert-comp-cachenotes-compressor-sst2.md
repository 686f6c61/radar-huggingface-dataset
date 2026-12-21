# Hooshaai/bert-comp-cachenotes-compressor-sst2

## Resumen

`Hooshaai/bert-comp-cachenotes-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,5 M de parametros, 12 capas, dimension oculta 768) afinado en GLUE SST-2 y posteriormente comprimido mediante el operador `CacheNotesCompressor` de la libreria NeuralOps. El autor es Hooshaai y el modelo se publica bajo licencia MIT. El rango de compresion serializado es `k=64`, lo que reduce el numero de parametros a 35,17 M (-67,88 %) y produce una ratio de compresion fisica de 3,11x.

La relevancia del modelo no esta en su precision, sino en su caracter de demostracion tecnica: muestra el compromiso entre ratio de compresion y precision en una tarea de clasificacion de sentimiento (SST-2), con evaluacion Pareto en cuatro rangos (k=256, 128, 64 y 32) y una fase de recuperacion mediante LoRA (`r=8`, 50 pasos, `lr=2e-4`) cuando la caida zero-shot supera el 2 %. El checkpoint entregado alcanza 71,56 % de accuracy en la validacion de SST-2 (872 muestras), frente al 91,63 % del modelo profesor sin comprimir, es decir, una perdida de 20,07 puntos porcentuales.

Es un modelo de clasificacion de texto en ingles, no un generador: su unica tarea es predecir sentimiento binario (0 = negativo, 1 = positivo). Su interes practico es servir como referencia reproducible de compresion de pesos con curacion LoRA y como ejemplo de integracion con la API de NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, D=768, comprimido con `CacheNotesCompressor` |
| Parametros totales | 35.170.562 (comprimido, k=64); base sin comprimir: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no declara longitud maxima; BERT-Base estandar admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch con factores de bajo rango, buffers y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 dimensiones ocultas, afinado originalmente para clasificacion de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre esa base se aplica `CacheNotesCompressor` (clase `CacheNotesCompressor`, familia `kv_cache`), un operador neural de compresion estatica de pesos y de cache clave-valor con generador continuo aprendible de tokens de planificacion de compresion (CPT). El rango seleccionado para el checkpoint publicado es `k=64`, que reduce el modelo a 35,17 M de parametros (-67,88 %, ratio 3,11x).

El proceso de evaluacion cubre cuatro rangos (`k=256, 128, 64, 32`) medidos fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de SST-2 (872 muestras). Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica una curacion LoRA dirigida (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s). En el rango `k=64` la precision pasa de 51,49 % zero-shot a 71,56 % tras la curacion LoRA. No se documenta el numero de tokens de preentrenamiento ni la composicion del dataset de afinado mas alla de GLUE SST-2, ni si hubo RLHF o DPO (no aplica a un clasificador).

## Capacidades

- Clasificacion de sentimiento binaria en ingles (0 = negativo, 1 = positivo) sobre textos cortos o medianos.
- Inferencia de una sola pasada mediante `BertForSequenceClassification` con la cabeza de 2 etiquetas.
- Integracion con la libreria NeuralOps: reconstruccion del topologia comprimida con `compress_model` y carga del state dict con `strict=False`.
- Carga directa desde el Hub mediante `neuralops.hub.load_surgeried_model` (API universal de NeuralOps).
- Tokenizacion estandar de `bert-base-uncased` (vocabulario `vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, vision, audio ni modo de pensamiento.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo clasifica cada texto en positivo o negativo con una pasada de inferencia; su tamano comprimido (35,17 M de parametros, 67,2 MB de pesos) permite desplegarlo en entornos con recursos limitados.
- Filtrado previo de quejas en bandejas de soporte: se puede ejecutar como clasificador ligero en un pipeline de triaje para priorizar tickets negativos antes de pasarlos a un modelo mayor o a un agente humano.
- Monitorizacion de reputacion en redes sociales: procesamiento por lotes de menciones en ingles, con la ventaja de que el checkpoint cabe en CPU y no requiere GPU dedicada.
- Clasificacion de encuestas de satisfaccion (NPS, CSAT) a escala: el modelo puede puntuar respuestas abiertas cortas en ingles y agregar resultados por segmento.
- Referencia reproducible para investigacion en compresion de modelos: el repositorio incluye `compression_summary.json` con telemetria de los cuatro rangos evaluados, lo que permite reproducir la curva Pareto y comparar tecnicas de compresion.
- Integracion en pipelines de NeuralOps: sirve como ejemplo funcional de reconstruccion de topologia comprimida (`compress_model` + `load_state_dict(strict=False)`) y de carga mediante `load_surgeried_model`.
- Evaluacion comparativa de tecnicas de curacion LoRA: el par zero-shot (51,49 %) frente a curado (71,56 %) en `k=64` documenta el efecto de la fase de recuperacion y puede usarse como linea base en experimentos de compresion.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2, split validation, accuracy | 71,56 % |
| Profesor sin comprimir (referencia) | 91,63 % |
| Diferencia frente al profesor (parity delta) | -20,07 % |
| Zero-shot tras compresion k=64 | 51,49 % |

Evaluacion Pareto multi-rango declarada por el autor (RTX 3090, 872 muestras de validacion):

| Rango k | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy curada (LoRA) | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,75 % | 50,92 % | -40,71 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 50,92 % | -40,71 % |
| 64 (serializado) | 3,11x | 35.170.562 (-67,9 %) | 51,49 % | 71,56 % | -20,07 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 50,46 % | 67,32 % | -24,31 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35,17 M de parametros en `pytorch_model.bin` (repositorio de 0,1 GB) el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB); para inferencia real basta una GPU de gama media o baja, o CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: PyTorch con `transformers` (`BertForSequenceClassification`) mas la libreria `neuralops` para reconstruir la topologia comprimida; carga directa desde el Hub con `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-cachenotes-compressor-sst2` (k=64) | 35,17 M (comprimido) | no disponible (BERT-Base admite 512 tokens) | 71,56 % (declarado) | MIT | Hugging Face Hub, libreria `neuralops` |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face Hub, `transformers` |
| Otros clasificadores BERT-Base afinados en SST-2 | ~109 M | 512 tokens | no disponible en esta informacion | variable | Hugging Face Hub |
| Modelos de clasificacion de sentimiento mas pequenos (por ejemplo, DistilBERT) | no disponible | no disponible | no disponible | variable | Hugging Face Hub |

La comparativa se limita al profesor declarado por el autor; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Precision muy inferior al profesor: 71,56 % frente a 91,63 % en SST-2, una perdida de 20,07 puntos porcentuales. No es adecuado para produccion donde se exija precision cercana al estado del arte.
- El resultado de 71,56 % es declarado por el autor y figura como no verificado en el `model-index`.
- Solo soporta ingles (`en`); no hay capacidades multilingues.
- Es un clasificador binario de sentimiento, no un modelo generativo: no admite generacion de texto, razonamiento, tool calling ni uso como agente.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en textos fuera de dominio o con sarcasmo, ironia o negaciones complejas, no evaluado en la model card.
- La carga requiere reconstruir la topologia comprimida con `neuralops` antes de aplicar el state dict (`strict=False`); no es un checkpoint estandar de `transformers` cargable directamente con `from_pretrained`.
- La licencia MIT se enlaza al repositorio de NeuralOps (`github.com/tahamajs/NeuralOps/blob/main/LICENSE`); conviene revisar los terminos del codigo de NeuralOps, que es necesario para reconstruir el modelo.
- No se documentan sesgos conocidos, ni datos de calibracion, ni evaluaciones fuera de SST-2.
- El repositorio tiene muy poca traccion (27 descargas, 0 likes) y no consta validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-cachenotes-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/cachenotes_compressor.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
