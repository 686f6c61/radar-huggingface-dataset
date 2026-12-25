# Hooshaai/bert-eat-sst2

## Resumen

`Hooshaai/bert-eat-sst2` es un checkpoint de clasificación de sentimiento binaria (tarea SST-2 del benchmark GLUE) derivado de `bert-base-uncased`. Lo desarrolla Hoosha AI (Mohammad Taha Majlesi) dentro de la librería NeuralOps, y sustituye la atención softmax cuadrática estándar de las 12 capas del transformer por un mecanismo denominado `eat`, con complejidad subcuadrática (O(N) o O(N log N) según el autor). El modelo se distribuye como un checkpoint modular: solo se publican los pesos de atención destilados y la cabeza de clasificación en FP16 (~55 MB), mientras que los pesos base congelados de BERT se inicializan en tiempo de carga desde `bert-base-uncased`.

El modelo se entrenó mediante un protocolo de destilación de representaciones en caché (NeuralOps Cached Representation Distillation Protocol) sobre una NVIDIA RTX 3090 de 24 GB, en 208 pasos y 48 segundos, con un throughput efectivo de 35.525 tokens por segundo. La motivación es doble: por un lado, demostrar que un mecanismo de atención subcuadrática puede igualar casi exactamente al teacher cuadrático en una tarea GLUE concreta (91,40 % frente a 91,63 % de precisión en SST-2); por otro, ofrecer un formato de pesos quirúrgico y ligero que evita replicar los ~450 MB del BERT base.

La relevancia actual es acotada pero clara: es una pieza de investigación reproducible sobre eficiencia de atención en transformers, con código remoto y API de carga propia, más que un modelo listo para producción general. Su licencia MIT y su tamaño reducido lo hacen fácil de inspeccionar y de integrar en experimentos comparativos de mecanismos de atención.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática `eat` en las 12 capas |
| Parámetros totales | ~110 M (base `bert-base-uncased`); pesos publicados: solo atención + cabeza de clasificación (~55 MB en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (formato de publicación); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16); requiere `trust_remote_code=True` y `modeling_neuralops_bert.py` |
| Librería | `neuralops` (con compatibilidad vía `transformers` con código remoto) |
| Pipeline | `text-classification` (clasificación binaria de sentimiento) |
| Tamaño del repositorio | 0,5 GB |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de entrenamiento/evaluación | GLUE / SST-2 |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parámetros) y reemplaza los bloques de atención softmax cuadrática por el mecanismo `eat` de la librería NeuralOps, que el autor describe como de complejidad efectiva O(N) u O(N log N) frente al O(N²) de la multi-head attention estándar. Los pesos base permanecen congelados; únicamente se entrenan y serializan los parámetros de atención y la cabeza de clasificación, que el código remoto (`modeling_neuralops_bert.py`) inyecta sobre el BERT base al cargar el modelo.

El entrenamiento se realizó con el protocolo de destilación en dos etapas del autor: primero una alineación de subespacio de estados ocultos (Stage 1) y después una combinación de KL entre logits del teacher y entropía cruzada de la tarea (Stage 2). El teacher fue el propio `bert-base-uncased` afinado en SST-2, y la destilación se hizo con representaciones cacheadas offline, sin asignar VRAM al teacher durante el entrenamiento. La ejecución completa constó de 208 pasos de optimización en 48 segundos sobre una RTX 3090, con un pico de 13.512 MB de VRAM y 35.525,4 tokens/s de throughput efectivo. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset más allá de SST-2, ni si hubo fases de RLHF o DPO (no aplicables en un clasificador).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Codificación de secuencias con atención subcuadrática `eat`, pensada para reducir el coste computacional frente a la atención cuadrática en secuencias largas.
- Carga modular: reconstruye el modelo completo a partir de los pesos de atención destilados y del BERT base congelado.
- Integración con `transformers` mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`, y con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Carga universal mediante `neuralops.hub.load_surgeried_model`.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito; es exclusivamente un clasificador de secuencias.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede ejecutarse en lotes sobre un corpus de opiniones; su tamaño reducido permite desplegarlo en CPU o en GPU de gama media.
- Moderación de comentarios y detección de tono negativo: como clasificador de secuencia corta, se integra en un pipeline previo a la publicación para marcar mensajes con polaridad negativa.
- Investigación comparativa de mecanismos de atención: sirve como punto de partida reproducible para medir el impacto de `eat` frente a softmax cuadrática en una tarea GLUE concreta, con métricas publicadas (91,40 % de precisión) y un protocolo de destilación documentado.
- Docencia y experimentación con destilación de conocimiento: el repositorio publica el detalle de las dos etapas de destilación, la telemetría de entrenamiento y el código remoto, lo que lo convierte en un ejemplo práctico de destilación con representaciones cacheadas.
- Prototipado rápido de clasificadores de texto: al publicarse solo ~55 MB de pesos de atención y cabeza, la descarga y la carga son ligeras comparadas con un checkpoint BERT completo, lo que acelera iteraciones en entornos de desarrollo.
- Evaluación de formatos de pesos modulares: el esquema `attention_only_fp16` con reconstrucción en tiempo de carga es un caso de estudio para equipos que diseñan pipelines de distribución de checkpoints eficientes.
- Integración en pipelines de análisis de opiniones a pequeña escala: con 110 M de parámetros y FP16, cabe en GPUs de consumo y permite inferencia local sin depender de servicios externos.

## Benchmarks y rendimiento

Evaluación publicada en el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Métrica | Teacher (`bert-base-uncased`) | Student `eat` pre-KD | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precisión GLUE SST-2 | 91,63 % | 91,63 % | 91,40 % | -0,23 % |
| Entropía cruzada de validación | 0,2428 | No calibrado | 0,3091 | Convergido |

Telemetría de entrenamiento (clúster HPC Sharif):

| Parámetro | Valor |
|---|---|
| GPU | NVIDIA GeForce RTX 3090 24 GB (Ampere) |
| Duración del entrenamiento | 48,0 s |
| Pasos de optimización | 208 |
| Throughput efectivo | 35.525,4 tokens/s |
| Pico de VRAM | 13.512 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido ronda los 110 M de parámetros; en FP16 son ~220 MB de pesos, más activaciones. El pico de entrenamiento documentado fue de 13.512 MB en una RTX 3090, pero la inferencia es mucho más ligera.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para inferencia en FP16; el autor entrenó en una RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o inferiores, y también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: el único dato publicado es el throughput de entrenamiento (35.525,4 tokens/s en RTX 3090); no se documenta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-eat-sst2` | ~110 M (base); ~55 MB publicados | No disponible | 91,40 % | MIT | Hugging Face, código remoto |
| `bert-base-uncased` (teacher) | ~110 M | 512 tokens (estándar BERT) | 91,63 % | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 tokens (estándar BERT) | No disponible en la información | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia BERT-base porque no se dispone de datos de otros clasificadores SST-2 en la información proporcionada. Frente al teacher, el modelo `eat` pierde 0,23 puntos de precisión a cambio de un mecanismo de atención subcuadrática y de un formato de pesos modular mucho más ligero.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de `bert-base-uncased` y entrenarse solo en SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios alejados de SST-2 (reseñas de películas), ya que el modelo solo se ha evaluado en esa tarea.
- Limitaciones de contexto o idioma: solo inglés (`en`); la longitud de contexto no está documentada y, al ser un BERT base, no se garantiza soporte más allá de los 512 tokens habituales.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el código remoto (`modeling_neuralops_bert.py`) se ejecuta con `trust_remote_code=True`, lo que implica confiar en código del autor; conviene auditarlo antes de usarlo en producción.
- Caveats para producción: el modelo requiere reconstruir los pesos base desde `bert-base-uncased` en tiempo de carga, por lo que la disponibilidad del modelo base y del código remoto son dependencias críticas; el repositorio tiene 39 descargas y 0 likes, sin validación externa; la precisión de 91,40 % proviene de un único split de validación (872 muestras) y no se han publicado evaluaciones independientes; el mecanismo `eat` no está documentado en detalle en la información disponible (no se especifica si es O(N) u O(N log N) en la práctica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-eat-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
