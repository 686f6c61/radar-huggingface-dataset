# Hooshaai/bert-sink-attention-sst2

## Resumen

`Hooshaai/bert-sink-attention-sst2` es un checkpoint experimental de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (110 millones de parámetros). Su particularidad es que sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `sink_attention` de la librería NeuralOps, con complejidad operativa subcuadrática (O(N) o O(N log N)) frente a la O(N²) de la multi-head attention estándar. El modelo se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilación de representaciones en caché (sin asignar VRAM al modelo profesor).

El repositorio no almacena los pesos completos de BERT: solo publica los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), que se aplican sobre los pesos congelados de `bert-base-uncased` mediante código remoto (`trust_remote_code=True`). Es relevante como prueba de concepto reproducible de atención subcuadrática sobre un backbone estándar, pero su rendimiento está muy lejos de un clasificador utilizable en producción: la precisión en SST-2 es del 50,92 %, frente al 91,63 % del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `sink_attention` subcuadrática en las 12 capas |
| Parametros totales | 110 M (base BERT) + cabeza de clasificación; solo se publican los pesos de atención y la cabeza (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP16, `attention_weights.safetensors`); requiere código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención softmax cuadrática por `sink_attention`, un mecanismo de la Attention Zoo de NeuralOps con escalado subcuadrático. La serialización es modular: el repositorio contiene únicamente los parámetros de atención entrenados y el adaptador de clasificación, y el shim de código remoto inicializa los pesos congelados del BERT base desde el Hub y aplica encima los pesos destilados.

El entrenamiento se realizó con el protocolo NeuralOps Cached Representation Distillation, en dos etapas: alineamiento de subespacio oculto y después KL de logits más entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB durante 50,8 segundos, con 305 pasos de optimización, un throughput efectivo de 49.176,5 tokens/s y un pico de VRAM de 5.920 MB. El dataset es la tarea SST-2 de GLUE (clasificación binaria de sentimiento, 872 muestras de validación). No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`, o mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- Carga modular: reconstruye el modelo completo aplicando los pesos de atención destilados sobre `bert-base-uncased` congelado.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión ni audio.
- Capacidad multilingüe: no; solo inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación sobre atención subcuadrática: sirve como referencia reproducible para comparar `sink_attention` frente a atención softmax cuadrática en un backbone BERT estándar, con un protocolo de destilación documentado y telemetría de entrenamiento completa.
- Prototipado de infraestructura de inferencia modular: permite validar el flujo de carga con pesos parciales (`attention_weights.safetensors`) y código remoto antes de aplicar el patrón a checkpoints con precisión utilizable.
- Benchmarking de eficiencia de memoria: al publicar solo ~55 MB de pesos de atención, es adecuado para medir el coste de reconstrucción del modelo completo desde el Hub en entornos con ancho de banda limitado.
- Docencia y experimentación con destilación de representaciones en caché: el protocolo de dos etapas y la telemetría (305 pasos, 5.920 MB de pico) permiten reproducir el experimento en una GPU consumer.
- Evaluación de riesgos de despliegue: útil como caso de estudio de por qué un checkpoint con precisión cercana al azar (50,92 % en una tarea binaria) no debe promocionarse a producción pese a su licencia permisiva.
- No es adecuado para análisis de sentimiento real, moderación de contenido ni ningún pipeline de decisión automatizada, dado su rendimiento.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`sink_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 56,54 % | 50,92 % | -5,62 % frente al pre-KD; -40,71 % frente al profesor |
| Entropía cruzada de validación | 0,2428 | Sin calibrar | 0,6946 | No aplica |

El resultado destilado (50,92 %) está prácticamente en el nivel de azar para una tarea binaria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido ronda los 110 M de parámetros; en FP16 ocupa aproximadamente 220 MB de pesos, más activaciones. El pico registrado durante el entrenamiento fue de 5.920 MB en una RTX 3090.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para inferencia; el entrenamiento documentado se ejecutó en una RTX 3090 de 24 GB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4070 o superiores; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `safetensors` parcial más código remoto complica su uso en servidores de inferencia estándar.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (49.176,5 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-sink-attention-sst2` | 110 M (solo ~55 MB publicados) | No disponible (heredado de BERT-base) | 50,92 % | MIT | Hugging Face, requiere código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, Transformers estándar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, Transformers estándar |

La comparativa se limita a alternativas de la misma familia y tarea; no se dispone de datos de otros mecanismos de atención subcuadrática en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: 50,92 % de accuracy en una clasificación binaria equivale prácticamente a una predicción aleatoria; no debe usarse en producción.
- La destilación empeoró el resultado respecto al estudiante pre-KD (56,54 % a 50,92 %), lo que sugiere un fallo en el protocolo de alineamiento o en la calibración de logits.
- Solo inglés; no hay soporte multilingüe.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica revisar el código antes de cargarlo en entornos sensibles.
- Los pesos publicados son parciales: sin acceso al Hub y a `bert-base-uncased` no se puede reconstruir el modelo.
- Licencia MIT permisiva para uso comercial, pero el rendimiento invalida cualquier aplicación real.
- No se documentan sesgos específicos, aunque hereda los del corpus de entrenamiento de BERT-base y de SST-2 (reseñas de cine en inglés).
- Riesgo de alucinación no aplica directamente a una tarea de clasificación, pero la salida de logits no está calibrada (entropía cruzada de 0,6946).
- El repositorio tiene 35 descargas y 0 likes, y la model card contiene referencias a un ID distinto (`tahamajs/bert-sink-attention-sst2`), lo que indica posible inconsistencia en la publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-sink-attention-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
