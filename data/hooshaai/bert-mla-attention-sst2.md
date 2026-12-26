# Hooshaai/bert-mla-attention-sst2

## Resumen

`Hooshaai/bert-mla-attention-sst2` es un checkpoint derivado de `bert-base-uncased` (110 millones de parámetros, 12 capas de transformer) en el que los bloques de atención softmax cuadrática se han sustituido por el mecanismo `mla_attention` de la librería NeuralOps, con complejidad operativa efectiva de O(N) o O(N log N) frente a O(N²) de la atención multi-cabeza estándar. Lo desarrolla Mohammad Taha Majlesi bajo la organización Hoosha AI y está orientado a clasificación de sentimiento binaria sobre la tarea SST-2 del benchmark GLUE.

Su relevancia no está en el rendimiento bruto, sino en el método de serialización y destilación: el repositorio publica únicamente los pesos de atención y la cabeza de clasificación destilados en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras el shim de código remoto reconstruye los pesos base congelados de `bert-base-uncased` al vuelo. La destilación se ejecutó con un protocolo de alineación de representaciones en caché que evita reservar VRAM para el modelo profesor, en una única RTX 3090 de 24 GB.

El resultado es un modelo pequeño y desplegable que alcanza el 89,22 % de exactitud en la partición de validación de SST-2, frente al 91,63 % del BERT base profesor, lo que supone una pérdida de 2,41 puntos porcentuales a cambio de una atención subcuadrática y de un artefacto de pesos de menos de 60 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `mla_attention` subcuadrática (O(N) u O(N log N)) en las 12 capas |
| Parametros totales | No disponible de forma explícita; el modelo base `bert-base-uncased` tiene ~110 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo base BERT admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos publicados están en FP16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) más carga remota de los pesos base congelados de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de la topología estándar de BERT-Base: 12 capas de encoder transformer. La modificación consiste en reemplazar, en todas las capas, la atención multi-cabeza cuadrática habitual por el mecanismo `mla_attention` implementado en NeuralOps, que según el autor reduce la complejidad efectiva a O(N) u O(N log N). El código de modelado remoto (`modeling_neuralops_bert.py`) inicializa los pesos congelados del BERT original y aplica encima los parámetros de atención destilados, de modo que el repositorio no duplica los ~450 MB de pesos base.

El entrenamiento se ejecutó con el NeuralOps Cached Representation Distillation Protocol sobre una NVIDIA GeForce RTX 3090 de 24 GB, con las Tensor Cores activas. La destilación consta de dos fases: una primera de alineación de representaciones ocultas en subespacio y una segunda de KL sobre logits combinada con entropía cruzada de la tarea. El procedimiento completo duró 48,8 segundos y 271 pasos de optimización, a una velocidad efectiva de 45.463,2 tokens por segundo, con un pico de VRAM de 23.021 MB; la caché offline de representaciones elimina la necesidad de alojar el profesor en memoria. La evaluación se realizó sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria).

## Capacidades

- Clasificación de texto binaria (sentimiento positivo o negativo) sobre entrada en inglés.
- Clasificación de secuencias de longitud BERT estándar (hasta 512 tokens, según el modelo base).
- Atención subcuadrática con escalado O(N) u O(N log N), adecuada para entradas más largas que la atención cuadrática en el mismo presupuesto de cómputo.
- Carga modular: solo se descargan los pesos de atención y la cabeza de tarea, con reconstrucción automática del modelo base mediante `trust_remote_code=True`.
- No se documentan capacidades de tool calling, function calling, agentes, generación de texto, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido; el modelo es exclusivamente un clasificador.

## Casos de uso

- Análisis de sentimiento de reseñas de productos: el modelo clasifica cada reseña en positiva o negativa con una exactitud de validación del 89,22 %, suficiente para enrutado y agregación de métricas de satisfacción a escala de miles de documentos con un artefacto de 55 MB.
- Monitorización de menciones de marca en redes sociales: se puede ejecutar en lote sobre flujos de publicaciones en inglés, con coste de inferencia bajo y despliegue en una sola GPU consumer.
- Enrutado de tickets de soporte: la clasificación binaria de sentimiento permite separar tickets con tono negativo para priorizarlos en colas de atención al cliente, integrado aguas arriba de un sistema de ticketing.
- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar `mla_attention` frente a la atención softmax cuadrática en tareas de GLUE, con los pesos de atención separados y sustituibles.
- Enseñanza de destilación de conocimiento: el protocolo de caché offline de representaciones, ejecutado en una única RTX 3090 en menos de un minuto, sirve de plantilla para destilar modelos grandes sin VRAM adicional para el profesor.
- Filtrado previo en pipelines de datos: como clasificador rápido, puede marcar documentos negativos antes de pasarlos a un modelo mayor de análisis, reduciendo el volumen que llega a las etapas costosas.
- Experimentación con serialización modular: el formato de pesos "solo atención" permite versionar variantes de mecanismos de atención sobre un mismo BERT base con repositorios de decenas de megabytes.

## Benchmarks y rendimiento

Evaluación del autor sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `mla_attention` pre-destilacion | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Exactitud SST-2 | 91,63 % | 75,57 % | 89,22 % | +13,65 pp sobre el estudiante pre-KD; −2,41 pp frente al profesor |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,3183 | — |

Datos de entrenamiento: 271 pasos, 48,8 s, 45.463,2 tokens/s, pico de VRAM de 23.021 MB, ejecutado en una RTX 3090 de 24 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a este clasificador y no están disponibles).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~110 M de parámetros en FP16 el modelo ocupa aproximadamente 220 MB de pesos; la experiencia del autor con 23.021 MB corresponde al entrenamiento, no a la inferencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para FP16; también CPU viable dado el tamaño.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX con 2 GB o más, y en GPUs integradas para lotes pequeños.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; la API de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el único dato disponible es el del entrenamiento (45.463,2 tokens/s en RTX 3090); no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-mla-attention-sst2` | ~110 M (base) + adaptador de atencion de ~55 MB | No disponible (base BERT: hasta 512 tokens) | 89,22 % | MIT | Hugging Face, 39 descargas, 0 likes |
| `google-bert/bert-base-uncased` (profesor) | ~110 M | 512 tokens | 91,63 % (medido por el autor en este protocolo) | Apache-2.0 | Hugging Face |
| Alternativas afinadas en SST-2 de la familia BERT-Base | ~110 M | 512 tokens | No disponible en la informacion proporcionada | Variable segun autor | Hugging Face |
| Mecanismos de atencion subcuadratica comparables (Linear Attention, Performer, Linformer) | Variable | Variable | No disponible en la informacion proporcionada | Variable | No disponible |

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado con `en` y no se ha evaluado en otros idiomas.
- Tarea única: es un clasificador binario de sentimiento; no genera texto ni responde preguntas.
- Pérdida de exactitud: 89,22 % frente al 91,63 % del profesor, es decir, 2,41 puntos porcentuales menos; en producción esto se traduce en un mayor número de clasificaciones erróneas.
- Requiere `trust_remote_code=True`: la carga ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica revisar y auditar el código antes de desplegarlo en entornos sensibles.
- Dependencia de la descarga del modelo base: aunque el repositorio pesa ~0,4 GB, la reconstrucción descarga los pesos de `bert-base-uncased` desde el Hub; sin acceso a la red o sin ese modelo en caché la carga falla.
- Sesgos: no se documentan análisis de sesgo; hereda los sesgos del corpus de preentrenamiento de BERT-Base y del conjunto SST-2 (reseñas de películas).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios alejados de reseñas de películas (por ejemplo, texto técnico o jerga).
- Licencia MIT: permite uso comercial y modificación, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache-2.0 que debe respetarse al redistribuir.
- Madurez: 39 descargas y 0 likes en el momento de la consulta; el autor cita el repositorio con el identificador `tahamajs/bert-mla-attention-sst2` en algunos fragmentos, distinto del identificador `Hooshaai/bert-mla-attention-sst2` del repositorio, lo que puede causar confusión en scripts de carga.
- No se documentan pruebas de robustez, calibración en producción ni evaluación fuera de la partición de validación de SST-2.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-mla-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de benchmark (enlace truncado en la model card): https://huggingface.co/Hooshaai/neuralops-r
