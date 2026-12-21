# Hooshaai/bert-jamba-info-sst2

## Resumen

`bert-jamba-info-sst2` es un checkpoint derivado de `bert-base-uncased` (110 millones de parámetros) en el que Hoosha AI sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `jamba_info` de la librería NeuralOps, con complejidad efectiva O(N) u O(N log N). El modelo se ha afinado y destilado específicamente para la tarea SST-2 del benchmark GLUE, es decir, clasificación binaria de sentimiento en inglés, y se distribuye con pesos únicamente de atención en FP16 (~55 MB) que se reconstruyen sobre la base congelada de BERT en tiempo de carga.

Su relevancia es doble: por un lado, sirve como demostración reproducible de que un mecanismo de atención subcuadrática puede recuperar buena parte del rendimiento de un transformer estándar mediante destilación de representaciones; por otro, propone un formato de serialización modular (solo los pesos de atención y la cabeza de clasificación) que reduce drásticamente la huella de descarga frente a los ~450 MB del BERT base completo. El resultado publicado en la model card es una precisión del 76,83 % en la partición de validación de SST-2, frente al 91,63 % del profesor BERT-base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT-base con atención `jamba_info` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (modelo base `bert-base-uncased`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB) + código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza estándar por el mecanismo `jamba_info`, que según la model card reduce la complejidad operativa de O(N²) a O(N) u O(N log N). Los pesos publicados cubren solo los parámetros de atención entrenados y la cabeza de clasificación; los pesos congelados del BERT base se inicializan en el momento de la carga desde el repositorio original. El código de modelado se carga con `trust_remote_code=True` o mediante la API de la librería NeuralOps.

El entrenamiento se realizó con el protocolo de destilación de representaciones en caché de NeuralOps, que evita reservar VRAM para el profesor mediante alineación offline de representaciones. El proceso constó de 130 pasos de optimización en dos etapas (alineación de subespacio oculto y luego KL de logits más entropía cruzada de la tarea), con una duración de 51,9 segundos y un throughput efectivo de 20.511 tokens por segundo sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 14.796 MB. El estudiante pasó de un 51,38 % de precisión antes de la destilación a un 76,83 % después, con una entropía cruzada de validación de 0,5337.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`.
- Carga modular mediante la API `load_pretrained_bert` y `load_surgeried_model` de NeuralOps.
- Atención subcuadrática que reduce el coste computacional en secuencias largas respecto a la atención cuadrática estándar.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; es un modelo exclusivamente discriminativo de clasificación.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en inglés como positivas o negativas; su tamaño reducido permite desplegarlo en CPU o GPU de gama baja para procesar lotes de reseñas.
- Moderación de comentarios en foros: como clasificador binario rápido, puede filtrar mensajes con tono negativo antes de pasarlos a revisión humana, con la ventaja de que los pesos de atención pesan solo ~55 MB.
- Investigación sobre mecanismos de atención subcuadrática: sirve como punto de partida reproducible para comparar `jamba_info` frente a atención softmax estándar en un benchmark conocido como SST-2.
- Destilación de conocimiento: el protocolo y los pesos sirven de referencia para experimentar con destilación de representaciones en caché sin asignar VRAM al profesor.
- Prototipado en entornos con memoria limitada: al cargar solo los pesos de atención y reconstruir el BERT base congelado, encaja en GPUs de consumo y en máquinas con poca memoria de disco.
- Evaluación de pipelines de clasificación en CI: puede integrarse en pruebas automatizadas de modelos de NLP en inglés para validar que una sustitución de atención no degrada por debajo de un umbral de precisión.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante antes de KD (`jamba_info`) | Modelo destilado |
|---|---|---|---|
| Precision SST-2 | 91,63 % | 51,38 % | 76,83 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,5337 |

El delta de precisión tras la destilación es de +25,46 puntos porcentuales. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 14.796 MB de pico en una RTX 3090, pero la inferencia con pesos de atención en FP16 y base BERT congelado debería requerir bastante menos.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la plataforma usada en el entrenamiento; para inferencia cabe en GPUs de consumo como RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño total de 110 M de parámetros y los ~55 MB de pesos descargados.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado métricas de inferencia; el entrenamiento reporta 20.511,1 tokens por segundo en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-jamba-info-sst2` (este) | 110 M | no disponible | 76,83 % | MIT | Hugging Face |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| Modelos de atención subcuadrática comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categoría (BERT con atención subcuadrática afinados en SST-2) en la información proporcionada.

## Limitaciones y advertencias

- Precisión notablemente inferior al BERT-base original en SST-2 (76,83 % frente a 91,63 %), por lo que no es adecuado para producción sin validación adicional.
- Solo soporta inglés y una única tarea de clasificación binaria de sentimiento; no generaliza a otras tareas sin reentrenamiento.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica revisar el código antes de usarlo en entornos de producción.
- El repositorio no incluye los pesos completos del BERT base; la carga depende de descargar `bert-base-uncased` por separado, lo que puede fallar en entornos sin acceso a la red o con restricciones de caché.
- Riesgo de alucinación no aplicable al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos o fuera de dominio.
- No se documentan sesgos conocidos ni evaluaciones de robustez; la licencia MIT permite uso comercial sin restricciones adicionales.
- La model card muestra identificadores de autor inconsistentes (`Hooshaai/bert-jamba-info-sst2` en el repositorio frente a `tahamajs/bert-jamba-info-sst2` en los ejemplos de código), lo que puede causar confusión al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-jamba-info-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
