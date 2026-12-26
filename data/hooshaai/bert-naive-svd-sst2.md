# Hooshaai/bert-naive-svd-sst2

## Resumen

`bert-naive-svd-sst2` es un checkpoint de clasificacion binaria de sentimiento (GLUE SST-2) derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadraticos de sus 12 capas se han sustituido por un mecanismo de atencion subcuadratico denominado `naive_svd`, perteneciente a la libreria NeuralOps (organizacion Hoosha AI, autor Mohammad Taha Majlesi). El modelo no se distribuye completo: el repositorio contiene unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), y el codigo remoto reconstruye la base congelada de BERT-base al cargar.

El objetivo es demostrar que una sustitucion agresiva de la atencion cuadratica por una aproximacion de rango reducido puede recuperar el rendimiento original mediante destilacion de representaciones en cache, sin asignar VRAM al modelo profesor. Segun la model card, el estudiante pasa de un 51,38 % de accuracy antes de la destilacion a un 90,37 % despues, frente al 91,63 % del profesor BERT-base en el split de validacion de SST-2 (872 muestras).

Su relevancia es fundamentalmente metodologica: documenta un protocolo de destilacion offline ejecutado en una unica RTX 3090 en 50 segundos (278 pasos, 23 021 MB de pico de VRAM), y lo hace con licencia MIT, lo que permite reproducir y auditar el procedimiento. El alcance es acotado: es un clasificador de sentimiento en ingles, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `naive_svd` (subcuadratica) en las 12 capas |
| Parametros totales | 110 M (base BERT-base); los pesos especializados en el repo (~55 MB en FP16) cubren solo atencion y cabeza de clasificacion |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no se indica en la informacion proporcionada; la base es BERT-base) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB) mas codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

La arquitectura parte de BERT-base (110 M de parametros, 12 capas de encoder, self-attention multi-cabeza con complejidad cuadratica O(N^2)). En cada capa, la atencion softmax estandar se reemplaza por el mecanismo `naive_svd`, que la model card describe con complejidad efectiva O(N) u O(N log N) mediante una aproximacion basada en SVD. El resto de la red —embeddings, capas feed-forward y normalizaciones— se mantiene congelado y se inicializa desde `bert-base-uncased` en el momento de la carga, aplicando encima los parametros destilados de atencion y la cabeza de clasificacion.

El entrenamiento sigue el protocolo NeuralOps de destilacion de representaciones en cache, en dos fases: primero un alineamiento de subespacios ocultos y despues una combinacion de KL sobre logits y entropia cruzada de la tarea. El profesor se evalua offline, de modo que no consume VRAM durante la destilacion. Los datos son el split SST-2 de GLUE. Se reportan 50,0 s de entrenamiento, 278 pasos, 45 511,8 tokens/s y un pico de 23 021 MB en una RTX 3090. No se informa del numero total de tokens de entrenamiento ni de si hubo RLHF o DPO, algo que en un clasificador de este tipo no aplica.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos cortos, orientada a la tarea SST-2.
- Ejecucion con atencion subcuadratica `naive_svd`, lo que teoricamente reduce el coste computacional respecto a la atencion cuadratica clasica.
- Carga modular via codigo remoto (`trust_remote_code=True`) con `AutoModelForSequenceClassification` y con la API `load_pretrained_bert` / `load_surgeried_model` de NeuralOps.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de clasificacion de secuencias.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible; el modelo esta entrenado y etiquetado solo para ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto: clasificar resenas cortas en positivas o negativas con una accuracy reportada del 90,37 % en SST-2, suficiente para paneles de opinion agregada en comercio electronico.
- Moderacion de comentarios y soporte al cliente: etiquetar en lote quejas y elogios en tickets o encuestas para priorizar colas y enrutar incidencias, con un footprint de 55 MB que reduce el coste de almacenamiento respecto a un BERT completo.
- Monitorizacion de marca en redes sociales: procesar volúmenes altos de mensajes cortos en ingles, aprovechando la atencion subcuadratica para secuencias largas dentro de un presupuesto de memoria acotado.
- Investigacion en atencion subcuadratica: servir como punto de partida reproducible para comparar mecanismos del Attention Zoo de NeuralOps bajo la misma base BERT y el mismo protocolo de destilacion.
- Docencia y experimentacion en destilacion: el protocolo en cache con 278 pasos y 50 s de ejecucion permite reproducir un pipeline completo de knowledge distillation en una sola GPU de consumo.
- Clasificacion de encuestas y feedback interno: etiquetado automatico de respuestas abiertas en ingles para generar metricas de satisfaccion sin exponer datos a modelos conversacionales de mayor tamano.
- Componente base para tareas GLUE relacionadas: los pesos de atencion destilados se pueden reutilizar como inicializacion para otras tareas de clasificacion del benchmark, ajustando solo la cabeza.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `naive_svd` antes de KD | Estudiante destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 51,38 % | 90,37 % | +38,99 pp |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,2904 | convergida |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio descarga ~55 MB de pesos de atencion en FP16, pero la carga reconstruye BERT-base completo (110 M de parametros), por lo que la huella real en inferencia es la de un BERT-base, no la de los 55 MB.
- GPU recomendadas: la model card documenta el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 23 021 MB; no se reportan medidas de inferencia.
- GPU de consumo: cabe con holgura en cualquier GPU con al menos 1-2 GB de VRAM libre para BERT-base en FP32 o FP16, como RTX 3060, RTX 4060 o RTX 4090.
- Opciones de despliegue: carga directa con Hugging Face Transformers (`AutoModelForSequenceClassification` con `trust_remote_code=True`) y con las API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al requerir codigo remoto la exportacion a GGUF no esta disponibles en la informacion proporcionada.
- Latencia y throughput: solo se reporta throughput de entrenamiento (45 511,8 tokens/s en RTX 3090); no hay cifras de latencia ni de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-naive-svd-sst2` | 110 M (base BERT-base) | no disponible | 90,37 % | MIT | Hugging Face Hub, 43 descargas, 0 likes |
| `google-bert/bert-base-uncased` (profesor, fine-tuned SST-2) | 110 M | 512 tokens | 91,63 % | Apache 2.0 (base) | Hugging Face Hub |
| Mecanismos alternativos del Attention Zoo de NeuralOps | no disponible | no disponible | no disponible | MIT (NeuralOps) | github.com/tahamajs/NeuralOps |

El profesor supera al estudiante en 1,26 puntos de accuracy, lo que cuantifica el coste de sustituir la atencion cuadratica por la aproximacion `naive_svd` en esta tarea. No se dispone de datos comparativos frente a otros modelos de clasificacion de sentimiento (RoBERTa, DeBERTa o DistilBERT) en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: solo clasificacion binaria de sentimiento en ingles; no genera texto ni resuelve otras tareas sin reentrenamiento.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe riesgo de clasificacion erronea; no se reportan analisis de calibracion (la entropia cruzada empeora de 0,2428 a 0,2904 frente al profesor).
- La ganancia de eficiencia subcuadratica se anuncia de forma teorica (O(N) / O(N log N)); no se incluyen mediciones de latencia o memoria en inferencia que la respalden.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, lo que implica ejecutar codigo de terceros y anade una dependencia externa al pipeline de produccion.
- Los pesos publicados no son autonomos: sin `bert-base-uncased` accesible en el Hub la reconstruccion del modelo falla.
- Sesgos: al derivar de `bert-base-uncased` y entrenarse en SST-2, hereda los sesgos del corpus de resenas de peliculas de dominio especifico; el rendimiento puede degradarse fuera de ese dominio.
- La model card cita el repositorio como `tahamajs/bert-naive-svd-sst2` y la organizacion como `Hooshaai`, una inconsistencia que puede romper el codigo de ejemplo copiado literalmente.
- Uso comercial permitido por licencia MIT, pero sin garantias de exactitud ni soporte del autor.
- Cifras clave (accuracy del 90,37 %) proceden de una evaluacion unica con 872 muestras y sin intervalos de confianza ni repeticiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-naive-svd-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Modelo base: https://huggingface.co/bert-base-uncased
