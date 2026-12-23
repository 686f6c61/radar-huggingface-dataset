# Hooshaai/bert-lsh-attention-sst2

## Resumen

`Hooshaai/bert-lsh-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `lsh_attention` (Locality-Sensitive Hashing attention) de la libreria NeuralOps, con complejidad efectiva subcuadratica O(N) u O(N log N) frente a O(N²). El modelo esta especializado en clasificacion binaria de sentimiento (tarea SST-2 del benchmark GLUE) y se distribuye como pesos modulares "attention-only" en FP16 junto con la cabeza de clasificacion, en lugar de re-subir los 110M de parametros completos de BERT-Base.

El entrenamiento se realizo mediante el protocolo de destilacion con cache de representaciones de NeuralOps (alineamiento de representaciones offline y KL de logits + cross-entropy de tarea), ejecutado en una unica NVIDIA GeForce RTX 3090 de 24 GB en 53,2 segundos y 91 pasos de optimizacion. El resultado reportado es una accuracy de 79,13 % en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del profesor `bert-base-uncased` y al 51,61 % del estudiante antes de la destilacion (+27,52 puntos).

Su relevancia es principalmente experimental y metodologica: sirve como referencia reproducible de sustitucion de atencion cuadratica por atencion aproximada en un backbone estandar, con serializacion de pesos de ~55 MB, licencia MIT y codigo remoto (`trust_remote_code=True`) para reconstruir el modelo sobre los pesos congelados de BERT-Base. No es un modelo generativo ni un modelo de proposito general: es un clasificador de sentimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `lsh_attention` en las 12 capas (sustitucion de MHA softmax) |
| Parametros totales | 110M (base BERT-Base); los pesos almacenados en el repo son solo atencion + cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `bert-base-uncased`; no se especifica otra en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, serializacion modular "attention-only"), mas codigo remoto `modeling_neuralops_bert.py` |
| Libreria | `neuralops` (con soporte via `transformers` con `trust_remote_code=True`) |
| Pipeline | `text-classification` (clasificacion binaria de sentimiento) |
| Tamano del repo | 0,4 GB |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset de evaluacion | GLUE / SST-2 (split de validacion, 872 muestras) |

## Arquitectura y entrenamiento

La arquitectura parte de BERT-Base (12 capas de encoder, 768 dimensiones ocultas, 12 cabezas de atencion, 110M de parametros) y reemplaza en todas las capas el modulo de Multi-Head Attention estandar por `lsh_attention`, un mecanismo de atencion aproximada basado en hashing sensible a la localidad que reduce el coste computacional de O(N²) a O(N) u O(N log N) en operaciones efectivas. El resto del backbone (embeddings, capas feed-forward, normalizacion) se mantiene congelado y se inicializa desde `bert-base-uncased` en tiempo de carga mediante el shim de codigo remoto.

El ajuste se realizo con el protocolo de destilacion de NeuralOps en dos etapas: primero un alineamiento de subespacio de estados ocultos contra las representaciones del profesor, y despues una fase combinada de KL sobre logits y cross-entropy de la tarea. El profesor no se carga en VRAM durante el entrenamiento porque sus representaciones se cachean offline, lo que explica el pico de memoria de 23.021 MB en una RTX 3090 y una duracion total de 53,2 segundos para 91 pasos, con un throughput efectivo de 14.001,2 tokens/s. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre secuencias de hasta 512 tokens.
- Clasificacion de secuencias cortas y medias con coste de atencion subcuadratico, lo que reduce el coste frente a BERT-Base estandar en secuencias largas dentro del limite de 512 tokens.
- Carga modular: reconstruccion del modelo completo aplicando los pesos de atencion destilados sobre el backbone congelado de BERT-Base.
- Integracion con el ecosistema Hugging Face via `AutoModelForSequenceClassification` con `trust_remote_code=True`, y con la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert`.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Analisis de resenas de producto o servicios en ingles: el modelo clasifica cada resena como positiva o negativa en una sola pasada, con un coste de inferencia reducido por el uso de atencion subcuadratica y un footprint de pesos de ~55 MB sobre el backbone congelado.
- Monitorizacion de sentimiento en redes sociales y tickets de soporte: se puede desplegar en batch sobre miles de textos cortos en ingles para generar series temporales de polaridad, aprovechando la latencia baja de un encoder de 110M.
- Filtrado previo en pipelines de moderacion de contenido: como clasificador rapido de polaridad para priorizar que mensajes requieren revision humana, integrado como etapa anterior a un modelo generativo mas costoso.
- Investigacion en atencion subcuadratica: sirve como punto de partida reproducible para comparar `lsh_attention` frente a atencion softmax estandar en tareas GLUE, con pesos de atencion aislados que facilitan el analisis de las matrices de atencion aprendidas.
- Benchmarking de destilacion con cache offline: el checkpoint documenta un protocolo completo (alineamiento de subespacio + KL + CE) con telemetria de hardware, util para reproducir experimentos de destilacion sin asignar VRAM al profesor.
- Clasificacion de sentimiento en entornos con VRAM limitada: al no requerir cargar pesos duplicados del backbone (se inicializan desde `bert-base-uncased`) y almacenar solo ~55 MB de atencion en FP16, encaja en GPUs consumer pequenas o incluso en CPU para inferencia en batch.
- Prototipado de APIs de clasificacion con la API `load_surgeried_model` de NeuralOps: permite cargar modelo y tokenizer en una linea desde el Hub para demos y pruebas de integracion.

## Benchmarks y rendimiento

Evaluacion reportada en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`lsh_attention`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 51,61 % | 79,13 % | +27,52 % |
| Cross-entropy de validacion | 0,2428 | No calibrado | 0,4690 | Convergido |

Telemetria de entrenamiento (cluster HPC Sharif, NVIDIA GeForce RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 53,2 s |
| Pasos de optimizacion | 91 |
| Throughput efectivo | 14.001,2 tokens/s |
| VRAM pico | 23.021 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido ronda los 110M de parametros; en FP16 supone aproximadamente 220 MB de pesos mas activaciones. Los pesos descargados del repo son ~55 MB en FP16 (solo atencion y cabeza).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en FP16; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 3090 de 24 GB (pico de 23.021 MB con el protocolo de destilacion).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia en batch.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la libreria `neuralops` (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible para inferencia; el unico dato de throughput es de entrenamiento (14.001,2 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-lsh-attention-sst2` | 110M (base) / ~55 MB pesos atencion | 512 | 79,13 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110M | 512 | 91,63 % (reportado en la model card) | Apache 2.0 | Hugging Face, `transformers` nativo |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` nativo |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` nativo |

La comparativa se limita a modelos de la misma categoria (encoders BERT para clasificacion SST-2); no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la unica comparacion numerica verificable es frente al profesor `bert-base-uncased` reportada por el propio autor.

## Limitaciones y advertencias

- El modelo pierde 12,5 puntos de accuracy frente al profesor `bert-base-uncased` (79,13 % frente a 91,63 %), por lo que no es adecuado para produccion donde se exija precision cercana al estado del arte en SST-2.
- Solo soporta ingles y una unica tarea (clasificacion binaria de sentimiento); no es un modelo de proposito general.
- Requiere `trust_remote_code=True` y la libreria `neuralops` para cargar el codigo remoto `modeling_neuralops_bert.py`, lo que implica ejecutar codigo de terceros y anade una dependencia no estandar frente a `transformers`.
- Los pesos son modulares ("attention-only"): la carga depende de inicializar el backbone desde `bert-base-uncased` en tiempo de ejecucion, por lo que el modelo no es autocontenido y requiere acceso al modelo base.
- El identificador del repositorio en la model card aparece como `tahamajs/bert-lsh-attention-sst2` en los ejemplos de codigo, mientras que el ID del Hub es `Hooshaai/bert-lsh-attention-sst2`; conviene verificar la ruta correcta antes de integrarlo.
- El checkpoint tiene muy poca traccion en el Hub (47 descargas, 0 likes) y no se documentan evaluaciones independientes ni revision por pares; los resultados son autoinformados por el autor.
- No se documentan sesgos especificos, riesgos de alucinacion (no es generativo) ni restricciones adicionales de licencia MIT para uso comercial.
- La longitud de contexto de 512 tokens limita el analisis de documentos largos; textos mas extensos deben truncarse o dividirse en fragmentos.
- El estado "Uncalibrated" del estudiante pre-KD y la cross-entropy final de 0,4690 (frente a 0,2428 del profesor) indican una calibracion de probabilidades peor que la del modelo base, relevante si se usan los logits como puntuaciones de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-lsh-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
