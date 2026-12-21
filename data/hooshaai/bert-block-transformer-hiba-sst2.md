# Hooshaai/bert-block-transformer-hiba-sst2

## Resumen

`bert-block-transformer-hiba-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 M de parámetros) en el que el autor, Hooshaai (Mohammad Taha Majlesi), ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `block_transformer_hiba` de la librería NeuralOps, con complejidad efectiva subcuadrática (O(N) u O(N log N) frente a O(N²)). El modelo se ha afinado para clasificación binaria de sentimiento en la tarea SST-2 del benchmark GLUE y se distribuye como un adaptador modular de solo atención y cabeza de clasificación en FP16 (~55 MB), reconstruyendo los pesos base congelados de BERT-Base en tiempo de carga mediante código remoto.

La relevancia del proyecto es metodológica más que de rendimiento: documenta un protocolo de destilación con caché offline de representaciones del profesor (sin asignar VRAM al teacher) ejecutado en una RTX 3090 de 24 GB en 47,3 s y 235 pasos de optimización. Los resultados publicados son, no obstante, muy limitados: la precisión en la partición de validación de SST-2 (872 ejemplos) es del 50,92 %, idéntica antes y después de la destilación y muy por debajo del 91,63 % del profesor BERT-Base, lo que indica que el estudiante no ha convergido a una solución útil. El repositorio tiene 50 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención `block_transformer_hiba` subcuadrática en lugar de softmax cuadrática |
| Parametros totales | 110 M (modelo base BERT-Base); el repositorio almacena solo pesos de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-Base soporta 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, FP16, serialización `attention_only_fp16`) |
| Libreria | `neuralops` (requiere `trust_remote_code=True` en Transformers) |
| Pipeline | `text-classification` (clasificación binaria de secuencias) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluación | GLUE / SST-2 |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza estándar de las 12 capas por el mecanismo `block_transformer_hiba`, que el autor describe como de escalado subcuadrático con complejidad operativa efectiva O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan automáticamente al cargar el modelo a través del shim de código remoto (`modeling_neuralops_bert.py`), que aplica encima los parámetros de atención destilados y la cabeza de clasificación.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation": alineación de subespacio oculto en una primera etapa y, en una segunda, KL sobre logits más entropía cruzada de la tarea. El profesor se ejecuta offline y sus representaciones se cachean, de modo que no consume VRAM durante el ajuste del estudiante. La ejecución física se realizó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster Sharif HPC) con 235 pasos de optimización, 47,3 s de duración, 40 738,1 tokens/s de throughput efectivo y un pico de VRAM de 8 487 MB. No se especifica el volumen de tokens de entrenamiento ni la composición del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) sobre texto en inglés, con salida de logits de dos clases.
- Atención subcuadrática teórica que, según el autor, reduce el coste computacional frente a la atención cuadrática de BERT-Base.
- Carga modular: solo se descargan los pesos de atención y la cabeza de tarea, reconstruyendo el resto desde el modelo base.
- Integración con la API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`) además de `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito: es un clasificador de secuencias.
- Capacidad multilingüe: no disponible (entrenado y evaluado únicamente en inglés).

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia; su uso en producción exigiría antes validar la calidad, dado el 50,92 % de precisión reportada.
- Filtrado de comentarios en pipelines de moderación: podría actuar como primera etapa de triaje para separar texto positivo de negativo, aunque el rendimiento actual es equivalente a azar.
- Banco de pruebas de mecanismos de atención subcuadrática: el checkpoint sirve para reproducir y comparar el comportamiento de `block_transformer_hiba` frente a la atención softmax estándar en una tarea GLUE concreta.
- Investigación en destilación con representaciones cacheadas: el protocolo documentado (sin VRAM de profesor) es replicable en una GPU de consumo para experimentos de alineación de representaciones.
- Evaluación de serialización modular de pesos: útil para estudiar el intercambio de adaptadores de atención sobre un backbone congelado sin redistribuir los 450 MB del modelo base.
- Integración en entornos con memoria limitada: el footprint de descarga de ~55 MB y el pico de entrenamiento de 8 487 MB permiten experimentar en GPUs de consumo como la RTX 3090.
- Referencia negativa en benchmarks: el delta de +0,00 % tras la destilación lo convierte en un caso de estudio de fallo de convergencia en destilación de atención.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 ejemplos de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 50,92 % | 50,92 % | +0,00 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,7219 | Convergida (según el autor) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La precisión del estudiante coincide con la de un clasificador aleatorio binario, y el autor etiqueta el resultado como "Subquadratic Probe".

## Requisitos de hardware

- VRAM de inferencia: el repositorio descarga ~55 MB de pesos de atención en FP16, pero la carga completa reconstruye BERT-Base (110 M de parámetros, ~450 MB en FP32, ~220 MB en FP16); se estima un consumo de inferencia por debajo de 1 GB en FP16, aunque no se proporciona una cifra oficial.
- VRAM de entrenamiento documentada: pico de 8 487 MB en una RTX 3090 de 24 GB con el protocolo de destilación con caché offline.
- GPU recomendadas: el autor reporta ejecución en NVIDIA GeForce RTX 3090 (Ampere, Tensor Cores activos); no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en una RTX 3090; por el tamaño del modelo base es previsible que quepa en GPUs con 8 GB o más, aunque no está verificado en la información disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la librería `neuralops` (`load_pretrained_bert`, `load_surgeried_model`) y el shim `modeling_neuralops_bert.py`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: throughput efectivo de entrenamiento de 40 738,1 tokens/s en RTX 3090; no se reportan cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-block-transformer-hiba-sst2` (Hooshaai) | 110 M (base BERT-Base) | No disponible | 50,92 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, Transformers estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, Transformers estándar |

La comparación directa con el profesor muestra una brecha de 40,71 puntos porcentuales en precisión. No se dispone de datos de otros modelos con atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión de 50,92 % en SST-2, equivalente a clasificación aleatoria binaria; el modelo no es apto para uso en producción sin un reentrenamiento sustancial.
- El delta de destilación es de +0,00 %, lo que sugiere que la etapa de destilación no produjo mejora medible en la métrica principal.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código del autor y añade una dependencia no estándar frente a Transformers.
- Solo inglés; no hay evaluación multilingüe.
- La evaluación se limita a 872 ejemplos de la partición de validación de SST-2; no se reportan resultados en test ni en otras tareas de GLUE.
- No se documenta el volumen de datos de entrenamiento ni posibles sesgos del corpus; al derivar de BERT-Base uncased, hereda los sesgos conocidos de ese modelo.
- Licencia MIT para el checkpoint, pero el modelo base `bert-base-uncased` se distribuye bajo Apache 2.0; conviene verificar la compatibilidad en despliegues comerciales.
- El repositorio tiene 50 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- La model card contiene referencias a un identificador de organización distinto (`tahamajs`) en los ejemplos de código y en la cita, mientras que el repositorio publicado es `Hooshaai/bert-block-transformer-hiba-sst2`; esto puede provocar errores al copiar los fragmentos de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-block-transformer-hiba-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Cita del modelo (BibTeX): https://huggingface.co/Hooshaai/bert-block-transformer-hiba-sst2
- Resultado de búsqueda web no relacionado con el modelo (análisis de Binance Research): https://www.binance.com/en/research/analysis
