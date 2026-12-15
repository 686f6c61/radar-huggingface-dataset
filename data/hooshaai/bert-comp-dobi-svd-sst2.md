# Hooshaai/bert-comp-dobi-svd-sst2

## Resumen

`bert-comp-dobi-svd-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido comprimiendo físicamente `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) mediante la técnica `dobi_svd` del proyecto NeuralOps, con rango seleccionado k=64 y un posterior "LoRA healing" de recuperación. El resultado es un modelo de 35,17 M de parámetros (–67,88 %), es decir, una ratio de compresión física de 3,11x, empaquetado en un único `pytorch_model.bin` de unos 67,2 MB.

Lo relevante no es su calidad —muy lejos del profesor original— sino que sirve como ejemplo reproducible de un pipeline de compresión agresiva con recuperación mediante adaptadores de bajo rango sobre un benchmark estándar (GLUE SST-2). El modelo base fine-tuneado alcanza el 91,63 % de accuracy en SST-2; este checkpoint comprimido se queda en 64,22 %, una pérdida de 27,41 puntos porcentuales.

Es un artefacto de investigación y demostración del ecosistema NeuralOps (librería `neuralops`, no `transformers` estándar), con licencia MIT y muy poca tracción (87 descargas, 0 likes en el momento de la consulta). No está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), comprimido con SVD de bajo rango (`dobi_svd`) |
| Parametros totales | 35.170.562 (modelo comprimido); base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el BERT-base original soporta 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 según el binario) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json` personalizado y `compression_summary.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: 12 capas de encoder transformer con atención bidireccional, 768 de dimensión oculta y 109,48 M de parámetros. Sobre esa base pre-entrenada se hizo un fine-tuning de clasificación binaria (2 etiquetas) en GLUE SST-2, que alcanzó el 91,63 % de accuracy en validación.

El checkpoint publicado aplica compresión SVD (`dobi_svd`, implementado en `neuralops/compression/svd/dobi_svd.py`) con rango k=64, reduciendo los parámetros a 35,17 M (–67,88 %). Según la model card, cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2. No se describe en la información disponible el corpus de pre-entrenamiento original de BERT (BookCorpus y Wikipedia en inglés) ni detalles adicionales del proceso de fine-tuning.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos tipo SST-2.
- Inferencia estándar de `BertForSequenceClassification` tras reconstruir la topología comprimida con `neuralops`.
- Carga directa desde el Hub mediante `neuralops.hub.load_surgeried_model`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un clasificador de dos clases.
- Capacidad multilingüe: no, únicamente inglés.

## Casos de uso

- Reproducción de experimentos de compresión de modelos: sirve para validar pipelines de SVD de bajo rango y LoRA healing sobre un benchmark conocido (SST-2) y comparar ratios de compresión frente a accuracy.
- Evaluación comparativa de técnicas de compresión: permite contrastar `dobi_svd` con otros métodos (poda, cuantización, destilación) usando la misma base y el mismo conjunto de validación.
- Docencia e investigación en eficiencia de modelos: ejemplo tangible de la curva de Pareto entre tamaño y rendimiento (k=256, 128, 64 y 32) con métricas publicadas.
- Prototipado de clasificadores de sentimiento de baja huella: en entornos con restricciones de memoria muy severas (menos de 100 MB de pesos) y donde una accuracy del ~64 % sea aceptable.
- Integración en pipelines de CI para regresión de compresión: el `compression_summary.json` y el script de carga permiten comprobar automáticamente que una nueva versión del compresor no empeora las métricas.
- Benchmarking de infraestructura de inferencia: modelo pequeño (35 M de parámetros) útil para medir latencia y throughput de frameworks como vLLM o TGI sin coste elevado de GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card (no verificados):

| Modelo | Dataset | Split | Accuracy |
|---|---|---|---|
| Profesor (BERT-base fine-tuneado) | GLUE SST-2 | validation | 91,63 % |
| `bert-comp-dobi-svd-sst2` (k=64, LoRA healing) | GLUE SST-2 | validation | 64,22 % |
| k=64 zero-shot (sin healing) | GLUE SST-2 | validation | 51,38 % |
| k=32 (LoRA healing) | GLUE SST-2 | validation | 65,83 % |
| k=128 / k=256 (LoRA healing) | GLUE SST-2 | validation | 50,92 % |

Nota: la model card reporta 872 muestras de validación, mientras que el split estándar de SST-2 en GLUE tiene 872 ejemplos; se indica tal cual. La accuracy de 64,22 % supone una paridad de –27,41 puntos frente al profesor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (35,17 M de parámetros ≈ 140 MB de pesos más activaciones) y del orden de 70–150 MB en float16.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; no requiere A100, H100 ni similares.
- Cabe holgadamente en GPU de consumo: RTX 3090 (usada por el autor para la evaluación), RTX 4090, RTX 3060, e incluso en CPU.
- Opciones de despliegue: no es un checkpoint estándar de `transformers`; requiere reconstruir la topología con `neuralops.core.compression_pipeline.compress_model` y cargar el `state_dict` con `strict=False`, o usar `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-dobi-svd-sst2` (este) | 35,17 M | no disponible (base 512) | 64,22 % | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` fine-tuneado en SST-2 | 109,48 M | 512 | 91,63 % (profesor reportado) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | ~92–93 % (referencia pública) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | ~91 % (referencia pública) | Apache 2.0 | Hugging Face, `transformers` estándar |

La comparativa muestra que la compresión a 35 M de parámetros sacrifica más de 25 puntos de accuracy frente a alternativas destiladas de tamaño similar que sí mantienen el rendimiento. Los datos de los modelos de referencia son aproximados y no provienen de la información proporcionada.

## Limitaciones y advertencias

- Pérdida severa de accuracy: 64,22 % frente al 91,63 % del profesor; en una tarea binaria esto está muy cerca del azar (50 %).
- El "LoRA healing" no recupera el rendimiento de forma consistente: en k=128 y k=256 la accuracy curada (50,92 %) es incluso inferior a la zero-shot (52,41 %).
- La accuracy de 64,22 % está marcada como `verified: false` en el `model-index`; no ha sido verificada de forma independiente.
- Riesgo de alucinación no aplica (es un clasificador), pero sí de clasificaciones erróneas sistemáticas por la degradación de los pesos.
- Solo inglés; no hay soporte multilingüe.
- Dependencia de la librería `neuralops` y de un procedimiento de carga no estándar (`compress_model` + `load_state_dict(strict=False)`); no es plug-and-play con `transformers`.
- Licencia MIT, por lo que el uso comercial está permitido, pero el modelo no es apto para producción dado su rendimiento.
- La model card parece truncada en la sección de citación; falta información sobre el proceso de entrenamiento y sobre el dataset exacto usado en el fine-tuning.
- Repositorio con muy poca tracción (87 descargas, 0 likes) y sin mantenimiento aparente más allá de la actualización de diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-dobi-svd-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor `dobi_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/dobi_svd.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
