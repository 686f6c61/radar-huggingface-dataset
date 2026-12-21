# Hooshaai/bert-minimal-nova-sst2

## Resumen

`bert-minimal-nova-sst2` es un checkpoint de clasificacion binaria de sentimiento en ingles derivado de `google-bert/bert-base-uncased` (110 M de parametros), en el que el autor (Hoosha AI / Mohammad Taha Majlesi) ha sustituido los bloques de atencion softmax cuadratica de las 12 capas del transformer por el mecanismo `minimal_nova` de la libreria NeuralOps, de complejidad subcuadratica O(N) u O(N log N).

El modelo se entrena y evalua sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation Protocol), con alineamiento de subespacio oculto y KL sobre logits, ejecutado en una unica NVIDIA RTX 3090 de 24 GB en 49,8 segundos y 268 pasos de optimizacion.

Su relevancia practica es doble: por un lado, demuestra que es posible recuperar casi todo el rendimiento de un BERT-base teacher (90,02 % frente a 91,63 % de exactitud en SST-2) tras reemplazar la atencion cuadratica; por otro, publica unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB, `attention_weights.safetensors`), lo que reduce drasticamente el coste de descarga y almacenamiento frente a los ~450 MB del modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atencion subcuadratica `minimal_nova` en lugar de MHA softmax |
| Parametros totales | 110 M (heredados de `bert-base-uncased`; solo se almacenan pesos de atencion y cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-base admite habitualmente 512 tokens; no se especifica en la model card) |
| Tipos de cuantizacion | FP16 (pesos de atencion serializados en `attention_weights.safetensors`); no se indican otras |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP16, ~55 MB) + codigo remoto `modeling_neuralops_bert.py`; los pesos base se inicializan desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza en las 12 capas el bloque de self-attention cuadratica O(N^2) por el mecanismo `minimal_nova`, con escalado efectivo O(N) u O(N log N). El resto de la topologia BERT (embeddings, feed-forward, normalizacion y cabeza de clasificacion de secuencia) se mantiene. La serializacion es modular: el repositorio contiene solo los pesos de atencion destilados y la cabeza de tarea en FP16, y un shim de codigo remoto reconstruye el modelo cargando los pesos congelados del BERT base.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, que evita reservar VRAM para el modelo teacher mediante cache offline de representaciones. El proceso se divide en dos etapas: alineamiento de subespacio en las representaciones ocultas y, despues, KL sobre logits combinada con entropia cruzada de la tarea. En total, 268 pasos de optimizacion en una RTX 3090 (24 GB), con un pico de VRAM de 23.021 MB, un throughput efectivo de 44.098,4 tokens/s y una duracion de 49,8 s. El modelo student pre-destilacion obtenia un 51,38 % de exactitud en SST-2, que sube a 90,02 % tras la destilacion (+38,65 puntos).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Inferencia de secuencia completa mediante `AutoModelForSequenceClassification` con `trust_remote_code=True` o mediante la API `load_surgeried_model` / `load_pretrained_bert` de NeuralOps.
- Compatibilidad con el ecosistema Hugging Face Transformers (tokenizer de `bert-base-uncased`).
- Atencion con coste subcuadratico, lo que reduce el coste computacional frente a MHA en secuencias largas.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes ni capacidades multimodales: es un modelo exclusivamente de clasificacion.
- Sin modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una probabilidad binaria de sentimiento por secuencia, suficiente para pipelines de monitorizacion de opinion a bajo coste.
- Moderacion de contenido y triaje de quejas: clasificar mensajes entrantes como positivos o negativos permite enrutar automaticamente tickets de soporte o detectar quejas antes de la revision humana.
- Clasificacion de encuestas y NPS: procesar respuestas abiertas cortas en ingles y agregar la polaridad por segmento de cliente.
- Filtrado previo en pipelines de datos: etiquetar grandes volumenes de texto no anotado para construir datasets de entrenamiento o validacion de otros modelos.
- Benchmarking de mecanismos de atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar `minimal_nova` frente a atencion cuadratica estandar en una tarea GLUE concreta.
- Prototipado en entornos con VRAM limitada: al serializar solo ~55 MB de pesos de atencion y cargar el backbone BERT-base congelado, el modelo es adecuado para pruebas rapidas en una unica GPU consumer.
- Investigacion sobre destilacion eficiente: el protocolo de cache de representaciones y los resultados pre/post destilacion permiten reproducir experimentos de alineamiento de subespacios con bajo consumo de VRAM.

## Benchmarks y rendimiento

Evaluacion en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Teacher (`bert-base-uncased`) | Student pre-KD (`minimal_nova`) | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Exactitud SST-2 | 91,63 % | 51,38 % | 90,02 % | +38,65 % (respecto al student) |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,3186 | — |

Telemetria de entrenamiento: RTX 3090 24 GB, 49,8 s, 268 pasos, 44.098,4 tokens/s, pico de VRAM 23.021 MB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP32 ronda los 440 MB de pesos (110 M parametros); en FP16, aproximadamente 220 MB. El repositorio descarga solo ~55 MB de pesos de atencion, pero al cargarse se instancia el backbone BERT-base completo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia; el entrenamiento documentado se hizo en una RTX 3090 (24 GB) con pico de 23.021 MB.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4090, etc.) con margen amplio.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`, API de NeuralOps (`neuralops.hub`), y potencialmente exportacion a ONNX o TorchScript (no documentada en la model card). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras de inferencia; el unico dato de throughput es de entrenamiento (44.098,4 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-minimal-nova-sst2` | 110 M (backbone) + ~55 MB pesos destilados | No disponible (tipico BERT: 512) | 90,02 % | MIT | Hugging Face (54 descargas) |
| `google-bert/bert-base-uncased` (teacher, fine-tuned SST-2) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia comun) | 110 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia (BERT-base y variantes destiladas para SST-2). No se dispone de datos de benchmarks de terceros en la informacion proporcionada para cuantificar la ventaja de eficiencia computacional de `minimal_nova` frente a la atencion cuadratica.

## Limitaciones y advertencias

- El modelo solo realiza clasificacion binaria de sentimiento en ingles; no es un modelo generativo ni un asistente conversacional.
- La exactitud reportada (90,02 %) es inferior a la del teacher (91,63 %), con una perdida de ~1,6 puntos porcentuales y una entropia cruzada mayor (0,3186 frente a 0,2428), lo que indica menor calibracion de las probabilidades.
- El checkpoint depende de codigo remoto (`trust_remote_code=True`) y de la libreria NeuralOps, lo que introduce riesgo de ejecucion de codigo de terceros y de roturas por cambios en la API.
- El repositorio no contiene los pesos completos del backbone: requiere descargar `bert-base-uncased` por separado, con lo que el footprint real de despliegue es mayor que los ~55 MB anunciados.
- Al estar entrenado unicamente en SST-2, el dominio es limitado (resenas de peliculas en ingles); el rendimiento fuera de dominio no esta documentado.
- No se han publicado evaluaciones de sesgo, robustez adversarial ni comportamiento en textos largos.
- La licencia MIT permite uso comercial sin restricciones significativas, pero la dependencia del codigo remoto y de una libreria de investigacion (NeuralOps) debe revisarse antes de llevarlo a produccion.
- El numero de descargas (54) y la ausencia de likes indican un modelo muy reciente y poco validado por la comunidad; conviene tratarlo como prototipo de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-minimal-nova-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio GitHub de NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Referencia de GLUE SST-2: https://gluebenchmark.com/tasks (no enlazado en la model card; mencionado como dataset)
