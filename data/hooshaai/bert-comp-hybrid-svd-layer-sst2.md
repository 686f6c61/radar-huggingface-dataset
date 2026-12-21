# Hooshaai/bert-comp-hybrid-svd-layer-sst2

## Resumen

`bert-comp-hybrid-svd-layer-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) y comprimido físicamente mediante el compresor `hybrid_svd_layer` (`HybridSVDCompressor`) de la librería NeuralOps. El autor, Hooshaai, publica el checkpoint en el rango seleccionado por Pareto `k=32`, que reduce el modelo a 35,22 M de parámetros (67,83 % menos) con una ratio de compresión física de 3,108x, y aplica un proceso de recuperación con LoRA (`r=8`, 50 pasos, `lr=2e-4`) para paliar la degradación de precisión.

El modelo está ajustado sobre GLUE SST-2 (clasificación binaria de sentimiento, etiquetas 0 = negativo, 1 = positivo) y declara una precisión de validación de 69,61 % frente al 91,63 % del profesor original, es decir, una pérdida de paridad de 22,02 puntos. Su relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de compresión por SVD de capas lineales con reparación LoRA y de evaluación multi-rango (`k=256, 128, 64, 32`) en una GPU de consumo (RTX 3090 de 24 GB). No es un modelo de propósito general: es un clasificador de sentimiento en inglés, pequeño y de licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder) con capas lineales comprimidas por SVD híbrido |
| Parametros totales | 35.222.334 (comprimido); modelo base original: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 según pesos serializados) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict comprimido con factores de bajo rango y adaptadores LoRA integrados) |
| Libreria | neuralops |
| Pipeline | text-classification |
| Tamano del repositorio | 0,1 GB |
| Rango de compresion | k=32 (ratio fisica 3,108x, -67,83 % de parametros) |
| Modelo base | google-bert/bert-base-uncased |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y dimensión 768, y aplica el compresor `HybridSVDCompressor` (clave de registro `hybrid_svd_layer`), un compresor basado en SVD de pesos para capas `Linear` y `Conv1D`. La compresión reduce cada matriz de pesos a factores de bajo rango de rango `k`, lo que rebaja el número de parámetros de 109,48 M a 35,22 M. Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica una reparación LoRA dirigida (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos) sobre el modelo comprimido.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). Se compararon cuatro rangos: `k=256` (1,63x, 67,03 M de parámetros, 68,58 % con LoRA), `k=128` (2,39x, 45,79 M, 66,97 % con LoRA), `k=64` (3,03x, 36,15 M, 50,92 % con LoRA) y `k=32` (3,11x, 35,22 M, 69,61 % con LoRA). El checkpoint empaquetado corresponde a `k=32`. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO (no aplicables a un clasificador de este tipo).

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2): salida de 2 clases (0 = negativo, 1 = positivo).
- Inferencia de texto corto a media longitud con el tokenizador estándar `bert-base-uncased` (vocabulario WordPiece).
- Ejecución en CPU y GPU con PyTorch; reconstrucción del grafo comprimido mediante `compress_model` de NeuralOps.
- Carga directa desde el Hub mediante la API `load_surgeried_model` de NeuralOps.
- No soporta generación de texto, razonamiento multi-paso, tool calling, function calling, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés en positivas o negativas; su tamaño reducido (35,22 M de parámetros) permite desplegarlo en CPU o en GPUs de gama baja con latencia baja por petición.
- Moderación de comentarios en foros y redes: filtrado automático de mensajes con carga negativa en inglés, integrable en pipelines de preprocesado previos a revisión humana.
- Enriquecimiento de datasets para investigación: etiquetado automático de sentimiento en corpus en inglés para construir conjuntos de entrenamiento o validación de modelos mayores.
- Benchmark de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar SVD, cuantización y LoRA healing frente al profesor `bert-base-uncased` en GLUE SST-2.
- Despliegue en entornos con restricciones de memoria: con 0,1 GB de repositorio y 35,22 M de parámetros, cabe en dispositivos edge o contenedores con límites estrictos de RAM/VRAM.
- Evaluación de pipelines de inferencia: útil para medir throughput y latencia de modelos comprimidos en RTX 3090 u otras GPUs de consumo antes de escalar a modelos mayores.
- Docencia y reproducción de experimentos: el código de reconstrucción y la telemetría `compression_summary.json` permiten reproducir el flujo completo de compresión y evaluación multi-rango.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (k=32, con LoRA) | 69,61 % |
| GLUE SST-2 Validation Accuracy (zero-shot, k=32) | 50,92 % |
| Teacher Baseline (bert-base-uncased SST-2) | 91,63 % |
| Parity delta vs teacher | -22,02 % |

Evaluación multi-rango declarada por el autor:

| Rank (k) | Ratio fisica | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc (LoRA) | Paridad vs teacher |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 68,58 % | -23,05 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 66,97 % | -24,66 % |
| 64 | 3,03x | 36.153.858 (-67,0 %) | 51,26 % | 50,92 % | -40,71 % |
| 32 | 3,11x | 35.222.334 (-67,8 %) | 50,92 % | 69,61 % | -22,02 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para 35,22 M de parámetros (aproximadamente 141 MB solo de pesos, más activaciones y tokenizador); el modelo base sin comprimir requiere unos 438 MB en float32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o incluso iGPU con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna; también en CPU.
- Opciones de despliegue: PyTorch con la librería `neuralops` (reconstrucción mediante `compress_model` y carga del state dict), API `load_surgeried_model` de NeuralOps Hub, y exportación a ONNX o TorchScript si se requiere. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-hybrid-svd-layer-sst2 (k=32) | 35,22 M | No disponible | 69,61 % | MIT | Hugging Face (Hooshaai) |
| google-bert/bert-base-uncased (teacher) | 109,48 M | 512 tokens | 91,63 % (declarado) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2 | 66 M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| RoBERTa-base SST-2 | 125 M | 512 tokens | No disponible en la informacion | MIT | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado resultados de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se incluyen cifras no verificadas.

## Limitaciones y advertencias

- La precisión en SST-2 (69,61 %) es 22,02 puntos inferior a la del profesor (91,63 %); el modelo no es adecuado para producción con requisitos de precisión altos sin un ajuste adicional.
- El resultado zero-shot en k=32 es de 50,92 %, prácticamente aleatorio; la utilidad del checkpoint depende íntegramente del proceso de LoRA healing.
- Solo soporta inglés; no hay capacidades multilingües.
- El modelo es un clasificador de sentimiento binario; no genera texto ni razona, y no debe usarse para tareas fuera de la clasificación.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto al de SST-2.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de `bert-base-uncased`, hereda los sesgos del corpus de preentrenamiento original.
- Restricciones de licencia: MIT, permite uso comercial con atribución; el código de NeuralOps se distribuye bajo MIT según el enlace de licencia del repositorio.
- Caveat de producción: la carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar el state dict (`strict=False`); no es un checkpoint estándar de `transformers` cargable directamente con `AutoModelForSequenceClassification.from_pretrained`.
- El repositorio tiene 57 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente de los resultados declarados.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-hybrid-svd-layer-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/hybrid_svd_layer.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
