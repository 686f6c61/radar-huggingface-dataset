# Hooshaai/bert-comp-mlorq-compressor-sst2

## Resumen

`bert-comp-mlorq-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado para clasificación de sentimiento en GLUE SST-2 y comprimido mediante el motor `mlorq_compressor` (MLoRQCompressor, "Multi-Layer Optimal Rank and Quantization under Memory Budget") de la librería NeuralOps, desarrollada por el autor Hooshaai (repositorio `tahamajs/NeuralOps`). El modelo reduce los 109.483.778 parámetros del BERT-Base original a 24.549.122 parámetros (-77,58 %), lo que supone una ratio de compresión física de 4,46x, manteniendo un rank de showcase k=32.

El resultado declarado por el autor es una accuracy de 91,86 % en la partición de validación de GLUE SST-2 (872 muestras), frente al 91,63 % del profesor sin comprimir, es decir, una ganancia de +0,23 puntos porcentuales. Es relevante porque demuestra que una compresión agresiva de bajo rango combinada con evaluación multi-rank y "LoRA healing" selectivo puede preservar (incluso mejorar ligeramente) el rendimiento downstream de un encoder clásico, con un peso serializado de 168,6 MB.

Se trata de un modelo de clasificación de texto en inglés, con licencia MIT, pensado para servir como artefacto de referencia en el zoo de compresores de NeuralOps más que como un modelo generalista de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional, 12 capas, dimensión oculta D=768), con topología comprimida por descomposición de bajo rango MLoRQ |
| Parametros totales | 24.549.122 (comprimido); 109.483.778 en el BERT-Base original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; heredada de BERT-Base (típicamente 512 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint incluye factores de bajo rango y buffers de cuantización según la model card, sin detallar esquemas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado, 168,6 MB); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con D=768 y 109,5 M de parámetros, afinado previamente sobre GLUE SST-2. Sobre esa base se aplica el compresor `mlorq_compressor` de NeuralOps, que selecciona un rank óptimo por capa bajo una restricción de presupuesto de memoria y reduce físicamente los pesos a 24,5 M de parámetros (ratio 4,46x, -77,6 %). El checkpoint empaquetado corresponde al rank k=32, marcado como showcase.

La evaluación multi-rank del autor cubre k=256, 128, 64 y 32 sobre las 872 muestras de validación de SST-2 en una NVIDIA GeForce RTX 3090 (24 GB). La política de "LoRA healing" se activa cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, aplicando LoRA de r=8 durante 50 pasos con lr=2e-4 y un presupuesto de 45 segundos. En el caso de k=32 no fue necesario aplicar recuperación LoRA (`LoRA Recovery Applied: False`), y la accuracy zero-shot ya igualaba el 91,86 % final. El rank k=128 registró un fallo (`FAIL_CRASH`) durante la evaluación. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) en inglés sobre texto corto, salida de 2 logits.
- Clasificación de texto general mediante `BertForSequenceClassification` con `num_labels=2`.
- Inferencia zero-shot tras reconstruir la topología comprimida con NeuralOps (`compress_model` + carga del state dict).
- Carga directa desde el Hub mediante la API `load_surgeried_model` de NeuralOps.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un encoder de clasificación.
- Capacidad multilingüe limitada al inglés (vocabulario `bert-base-uncased`).

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve directamente una etiqueta binaria con 91,86 % de accuracy declarada en SST-2, adecuado para pipelines de moderación o scoring de opiniones a gran escala con bajo coste de cómputo.
- Clasificación de tickets de soporte por tono (cliente satisfecho frente a insatisfecho): al ocupar solo 168,6 MB de pesos y 24,5 M de parámetros, puede desplegarse en CPU o en GPUs de gama baja para preclasificar colas antes de un modelo mayor.
- Señal auxiliar en sistemas de recomendación: puntuar automáticamente reseñas nuevas para alimentar rankings o alertas de calidad sin necesidad de un LLM generativo.
- Filtrado previo en pipelines de anotación: usar el modelo como primera pasada para separar ejemplos positivos y negativos y reducir el volumen que revisan anotadores humanos.
- Benchmark de referencia para investigación en compresión: sirve como punto de comparación reproducible (rank k=32, 4,46x, 91,86 %) frente a otras técnicas de pruning, destilación o cuantización sobre BERT-Base.
- Docencia y prototipado de despliegue: ejemplo mínimo de reconstrucción de un modelo comprimido con NeuralOps y carga desde Hugging Face Hub, útil para validar el flujo `compress_model` → `load_state_dict` → inferencia.
- Monitorización de opinión en redes sociales o foros en inglés: clasificación por lotes con latencia baja al tratarse de un encoder pequeño.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (modelo comprimido, k=32) | 91,86 % |
| GLUE SST-2 Validation Accuracy (profesor BERT-Base sin comprimir) | 91,63 % |
| Delta frente al profesor | +0,23 % |

Evaluación multi-rank declarada por el autor (RTX 3090, 872 muestras de validación):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras healing |
|---|---|---|---|---|
| 256 | 4,46x | 24.549.122 (-77,6 %) | 91,86 % | 91,86 % |
| 128 | — | — | FAIL_CRASH | — |
| 64 | 4,46x | 24.549.122 (-77,6 %) | 91,86 % | 91,86 % |
| 32 (checkpoint empaquetado) | 4,46x | 24.549.122 (-77,6 %) | 91,86 % | 91,86 % |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 24,5 M de parámetros (aproximadamente 100 MB de pesos más activaciones); el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en RTX 3060, RTX 4090, T4, A100 o H100.
- Cabe en GPU consumer y también en CPU; la inferencia en CPU es viable por el tamaño reducido.
- Opciones de despliegue: la carga estándar requiere la librería NeuralOps (`neuralops`) para reconstruir la topología comprimida antes de cargar el state dict; no se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, y no se distribuye en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-mlorq-compressor-sst2` (este) | 24,5 M (comprimido) | No disponible (heredado de BERT-Base) | 91,86 % (declarado) | MIT | Hugging Face + NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens (típico) | 91,63 % (línea base del autor) | Apache 2.0 | Hugging Face + Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens (típico) | No disponible en esta ficha | Apache 2.0 | Hugging Face + Transformers |
| `roberta-base` afinado en SST-2 | 125 M | 512 tokens (típico) | No disponible en esta ficha | MIT | Hugging Face + Transformers |

La comparación se limita a los datos aportados por la model card; no se dispone de cifras verificadas de los modelos alternativos en esta información.

## Limitaciones y advertencias

- La accuracy de 91,86 % está declarada por el autor con `verified: false`; conviene reproducirla antes de usarla como referencia en producción.
- El rank k=128 falló con `FAIL_CRASH` durante la evaluación multi-rank, lo que sugiere inestabilidad del compresor en ciertos rangos; el checkpoint empaquetado es k=32, pero la robustez del método no está garantizada en todos los ajustes.
- Solo inglés: el vocabulario `bert-base-uncased` y el entrenamiento en SST-2 limitan el uso a texto en inglés.
- Clasificación binaria de sentimiento: no es un modelo generativo ni un clasificador multietiqueta; no debe esperarse razonamiento, tool calling ni respuestas abiertas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos de reseñas (sarcasmo, jerga, dominios técnicos).
- La carga requiere la librería NeuralOps y reconstruir la topología comprimida antes de aplicar el state dict; no es un `from_pretrained` estándar de Transformers, lo que añade dependencia de un proyecto externo.
- La licencia MIT del modelo es permisiva para uso comercial, pero el código de NeuralOps referenciado en `license_link` debe revisarse por separado.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con poca validación comunitaria.
- La model card incluye un `repo_id` de ejemplo (`tahamajs/bert-comp-mlorq-compressor-sst2`) distinto del ID real del repositorio (`Hooshaai/bert-comp-mlorq-compressor-sst2`), lo que puede causar confusión al copiar el código de ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-mlorq-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/mlorq_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
