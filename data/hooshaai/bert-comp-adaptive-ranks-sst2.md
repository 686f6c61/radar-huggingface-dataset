# Hooshaai/bert-comp-adaptive-ranks-sst2

## Resumen
`bert-comp-adaptive-ranks-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (clasificación de sentimiento en inglés) y posteriormente comprimido mediante la técnica `AdaptiveRanksCompressor` de la librería NeuralOps. El modelo pertenece al "Compressor Zoo" del autor (Hooshaai / tahamajs) y muestra un caso de estudio de compresión SVD con selección dinámica de rango por capa, seguida de un ajuste LoRA de recuperación ("LoRA healing").

El checkpoint serializado corresponde al rango `k=256`, con 67.034.882 parámetros (reducción del 38,8 % frente a los 109.483.778 del BERT-base original, ratio de compresión físico de 1,63x) y una precisión del 75,80 % en la partición de validación de SST-2, frente al 91,63 % del modelo profesor. Es relevante como referencia reproducible de compresión de modelos transformer y como ejemplo de evaluación Pareto multi-rango (k=256, 128, 64, 32) con curación LoRA selectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta 768), comprimido con AdaptiveRanksCompressor (SVD de rangos adaptativos por capa) |
| Parametros totales | 67.034.882 (reducción del 38,77 % respecto a 109.483.778) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-base estándar: 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict comprimido con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased` (12 capas, 768 dimensiones, 109.483.778 parámetros) y se comprime con `AdaptiveRanksCompressor`, un operador de la familia SVD que selecciona el rango de truncamiento por capa de forma dinámica según el espectro de energía de los valores singulares. El rango elegido para el checkpoint publicado es `k=256`, lo que reduce el número de parámetros a 67.034.882 (1,633x de compresión física).

Tras la compresión se aplica "LoRA healing" (adaptadores de rango r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) cuando la caída de precisión en zero-shot supera el 2,0 % con una reducción mayor de 1,10x. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). El modelo profesor de referencia alcanza 91,63 % de precisión en SST-2.

## Capacidades
- Clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) sobre textos cortos tipo reseña.
- Generación de logits para dos clases mediante `BertForSequenceClassification` (`num_labels=2`).
- Inferencia sobre entradas tokenizadas con el vocabulario estándar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Reconstrucción del grafo comprimido mediante la API de NeuralOps (`compress_model` + carga del state dict con `strict=False`).
- Carga directa con la API universal de NeuralOps Hub (`load_surgeried_model`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso
- Análisis de sentimiento en reseñas de producto: el modelo clasifica textos cortos en inglés en dos clases; es adecuado por su tamaño reducido (128 MB) y su pipeline `text-classification` estándar.
- Filtrado de comentarios en foros o redes sociales: permite preclasificar mensajes negativos o positivos con un modelo de 67 M de parámetros desplegable en CPU o GPU consumer.
- Línea base de investigación en compresión de modelos: sirve como referencia reproducible para comparar técnicas SVD o de poda frente al profesor BERT-base en SST-2.
- Evaluación de pipelines de "LoRA healing": el repositorio incluye telemetría multi-rango (`compression_summary.json`) útil para estudiar el compromiso precisión/compresión.
- Prototipado en entornos con recursos limitados: el checkpoint de 128 MB cabe en memoria de GPUs consumer modestas y en contenedores pequeños.
- Docencia y demostraciones de NeuralOps: los scripts de "Quick Start" permiten reconstruir y ejecutar el modelo comprimido paso a paso.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card) en GLUE SST-2, partición de validación (872 muestras):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot Acc | Healed Acc | Parity vs Teacher (91,63 %) |
|---|---|---|---|---|---|
| 256 (publicado) | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 75,80 % (LoRA) | -15,83 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 61,47 % (LoRA) | -30,16 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 50,92 % (LoRA) | -40,71 % |
| 32 | 3,67x | 29.859.842 (-72,7 %) | 50,00 % | 68,12 % (LoRA) | -23,51 % |

La métrica oficial del model-index para el checkpoint publicado es `accuracy = 75,8` (marcada como `verified: false`).

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint pesa 128 MB en `pytorch_model.bin`, por lo que la inferencia en FP32 requiere aproximadamente 300-400 MB de VRAM sumando activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el tamaño no exige ese hardware.
- Cabe en GPU consumer: sí, en cualquier RTX/GTX moderna (por ejemplo, RTX 3050, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el flujo oficial es `transformers` + `neuralops` (reconstrucción del grafo comprimido y carga del state dict).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-adaptive-ranks-sst2` (este) | 67,0 M | no disponible | 75,80 % | MIT | Hugging Face (53 descargas) |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,5 M | 512 tokens (estándar BERT) | 91,63 % (baseline del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M aprox. | 512 tokens (estándar DistilBERT) | no disponible en la información | Apache 2.0 | Hugging Face |

La comparativa con DistilBERT se incluye por tamaño similar, pero los datos de precisión de ese modelo no están en la información proporcionada.

## Limitaciones y advertencias
- Caída de precisión notable frente al profesor: 75,80 % frente a 91,63 % (-15,83 puntos) en SST-2, lo que limita su uso en producción sensible a la calidad.
- Solo inglés: el modelo está etiquetado con `language: en` y no se documenta soporte multilingüe.
- Tarea restringida: es un clasificador binario de sentimiento; no es un modelo generativo ni sirve para otras tareas sin reentrenamiento.
- Requiere reconstrucción del grafo comprimido con NeuralOps: no es un checkpoint estándar de `transformers` y necesita `compress_model` antes de cargar el state dict (`strict=False`).
- Riesgo de sesgos heredados de `bert-base-uncased` y de SST-2 (dominio de reseñas de películas), no analizados en la ficha.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios fuera de SST-2.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni evaluación fuera del conjunto de validación de SST-2.
- Métrica marcada como `verified: false` en el model-index: no hay verificación independiente de los resultados.
- El repositorio tiene muy baja adopción (53 descargas, 0 likes) y no se documentan pruebas en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-adaptive-ranks-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/adaptive_ranks.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/nyu-mll/glue
