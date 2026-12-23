# Hooshaai/bert-comp-astro-quantizer-sst2

## Resumen

`bert-comp-astro-quantizer-sst2` es un checkpoint de `google-bert/bert-base-uncased` (BERT-Base uncased, 12 capas, dimensión oculta 768, 109.483.778 parámetros) afinado en GLUE SST-2 y posteriormente procesado con el motor de compresión `astro_quantizer` de la librería NeuralOps, desarrollada por el autor Hooshaai (repositorio `tahamajs/NeuralOps`). El modelo resuelve una tarea concreta de clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) y se publica como ejemplo de la "compressor zoo" de NeuralOps.

Su relevancia es metodológica más que de rendimiento bruto: demuestra el flujo de cuantización uniforme min-max/simétrica con asignación adaptativa de bits por canal guiada por la información de Fisher, junto con un mecanismo de "LoRA healing" (adaptadores LoRA de rango 8, 50 pasos, lr=2e-4) que se activa cuando la compresión degrada la precisión más de 2 puntos. En el rango publicado (`k=32`) el ratio de compresión físico es 1,00x, es decir, no hay reducción real de parámetros: el checkpoint conserva los 109.483.778 parámetros del modelo base y un tamaño de repo de 0,2 GB.

El resultado declarado en la validación de SST-2 (872 muestras) es 91,86 % de accuracy, frente al 91,63 % del profesor de referencia (+0,23 puntos). El modelo está pensado para experimentación con pipelines de compresión en PyTorch, no como un clasificador de sentimiento listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base uncased (12 capas, dimensión oculta 768) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base BERT-Base, típicamente 512 tokens, no declarado en la ficha) |
| Tipos de cuantizacion | Cuantización uniforme min-max / simétrica con asignación adaptativa de bits por canal (Fisher-Adaptive Bit Allocation), rango configurable `[min_bits, max_bits]`; en el checkpoint publicado el ratio físico es 1,00x (sin reducción efectiva) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) junto con `config.json`, `compression_summary.json` y activos del tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

La base es `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y 768 de dimensión oculta, afinado para clasificación de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `AstroQuantizer` de NeuralOps, que implementa cuantización uniforme min-max/simétrica con asignación adaptativa de bits por canal de salida basada en la información de Fisher. El compresor soporta envoltorios `LoRALinear`, `nn.Linear` y `Conv1D` (GPT-2), y dispone de un parámetro `target_attention_only` que omite FFN/MLP y preserva las cabezas de clasificación.

El pipeline evalúa varios rangos (`k=256, 128, 64, 32`) sobre la partición de validación de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Si la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, se activa un "LoRA healing" con adaptadores de rango 8, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. En los cuatro rangos publicados el ratio físico es 1,00x y la reducción de parámetros es del 0,0 %, por lo que el healing no llegó a aplicarse (`LoRA Recovery Applied: False`). No se declaran detalles sobre el dataset de entrenamiento (número de tokens, composición) ni sobre el uso de RLHF o DPO; el único conjunto de datos referenciado es `nyu-mll/glue` en su configuración `sst2`.

## Capacidades

- Clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia estándar de transformer encoder bidireccional con tokenizador WordPiece de `bert-base-uncased`.
- Reconstrucción del grafo comprimido mediante `compress_model` de NeuralOps antes de cargar el state dict con `strict=False`.
- Evaluación comparativa de ratios de compresión (`k=256, 128, 64, 32`) con telemetría en `compression_summary.json`.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.
- No se declara soporte multilingüe: únicamente inglés.

## Casos de uso

- Clasificación de sentimiento en reseñas cortas en inglés: el modelo recibe texto tokenizado con el vocabulario de `bert-base-uncased` y devuelve una etiqueta binaria; su accuracy declarada de 91,86 % en SST-2 lo hace utilizable como línea base en experimentos de análisis de opinión.
- Investigación en compresión de modelos: sirve como caso reproducible para comparar `astro_quantizer` frente a otras técnicas de cuantización, ya que el repositorio incluye `compression_summary.json` con la telemetría de los rangos evaluados.
- Validación de pipelines de "LoRA healing": el checkpoint documenta el criterio de activación (caída > 2,0 puntos y reducción > 1,10x) y permite reproducir el flujo completo con `compress_model` y carga de pesos con `strict=False`.
- Filtrado de comentarios en pipelines de datos en inglés: puede emplearse como clasificador rápido de polaridad en procesos de curación de datasets, siempre que se acepte la ausencia de garantías de calibración.
- Benchmark de referencia para modelos comprimidos: al conservar el 100 % de los parámetros con 91,86 % de accuracy, funciona como control frente a variantes con reducción real de parámetros en estudios de Pareto.
- Docencia y demostración de cuantización adaptativa: el código de ejemplo del repositorio (descarga de `pytorch_model.bin`, reconstrucción del grafo y predicción) permite ilustrar el ciclo completo de compresión y evaluación en una GPU de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 91,86 % |

Evaluación multi-rango declarada por el autor (RTX 3090, 872 muestras):

| Rank (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,86 % | 91,86 % | +0,23 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,5 millones de parámetros en precisión completa el peso ronda los 0,44 GB en fp32 y unos 0,22 GB en fp16, a lo que hay que sumar activaciones y el grafo reconstruido por NeuralOps.
- GPU recomendadas: el autor declara evaluaciones en NVIDIA GeForce RTX 3090 (24 GB). No se especifican otras GPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros es apto para GPU de gama media y consumer; no se aportan mediciones concretas por modelo.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El flujo declarado es PyTorch con `transformers` (`AutoTokenizer`, `BertForSequenceClassification`) más `neuralops.core.compression_pipeline.compress_model` para reconstruir el grafo antes de cargar el state dict.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-astro-quantizer-sst2` | 109.483.778 | no disponible | 91,86 % (validacion, declarado por el autor) | MIT | Hugging Face, libreria `neuralops` |
| `google-bert/bert-base-uncased` (base) | 109.483.778 | no disponible | no disponible en la informacion | Apache 2.0 (modelo base referenciado) | Hugging Face, libreria `transformers` |
| Profesor de referencia del estudio NeuralOps | no disponible | no disponible | 91,63 % (declarado por el autor) | no disponible | no disponible (referencia interna del informe) |

No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado no aplica reducción real de parámetros: el ratio de compresión es 1,00x y la reducción es del 0,0 %, por lo que no debe presentarse como un modelo comprimido en sentido estricto.
- La accuracy de 91,86 % está marcada como no verificada (`verified: false`) y procede únicamente del autor.
- Sesgos conocidos: no se documentan; al derivar de `bert-base-uncased` y de SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Riesgo de alucinación: no aplica a una tarea de clasificación, pero no hay información sobre calibración de probabilidades ni sobre umbrales de confianza.
- Limitaciones de idioma: solo inglés; el tokenizador WordPiece de `bert-base-uncased` no está pensado para otros idiomas.
- Restricciones de licencia: MIT para este checkpoint, con enlace a la licencia del repositorio NeuralOps; el modelo base `google-bert/bert-base-uncased` tiene su propia licencia, que debe revisarse por separado antes de uso comercial.
- La carga requiere reconstruir el grafo con `compress_model` y usar `strict=False` en `load_state_dict`, lo que puede ocultar discrepancias entre pesos esperados y cargados.
- El repositorio tiene 39 descargas y 0 likes; no hay evidencia de uso en producción ni de validación independiente.
- La model card incluye un identificador de repositorio distinto (`tahamajs/bert-comp-astro-quantizer-sst2`) en el código de ejemplo, mientras que el ID publicado es `Hooshaai/bert-comp-astro-quantizer-sst2`; conviene verificar la ruta antes de ejecutar el script.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-astro-quantizer-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/astro_quantizer.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
