# Hooshaai/bert-comp-auto-svd-sst2

## Resumen

`bert-comp-auto-svd-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, comprimido mediante la técnica `auto_svd` (AutoSVDCompressor) de la librería NeuralOps y ajustado posteriormente con LoRA ("LoRA healing") sobre el conjunto GLUE SST-2. Lo publica el usuario Hooshaai (los ejemplos de la model card apuntan al repositorio `tahamajs/NeuralOps`) como parte de un "compressor zoo" orientado a estudiar la relación entre ratio de compresión y precisión en modelos transformer.

El modelo reduce el número de parámetros de 109.483.778 a 69.414.338 (−36,60 %, ratio físico de compresión 1,577x) manteniendo la arquitectura BERT-base de 12 capas y dimensión oculta 768. El checkpoint serializado corresponde al rango de compresión k=32, seleccionado como punto de Pareto tras evaluar k=256, 128, 64 y 32 sobre la partición de validación de SST-2 (872 muestras).

Su relevancia es metodológica más que de rendimiento: documenta de forma reproducible el coste en precisión de la compresión SVD agresiva (de 91,63 % del profesor a 73,28 % tras el ajuste LoRA, con 61,70 % en modo zero-shot) y sirve como referencia para pipelines de compresión de modelos pequeños en entornos con recursos limitados. No es un modelo destinado a producción por su caída de precisión, sino una pieza de investigación sobre compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta 768), comprimido con SVD de rango bajo y ajuste LoRA |
| Parametros totales | 69.414.338 (modelo base original: 109.483.778; reducción del 36,60 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base `bert-base-uncased` soporta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`; la model card menciona "quantization buffers" genéricos sin detallar) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch con factores de rango bajo y adaptadores LoRA integrados), `config.json`, `compression_summary.json`, assets de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, D=768, 109.483.778 parámetros) y aplica el compresor `AutoSVDCompressor` de NeuralOps, que combina un perfilado de sensibilidad basado en Fisher y Gram con una asignación de rangos multiobjetivo de Pareto. El resultado es una factorización SVD de rango bajo de las matrices del transformer, con rango de exhibición k=32 y un ratio de compresión físico de 1,577x (36,60 % de parámetros eliminados). La model card indica que el perfilado evalúa los rangos k=256, 128, 64 y 32, y que todos convergen al mismo número de parámetros comprimidos (69.414.338) en la evaluación reportada.

El ajuste posterior ("LoRA healing") se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x: se aplica LoRA con r=8 durante 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos, sobre GLUE SST-2. El profesor sin comprimir alcanza 91,63 % de precisión en validación; el modelo comprimido en zero-shot cae a 61,70 % y, tras el ajuste LoRA, recupera hasta 73,28 % (−18,35 puntos respecto al profesor). La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2.

## Capacidades

- Clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) sobre textos cortos, orientada a la tarea GLUE SST-2.
- Codificación de representaciones contextuales de texto en inglés mediante el encoder BERT subyacente.
- Inferencia con el pipeline `text-classification` de Hugging Face y con la API `load_surgeried_model` de NeuralOps.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés (vocabulario `bert-base-uncased`).
- Compatibilidad con el ecosistema NeuralOps para reconstruir la topología comprimida y cargar los pesos serializados.

## Casos de uso

- Investigación en compresión de modelos: sirve como punto de referencia reproducible para medir la caída de precisión de SVD de rango bajo con y sin ajuste LoRA en un transformer pequeño, comparando los rangos k=256, 128, 64 y 32 documentados en `compression_summary.json`.
- Análisis de sentimiento en prototipos académicos: para experimentos sobre reseñas o tuits en inglés donde el coste computacional importa más que la precisión máxima, el checkpoint ofrece 69,4 M de parámetros y un 36,6 % menos de peso que BERT-base.
- Validación de pipelines de compresión en CI: el script de reconstrucción de la model card permite verificar de forma automática que la carga de pesos comprimidos y el ajuste LoRA producen la precisión esperada (73,28 %) sobre un subconjunto de SST-2.
- Despliegue en entornos con memoria limitada: con 132,6 MB de pesos en disco, el modelo cabe en GPUs de gama baja y en CPU, útil para demos de clasificación de sentimiento en dispositivos periféricos o contenedores pequeños.
- Estudio de la técnica "LoRA healing": permite reproducir el protocolo de ajuste (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) y medir su efecto sobre la recuperación de precisión tras la compresión.
- Benchmarking de la librería NeuralOps: el checkpoint forma parte del "compressor zoo" y se usa para comparar el compresor `auto_svd` frente a otros compresores registrados en `COMPRESSOR_REGISTRY`.
- Filtrado de opiniones en inglés en entornos de bajo presupuesto: aunque con precisión moderada (73,28 %), puede emplearse como clasificador aproximado en tareas internas donde no se requiere exactitud alta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Modelo | Dataset / split | Métrica | Valor |
|---|---|---|---|
| `bert-comp-auto-svd-sst2` (k=32, con LoRA) | GLUE SST-2, validation (872 muestras) | Accuracy | 73,28 % |
| `bert-comp-auto-svd-sst2` (zero-shot, sin LoRA) | GLUE SST-2, validation | Accuracy | 61,70 % |
| Profesor `bert-base-uncased` fine-tuned en SST-2 | GLUE SST-2, validation | Accuracy | 91,63 % |

Evaluación multi-rango reportada por el autor (todos los rangos convergen al mismo recuento de parámetros en la tabla publicada):

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy con LoRA | Diferencia vs profesor |
|---|---|---|---|---|---|
| 256 | 1,58x | 69.414.338 (−36,6 %) | 61,70 % | 73,28 % | −18,35 |
| 128 | 1,58x | 69.414.338 (−36,6 %) | 61,70 % | 73,28 % | −18,35 |
| 64 | 1,58x | 69.414.338 (−36,6 %) | 61,70 % | 73,28 % | −18,35 |
| 32 (checkpoint publicado) | 1,58x | 69.414.338 (−36,6 %) | 61,70 % | 73,28 % | −18,35 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,6 GB en fp32 para un modelo de 69,4 M de parámetros (unos 278 MB de pesos en fp32, más activaciones y overhead del runtime); en fp16 rondaría los 140 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para ese hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: el flujo documentado usa `transformers` con `BertForSequenceClassification` más la librería NeuralOps para reconstruir la topología comprimida y cargar el state dict; también se ofrece `neuralops.hub.load_surgeried_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el formato `pytorch_model.bin` no es GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor menciona un presupuesto de 45 segundos para el ajuste LoRA en RTX 3090, pero no reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-auto-svd-sst2` (k=32) | 69,4 M | No disponible (base: 512 tokens) | 73,28 % | MIT | Hugging Face, librería NeuralOps |
| `google-bert/bert-base-uncased` fine-tuned en SST-2 (profesor) | 109,5 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face, transformers |
| `textattack/bert-base-uncased-SST-2` (referencia de la comunidad) | 109,5 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, transformers |

La comparación directa con DistilBERT es la más pertinente por tamaño (66,9 M frente a 69,4 M), pero no se dispone de cifras de precisión en la información proporcionada para establecer una comparación cuantitativa. El checkpoint comprimido se distingue por su licencia MIT y por la documentación de telemetría de compresión, pero su precisión (73,28 %) es sustancialmente inferior a la del profesor BERT-base (91,63 %).

## Limitaciones y advertencias

- Caída de precisión severa: 73,28 % frente al 91,63 % del profesor, una diferencia de 18,35 puntos. El modelo no es adecuado para aplicaciones donde se requiera una precisión cercana al estado del arte.
- En modo zero-shot (sin el ajuste LoRA ya integrado en el checkpoint) la precisión es de 61,70 %, apenas por encima del azar en una tarea binaria. Hay que asegurarse de cargar los pesos completos con los adaptadores LoRA integrados.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero al derivar de `bert-base-uncased` y entrenarse solo en inglés, hereda los sesgos del corpus de preentrenamiento y del conjunto SST-2 (reseñas de películas).
- Riesgo de alucinación: no aplica en sentido estricto (es un clasificador, no un generador), pero sí existe riesgo de clasificaciones erróneas por la degradación introducida por la compresión.
- Limitaciones de contexto e idioma: solo inglés y textos de longitud limitada; la información disponible no especifica la longitud máxima de secuencia del checkpoint comprimido (el base admite 512 tokens).
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, pero el uso comercial con esta precisión no es recomendable.
- Caveats para producción: el modelo depende de la librería NeuralOps para reconstruir la topología comprimida antes de cargar los pesos (`compress_model` con `auto_svd` y rango 32); no es un checkpoint estándar de `transformers` cargable directamente sin ese paso. La librería NeuralOps es un proyecto de autor único con pocas descargas (60) y sin verificación externa de los resultados.
- La model card muestra una inconsistencia: los rangos k=256, 128, 64 y 32 reportan el mismo número de parámetros comprimidos (69.414.338) y la misma precisión, lo que sugiere que la tabla puede repetir los resultados del rango k=32 en lugar de reflejar evaluaciones independientes por rango. Conviene tratar esos números con cautela.
- El repositorio de ejemplo en la model card apunta a `tahamajs/bert-comp-auto-svd-sst2`, mientras que el ID real del modelo es `Hooshaai/bert-comp-auto-svd-sst2`; hay que ajustar el `repo_id` en los scripts de ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-auto-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementación del compresor AutoSVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/auto_svd.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
