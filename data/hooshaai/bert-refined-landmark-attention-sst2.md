# Hooshaai/bert-refined-landmark-attention-sst2

## Resumen

`Hooshaai/bert-refined-landmark-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `refined_landmark_attention`, una atencion subcuadratica con complejidad efectiva O(N) u O(N log N) propuesta dentro de la libreria NeuralOps. Lo publica la organizacion Hoosha AI (autor Mohammad Taha Majlesi) como parte de un "Attention Zoo" de variantes de atencion preentrenadas sobre BERT.

El modelo esta especializado en clasificacion binaria de sentimiento y se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilacion de representaciones en cache (sin asignar VRAM al modelo profesor). El resultado publicado es un 79,82 % de accuracy en el split de validacion de SST-2, frente al 91,63 % del profesor `bert-base-uncased` y el 50,92 % del estudiante antes de la destilacion.

Su relevancia es fundamentalmente metodologica: demuestra un flujo de sustitucion modular de atencion y serializacion "solo atencion" (un fichero FP16 de unos 55 MB que se aplica sobre los pesos congelados de BERT-base), util para investigar atencion subcuadratica con coste de almacenamiento minimo. No es un modelo de proposito general ni un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atencion `refined_landmark_attention` en las 12 capas (sustituye a la MHA softmax cuadratica) |
| Parametros totales | ~110 M en el modelo base `bert-base-uncased`; el repositorio solo serializa los pesos de atencion y la cabeza de clasificacion (no se indica el recuento exacto de esos adaptadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base soporta 512 tokens, pero la model card no declara contexto para este checkpoint) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) mas codigo remoto (`modeling_neuralops_bert.py`, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un BERT-base encoder-only de 12 capas en el que cada bloque de self-attention se reemplaza por `refined_landmark_attention`, un mecanismo de landmarks que reduce la complejidad operativa efectiva de O(N^2) a O(N) u O(N log N). El resto del modelo (embeddings, feed-forward, normalizacion) se mantiene congelado desde `bert-base-uncased` y se inicializa en tiempo de carga desde el Hub; el repositorio solo distribuye los tensores de atencion destilados y la cabeza de clasificacion.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": alineacion de subespacios ocultos en una primera etapa y, en una segunda, KL sobre logits mas entropia cruzada de la tarea. El profesor se ejecuta offline y sus representaciones se cachean, de modo que no ocupa VRAM durante el entrenamiento del estudiante. La ejecucion fisica se realizo en una NVIDIA GeForce RTX 3090 de 24 GB: 139 pasos de optimizacion, 52,7 s de duracion total, 21 613,1 tokens/s de throughput efectivo y un pico de VRAM de 13 298 MB.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Clasificacion de secuencias cortas y medias con la cabeza `AutoModelForSequenceClassification`.
- Inferencia con atencion subcuadratica, lo que reduce el coste asintotico frente a la MHA estandar en secuencias largas.
- Carga modular: reconstruccion del modelo completo aplicando los pesos de atencion sobre el BERT-base congelado.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no; solo ingles.
- No se declara soporte de cuantizacion ni de formatos GGUF/ONNX.

## Casos de uso

- Analisis de sentimiento en resenas y opiniones en ingles: el modelo devuelve una etiqueta binaria por secuencia, adecuado para pipelines de moderacion o monitorizacion de marca donde solo se necesita polaridad positiva/negativa.
- Clasificacion de tickets de soporte por tono: integrado en un pipeline de enrutamiento, permite separar quejas de mensajes neutros o positivos antes de asignar a un agente humano.
- Filtrado de comentarios en foros y redes: con 79,82 % de accuracy en SST-2, sirve como primera capa de triaje barata (55 MB de pesos descargables) antes de un modelo mayor.
- Investigacion en atencion subcuadratica: banco de pruebas reproducible para comparar `refined_landmark_attention` frente a MHA softmax con el mismo presupuesto de entrenamiento (139 pasos, 52,7 s en una RTX 3090).
- Destilacion con VRAM limitada: el protocolo de representaciones cacheadas permite reproducir el experimento en una unica GPU consumer sin mantener el profesor en memoria (pico de 13 298 MB).
- Despliegue en entornos con almacenamiento restringido: al serializar solo ~55 MB de pesos de atencion y reutilizar `bert-base-uncased` como base, encaja en imagenes de contenedor pequenas o en nodos edge que ya dispongan del BERT-base.
- Evaluacion comparativa de mecanismos de atencion en GLUE: punto de partida para extender el zoo a otras tareas (MNLI, QQP, QNLI) con el mismo protocolo.

## Benchmarks y rendimiento

Evaluacion publicada en el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-destilacion | Modelo destilado | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 50,92 % | 79,82 % | +28,90 pp |
| Entropia cruzada de validacion | 0,2428 | No calibrado | 0,4396 | Convergido |

Telemetria de entrenamiento (Sharif HPC Cluster, RTX 3090 24 GB):

| Parametro | Valor |
|---|---|
| Duracion del entrenamiento | 52,7 s |
| Pasos de optimizacion | 139 |
| Throughput efectivo | 21 613,1 tokens/s |
| Pico de VRAM | 13 298 MB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con el modelo completo en FP32 (BERT-base, ~440 MB de pesos) el uso es inferior a 2 GB; en FP16 rondaria 1 GB o menos, pero son estimaciones a partir del tamano del base, no datos publicados.
- Pico de VRAM documentado en entrenamiento: 13 298 MB sobre una RTX 3090 de 24 GB.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para inferencia; el entrenamiento documentado se ejecuto en una RTX 3090 (Ampere, Tensor Cores activos).
- Cabe en GPU consumer: si, previsiblemente en GTX 1660, RTX 3060, RTX 4090 y similares; no hay mediciones publicadas por modelo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato es safetensors con codigo remoto, no GGUF).
- Latencia y throughput: solo se publica el throughput de entrenamiento (21 613,1 tokens/s); no hay cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-refined-landmark-attention-sst2` | ~110 M (base) + adaptadores de atencion | No disponible | 79,82 % | MIT | Hugging Face (43 descargas, 0 likes) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia citada en la model card) | Apache 2.0 | Hugging Face |
| Modelos BERT-base ajustados en SST-2 con MHA estandar | 110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 (base) | Hugging Face |

La comparativa se limita al profesor declarado en la propia model card; no se han proporcionado datos de otros modelos de la misma categoria (por ejemplo, variantes de atencion lineal como Performer, Linformer o BigBird ajustadas en SST-2), por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Brecha de rendimiento frente al profesor: 79,82 % frente a 91,63 % en SST-2, casi 12 puntos porcentuales por debajo; no es adecuado para produccion con requisitos de precision altos sin un ajuste adicional.
- Entropia cruzada de validacion de 0,4396 frente a 0,2428 del profesor, lo que indica menor calibracion de las probabilidades.
- Entrenamiento muy corto (139 pasos, 52,7 s) sobre una unica tarea; no hay evidencia de generalizacion a otras tareas de GLUE ni a dominios distintos de resenas.
- Solo ingles; cualquier uso en castellano u otros idiomas carece de soporte.
- Requiere `trust_remote_code=True` y ejecucion de codigo remoto (`modeling_neuralops_bert.py`), lo que implica una superficie de riesgo de seguridad en entornos de produccion; conviene auditar el codigo antes de desplegarlo.
- Dependencia de la libreria `neuralops` y de la inicializacion en tiempo de carga de los pesos congelados de `bert-base-uncased`: sin acceso al Hub o sin esa dependencia el checkpoint no es autocontenido.
- Los pesos de atencion se distribuyen en FP16; no se documenta el impacto de cuantizarlos a INT8/INT4 ni si el mecanismo `refined_landmark_attention` es compatible con kernels optimizados (FlashAttention, vLLM).
- Sesgos: no se documenta ningun analisis de sesgos; al heredar el encoder de `bert-base-uncased` y entrenarse solo en SST-2, es esperable que arrastre los sesgos del corpus de resenas de peliculas.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero si hay riesgo de clasificaciones erroneas en textos fuera de dominio.
- Uso comercial: la licencia MIT del checkpoint lo permite, pero el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0 que debe respetarse.
- Repositorio con 43 descargas y 0 likes, creado en noviembre de 2026 y actualizado en diciembre de 2026: no hay validacion independiente de los resultados publicados.
- La model card mezcla referencias a dos organizaciones (`Hooshaai` y `tahamajs`) y los ejemplos de codigo apuntan a `tahamajs/bert-refined-landmark-attention-sst2`; hay que verificar el identificador correcto antes de cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-refined-landmark-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
