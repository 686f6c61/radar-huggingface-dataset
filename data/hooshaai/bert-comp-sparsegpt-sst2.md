# Hooshaai/bert-comp-sparsegpt-sst2

## Resumen

`Hooshaai/bert-comp-sparsegpt-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768), afinado sobre GLUE SST-2 y procesado con el compresor `SparseGPTCompressor` de la librería NeuralOps. El modelo se publica como ejemplo de la "Compressor Zoo" de NeuralOps, una iniciativa que documenta checkpoints comprimidos y, en su caso, reparados mediante LoRA ("LoRA healing").

El punto de interés es metodológico más que de rendimiento: el checkpoint empaquetado corresponde al rango `k=256`, que según la propia model card no aplica reducción física de parámetros (`1.00x`, `-0.0%`), de modo que el artefacto conserva el tamaño completo de BERT-base. La precisión declarada en la validación de SST-2 es 87,27 %, frente al 91,63 % del modelo profesor, una caída de 4,36 puntos. La model card publica además una tabla Pareto con rangos `k=256, 128, 64, 32`, donde la precisión cae hasta 58,03 % en `k=32`.

Es relevante ahora porque ilustra el ecosistema emergente de herramientas de compresión (poda estructurada 2:4, sparsity no estructurada, compensación OBS) integradas en pipelines reproducibles, aunque el checkpoint concreto no ofrece todavía una ventaja de eficiencia medible sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (12 capas, dimensión oculta 768, 12 cabezas de atención) |
| Parametros totales | 109.483.778 (sin reducción: `-0.00%` respecto al base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (BERT-base estándar: 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 según el estado serializado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); assets de tokenizer de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |
| Compresor | `SparseGPTCompressor` (registro `sparsegpt`, familia `pruning`) |
| Rango de compresión | `k=256` (rango destacado y empaquetado) |
| Tarea | Clasificación de texto (2 clases: negativo / positivo) |
| Librería | `neuralops` |
| Tamaño del repositorio | 0,5 GB |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas con 109,48 millones de parámetros, preentrenado con objetivos de masked language modeling y next sentence prediction. Sobre esa base se realizó un ajuste fino de clasificación de secuencias (2 etiquetas) en GLUE SST-2, el corpus de análisis de sentimiento de frases de Stanford.

La compresión se aplica con `SparseGPTCompressor`, que implementa poda capa por capa de segundo orden con compensación de pesos mediante Optimal Brain Surgeon (OBS). El compresor soporta sparsity no estructurada, sparsity por bloques y sparsity estructurada estricta 2:4. Según la model card, cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos). En el rango empaquetado (`k=256`) el campo `LoRA Recovery Applied` es `False`: no hubo reducción física ni reparación LoRA. La evaluación se realizó en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (negativo / positivo) sobre frases y textos cortos.
- Extracción de representaciones contextuales mediante el encoder BERT subyacente (útil para fine-tuning posterior en otras tareas de clasificación).
- Inferencia zero-shot sobre SST-2 sin necesidad de reentrenamiento adicional, según los resultados declarados.
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de clasificación.
- No dispone de modo de razonamiento ("thinking mode"), visión, audio ni capacidades multimodales.
- Soporte multilingüe limitado al inglés (el vocabulario `uncased` de BERT-base está orientado a inglés).

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés en positivo o negativo; su ventana de contexto y su ajuste específico en SST-2 lo hacen adecuado para volúmenes altos de texto breve con latencia baja.
- Moderación de comentarios en plataformas en inglés: permite filtrar mensajes con carga negativa antes de la revisión humana, usando la salida de logits para umbralizar la confianza.
- Monitorización de opinión en redes sociales: clasificación por lotes de tuits o publicaciones en inglés para construir series temporales de sentimiento.
- Enriquecimiento de pipelines de análisis de encuestas abiertas: etiquetado automático de respuestas de texto libre en inglés (NPS, encuestas de satisfacción) antes de agregar métricas.
- Benchmark interno de compresión de modelos: el checkpoint sirve como referencia reproducible para comparar técnicas de poda (SparseGPT frente a otras) sobre una tarea estándar como SST-2, con la tabla Pareto ya publicada.
- Filtrado previo en sistemas de recuperación: puntuar documentos o pasajes en inglés por polaridad para descartar contenido negativo en un pipeline de búsqueda o recomendación.
- Evaluación académica de "LoRA healing": el repositorio documenta el efecto de la reparación LoRA en rangos bajos (`k=128, 64, 32`), útil como caso de estudio en experimentos de compresión.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo / rango | Dataset | Métrica | Valor |
|---|---|---|---|
| `bert-comp-sparsegpt-sst2` (k=256) | GLUE SST-2 (validación) | Accuracy | 87,27 % |
| Profesor (`bert-base-uncased` afinado) | GLUE SST-2 (validación) | Accuracy | 91,63 % |
| Rango k=128 | GLUE SST-2 (validación) | Accuracy | 75,57 % |
| Rango k=64 | GLUE SST-2 (validación) | Accuracy | 62,84 % |
| Rango k=32 | GLUE SST-2 (validación) | Accuracy | 58,03 % |

Todos los rangos evaluados muestran una ratio de compresión física de `1.00x` (109.483.778 parámetros, `-0.0%`), por lo que la caída de precisión no va acompañada de ahorro de parámetros en esta configuración.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en pesos (451,9 MB declarados) más overhead de activaciones; con batch pequeño cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB). Funciona en RTX 4090, A100, H100 y GPUs consumer de gama media (RTX 3060, GTX 1660, etc.).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la model card documenta carga mediante `neuralops.hub.load_surgeried_model` y reconstrucción manual con `neuralops.core.compression_pipeline.compress_model` más `transformers`. No se documentan exportaciones a GGUF, ONNX ni integración con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El coste de reconstrucción incluye ejecutar el pipeline de compresión antes de cargar los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-sparsegpt-sst2` (k=256) | 109,48 M | No disponible | 87,27 % | MIT | Hugging Face (repo NeuralOps) |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` afinado en SST-2 | 66 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| `roberta-base` afinado en SST-2 | 125 M | 512 tokens | No disponible en la información | MIT | Hugging Face |

El checkpoint comprimido no supera al profesor en precisión y, en el rango empaquetado, tampoco reduce parámetros; su ventaja es la reproducibilidad del pipeline NeuralOps y la trazabilidad de los rangos evaluados.

## Limitaciones y advertencias

- El checkpoint empaquetado (k=256) no aplica reducción física: `1.00x` de compresión y `-0.0%` de parámetros eliminados, por lo que no ofrece ahorro de memoria ni de cómputo frente a `bert-base-uncased`.
- Caída de precisión de 4,36 puntos respecto al profesor (87,27 % frente a 91,63 %), y degradación severa en rangos bajos (58,03 % en k=32), lo que desaconseja su uso en producción con esos rangos.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Modelo exclusivamente en inglés; no soporta otros idiomas.
- Tarea limitada a clasificación binaria de sentimiento; no es un modelo generativo ni apto para razonamiento, código o agentes.
- Riesgo de sesgo heredado del corpus de preentrenamiento de BERT-base y de las anotaciones de SST-2 (dominio de reseñas de cine), con posible degradación en dominios distintos.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- La licencia MIT del repositorio enlaza a la licencia del proyecto NeuralOps; conviene revisar las condiciones del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) antes de uso comercial.
- La carga requiere la librería `neuralops` y ejecutar el pipeline de compresión antes de aplicar el state dict; no es un `from_pretrained` estándar de `transformers`.
- El repositorio tiene 33 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- La model card menciona el identificador `tahamajs/bert-comp-sparsegpt-sst2` en sus ejemplos, distinto del ID del repositorio (`Hooshaai/bert-comp-sparsegpt-sst2`); hay que ajustar el `repo_id` en el código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-sparsegpt-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementación de SparseGPTCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/sparsegpt.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
