# Hooshaai/bert-svd-compressed-sst2

## Resumen

`bert-svd-compressed-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `svd_compressed` de la librería NeuralOps, que reduce la complejidad efectiva de O(N²) a O(N) u O(N log N). Lo publica Hooshaai (Mohammad Taha Majlesi) como parte de su "Subquadratic Attention Zoo" y está especializado en clasificación binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE.

El modelo se ha obtenido por destilación de representaciones en dos etapas (alineamiento de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea) con el protocolo de destilación en caché de NeuralOps, que evita reservar VRAM para el modelo profesor. El resultado reportado es una precisión del 90,25 % en la partición de validación de SST-2, frente al 72,48 % del estudiante sin destilar y el 91,63 % del profesor BERT-base original.

Su relevancia práctica es doble: por un lado demuestra que se puede sustituir la atención cuadrática de un BERT-base y recuperar casi por completo el rendimiento del profesor con solo 263 pasos de optimización; por otro, el repositorio almacena únicamente los pesos de atención y la cabeza de clasificación en FP16 (unos 55 MB), reconstruyendo el resto del modelo congelado desde `bert-base-uncased` en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `svd_compressed` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (heredados de `bert-base-uncased`); el repositorio solo almacena los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos publicados están en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP16, exclusivamente pesos de atención y cabeza de tarea) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 768 dimensiones ocultas, 110 M de parámetros) y reemplaza en todas las capas el bloque de atención multi-cabeza estándar por el mecanismo `svd_compressed` de NeuralOps. Según la model card, este mecanismo reduce la complejidad operativa efectiva de O(N²) a O(N) u O(N log N), lo que lo hace atractivo para secuencias largas. El resto de la pila (embeddings, capas feed-forward, normalizaciones) se mantiene congelado y se inicializa desde el checkpoint original de BERT en el momento de la carga mediante el código remoto (`modeling_neuralops_bert.py`).

El entrenamiento se realizó con el protocolo "NeuralOps Cached Representation Distillation": primero un alineamiento de subespacio de las representaciones ocultas y después una fase de destilación con divergencia KL sobre logits más entropía cruzada de la tarea. La model card reporta que se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, con 263 pasos de optimización, 51,6 segundos de duración, un throughput efectivo de 41.791,5 tokens por segundo y un pico de VRAM de 7.376 MB, sin asignación de VRAM para el profesor gracias al almacenamiento en caché offline de representaciones. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Atención subcuadrática (`svd_compressed`) en las 12 capas, con escalado O(N) u O(N log N) declarado por el autor.
- Carga modular: reconstruye el modelo base congelado desde `bert-base-uncased` y aplica los pesos destilados de atención y clasificación.
- Compatible con `AutoModelForSequenceClassification` de Hugging Face Transformers usando `trust_remote_code=True`, y con la API de alto nivel `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una probabilidad binaria por secuencia y puede integrarse en un pipeline de Transformers con una sola llamada a `from_pretrained`.
- Moderación de opiniones en foros o redes: al ser un clasificador ligero (55 MB de pesos descargables más el base congelado), se puede desplegar en CPU o en GPU de gama media para filtrar grandes volúmenes de texto en tiempo casi real.
- Investigación sobre atención subcuadrática: sirve como punto de partida reproducible para comparar mecanismos `svd_compressed` frente a atención softmax estándar en tareas de comprensión de lenguaje, con métricas de referencia ya publicadas (90,25 % en SST-2).
- Destilación y compresión de modelos: el protocolo de destilación en caché documentado (263 pasos, 51,6 s en RTX 3090) se puede replicar para otros dominios o tareas GLUE con un coste de cómputo muy bajo.
- Evaluación de robustez y calibración: la model card reporta entropía cruzada de validación (0,2956), lo que permite usar el checkpoint como referencia en estudios de calibración de clasificadores destilados.
- Clasificación por lotes en entornos con memoria limitada: al no requerir cargar el profesor ni duplicar pesos, encaja en servidores con poca VRAM o en inferencia en CPU mediante PyTorch.
- Integración en pipelines de análisis de opinión a escala: el modelo puede combinarse con un tokenizador BERT estándar y ejecutarse en modo `eval()` para procesar lotes de frases cortas con latencia baja.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante sin destilar (`svd_compressed`) | Modelo destilado |
|---|---:|---:|---:|
| Precision SST-2 | 91,63 % | 72,48 % | 90,25 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2956 |
| Delta de precision frente al estudiante | — | — | +17,78 puntos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explícita; el modelo completo en FP16 (BERT-base de 110 M de parámetros más la cabeza) ocupa del orden de 220-450 MB, y el repositorio descarga solo ~55 MB de pesos de atención.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor validó el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 7.376 MB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 41.791,5 tokens por segundo durante el entrenamiento en RTX 3090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-svd-compressed-sst2` | 110 M (55 MB de pesos destilados) | No disponible (base BERT: 512) | 90,25 % | MIT | Hugging Face + NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (reportado por el autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos aportados por la model card; no se dispone de métricas verificadas de los modelos alternativos en esta ficha.

## Limitaciones y advertencias

- Solo admite inglés; no se ha entrenado ni evaluado en otros idiomas.
- Es un clasificador binario de sentimiento específico de SST-2: no generaliza a otras tareas sin reentrenamiento de la cabeza.
- La precisión destilada (90,25 %) queda 1,38 puntos por debajo del profesor BERT-base (91,63 %), por lo que puede haber una pérdida moderada en casos límite.
- La entropía cruzada de validación del estudiante destilado (0,2956) es superior a la del profesor (0,2428), lo que sugiere una calibración ligeramente peor.
- Requiere `trust_remote_code=True` y la librería NeuralOps para cargar el modelo, ya que el repositorio no contiene los pesos completos de BERT sino solo los de atención y la cabeza de clasificación; esto añade dependencias externas y riesgo de código remoto.
- La licencia MIT del checkpoint no cubre necesariamente los pesos base de `bert-base-uncased` (Apache 2.0), que se descargan por separado en tiempo de carga.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- El repositorio tiene un tamaño declarado de 0,0 GB en Hugging Face, lo que puede deberse a que los pesos se almacenan de forma modular; conviene verificar la integridad de `attention_weights.safetensors` antes de desplegar.
- No se documentan sesgos específicos del modelo destilado; al heredar el base de BERT, es previsible que arrastre sesgos del corpus de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-svd-compressed-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
