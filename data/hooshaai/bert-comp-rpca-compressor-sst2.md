# Hooshaai/bert-comp-rpca-compressor-sst2

## Resumen

`bert-comp-rpca-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` fine-tuneado en GLUE SST-2 (clasificacion de sentimiento binaria en ingles) y comprimido fisicamente mediante el motor `rpca_compressor` (RPCACompressor) de la libreria NeuralOps. El autor del repositorio es Hooshaai, y la model card referencia el proyecto NeuralOps de `tahamajs`. La compresion aplica descomposicion Robust PCA (W = L + S) sobre las matrices de pesos, factorizando el componente de bajo rango con `SVDLinear` en un rango seleccionado `k=128`.

El checkpoint empaquetado reduce los 109.483.778 parametros del BERT-Base original a 45.792.002 (-58,17%), lo que equivale a una ratio de compresion fisica de 2,391x y un peso de aproximadamente 87,5 MB. Tras la compresion se aplica un "LoRA healing" (adaptadores LoRA de rango r=8, 50 pasos, lr=2e-4) para recuperar parte de la precision perdida por la poda de rango.

Es relevante ahora porque documenta de forma reproducible el compromiso entre ratio de compresion y precision downstream en un modelo de referencia bien conocido, con evaluacion multi-rango (k=256, 128, 64, 32) sobre el split de validacion de SST-2. El resultado es modesto: 72,71% de accuracy frente al 91,63% del profesor, una perdida de paridad de -18,92 puntos, lo que lo sitúa como una pieza de investigacion sobre compresion mas que como un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, D=768), comprimido con RPCACompressor (descomposicion Robust PCA + SVDLinear de bajo rango) |
| Parametros totales | 45.792.002 (checkpoint comprimido en k=128); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-Base estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float, sin cuantizacion declarada) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), assets de tokenizer BERT (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimension oculta 768 y 109.483.778 parametros, ya fine-tuneado para clasificacion de secuencias con 2 etiquetas (negativo/positivo) sobre GLUE SST-2. Sobre ese checkpoint se aplica el operador `RPCACompressor`, registrado en `COMPRESSOR_REGISTRY` como `rpca`, `rpca_factory` y `rpca_compressor_factory`. El metodo descompone cada matriz de pesos W en L + S (componente de bajo rango mas componente dispersa) y factoriza L mediante `SVDLinear` truncado al rango `k`.

La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de SST-2 (872 muestras). Cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica un LoRA healing dirigido (r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos). El checkpoint serializado corresponde al rango k=128 con LoRA healing aplicado. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO (en un clasificador BERT no es el mecanismo habitual).

## Capacidades

- Clasificacion de texto binaria de sentimiento en ingles (SST-2: 0 = negativo, 1 = positivo).
- Inferencia sobre secuencias de texto cortas y medias propias de resenas (dominio SST-2).
- Carga y reconstruccion mediante la API de NeuralOps (`compress_model` con `rpca_compressor` y rango 128) o mediante `load_surgeried_model` del hub de NeuralOps.
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio: es un encoder de clasificacion.
- No hay soporte declarado de tool calling, function calling ni agentes.
- Capacidad multilingue limitada al ingles (modelo `uncased`).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificacion de sentimiento en resenas de producto en ingles: el modelo devuelve una etiqueta binaria por resena; es adecuado para experimentos de compresion y para pipelines donde el coste de inferencia y el tamano del artefacto (87,5 MB) importan mas que la precision maxima.
- Investigacion sobre compresion de modelos: sirve como punto de comparacion reproducible entre rangos k=256, 128, 64 y 32, con telemetria en `compression_summary.json`, para estudiar el compromiso entre ratio de compresion y accuracy.
- Validacion de la libreria NeuralOps: el checkpoint permite verificar el flujo completo de reconstruccion (`compress_model` + carga de `state_dict` con `strict=False`) y el API `load_surgeried_model`.
- Despliegue en entornos con memoria muy limitada: al ocupar ~0,1 GB de repo y 45,8 M de parametros, cabe en CPU y en GPUs de gama baja para tareas de clasificacion por lotes no criticas.
- Filtrado preliminar de resenas en pipelines de analisis: como primera etapa de triaje de sentimiento en ingles antes de un modelo mayor, aceptando la perdida de precision frente al profesor.
- Docencia y formacion: ejemplo practico de poda de bajo rango (RPCA/SVD) y recuperacion con LoRA sobre un modelo de referencia ampliamente conocido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| bert-comp-rpca-compressor-sst2 (k=128) | GLUE SST-2, validation | Accuracy | 72,71% |
| Profesor `bert-base-uncased` fine-tuneado en SST-2 | GLUE SST-2, validation | Accuracy | 91,63% |

Evaluacion multi-rango declarada por el autor (RTX 3090, 872 muestras de validacion):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA healing | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8%) | 59,75% | 50,92% | -40,71% |
| 128 (checkpoint publicado) | 2,39x | 45.792.002 (-58,2%) | 52,87% | 72,71% | -18,92% |
| 64 | 3,11x | 35.170.562 (-67,9%) | 51,38% | 49,08% | -42,55% |
| 32 | 3,67x | 29.859.842 (-72,7%) | 49,43% | 66,74% | -24,89% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (45,8 M de parametros, ~183 MB de pesos) mas activaciones; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; la evaluacion del autor se realizo en una RTX 3090 de 24 GB, muy por encima de lo necesario.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas, y en CPU para lotes pequenos.
- Opciones de despliegue: carga via `transformers` (`BertForSequenceClassification`) tras reconstruir la topologia con `neuralops.core.compression_pipeline.compress_model`; tambien `neuralops.hub.load_surgeried_model`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI (el checkpoint es un `state_dict` comprimido que requiere reconstruccion previa de la arquitectura).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Notas |
|---|---|---|---|---|---|
| bert-comp-rpca-compressor-sst2 (k=128) | 45,8 M (comprimido) | no disponible | 72,71% | MIT | Checkpoint comprimido con RPCA + LoRA healing |
| `google-bert/bert-base-uncased` fine-tuneado en SST-2 (profesor) | 109,5 M | 512 tokens | 91,63% | Apache 2.0 | Referencia declarada por el autor |
| BERT-Base sin comprimir (estandar) | 109,5 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Base del checkpoint |

No se han aportado en la informacion disponible comparativas con otros modelos comprimidos (destilacion, poda estructurada o cuantizacion) de la misma categoria.

## Limitaciones y advertencias

- Perdida de precision muy elevada: -18,92 puntos de accuracy frente al profesor (72,71% vs 91,63%); no es apto para produccion con requisitos de calidad.
- Inconsistencia en los resultados declarados: en k=256 y k=64 el LoRA healing empeora la accuracy zero-shot (59,75% -> 50,92% y 51,38% -> 49,08%), lo que sugiere inestabilidad del procedimiento de recuperacion.
- Metrica no verificada (`verified: false`) y evaluada sobre solo 872 muestras de validacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos de `bert-base-uncased` entrenado en corpus web en ingles.
- Riesgo de alucinacion: no aplica como generador, pero si riesgo de clasificaciones erroneas en dominios distintos de resenas SST-2.
- Limitacion de idioma: solo ingles; el tokenizer `uncased` normaliza a minusculas.
- Restricciones de licencia: MIT para el checkpoint; el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse en uso comercial.
- Caveat de despliegue: el `pytorch_model.bin` no se carga directamente con `from_pretrained` estandar; requiere reconstruir la topologia comprimida con NeuralOps y cargar con `strict=False`. La dependencia de la libreria NeuralOps (y su repo `tahamajs/NeuralOps`) es un requisito adicional.
- La model card del repositorio Hooshaai referencia el repo `tahamajs/bert-comp-rpca-compressor-sst2` en los ejemplos de codigo; conviene verificar el `repo_id` correcto antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-rpca-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/rpca_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/nyu-mll/glue
