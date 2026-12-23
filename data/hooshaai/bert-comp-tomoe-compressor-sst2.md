# Hooshaai/bert-comp-tomoe-compressor-sst2

## Resumen

`Hooshaai/bert-comp-tomoe-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109,5 M de parámetros, 12 capas, dimensión oculta 768), afinado originalmente sobre GLUE SST-2 y posteriormente comprimido mediante el motor `ToMoECompressor` de la librería NeuralOps. El modelo resultante tiene 77.965.346 parámetros, lo que supone una reducción del 28,79 % y una ratio de compresión física de 1,404x respecto al BERT-base original.

La técnica aplicada, etiquetada como `tomoe_compressor` dentro de la familia `low_rank`, sustituye capas feed-forward y de proyección densas por equivalentes con estructura MoE y factores de bajo rango, a los que se añade un proceso de "LoRA healing" (adaptadores LoRA de rango r=8, 50 pasos, lr=2e-4) para intentar recuperar precisión tras la compresión. El checkpoint publicado corresponde al rango k=128, seleccionado como punto de Pareto dentro de una evaluación multi-rango (k=256, 128, 64 y 32).

Su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible para estudiar el compromiso entre ratio de compresión y precisión en modelos transformer pequeños. El resultado declarado por el autor es una accuracy de 52,41 % en la partición de validación de GLUE SST-2, frente al 91,63 % del profesor sin comprimir, lo que evidencia una degradación severa y convierte al modelo en una referencia de lo que ocurre cuando la compresión agresiva no va acompañada de recuperación efectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), modificada con `ToMoECompressor` (capas FFN/proyección reemplazadas por equivalentes MoE de bajo rango) |
| Parametros totales | 77.965.346 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no se documenta el número de expertos ni la política de enrutamiento) |
| Longitud de contexto | no disponible en la informacion proporcionada (el BERT-base subyacente admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`, 151,5 MB); requiere reconstruir la topología con NeuralOps antes de cargar el `state_dict` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 109.483.778 parámetros y dimensión oculta 768, afinado para clasificación binaria de sentimiento (2 etiquetas) sobre GLUE SST-2. Sobre esa base se aplica `ToMoECompressor`, un compresor de la familia `low_rank` que, según la model card, "reemplaza dinámicamente capas feed-forward y de proyección densas por un equivalente MoE-ficado". El checkpoint publicado fija el rango k=128, con un recuento de parámetros de 77.965.346 (-28,79 %) y una ratio de compresión física de 1,404x.

El proceso de recuperación ("LoRA healing") se activa cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. En ese caso se aplican adaptadores LoRA de rango r=8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de la partición de validación de SST-2. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE SST-2, ni si hubo RLHF o DPO (poco probable en un modelo de clasificación).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia sobre textos cortos o medianos en inglés; el tokenizador es el vocabulario estándar `bert-base-uncased`.
- No soporta generación de texto, razonamiento multi-paso, código, matemáticas ni visión.
- No dispone de tool calling ni function calling: es un clasificador, no un modelo instructivo.
- No soporta modo "thinking" ni etiquetas think.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- Requiere reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar el `state_dict`; no es un checkpoint cargable directamente con `AutoModel.from_pretrained`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo devuelve una etiqueta binaria por texto; su uso realista es como componente de un pipeline de etiquetado masivo, aunque la accuracy de 52,41 % en SST-2 lo sitúa cerca del azar y obliga a validar contra un conjunto propio antes de producción.
- Reproducción de experimentos de compresión: sirve como artefacto de referencia para comparar `ToMoECompressor` con otras técnicas (poda, cuantización, destilación) sobre el mismo BERT-base y el mismo split de SST-2.
- Estudio del compromiso precisión-compresión: la tabla multi-rango (k=256, 128, 64, 32) permite trazar curvas de Pareto y evaluar si el "LoRA healing" aporta ganancias reales frente al coste computacional.
- Benchmark de pipelines de inferencia: al ser un modelo de 78 M de parámetros y 151,5 MB en disco, es adecuado para medir latencia y throughput en GPUs de consumo (RTX 3090, RTX 4090) sin saturar memoria.
- Docencia y formación en compresión de modelos: el repositorio incluye `compression_summary.json` con telemetría por rango, lo que facilita explicar cómo se mide la reducción de parámetros y su impacto en métricas downstream.
- Filtrado preliminar de textos en inglés en entornos de bajo presupuesto: si se acepta una precisión moderada, puede usarse como primera pasada para descartar textos claramente positivos o negativos antes de un modelo mayor; no es recomendable como clasificador único en producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (no verificados):

| Modelo / Rango | Ratio físico | Parámetros (reducción) | Accuracy SST-2 val | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|
| BERT-base profesor | 1,00x | 109.483.778 (0 %) | 91,63 % | — |
| k=256 | 1,10x | 99.816.482 (-8,8 %) | 49,08 % | -42,55 % |
| k=128 (publicado) | 1,40x | 77.965.346 (-28,8 %) | 52,41 % (con LoRA) | -39,22 % |
| k=64 | 2,13x | 51.423.266 (-53,0 %) | 49,20 % (con LoRA) | -42,43 % |
| k=32 | 2,87x | 38.152.226 (-65,2 %) | 49,08 % (con LoRA) | -42,55 % |

La accuracy zero-shot reportada para todos los rangos es 49,08 %, es decir, prácticamente el azar en una tarea binaria. El "LoRA healing" solo mejora de forma apreciable en k=128 (de 49,08 % a 52,41 %); en k=64 el incremento es de 0,12 puntos y en k=256 y k=32 no hay mejora. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en fp32 para 78 M de parámetros, más el overhead de activaciones; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la empleada por el autor para la evaluación; cualquier RTX 3060, RTX 4090, A100 o H100 es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga requiere la librería `neuralops` (`load_surgeried_model` o `compress_model` + `load_state_dict`), por lo que el despliegue estándar con `transformers` no es directo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 val acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `Hooshaai/bert-comp-tomoe-compressor-sst2` (k=128) | 77,97 M | no disponible (base: 512) | 52,41 % (declarado) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 | 91,63 % (declarado) | Apache 2.0 | Hugging Face, `transformers` estándar |
| BERT-base comprimido con poda/cuantización típica | variable | 512 | no disponible | variable | variable |

La comparación directa con el profesor muestra una pérdida de 39,22 puntos de accuracy a cambio de una reducción del 28,8 % de parámetros, un compromiso desfavorable frente a alternativas de cuantización (por ejemplo, BERT-base en int8 mantiene habitualmente más del 90 % de la accuracy con una reducción de tamaño similar). No se dispone de datos de otros modelos comprimidos comparables en la información proporcionada.

## Limitaciones y advertencias

- Accuracy de 52,41 % en SST-2: muy por debajo del profesor (91,63 %) y apenas por encima del azar (50 %). No es apto para producción como clasificador de sentimiento sin un reentrenamiento o recuperación adicional.
- La evaluación se realizó sobre 872 muestras de validación; no se reportan intervalos de confianza ni evaluación en test.
- El checkpoint no es cargable directamente con `AutoModel`/`BertForSequenceClassification.from_pretrained`; exige reconstruir la topología con NeuralOps, lo que añade una dependencia externa y riesgo de incompatibilidad de versiones.
- El autor reporta el repositorio bajo el identificador `tahamajs/bert-comp-tomoe-compressor-sst2` en los ejemplos de código, mientras que el ID de Hugging Face es `Hooshaai/bert-comp-tomoe-compressor-sst2`; conviene verificar cuál es el repositorio activo antes de usarlo.
- El proceso de "LoRA healing" solo se aplicó con 50 pasos y 45 segundos de presupuesto; no hay evidencia de que un entrenamiento más largo recupere la precisión perdida.
- Licencia MIT declarada, pero el enlace de licencia apunta al repositorio `tahamajs/NeuralOps`; verificar compatibilidad con el uso comercial previsto.
- Solo inglés; no se declaran capacidades multilingües ni de otro tipo.
- Sesgos conocidos: no documentados en la información disponible; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-tomoe-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/tomoe_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
