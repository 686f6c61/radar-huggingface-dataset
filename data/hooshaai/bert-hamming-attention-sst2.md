# Hooshaai/bert-hamming-attention-sst2

## Resumen

`bert-hamming-attention-sst2` es un checkpoint de clasificación de sentimiento binaria derivado de `bert-base-uncased` (110 millones de parámetros) en el que Hoosha AI ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `hamming_attention` de la librería NeuralOps, de complejidad subcuadrática O(N) u O(N log N). El modelo se ha ajustado y destilado sobre la tarea SST-2 del benchmark GLUE, con evaluación sobre el split de validación de 872 ejemplos binarios.

La relevancia del proyecto es doble: por un lado, explora si una atención de coste lineal puede igualar a la atención estándar en una tarea de clasificación consolidada; por otro, introduce un formato de serialización modular que almacena únicamente los pesos de atención y la cabeza de clasificación en FP16 (unos 55 MB) y reconstruye el resto del modelo base congelado en tiempo de carga. El resultado publicado es una precisión del 89,33 % en SST-2 frente al 91,63 % del profesor `bert-base-uncased`, es decir, una pérdida de 2,3 puntos tras la destilación.

El modelo está orientado exclusivamente a inglés, se distribuye con licencia MIT y requiere código remoto (`trust_remote_code=True`) o la librería NeuralOps para su carga, ya que el repositorio no contiene los pesos completos de BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `hamming_attention` subcuadrática en las 12 capas |
| Parametros totales | 110 M (modelo base completo); el repositorio solo serializa los pesos de atención y la cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (formato de los pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB); el resto se inicializa desde `bert-base-uncased` |
| Libreria | `neuralops` |
| Tamano del repositorio | 0,9 GB |
| Tarea | Clasificación de texto (sentimiento binario, SST-2) |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parámetros, y reemplaza en todas las capas la atención multi-cabeza softmax de coste O(N²) por el mecanismo `hamming_attention`, que según la model card alcanza una complejidad operativa efectiva de O(N) u O(N log N). No se detalla en la información disponible la formulación matemática exacta del mecanismo ni cómo se gestionan las máscaras causales o de padding.

El entrenamiento sigue el protocolo *NeuralOps Cached Representation Distillation*, con el profesor `bert-base-uncased` congelado y sus representaciones cacheadas en disco para evitar asignar VRAM al profesor durante la destilación. El proceso consta de dos etapas: alineación de subespacios ocultos (Stage 1) y destilación por divergencia KL sobre logits combinada con entropía cruzada de la tarea (Stage 2). Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB durante 49,4 segundos, con 215 pasos de optimización, un throughput efectivo de 35 668 tokens/s y un pico de VRAM de 9 193 MB.

## Capacidades

- Clasificación de texto binaria de sentimiento (positivo/negativo) en inglés, con una única etiqueta de salida.
- Inferencia sobre secuencias de texto mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Carga modular: reconstruye el modelo base congelado y aplica únicamente los pesos de atención destilados.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés, heredada del tokenizador y del modelo base.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo devuelve una probabilidad binaria por reseña y puede procesarse en lotes sobre el split de validación de SST-2 con la precisión publicada del 89,33 %.
- Moderación de comentarios en foros o redes: clasificación rápida de tono positivo/negativo como señal auxiliar en un pipeline de moderación, con la ventaja de un peso de descarga de 55 MB.
- Enrutamiento de tickets de soporte: separar mensajes de clientes satisfechos de los insatisfechos para priorizar colas, usando la salida de logits como puntuación continua.
- Investigación en atención subcuadrática: banco de pruebas reproducible para comparar `hamming_attention` frente a atención softmax estándar en una tarea GLUE con métricas conocidas.
- Destilación y compresión de modelos: ejemplo funcional del protocolo de destilación con representaciones cacheadas, reutilizable para adaptar otros mecanismos de atención a tareas de clasificación.
- Evaluación comparativa de mecanismos de atención: el repositorio forma parte de un "attention zoo" que permite intercambiar el tipo de atención y medir el impacto en precisión y coste computacional.
- Clasificación en entornos con restricciones de memoria: al serializar solo 55 MB de pesos de atención, el checkpoint es adecuado para almacenamiento y distribución en entornos con poco ancho de banda, siempre que se disponga del modelo base.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 ejemplos de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hamming_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precisión SST-2 | 91,63 % | 83,83 % | 89,33 % | +5,50 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,3275 | Convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ocupa aproximadamente 440 MB de pesos; en FP16, unos 220 MB. Con activaciones y overhead de PyTorch, la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); para entrenamiento o destilación se documenta una RTX 3090 de 24 GB con un pico de 9 193 MB.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la librería `neuralops`, y exportación a ONNX o TorchScript para servir en producción. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: durante el entrenamiento se registraron 35 668 tokens/s en una RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-hamming-attention-sst2` | 110 M (55 MB serializados) | No disponible | 89,33 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face, estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | ~92-93 % (referencia habitual en la literatura, no verificada aquí) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual, no verificada aquí) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos BERT de clasificación de sentimiento; los valores de los modelos alternativos no proceden de la información proporcionada y deben verificarse antes de usarse en decisiones técnicas.

## Limitaciones y advertencias

- Pérdida de precisión de 2,3 puntos respecto al profesor `bert-base-uncased` en SST-2 (89,33 % frente a 91,63 %), lo que puede ser relevante en aplicaciones sensibles.
- El modelo solo clasifica sentimiento binario en inglés; no admite otras tareas ni idiomas sin reentrenamiento.
- Requiere `trust_remote_code=True` o la librería `neuralops` para cargarse, lo que implica ejecutar código arbitrario del repositorio y añade una dependencia no estándar.
- El repositorio no contiene los pesos completos de BERT: la carga depende de descargar `bert-base-uncased` por separado, con el coste de red y almacenamiento asociado.
- El identificador del modelo en los ejemplos de la model card (`tahamajs/bert-hamming-attention-sst2`) no coincide con el ID del repositorio (`Hooshaai/bert-hamming-attention-sst2`), lo que puede provocar errores de carga si se copian literalmente.
- No se documentan análisis de sesgos, robustez adversarial ni comportamiento fuera de dominio; la evaluación se limita a un único split de validación de 872 ejemplos.
- La formulación exacta de `hamming_attention` y su comportamiento con secuencias largas o máscaras de padding no están detallados en la información disponible.
- La licencia MIT permite uso comercial, pero la dependencia de código remoto y de un modelo base con su propia licencia (Apache 2.0) debe revisarse en despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-hamming-attention-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com
- Modelo base: https://huggingface.co/bert-base-uncased
