# Hooshaai/bert-comp-erc-svd-sst2

## Resumen

`bert-comp-erc-svd-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` y comprimido mediante la técnica `erc_svd` (Error-Controlled SVD con truncamiento acotado del error de Frobenius) implementada en la librería NeuralOps. El modelo parte del BERT-Base original (109,5 M de parámetros, 12 capas, dimensión oculta 768) y aplica una descomposición de rango bajo con rango seleccionado k=128, reduciendo el recuento de parámetros a 45,8 M (una reducción del 58,17 % y una ratio de compresión física de 2,391x). Tras la compresión se aplica un proceso de "LoRA healing" con adaptadores de rango 8 durante 50 pasos para intentar recuperar precisión.

El modelo está afinado para la tarea GLUE SST-2 (clasificación binaria de sentimiento en inglés) y se distribuye como ejemplo de la "compressor zoo" de NeuralOps, una librería orientada a compresión de modelos y evaluación de compromisos entre tamaño y rendimiento. Su relevancia es fundamentalmente metodológica: documenta de forma explícita la curva de degradación de precisión al comprimir BERT-Base con SVD controlado por error, incluyendo una evaluación multi-rango (k=256, 128, 64 y 32) sobre el split de validación de SST-2.

El resultado de rendimiento es notablemente bajo: la precisión declarada en validación de SST-2 es del 50,92 %, frente a un 91,63 % del modelo profesor sin comprimir, lo que supone una caída de 40,71 puntos porcentuales. El checkpoint debe interpretarse como una pieza de investigación sobre compresión agresiva, no como un clasificador de sentimiento listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base) con capas lineales comprimidas mediante SVD de rango bajo (`erc_svd`) |
| Parámetros totales | 45.792.002 (comprimido, k=128); 109.483.778 en el modelo base |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`; no se especifica en la model card) |
| Tipos de cuantización | No disponible (el artefacto distribuido es `pytorch_model.bin` en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch) y `config.json` con metadatos de compresión |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas, 12 cabezas de atención y dimensión oculta 768, con 109.483.778 parámetros en su forma original. Sobre esta base se aplica el compresor `erc_svd` (`ERCCompressor`, familia `svd`), que realiza una descomposición en valores singulares controlada por error con truncamiento acotado del error de Frobenius. El rango seleccionado para el checkpoint publicado es k=128, lo que reduce el número de parámetros a 45.792.002 (2,391x de compresión física, 58,17 % de reducción). El repositorio incluye también telemetría de los rangos k=256, 128, 64 y 32.

El proceso de ajuste combina la compresión con un paso de "LoRA healing": cuando la compresión zero-shot degrada la precisión en más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica adaptadores LoRA de rango 8 durante 50 pasos con tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). El modelo base estaba previamente afinado en SST-2 antes de la compresión.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre texto de hasta 512 tokens.
- Generación de logits y predicción de clase mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia en modo zero-shot sobre frases en inglés; no se documenta ajuste adicional más allá del "LoRA healing" de recuperación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de clasificación, no un modelo generativo.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés, coherente con el vocabulario `bert-base-uncased`.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para estudiar la relación entre rango SVD y precisión en BERT-Base, con telemetría multi-rango incluida en `compression_summary.json`.
- Evaluación de pipelines de compresión NeuralOps: permite validar el flujo `compress_model` + carga de state dict comprimido en entornos de desarrollo antes de aplicar la técnica a modelos mayores.
- Docencia y experimentación sobre SVD controlado por error: ilustra de forma cuantitativa cómo el truncamiento de Frobenius afecta a la precisión downstream (caída de 40,71 puntos frente al profesor).
- Benchmarking de "LoRA healing": permite comparar la recuperación obtenida con adaptadores r=8 frente a la precisión zero-shot en cada rango (por ejemplo, k=128 pasa de 53,67 % a 50,92 % tras healing, lo que sugiere que el healing no siempre mejora).
- Pruebas de integración de la API `load_surgeried_model` de NeuralOps Hub: el modelo se carga en una línea y sirve para verificar el ciclo completo de descarga y reconstrucción de topología comprimida.
- Análisis de compromisos tamaño/precisión en despliegues con restricciones de memoria: con 87,5 MB de pesos, el checkpoint permite medir el coste real de reducir el tamaño de un encoder sin recurrir a cuantización.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo / configuración | Ratio de compresión | Parámetros | Precisión SST-2 (validación) |
|---|---|---|---|
| Profesor (`bert-base-uncased` afinado) | 1,00x | 109.483.778 | 91,63 % |
| `erc_svd` k=256 (zero-shot) | 1,63x | 67.034.882 | 57,00 % |
| `erc_svd` k=256 (LoRA healing) | 1,63x | 67.034.882 | 50,92 % |
| `erc_svd` k=128 (zero-shot) | 2,39x | 45.792.002 | 53,67 % |
| `erc_svd` k=128 (LoRA healing, checkpoint publicado) | 2,39x | 45.792.002 | 50,92 % |
| `erc_svd` k=64 (zero-shot) | 3,11x | 35.170.562 | 50,92 % |
| `erc_svd` k=64 (LoRA healing) | 3,11x | 35.170.562 | 49,08 % |
| `erc_svd` k=32 (zero-shot) | 3,67x | 29.859.842 | 52,06 % |
| `erc_svd` k=32 (LoRA healing) | 3,67x | 29.859.842 | 49,08 % |

La precisión del 50,92 % en el checkpoint publicado equivale prácticamente a clasificación aleatoria en una tarea binaria, con una diferencia de -40,71 puntos respecto al profesor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en fp32 para los 45,8 M de parámetros del checkpoint comprimido, más overhead de activaciones para secuencias de hasta 512 tokens (del orden de 1-2 GB en total con batch pequeño).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, incluso GPUs integradas o CPU).
- Opciones de despliegue: la carga requiere reconstruir la topología comprimida con `compress_model` de NeuralOps antes de cargar el state dict; también es posible usar `load_surgeried_model` de `neuralops.hub`. No se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI, ya que el formato de pesos comprimido no es un checkpoint estándar de Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-erc-svd-sst2` (este modelo) | 45,8 M (comprimido) | 512 tokens | 50,92 % | MIT | Hugging Face (NeuralOps) |
| `google-bert/bert-base-uncased` afinado en SST-2 | 109,5 M | 512 tokens | 91,63 % (profesor declarado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 tokens | ~92 % (referencia habitual) | Apache 2.0 | Hugging Face |

La comparativa muestra que el checkpoint comprimido sacrifica más de 40 puntos de precisión frente a alternativas estándar de tamaño similar (DistilBERT afinado), por lo que su valor es metodológico y no competitivo en rendimiento.

## Limitaciones y advertencias

- Precisión muy baja: 50,92 % en SST-2 equivale a un clasificador binario aleatorio; no debe usarse en producción para análisis de sentimiento.
- El "LoRA healing" no mejora la precisión en la mayoría de rangos evaluados (en k=128 baja de 53,67 % a 50,92 %; en k=256 baja de 57,00 % a 50,92 %), lo que sugiere que el proceso de recuperación no está funcionando como se esperaba en esta configuración.
- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y del dataset GLUE SST-2 (reseñas de películas en inglés); no se documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas sistemáticas dado el bajo rendimiento.
- Limitaciones de contexto e idioma: ventana de 512 tokens y solo inglés; no soporta otros idiomas ni secuencias más largas.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque el modelo base `bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse igualmente.
- Caveat de producción: el checkpoint requiere reconstruir la topología comprimida con la librería NeuralOps antes de cargar los pesos; no es un checkpoint estándar de Transformers y la carga directa con `from_pretrained` fallará o dará resultados incorrectos.
- El autor declara los resultados como no verificados (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-erc-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor `erc_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/erc_svd.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
