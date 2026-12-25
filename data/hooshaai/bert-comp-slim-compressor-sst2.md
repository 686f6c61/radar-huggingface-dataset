# Hooshaai/bert-comp-slim-compressor-sst2

## Resumen

`bert-comp-slim-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, publicado por el usuario Hooshaai dentro del proyecto NeuralOps (repositorio `tahamajs/NeuralOps`). El modelo se presenta como una versión "comprimida y curada con LoRA" mediante el motor `slim_compressor` (SLiMCompressor: compresión de matrices de bajo rango integrada, con cuantización, dispersión 2:4 y corrección de residuo por SVD), aplicado sobre un BERT-Base afinado en GLUE SST-2.

El detalle relevante es que el checkpoint serializado corresponde al rango `k=256`, en el que la compresión física es nula (`1.00x`, `-0.0 %` de reducción de parámetros: 109 483 778 parámetros, idénticos al BERT-Base original). El resultado declarado en la validación de SST-2 (872 muestras) es de 67,55 % de accuracy, frente al 91,63 % de la línea base del profesor, lo que supone una degradación de 24,08 puntos. El modelo no aplica recuperación LoRA en este rango (`LoRA Recovery Applied: False`).

Su interés es, por tanto, principalmente metodológico: sirve como artefacto de referencia del pipeline de compresión de NeuralOps y como ejemplo de evaluación Pareto multi-rango (`k=256, 128, 64, 32`), más que como un clasificador de sentimiento listo para producción. La licencia es MIT y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta D=768) |
| Parametros totales | 109 483 778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (arquitectura base BERT-Base: 512 tokens) |
| Tipos de cuantizacion | No disponible como formato de pesos; el compresor SLiM declara cuantización + dispersión 2:4 + corrección por SVD, pero el checkpoint se distribuye como `pytorch_model.bin` en precisión completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y assets de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, 768 de dimensión, 109 483 778 parámetros) y se ha afinado para clasificación binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre esa base se aplica el compresor `slim_compressor` (`SLiMCompressor`, familia `low_rank`), registrado en `COMPRESSOR_REGISTRY` como `'slim'` y `'slim_compressor'`, cuya implementación vive en `neuralops/compression/low_rank/slim_compressor.py`. El método combina compresión de matrices de bajo rango integrada, cuantización, dispersión estructurada 2:4 y corrección de residuo mediante SVD.

El checkpoint publicado corresponde al rango `k=256`, seleccionado como "showcase" dentro de una evaluación Pareto con cuatro rangos (`k=256, 128, 64, 32`). En todos los rangos evaluados la ratio de compresión física es `1.00x` y el recuento de parámetros comprimidos es idéntico al original (109 483 778, reducción `-0.0 %`), por lo que la compresión no llega a materializarse en ahorro de parámetros en esta configuración. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). La política de curación descrita aplica LoRA de rango `r=8` (50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x; en el rango `k=256` no se activó (`LoRA Recovery Applied: False`).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos de tipo reseña, con la cabeza `BertForSequenceClassification` de 2 etiquetas.
- Codificación de texto mediante el vocabulario estándar `bert-base-uncased` (tokenizador incluido en el repositorio).
- Integración con el ecosistema NeuralOps: carga mediante `load_surgeried_model` o reconstrucción explícita del grafo comprimido con `compress_model` y carga del `state_dict` en modo `strict=False`.
- Telemetría de compresión legible por máquina en `compression_summary.json`, con resultados para los rangos `[256, 128, 64, 32]`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito: es un encoder de clasificación.

## Casos de uso

- Referencia metodológica para pipelines de compresión: el checkpoint permite reproducir el flujo de `slim_compressor` a `k=256` y comparar la accuracy resultante (67,55 %) con la del profesor (91,63 %) para calibrar políticas de compresión y curación LoRA en modelos BERT.
- Análisis de sensibilidad al rango en evaluación Pareto: los cuatro rangos evaluados (`k=256, 128, 64, 32`) permiten estudiar cómo degrada la accuracy al reducir el rango, con datos medidos sobre las mismas 872 muestras de validación de SST-2.
- Docencia y experimentación sobre compresión de modelos: útil para ilustrar en un curso o artículo el efecto de la compresión de bajo rango sobre una tarea de clasificación estándar, incluyendo el caso en que la ratio física es 1,00x y la accuracy cae 24 puntos.
- Clasificación de sentimiento en prototipos de bajo riesgo: para demos internas o pruebas de integración en las que no se requiera precisión de producción, el modelo ofrece una API estándar de `transformers` con dos etiquetas.
- Validación de integración de la librería NeuralOps: sirve para verificar que el registro de compresores, la reconstrucción del grafo y la carga de `state_dict` con `strict=False` funcionan correctamente en un entorno concreto.
- Base para experimentos de recuperación LoRA: al no haberse aplicado curación en `k=256`, el checkpoint es un punto de partida limpio para probar recetas de LoRA (`r=8`, 50 pasos, `lr=2e-4`) y medir cuánto se recupera respecto al profesor.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo / rango | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| `bert-comp-slim-compressor-sst2` (`k=256`) | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 67,55 % |
| Profesor (`bert-base-uncased` afinado, línea base declarada) | GLUE SST-2 | validation | Accuracy | 91,63 % |

Evaluación Pareto multi-rango declarada por el autor (RTX 3090, 872 muestras de validación):

| Rank (`k`) | Ratio fisica | Parametros comprimidos | Zero-Shot Acc | Healed Acc | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (checkpoint publicado) | 1,00x | 109 483 778 (-0,0 %) | 67,55 % | 67,55 % | -24,08 % |
| 128 | 1,00x | 109 483 778 (-0,0 %) | 58,37 % | 58,37 % | -33,26 % |
| 64 | 1,00x | 109 483 778 (-0,0 %) | 51,95 % | 51,95 % | -39,68 % |
| 32 | 1,00x | 109 483 778 (-0,0 %) | 55,05 % | 55,05 % | -36,58 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 451,9 MB en `pytorch_model.bin` (aproximadamente 0,5 GB de repositorio). En FP32, los 109,5 M de parámetros ocupan unos 438 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más de VRAM, incluyendo GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), muy por encima de lo necesario para este tamaño.
- Cabe en GPU consumer: sí, sin requisitos especiales; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la carga estándar es mediante `transformers` (`AutoTokenizer` + `BertForSequenceClassification`) reconstruyendo el grafo con `compress_model` de NeuralOps y cargando el `state_dict` con `strict=False`. No se documenta exportación a GGUF, ONNX ni integración con vLLM, TGI, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-slim-compressor-sst2` (k=256) | 109 483 778 | No disponible | 67,55 % (declarado, no verificado) | MIT | Hugging Face (`Hooshaai/bert-comp-slim-compressor-sst2`) |
| `google-bert/bert-base-uncased` (profesor afinado en SST-2, línea base declarada) | 109 483 778 | No disponible | 91,63 % (declarado por el autor) | Apache 2.0 (modelo base) | Hugging Face |
| BERT-Base afinado en SST-2 estándar (referencia de la comunidad) | 109 483 778 | 512 tokens (arquitectura BERT-Base) | No disponible en la información proporcionada | Apache 2.0 (modelo base) | Hugging Face |

La comparativa se limita a los datos declarados por el autor: el checkpoint comprimido rinde 24,08 puntos por debajo de su propio profesor y no ofrece reducción de parámetros en el rango publicado, por lo que, a igualdad de tamaño, un BERT-Base afinado convencional es la alternativa natural.

## Limitaciones y advertencias

- Degradación severa de accuracy: 67,55 % frente al 91,63 % del profesor (-24,08 puntos) en la validación de SST-2, con una compresión física nula (1,00x). No es adecuado para producción sin un nuevo ajuste o curación.
- El resultado de 67,55 % está marcado como `verified: false` en el `model-index`; no ha sido verificado de forma independiente.
- El rango `k=256` no aplica recuperación LoRA (`LoRA Recovery Applied: False`), a diferencia de lo que sugiere el título "LoRA-Healed" del repositorio.
- Sólo soporta inglés y una única tarea (clasificación binaria de sentimiento); no es un modelo generativo ni multilingüe.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; al derivar de `bert-base-uncased` y de SST-2, hereda los sesgos de dominio (reseñas de cine) y de idioma del corpus original.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas sistemáticas dado el bajo rendimiento.
- Restricciones de licencia: MIT para el checkpoint; el modelo base `google-bert/bert-base-uncased` se distribuye bajo Apache 2.0, por lo que conviene revisar ambas condiciones en uso comercial.
- Dependencia de la librería NeuralOps para reconstruir la topología comprimida: la carga no es directa con `from_pretrained` sobre el checkpoint, sino que requiere `compress_model` y `load_state_dict(..., strict=False)`.
- El repositorio tiene un tamaño de 0,5 GB y sólo 42 descargas, sin likes; no hay evidencia de uso o validación por parte de la comunidad.
- La model card menciona `tahamajs/bert-comp-slim-compressor-sst2` como `repo_id` en los ejemplos, mientras que el identificador real del repositorio es `Hooshaai/bert-comp-slim-compressor-sst2`; hay que ajustar el identificador en el código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-slim-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/slim_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
