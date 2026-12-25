# Hooshaai/bert-projection-factorized-attn-sst2

## Resumen

`bert-projection-factorized-attn-sst2` es un checkpoint de clasificación de sentimiento en inglés publicado por Hoosha AI (autor: Mohammad Taha Majlesi) sobre la arquitectura `bert-base-uncased` de Google. Su particularidad es que sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `projection_factorized_attn` de la librería NeuralOps, con una complejidad operativa subcuadrática declarada de O(N) u O(N log N) frente al O(N²) de la multi-head attention estándar.

El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE mediante el protocolo de destilación de representaciones en caché de NeuralOps, que evita reservar VRAM para el modelo profesor. El repositorio no almacena los pesos completos de BERT (unos 450 MB), sino únicamente los pesos de atención y la cabeza de clasificación en FP16 (aproximadamente 55 MB), que se cargan sobre la base congelada mediante código remoto.

Es relevante para desarrolladores e investigadores interesados en mecanismos de atención eficientes y en técnicas de destilación de bajo coste computacional: el autor reporta una precisión del 88,65 % en la partición de validación de SST-2 tras la destilación, partiendo de un 50,92 % antes de esta, con un entrenamiento de 230 pasos y 52,6 segundos en una RTX 3090.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-base con atención `projection_factorized_attn` (subcuadrática, O(N) u O(N log N)) en las 12 capas |
| Parámetros totales | 110M (base `bert-base-uncased`); los pesos almacenados en el repo son solo de atención y cabeza de clasificación (~55 MB en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, no especificada en la model card) |
| Tipos de cuantización | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, serialización `attention_only_fp16`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (transformer encoder de 12 capas, 110M de parámetros) y reemplaza la atención softmax cuadrática por `projection_factorized_attn`, un mecanismo de atención factorizada por proyección que reduce la complejidad efectiva a O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan en tiempo de carga desde el checkpoint original; el repositorio solo distribuye los parámetros de atención destilados y la cabeza de clasificación.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con alineación de representaciones offline (sin asignar VRAM al profesor) en dos etapas: primero alineación de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif) durante 52,6 segundos, con 230 pasos de optimización, un throughput efectivo de 35.820 tokens/s y un pico de VRAM de 7.744 MB. El conjunto de evaluación es la partición de validación de SST-2 (872 muestras binarias). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) mediante `text-classification`.
- Atención subcuadrática con escalado O(N) u O(N log N), orientada a secuencias largas con menor coste que la atención cuadrática.
- Carga modular: reconstrucción de los pesos de atención sobre la base `bert-base-uncased` mediante código remoto (`trust_remote_code=True`) o la API `load_surgeried_model` / `load_pretrained_bert` de NeuralOps.
- Compatibilidad con la API `AutoModelForSequenceClassification` de Hugging Face Transformers.
- No se declaran capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo devuelve una probabilidad binaria por secuencia, adecuado para clasificar lotes de opiniones en pipelines de analítica de reputación.
- Moderación de comentarios en foros y redes: clasificación rápida de polaridad negativa para priorizar revisiones humanas, con un footprint de descarga de ~55 MB que simplifica el despliegue.
- Monitorización de marca en redes sociales: procesamiento por lotes de menciones en inglés para agregar tendencia de sentimiento a lo largo del tiempo.
- Investigación en atención eficiente: banco de pruebas para comparar `projection_factorized_attn` frente a atención cuadrática estándar en tareas GLUE, reutilizando la base BERT congelada.
- Evaluación de técnicas de destilación: referencia reproducible del protocolo de destilación con representaciones en caché, con métricas de VRAM, pasos y throughput documentadas.
- Clasificación de encuestas abiertas: etiquetado automático de respuestas de texto libre en inglés para estudios de satisfacción, con la limitación de ser un clasificador binario específico de SST-2.
- Prototipado en entornos con recursos limitados: al cargar solo los pesos de atención destilados, es viable experimentar en GPU de consumo sin descargar el checkpoint completo de 450 MB.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 50,92 % | 88,65 % | +37,73 % |
| Entropía cruzada de validación | 0,2428 | Sin calibrar | 0,3792 | Convergido |

Telemetría de destilación: RTX 3090 24 GB, 52,6 s de entrenamiento, 230 pasos, 35.820 tokens/s, pico de VRAM de 7.744 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pico durante el entrenamiento fue de 7.744 MB en una RTX 3090. Al tratarse de un BERT-base de 110M en FP16, la inferencia debería situarse en el rango de 1-3 GB, pero es una estimación no confirmada por el autor.
- GPU recomendadas: cualquier GPU con soporte de Tensor Cores y al menos ~8 GB de VRAM para reproducir el entrenamiento (RTX 3090 usada por el autor); para inferencia, GPU de consumo como RTX 3060/4060 en adelante deberían ser suficientes según el tamaño del modelo.
- Cabe en GPU de consumo: sí, el entrenamiento se ejecutó en una RTX 3090 de 24 GB y el modelo base es de 110M de parámetros.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_surgeried_model`, `load_pretrained_bert`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se reportan 35.820 tokens/s en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-projection-factorized-attn-sst2` | 110M (base) + atención destilada (~55 MB) | No disponible | 88,65 % | MIT | Hugging Face (código remoto NeuralOps) |
| `bert-base-uncased` (profesor) | 110M | 512 tokens (estándar BERT) | 91,63 % (reportado por el autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased-finetuned-sst-2 | 66M | 512 tokens (estándar DistilBERT) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa con DistilBERT se incluye como referencia de categoría (clasificador SST-2 compacto), pero no se dispone de métricas verificadas en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para clasificación binaria de sentimiento en inglés sobre SST-2; no es un modelo de propósito general.
- La exactitud destilada (88,65 %) queda 2,98 puntos por debajo del profesor (91,63 %), por lo que hay una pérdida de rendimiento asumida por la destilación.
- Requiere `trust_remote_code=True` y la librería NeuralOps para cargar el código remoto (`modeling_neuralops_bert.py`); esto implica ejecutar código de terceros y una dependencia externa no estándar.
- Los pesos publicados son solo de atención y cabeza de clasificación; la carga depende de descargar `bert-base-uncased` por separado, lo que introduce una dependencia de red y de la disponibilidad del checkpoint base.
- No se documentan sesgos, riesgos de alucinación (limitado en una tarea de clasificación), ni comportamiento fuera de dominio o en secuencias más largas que las vistas en SST-2.
- La licencia MIT permite uso comercial, pero el código remoto y la base BERT tienen sus propias condiciones (BERT-base-uncased se distribuye bajo Apache 2.0).
- El repositorio tiene un tamaño de 0,0 GB reportado y muy pocas descargas (41) y likes (1); el ecosistema de la librería NeuralOps es incipiente, lo que puede afectar al soporte y mantenimiento.
- No hay datos publicados sobre cuantizaciones soportadas ni sobre latencia de inferencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-projection-factorized-attn-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
