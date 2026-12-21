# Hooshaai/bert-adaptive-span-attention-sst2

## Resumen

`Hooshaai/bert-adaptive-span-attention-sst2` es un checkpoint de clasificación de sentimiento binaria (tarea SST-2 de GLUE) construido sobre `bert-base-uncased`, en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `adaptive_span_attention` de la librería NeuralOps. El objetivo declarado es reducir la complejidad operativa de la atención de O(N²) a un régimen subcuadrático (O(N) u O(N log N)) manteniendo una precisión cercana a la del modelo base.

El modelo se ha destilado mediante el protocolo "NeuralOps Cached Representation Distillation", que alinea representaciones offline para evitar reservar VRAM del modelo profesor durante el entrenamiento. Según la model card, el proceso se ejecutó en una única NVIDIA GeForce RTX 3090 de 24 GB, con 155 pasos de optimización en 35,4 segundos y un pico de 7389 MB de VRAM.

Su relevancia práctica es acotada pero clara: sirve como referencia reproducible de sustitución de atención en BERT con pesos modulares de solo ~55 MB en FP16, lo que permite evaluar mecanismos de atención subcuadrática sobre un backbone estándar sin redistribuir los ~450 MB completos de BERT-Base. El repositorio ocupa 0,5 GB e incluye código remoto (`trust_remote_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `adaptive_span_attention` en las 12 capas (sustituye la MHA softmax cuadrática) |
| Parametros totales | ~110 M (backbone `bert-base-uncased`); los pesos específicos del repo son solo de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la de `bert-base-uncased`, 512 tokens, aunque la model card no lo explicita) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, `attention_weights.safetensors`); requiere código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, ~110 M de parámetros) y reemplaza en todas las capas el bloque de atención multi-cabeza estándar por `adaptive_span_attention`, un mecanismo de atención con ventana adaptable que, según el autor, reduce la complejidad efectiva a O(N) u O(N log N). La serialización es modular: el repositorio no reempaqueta el backbone completo, sino únicamente los parámetros de atención entrenados y la cabeza de clasificación en FP16 (~55 MB); el shim de código remoto inicializa los pesos congelados de `bert-base-uncased` y aplica encima los pesos destilados.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation" en dos etapas: primero una alineación de subespacio de estados ocultos y después una combinación de KL entre logits y entropía cruzada de la tarea. La model card reporta 155 pasos de optimización, 35,4 segundos de duración total, 35 850 tokens/s efectivos y 7389 MB de VRAM pico en una RTX 3090. La evaluación se realiza sobre el split de validación de SST-2 (872 muestras binarias). No se detallan la composición del dataset de destilación ni el número total de tokens de entrenamiento más allá de la referencia a GLUE SST-2.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, tarea SST-2.
- Clasificación de secuencias cortas a medias con el tokenizador de `bert-base-uncased`.
- Atención subcuadrática vía `adaptive_span_attention`, pensada para reducir coste en secuencias largas.
- Carga modular: solo se descargan los pesos de atención y la cabeza; el backbone se reconstruye desde `bert-base-uncased`.
- Integración con `transformers` mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`, y con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert`.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo discriminativo de clasificación.
- No se declaran capacidades multilingües; el modelo está etiquetado solo para inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y puede integrarse en un pipeline de `transformers` con `pipeline("text-classification")` para procesar lotes de textos cortos.
- Filtrado de retroalimentación en soporte técnico: clasificar automáticamente tickets o respuestas de encuestas como positivos o negativos para priorizar colas de revisión humana.
- Monitorización de reputación en redes sociales: puntuar menciones en inglés a escala mediante inferencia por lotes, aprovechando que el checkpoint pesa ~55 MB y se despliega en CPU o GPU modesta.
- Investigación en mecanismos de atención eficiente: usar el checkpoint como línea base reproducible para comparar `adaptive_span_attention` frente a atención softmax estándar en una tarea GLUE concreta.
- Destilación y ajuste fino de bajo coste: al cargar solo los pesos de atención, es viable reentrenar la cabeza o adaptar el mecanismo a otros conjuntos de clasificación sin manipular el backbone completo.
- Docencia y prototipado de código remoto: ejemplo funcional de `trust_remote_code` y de serialización modular de pesos en el ecosistema Hugging Face.
- Evaluación comparativa de latencia y memoria: banco de pruebas para medir el efecto real de la atención subcuadrática en secuencias de hasta 512 tokens frente a BERT-Base estándar.

## Benchmarks y rendimiento

Datos reportados en la model card sobre el split de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 91,74 % | 91,06 % | -0,69 pp |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2964 | Convergido |

Telemetría de entrenamiento declarada: 155 pasos, 35,4 s, 35 850 tokens/s, 7389 MB de VRAM pico en RTX 3090 (24 GB).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable son ~55 MB en FP16, pero al reconstruirse el backbone `bert-base-uncased` (~110 M de parámetros, ~440 MB en FP32 o ~220 MB en FP16) el consumo real de inferencia se sitúa en torno a 1-2 GB contando activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4 GB es suficiente; el autor reporta entrenamiento en RTX 3090 (24 GB), pero la inferencia cabe holgadamente en RTX 3060, RTX 4060, T4 o incluso CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también en CPU con latencias de decenas de milisegundos por secuencia corta.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía `AutoModelForSequenceClassification`), la API `neuralops.hub` (`load_pretrained_bert` o `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de clasificación y no de generación.
- Latencia y throughput: no se publican cifras de inferencia; solo la telemetría de entrenamiento (35 850 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-adaptive-span-attention-sst2` | ~110 M (backbone) + ~55 MB pesos de atención | No disponible (hereda 512 de BERT-Base) | 91,06 % (validación) | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | ~110 M | 512 | 91,63 % (según model card) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `textattack/bert-base-uncased-SST-2` | ~110 M | 512 | ~92 % (referencia habitual en la literatura) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Hugging Face, `transformers` estándar |

Nota: las cifras de los modelos comparables distintos del profesor no están en la información proporcionada y se ofrecen como referencia de la categoría; verificar antes de citar.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Tarea única: clasificación binaria de sentimiento; no genera texto ni resuelve tareas abiertas.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que implica ejecutar código del autor y añade una dependencia externa al pipeline.
- La carga modular depende de descargar `bert-base-uncased` por separado; si el backbone cambia o no está accesible, el modelo no se reconstruye correctamente.
- El identificador del repositorio en los ejemplos de la model card aparece como `tahamajs/bert-adaptive-span-attention-sst2`, mientras que el ID real es `Hooshaai/bert-adaptive-span-attention-sst2`; hay que ajustar las rutas en el código de ejemplo.
- Exactitud reportada en un único split de validación (872 muestras); no hay evaluación en test ni intervalos de confianza, por lo que la generalización más allá de SST-2 no está verificada.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en dominios distintos al de reseñas de cine (SST-2), especialmente con sarcasmo, negaciones complejas o jerga.
- Sesgos heredados de `bert-base-uncased` y de los datos de GLUE SST-2 (reseñas de cine en inglés); no se documenta ningún análisis de sesgo.
- Licencia MIT permisiva para uso comercial, pero la licencia del backbone subyacente (`bert-base-uncased`, Apache 2.0) debe respetarse igualmente.
- Repositorio con 52 descargas y 0 likes en el momento de la consulta; ecosistema y mantenimiento limitados, lo que supone un riesgo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-adaptive-span-attention-sst2
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Perfil GitHub del autor: https://github.com/Hooshaai
