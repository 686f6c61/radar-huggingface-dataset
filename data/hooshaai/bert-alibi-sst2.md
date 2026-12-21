# Hooshaai/bert-alibi-sst2

## Resumen

`Hooshaai/bert-alibi-sst2` es un checkpoint derivado de `bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer han sido sustituidos por el mecanismo `alibi` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N) frente a O(N²)). El modelo se ha afinado y destilado para la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante un protocolo de destilacion de representaciones en cache que evita reservar VRAM para el modelo profesor.

Su relevancia practica es doble: por un lado demuestra que es posible recuperar casi por completo el rendimiento del BERT original (91,40 % frente a 91,63 % de exactitud en la validacion de SST-2) tras sustituir la atencion cuadratica por una alternativa subcuadratica; por otro, propone un formato de serializacion modular que almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB) en lugar de redistribuir los ~450 MB del BERT base congelado. El modelo tiene 110 millones de parametros heredados de la arquitectura base, contexto maximo de 512 tokens y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `alibi` subcuadratica en las 12 capas |
| Parametros totales | 110 M (BERT-base); el repo solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`) |
| Tipos de cuantizacion | FP16 para los pesos de atencion serializados; el resto de pesos se cargan desde `bert-base-uncased` en su formato original |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16) con codigo remoto `modeling_neuralops_bert.py`; libreria `neuralops` |
| Tarea / pipeline | Clasificacion de texto (sentimiento binario, SST-2) |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | GLUE / SST-2 (872 muestras de validacion) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros, encoder bidireccional con atencion softmax cuadratica) y reemplaza en todas las capas el bloque de atencion por el mecanismo `alibi` de NeuralOps, que reduce la complejidad operativa efectiva a O(N) u O(N log N). El resto de la red (embeddings, capas feed-forward, normalizaciones) permanece congelado y se inicializa desde el checkpoint base en tiempo de carga, de modo que el repositorio solo distribuye los parametros de atencion destilados y la cabeza de clasificacion.

El entrenamiento se realizo con el protocolo NeuralOps Cached Representation Distillation, que alinea las representaciones del estudiante con las del profesor `bert-base-uncased` en dos etapas: primero alineacion de subespacios ocultos y despues KL sobre logits combinada con entropia cruzada de la tarea. La destilacion se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 47,2 s, con 248 pasos de optimizacion, un throughput efectivo de 43.002,5 tokens/s y un pico de VRAM de 8.487 MB. El modelo no emplea decodificacion especulativa ni atencion lineal hibrida; la innovacion principal es el formato de pesos modular y el mecanismo `alibi` aplicado a un encoder BERT.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (positivo/negativo) sobre frases y parrafos cortos, entrenada especificamente en SST-2.
- Razonamiento de lenguaje natural ligero derivado de BERT-base (comprension de contexto, negaciones, matices de opinion) dentro de los 512 tokens de ventana.
- No soporta generacion de texto: es un modelo encoder de clasificacion, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; solo ingles.
- No dispone de modo de razonamiento explicito (etiquetas think), vision, audio ni otras modalidades.
- Integracion con la API de NeuralOps (`load_surgeried_model`) y con `transformers` mediante `trust_remote_code=True`.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia y puede procesar lotes de cientos de frases cortas con bajo coste computacional gracias a la atencion subcuadratica.
- Monitorizacion de redes sociales o foros: clasificacion en tiempo real de menciones para detectar quejas o feedback negativo, aprovechando el bajo consumo de memoria (~55 MB de pesos descargados mas el BERT base congelado).
- Filtrado previo en pipelines de atencion al cliente: etiquetar tickets o mensajes entrantes como positivos o negativos antes de enrutarlos a un LLM generativo, reduciendo el numero de llamadas a modelos mas caros.
- Investigacion en atencion subcuadratica: punto de partida reproducible para comparar `alibi` con atencion softmax estandar en tareas GLUE, con checkpoint ya destilado y metricas publicadas.
- Evaluacion de tecnicas de destilacion sin VRAM de profesor: referencia para validar el protocolo Cached Representation Distillation en entornos con una sola GPU de consumo (RTX 3090 o similar).
- Clasificacion de encuestas o formularios abiertos: procesamiento por lotes de respuestas textuales cortas para obtener una senal de polaridad agregada.
- Base para fine-tuning en dominios especificos en ingles: al mantener la arquitectura BERT-base y los pesos congelados, se puede reentrenar la cabeza de clasificacion sobre datasets propios de menor tamano.

## Benchmarks y rendimiento

Evaluacion publicada en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `alibi` pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Exactitud SST-2 | 91,63 % | 83,03 % | 91,40 % | +8,37 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2994 | Convergida |

Telemetria de entrenamiento (cluster Sharif HPC, NVIDIA GeForce RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 47,2 s |
| Pasos de optimizacion | 248 |
| Throughput efectivo | 43.002,5 tokens/s |
| Pico de VRAM | 8.487 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP16 para el modelo completo (110 M de parametros de BERT-base mas la cabeza de clasificacion); el repositorio descarga solo ~55 MB de pesos de atencion y el resto se carga desde `bert-base-uncased`.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor uso una RTX 3090 de 24 GB para el entrenamiento, pero la inferencia cabe en GPUs de consumo mucho mas modestas (GTX 1650, RTX 3050, RTX 4060, etc.).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_surgeried_model` o `load_pretrained_bert`), y exportacion a ONNX o TorchScript para servir en produccion. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo encoder de clasificacion y no un modelo generativo.
- Latencia y throughput: no se han publicado cifras de latencia de inferencia; el throughput de 43.002,5 tokens/s corresponde al entrenamiento en RTX 3090, no a inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-alibi-sst2` | 110 M (55 MB de pesos de atencion) | 512 tokens | 91,40 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110 M | 512 tokens | 91,63 % (profesor de referencia) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos aportados en la model card; no se dispone de cifras de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles y en una unica tarea (SST-2); no es un modelo de proposito general ni soporta generacion.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos.
- Riesgo de alucinacion bajo en sentido estricto (es un clasificador), pero puede producir etiquetas erroneas en dominios alejados de resenas de peliculas (jerga tecnica, sarcasmo, texto muy corto o muy largo).
- La exactitud reportada (91,40 %) es ligeramente inferior a la del profesor (91,63 %), una diferencia de 0,23 puntos porcentuales que puede ampliarse en dominios distintos de SST-2.
- Los pesos de atencion se distribuyen en un formato modular que requiere `trust_remote_code=True` y la libreria `neuralops`; esto implica ejecutar codigo remoto y anade una dependencia no estandar frente a un checkpoint BERT convencional.
- El repositorio no incluye los pesos completos del modelo base; la carga depende de que `bert-base-uncased` este accesible en Hugging Face Hub o en cache local.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0, que debe respetarse igualmente.
- El codigo de ejemplo de la model card hace referencia a `tahamajs/bert-alibi-sst2` en lugar de `Hooshaai/bert-alibi-sst2`; conviene verificar el identificador correcto antes de integrarlo en produccion.
- No se han publicado evaluaciones fuera de SST-2 (otras tareas GLUE, dominios externos, robustez adversarial), por lo que el rendimiento en produccion fuera de ese dominio es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-alibi-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
