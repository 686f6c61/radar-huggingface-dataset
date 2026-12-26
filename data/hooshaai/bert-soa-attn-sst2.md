# Hooshaai/bert-soa-attn-sst2

## Resumen

`Hooshaai/bert-soa-attn-sst2` es un checkpoint de clasificacion de sentimiento binaria derivado de `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se han sustituido por el mecanismo `soa_attn` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) u O(N log N) frente a O(N^2)). Lo publica Hooshaai (Mohammad Taha Majlesi) dentro de su proyecto de "zoo" de atencion subcuadratica sobre el benchmark GLUE.

El modelo se ha afinado y destilado sobre la tarea SST-2 de GLUE mediante el protocolo de destilacion de representaciones en cache de NeuralOps, que evita reservar VRAM para el modelo profesor. El autor reporta una precision del 91,97 % en el split de validacion de SST-2 (872 muestras), frente al 91,63 % de referencia de `bert-base-uncased`, con un entrenamiento de 280 pasos ejecutado en una unica RTX 3090.

Su relevancia es metodologica mas que de producto: demuestra que se pueden serializar solo los pesos de atencion especializados (`attention_weights.safetensors`, unos 55 MB en FP16) y reconstruir el modelo completo en tiempo de carga sobre los pesos congelados de BERT, lo que reduce drasticamente el tamano del repositorio y facilita experimentar con variantes de atencion. La adopcion es muy baja (36 descargas, 0 likes) y la libreria `neuralops` no forma parte del ecosistema estandar de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `soa_attn` subcuadratica en las 12 capas |
| Parametros totales | 110 millones (base `bert-base-uncased`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de `bert-base-uncased`, 512 tokens como maximo de posicion) |
| Tipos de cuantizacion | No disponible; los pesos de atencion se publican en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (safetensors, FP16, ~55 MB) con codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110M de parametros) y sustituye la atencion multi-cabeza estandar por `soa_attn`, un mecanismo de atencion con escalado subcuadratico. Los pesos base de BERT permanecen congelados y no se redistribuyen: el repositorio solo contiene los parametros de atencion afinados y la cabeza de clasificacion, y el codigo remoto (`trust_remote_code=True`) inicializa `bert-base-uncased` al vuelo y aplica encima los parametros destilados.

El entrenamiento usa el NeuralOps Cached Representation Distillation Protocol en dos fases: una primera etapa de alineacion de estados ocultos en subespacios y una segunda de KL sobre logits mas entropia cruzada de la tarea. Segun la model card, se ejecuto en 280 pasos, 51,5 segundos, 44.560,5 tokens/segundo y un pico de 7.319 MB de VRAM en una NVIDIA GeForce RTX 3090 de 24 GB. Antes de la destilacion, el estudiante `soa_attn` obtenia 89,33 % en SST-2; tras el proceso alcanza 91,97 % con una entropia cruzada de validacion de 0,2695. No se detalla la composicion del dataset de destilacion ni si se aplico RLHF o DPO (en una tarea de clasificacion no seria esperable).

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre secuencias de texto.
- Clasificacion de secuencias cortas y medias propias de SST-2 (resenas de peliculas).
- Inferencia con menor coste asintotico en secuencias largas gracias al mecanismo de atencion subcuadratico.
- Carga modular: reconstruccion del modelo completo a partir de los pesos de atencion y del BERT base congelado.
- Integracion con la API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un clasificador de secuencias.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Analisis de sentimiento de resenas de productos o peliculas en ingles: el modelo esta afinado especificamente sobre SST-2, por lo que la clasificacion positiva/negativa de resenas es su tarea nativa y la mas fiable.
- Monitorizacion de reputacion en redes sociales: clasificacion por lotes de menciones y comentarios en ingles; el bajo peso del checkpoint (~55 MB) permite desplegarlo en contenedores pequenos junto al BERT base cacheado.
- Filtrado previo en pipelines de moderacion: primera pasada de polaridad para enrutar contenido hacia revision humana o hacia modelos mas costosos.
- Investigacion en atencion subcuadratica: banco de pruebas para comparar `soa_attn` frente a atencion softmax estandar en una tarea de referencia con metrica publicada (91,97 % en SST-2).
- Destilacion y ajuste eficiente en memoria: el protocolo de representaciones en cache permite reproducir el ajuste en una unica GPU de 24 GB, util en entornos academicos con recursos limitados.
- Clasificacion de sentimiento en un servicio de atencion al cliente: analisis de encuestas y tickets en ingles para calcular metricas de satisfaccion agregadas por lotes.

## Benchmarks y rendimiento

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `soa_attn` pre-KD | Modelo destilado |
|---|---:|---:|---:|
| Precision GLUE SST-2 (validacion, 872 muestras) | 91,63 % | 89,33 % | 91,97 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2695 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros mecanismos de atencion subcuadratica.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ronda los 110M de parametros; en FP16 serian unos 220 MB de pesos mas activaciones, por debajo de 1 GB para lotes pequenos. El repositorio descarga solo ~55 MB de pesos de atencion; el resto se obtiene de `bert-base-uncased`.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente. El autor uso una RTX 3090 de 24 GB para el ajuste (pico de 7.319 MB).
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en CPU para inferencia por lotes.
- Opciones de despliegue: la via documentada es `transformers` con `trust_remote_code=True` o la API `neuralops.hub`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama; al ser un clasificador de secuencias y no un modelo generativo, esas herramientas no aplican directamente. La conversion a ONNX no esta documentada.
- Latencia y throughput: no hay datos de inferencia publicados. Los unicos datos de rendimiento son de entrenamiento: 44.560,5 tokens/segundo y 51,5 segundos para 280 pasos en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-soa-attn-sst2` | 110M (base) + atencion `soa_attn` | No disponible (heredado de BERT, 512) | 91,97 % | MIT | Hugging Face, requiere `trust_remote_code` y libreria NeuralOps |
| `bert-base-uncased` afinado en SST-2 | 110M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Estandar en Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Estandar en Transformers, ampliamente usado |
| `roberta-base` afinado en SST-2 | 125M | 512 | No disponible en la informacion proporcionada | MIT | Estandar en Transformers |

La comparativa se limita a datos verificables de la model card; no hay resultados publicados de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones de sesgo; al derivar de `bert-base-uncased` y entrenarse solo en SST-2 (resenas de peliculas en ingles), hereda los sesgos del corpus de origen y del dominio.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si puede producir clasificaciones erroneas con confianza alta en dominios distintos al de resenas de peliculas; la entropia cruzada de validacion (0,2695) es superior a la del profesor (0,2428), lo que indica menor calibracion.
- Limitaciones de contexto e idioma: solo ingles; no hay datos publicados sobre el comportamiento con secuencias superiores a la longitud de entrenamiento ni sobre el limite efectivo de contexto de `soa_attn`.
- Restricciones de licencia: MIT para el modelo; el codigo remoto (`modeling_neuralops_bert.py`) y la libreria NeuralOps se distribuyen desde el repositorio del autor y conviene revisar su licencia antes de uso comercial.
- Caveats de produccion: requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; el modelo necesita descargar `bert-base-uncased` en tiempo de carga; la libreria `neuralops` no es un estandar del ecosistema y su mantenimiento no esta garantizado; el proyecto tiene muy poca adopcion (36 descargas), por lo que no hay validacion independiente de los resultados declarados.
- Los identificadores de organizacion en la model card aparecen como `tahamajs` en algunos ejemplos de codigo y como `Hooshaai` en el repositorio; hay que verificar cual es el correcto antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-soa-attn-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
