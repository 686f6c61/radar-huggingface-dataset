# Hooshaai/bert-comp-svd-linear-sst2

## Resumen

`bert-comp-svd-linear-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parametros, 12 capas, dimension oculta 768) ajustado a la tarea GLUE SST-2 (clasificacion binaria de sentimiento en ingles) y posteriormente comprimido mediante `SVDLinearCompressor`, un motor de la libreria NeuralOps que sustituye las capas `Linear`/`Conv1D` por `SVDLinearLayer` de rango bajo. El checkpoint publicado corresponde al rango `k=128`, con 72,91 M de parametros tras la compresion (reduccion del 33,40 % y ratio fisico de 1,502x). Tras la compresion se aplico un proceso de recuperacion con LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) que eleva la precision en validacion de 59,17 % en zero-shot a 73,51 %.

Lo desarrolla el autor Hooshaai dentro del proyecto NeuralOps (repositorio `tahamajs/NeuralOps`) y se publica bajo licencia MIT. Su interes practico es acotado pero claro: sirve como referencia reproducible de compresion de modelos con evaluacion multi-rango (k=256, 128, 64 y 32) y como ejemplo de pipeline de "compresion + healing" sobre un transformer clasico. No es un modelo generativo: es un clasificador de 2 clases en ingles, y su uso esperable es experimental o de investigacion sobre tecnicas de compresion, no de produccion en tareas abiertas.

El dato clave para evaluar su calidad es la brecha frente al profesor original: 73,51 % frente a 91,63 % de precision en SST-2, es decir, una perdida de 18,12 puntos. La compresion es real y medible, pero el coste en rendimiento es sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), con capas lineales sustituidas por `SVDLinearLayer` |
| Parametros totales | 72.914.690 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base trabaja habitualmente con 512 tokens, dato no declarado en la ficha) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en precision completa en `pytorch_model.bin`; no se declaran variantes GGUF, GPTQ ni AWQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) |

Datos adicionales declarados: rango de compresion `k=128`, ratio fisico 1,502x, reduccion de parametros del 33,40 %, tamano del repositorio 0,1 GB, libreria `neuralops`, pipeline `text-classification`.

## Arquitectura y entrenamiento

La base es un BERT-base estandar (`google-bert/bert-base-uncased`), un transformer encoder bidireccional de 12 capas con dimension oculta 768 y 109.483.778 parametros, ajustado previamente a clasificacion de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese modelo se aplica `SVDLinearCompressor`, que descompone cada matriz de pesos de las capas lineales en factores de rango `k` y reconstruye la capa como `SVDLinearLayer`. El checkpoint publicado es el resultado de `k=128`, con 72.914.690 parametros.

El proceso de recuperacion combina compresion y "healing" con LoRA: cuando la evaluacion zero-shot cae mas de 2,0 puntos de precision junto con una reduccion superior a 1,10x, NeuralOps aplica adaptadores LoRA de rango `r=8` durante 50 pasos con tasa de aprendizaje `2e-4` y un presupuesto de 45 segundos. En `k=128` esto recupera la precision de 59,17 % a 73,51 %. Los resultados multi-rango son irregulares: `k=256` cae a 49,08 % tras LoRA (peor que su zero-shot de 69,27 %), y `k=64` y `k=32` se quedan en torno al 50,92 %, es decir, practicamente al nivel de azar en una tarea binaria. No se documentan datos de preentrenamiento propios, composicion del dataset ni uso de RLHF/DPO; el ajuste se limita a SST-2 y al healing LoRA descrito.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre texto de una sola secuencia.
- Inferencia encoder-only con logits de 2 clases; no genera texto.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (vocabulario `bert-base-uncased`).
- Sin modo de razonamiento extendido, vision ni audio.
- El checkpoint incluye los factores de rango bajo y los adaptadores LoRA ya integrados en el state dict, por lo que la carga requiere reconstruir primero la topologia comprimida con NeuralOps.

## Casos de uso

- Investigacion sobre compresion de modelos: el checkpoint permite reproducir el punto `k=128` de la curva Pareto y comparar la precision obtenida (73,51 %) con el profesor (91,63 %) y con los rangos `k=256`, `64` y `32` usando `compression_summary.json`.
- Validacion de pipelines de "compresion + LoRA healing": sirve como caso de estudio de hasta que punto un ajuste LoRA de 50 pasos y 45 segundos puede recuperar precision tras una reduccion del 33,4 % de parametros.
- Clasificacion de sentimiento en ingles en prototipos academicos: con 72,9 M de parametros y un repositorio de 0,1 GB, se puede desplegar en una GPU de gama media o incluso en CPU para experimentos de bajo volumen, asumiendo la precision reducida.
- Filtrado preliminar de resenas o comentarios en ingles dentro de un pipeline de datos: util como primer clasificador barato si se acepta un margen de error alto, por ejemplo para separar muestras positivas y negativas antes de una revision humana.
- Benchmarking de infraestructura de inferencia: al ser un modelo pequeno y determinista en clasificacion, sirve para medir latencia y throughput de despliegues con NeuralOps frente a `transformers` estandar.
- Docencia y formacion en tecnicas SVD: el codigo de reconstruccion publicado (descarga de `pytorch_model.bin`, `compress_model` con `svd_linear` y `rank=128`, carga con `strict=False`) es un ejemplo completo y ejecutable de compresion de capas lineales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint publicado, `k=128` con LoRA) | 73,51 % |
| GLUE SST-2, validacion, accuracy (profesor `bert-base-uncased` ajustado) | 91,63 % |
| GLUE SST-2, validacion, accuracy (`k=128`, zero-shot sin healing) | 59,17 % |
| Brecha frente al profesor (`k=128` con LoRA) | -18,12 % |

Evaluacion multi-rango declarada por el autor (872 muestras de validacion de SST-2, RTX 3090 de 24 GB):

| Rango (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA | Brecha vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,27x | 85.890.818 (-21,5 %) | 69,27 % | 49,08 % | -42,55 % |
| 128 (publicado) | 1,50x | 72.914.690 (-33,4 %) | 59,17 % | 73,51 % | -18,12 % |
| 64 | 1,65x | 66.426.626 (-39,3 %) | 51,38 % | 50,92 % | -40,71 % |
| 32 | 1,73x | 63.182.594 (-42,3 %) | 50,92 % | 50,92 % | -40,71 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,1 GB y el checkpoint tiene 72,9 M de parametros; en FP32 el state dict ronda los 290 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien es viable en CPU para lotes pequenos. El autor evaluo la compresion en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU consumer: si, sin restricciones practicas por memoria.
- Opciones de despliegue: no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI. El unico camino documentado es NeuralOps (`load_surgeried_model` del hub o reconstruccion manual con `compress_model` y `BertForSequenceClassification` de `transformers`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-svd-linear-sst2` (`k=128`) | 72,9 M (comprimido) | no disponible | 73,51 % (declarado, no verificado) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` (profesor ajustado a SST-2) | 109,5 M | no disponible | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face, `transformers` estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face, `transformers` estandar |
| `roberta-base` ajustado a SST-2 | ~125 M | no disponible | no disponible en esta informacion | MIT | Hugging Face, `transformers` estandar |

Nota: el checkpoint comprimido iguala en orden de magnitud el tamano de DistilBERT, pero con una precision declarada muy inferior a la del profesor BERT-base y sin datos comparativos publicados frente a DistilBERT o RoBERTa en esta informacion.

## Limitaciones y advertencias

- Perdida de precision muy elevada: 73,51 % frente a 91,63 % del profesor, una brecha de 18,12 puntos en una tarea binaria donde el azar esta en el 50 %.
- Los resultados de `k=256` (49,08 % con LoRA), `k=64` (50,92 %) y `k=32` (50,92 %) indican que el proceso de healing no es estable ni monotono; el checkpoint publicado es el mejor de la serie, pero el margen es estrecho.
- La metrica declarada tiene `verified: false`; no hay verificacion independiente de la evaluacion.
- Sesgos conocidos: no se documentan analisis de sesgo; al derivar de `bert-base-uncased` y ajustarse solo a SST-2, hereda los sesgos del corpus de resenas de peliculas en ingles.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas con alta confianza en dominios distintos al de SST-2 (resenas de peliculas).
- Limitacion de idioma: solo ingles; el tokenizador `bert-base-uncased` no cubre adecuadamente otros idiomas.
- Restricciones de licencia: MIT, uso comercial permitido; el modelo base `bert-base-uncased` se distribuye bajo Apache 2.0, por lo que conviene revisar ambas condiciones.
- Caveat de produccion: la carga no es directa con `AutoModelForSequenceClassification.from_pretrained`; exige reconstruir la topologia comprimida con `compress_model` y cargar el state dict con `strict=False`, lo que anade una dependencia de la libreria NeuralOps y riesgo de desalineacion de claves.
- El repositorio de la model card referencia `tahamajs/bert-comp-svd-linear-sst2` en los ejemplos de codigo, mientras que el ID publicado es `Hooshaai/bert-comp-svd-linear-sst2`; hay que ajustar el `repo_id` para que los ejemplos funcionen.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-svd-linear-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor SVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/svd_linear.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
