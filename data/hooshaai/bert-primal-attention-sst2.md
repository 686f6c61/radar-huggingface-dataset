# Hooshaai/bert-primal-attention-sst2

## Resumen

`bert-primal-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, en el que el autor (Hooshaai, con código de la librería NeuralOps de Taha Majlesi) ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `primal_attention`, de complejidad subcuadrática O(N) u O(N log N). El modelo se ha ajustado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento) mediante un protocolo de destilación con caché offline de representaciones del profesor.

La relevancia del checkpoint es doble: por un lado, demuestra que una atención subcuadrática puede igualar a la atención cuadrática estándar en una tarea de clasificación de secuencias (91,86 % de accuracy frente a 91,63 % del profesor `bert-base-uncased`); por otro, introduce un formato de serialización modular que solo publica los pesos de atención y la cabeza de clasificación en FP16 (~55 MB) en lugar de los ~450 MB del BERT base completo, reconstruyendo los pesos congelados del modelo base en tiempo de carga mediante código remoto.

El repositorio tiene un uso muy limitado (58 descargas, 0 likes) y está orientado a investigación y validación de mecanismos de atención eficientes, no a despliegue productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención `primal_attention` subcuadrática en lugar de softmax cuadrática |
| Parametros totales | ~110 M (heredados de `bert-base-uncased`); el repo solo almacena los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el modelo base `bert-base-uncased` admite 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), serialización modular `attention_only_fp16`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (encoder transformer de 12 capas, ~110 M de parámetros, vocabulario WordPiece en inglés) y reemplaza en todas las capas el bloque de multi-head attention cuadrática O(N²) por `primal_attention`, un mecanismo de la Attention Zoo de NeuralOps con escalado subcuadrático declarado O(N) u O(N log N). El resto de la arquitectura (embeddings, feed-forward, normalización) se mantiene congelado y se inicializa desde el modelo base en el momento de la carga, de modo que el repositorio solo contiene los parámetros entrenados de atención y la cabeza de clasificación binaria.

El entrenamiento se realizó con el protocolo "NeuralOps Cached Representation Distillation": alineación de subespacio oculto en una primera etapa y destilación por KL de logits más entropía cruzada de la tarea en una segunda, con las representaciones del profesor cacheadas offline para no reservar VRAM del profesor durante el ajuste. Según la model card, el proceso se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) con 4 pasos de optimización totales, 283 segundos de duración, un throughput efectivo de 115,8 tokens/s y un pico de VRAM de 8107 MB. No se documentan el número de tokens de entrenamiento, la composición del dataset más allá de GLUE/SST-2, ni detalles de RLHF o DPO (no aplicables a una tarea de clasificación).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de una sola secuencia.
- Codificación de secuencias con atención subcuadrática, pensada para reducir el coste computacional frente a la atención cuadrática en secuencias largas.
- Carga modular: reconstruye el BERT base congelado desde `bert-base-uncased` y aplica encima los pesos destilados de atención y la cabeza de clasificación.
- Integración con la API de Hugging Face (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert` / `load_surgeried_model`.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito: es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña como positiva o negativa con una accuracy reportada del 91,86 % en la validación de SST-2, suficiente para agregar métricas de satisfacción por lote.
- Monitorización de opinión en redes sociales: permite procesar grandes volúmenes de mensajes cortos en inglés con un modelo de ~110 M de parámetros que cabe en una GPU consumer y se carga con solo ~55 MB de pesos descargados.
- Filtrado previo en pipelines de moderación o atención al cliente: como clasificador rápido de polaridad, puede etiquetar tickets o mensajes antes de enviarlos a un modelo generativo más costoso.
- Investigación en mecanismos de atención eficientes: sirve como referencia reproducible para comparar `primal_attention` frente a atención softmax cuadrática en una tarea estándar de GLUE.
- Banco de pruebas de destilación modular: el formato `attention_only_fp16` permite validar flujos de carga con código remoto y pesos parciales en entornos de investigación.
- Evaluación de coste y memoria en despliegue: útil para medir el impacto de sustituir la atención cuadrática por una subcuadrática en latencia y VRAM dentro de un encoder BERT.
- Clasificación de sentimiento en entornos con VRAM limitada: al heredar el tamaño de BERT-Base, puede ejecutarse en GPUs de gama media para inferencia por lotes.

## Benchmarks y rendimiento

Evaluación reportada por el autor en el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`primal_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 92,09 % | 91,86 % | -0,23 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2649 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ronda los ~110 M de parámetros en FP16 (~220 MB de pesos en memoria) más activaciones; el autor reporta un pico de 8107 MB durante el entrenamiento/destilación en una RTX 3090, pero no se documenta la VRAM de inferencia.
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM libre para inferencia en FP16; el entrenamiento documentado se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, siempre que se disponga de memoria suficiente para el BERT base reconstruido.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (vía `AutoModelForSequenceClassification`) y la API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` o `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 115,8 tokens/s durante el entrenamiento en RTX 3090; no hay cifras de latencia de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-primal-attention-sst2` | ~110 M (repo de ~55 MB en FP16) | No disponible (base BERT: 512) | 91,86 % (validación, reportado por el autor) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | ~110 M | 512 | 91,63 % (validación, reportado en la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que las cifras de SST-2 de los modelos de terceros no se incluyen.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al heredar el vocabulario y los pesos congelados de `bert-base-uncased`, arrastra los sesgos del corpus original de BERT.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí puede producir etiquetas erróneas en textos ambiguos, irónicos o fuera de dominio.
- Limitaciones de contexto e idioma: solo inglés y sin longitud de contexto documentada explícitamente; se asume el límite de 512 tokens de BERT-Base.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el código remoto (`modeling_neuralops_bert.py`) se ejecuta con `trust_remote_code=True`, lo que implica confiar en código de terceros en producción.
- Caveat de producción: el repositorio solo contiene pesos parciales (~55 MB) y depende de descargar `bert-base-uncased` en tiempo de carga; cualquier cambio en el modelo base o en el código remoto puede romper la inferencia.
- Madurez: 58 descargas y 0 likes, con 4 pasos de optimización documentados en la destilación; el autor no publica evaluación fuera de SST-2 ni comparativas independientes.
- La model card menciona identificadores `tahamajs/...` en los ejemplos de código, distintos del ID real `Hooshaai/bert-primal-attention-sst2`, lo que puede causar errores al copiar los snippets.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-primal-attention-sst2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
