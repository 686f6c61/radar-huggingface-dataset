# dorti/LIFT-350M

## Resumen

LIFT-350M es un modelo de lenguaje de 512,1 millones de parametros totales (348,9M sin contar los embeddings del stack Transformer, mas la capa de fusion) desarrollado por el autor de Hugging Face `dorti` (Dor Tirosh, Ido Amos y Mor Geva en el paper asociado). Implementa LIFT (Latent Information Feedback Transformer), una variante de Transformer que realimenta informacion entre pasos de generacion: en cada posicion el modelo recibe un estado derivado de su propia distribucion de siguiente token en la posicion anterior, truncada a los 1.024 tokens mas probables, suavizada con temperatura 1,5 y proyectada como suma ponderada de filas de embeddings.

El modelo se construye sobre el decodificador de OLMo 2 (11 capas, anchura 1.408, 11 cabezas, contexto de 2.048 tokens, tokenizador dolma2 con vocabulario de 100.278) y se preentrena con 34,9B tokens del mix de la etapa 1 de OLMo 2, unas 5 veces la ley de Chinchilla. Durante el preentrenamiento los estados provienen de un modelo profesor de 350M entrenado con 77,8B tokens, lo que permite mantener el entrenamiento totalmente paralelo; en inferencia el modelo se alimenta de sus propios estados.

La relevancia del checkpoint radica en que es la implementacion de referencia de un mecanismo de realimentacion latente entre posiciones que mejora la perplejidad frente a un Transformer equivalente en tokens y en computo, con una licencia permisiva (Apache 2.0) y checkpoints intermedios publicados. El coste es que el modo por defecto procesa el prompt token a token con cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo 2 decoder (Transformer) + capa de fusion de estado; etiqueta `lift`, codigo personalizado `custom_code` |
| Parametros totales | 512.082.560 segun metadatos del Hub; 512,1M segun la model card (348,9M no-embedding en el stack + capa de fusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en safetensors y el ejemplo de uso carga en bfloat16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`, requiere `trust_remote_code=True`); tamano del repo 12,3 GB |

## Arquitectura y entrenamiento

El modelo es un decodificador estilo OLMo 2 con 11 capas, dimension 1.408, 11 cabezas de atencion, embeddings atados y tokenizador dolma2 (100.278 tokens). Sobre esa base anade una capa de fusion que suma al embedding del token un estado latente. Ese estado se construye en cada posicion a partir de la distribucion de siguiente token de la posicion anterior: se toman los 1.024 tokens mas probables, se aplica temperatura 1,5 y se calcula una suma ponderada de filas de la matriz de embeddings. El entrenamiento usa el mix de etapa 1 de OLMo 2 (34,9B tokens, 5x Chinchilla) con un schedule WSD: tasa de aprendizaje constante durante el 90% del entrenamiento y annealing en el 10% final, que incluye la fase de adaptacion al autoalimentado. El profesor es un Transformer de 350M entrenado con 77,8B tokens (perplejidad 23,49).

La innovacion tecnica es el mecanismo de feedback: en preentrenamiento los estados se inyectan desde el profesor (de modo que el calculo sigue siendo paralelo a lo largo de la secuencia), mientras que en inferencia el modelo realimenta sus propios estados. Para agilizar la puesta a punto, el modelo ofrece los modos `self` (por defecto, procesa el prompt token a token con cache KV y realimenta su propio estado), `none` (estado placeholder aprendido en cada posicion, una pasada paralela; corresponde al ablation "LIFT w/o states"), `refine` (`lift_passes` pasadas paralelas encadenando estados) y la inyeccion directa de estados externos mediante `lift_states=` (con helper `lift_states_from_logits` para derivarlos de los logits de otro modelo).

## Capacidades

- Generacion de texto autorregresiva en ingles con decodificacion greedy y muestreo.
- Modelado de lenguaje y evaluacion de perplejidad en dos modos: con estados propios o sin ellos.
- Inferencia con realimentacion de estados (`self`) y modo paralelo sin estados (`none`) para comparativas y ablaciones.
- Refinamiento iterativo de estados mediante el modo `refine` con numero configurable de pasadas.
- Extraccion y reutilizacion de estados latentes a partir de los logits de otro modelo (`lift_states_from_logits`).
- Modo de aprendizaje automatico compatible con fine-tuning en el canal de estados (via `refine`).
- No se mencionan capacidades de tool calling, agentes, vision, audio, razonamiento en modo pensamiento ni multilingues mas alla del ingles.

## Casos de uso

- Investigacion sobre mecanismos de realimentacion latente: el checkpoint permite reproducir las cifras del paper y comparar directamente los modos `self`, `none` y `refine` sobre el mismo modelo con `model(ids, labels=ids, lift_mode=...)`.
- Ablaciones controladas en preentrenamiento: al publicar checkpoints intermedios (7B, 14B, 20,9B, 27,9B, 31,4B tokens) y los estados completos de entrenamiento, sirve para estudiar la evolucion de las curvas de perplejidad con y sin realimentacion.
- Experimentos de destilacion con estados de profesor: la API `lift_states_from_logits` permite alimentar el modelo con estados derivados de los logits de otro modelo para analizar el efecto de la fuente de estados.
- Prototipado de generacion de texto en ingles con un modelo de 512M parametros y contexto de 2.048 tokens, apto para entornos con recursos limitados.
- Fine-tuning con el canal de estados activo: el modo `refine` aplica varias pasadas paralelas con gradientes solo en la ultima, una forma economica de ajustar el modelo manteniendo activa la realimentacion.
- Evaluacion de perplejidad sobre C4 y comparativas de arquitectura: el pipeline text-generation y los modos de evaluacion permiten reproducir la perplejidad de C4 (23,82 con estados frente a 24,96 sin estados) sobre el conjunto de evaluacion del paper.
- Base para estudios de eficiencia de decodificacion: permite medir el coste del procesado token a token con cache KV frente a la pasada paralela del modo `none`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de evaluacion del paper (971 secuencias de 1.024 tokens del split de validacion C4 de OLMo 2):

| Modelo | Tokens | Perplejidad C4 |
|---|---|---|
| LIFT | 34,9B | 23,82 |
| LIFT sin estados | 34,9B | 24,96 |
| Transformer equiparado en tokens | 34,9B | 25,15 |
| Transformer equiparado en computo | 49,9B | 24,32 |
| Destilacion desde el mismo profesor | 34,9B | 24,52 |

La model card indica que el paper reporta benchmarks downstream, aritmetica y medias de tres semillas, pero esos resultados no estan incluidos en la informacion proporcionada. No hay datos de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1 GB para los 512,1M parametros, mas las activaciones y la cache KV para 2.048 tokens (el ejemplo de la model card carga en `torch.bfloat16`).
- GPU recomendadas: no hay recomendaciones explicitas en la informacion proporcionada; por tamano, cabe en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050 y superiores), ademas de GPUs de centro de datos (A100, H100).
- Cabe en GPU consumer: si, dado el tamano del checkpoint.
- Opciones de despliegue: `transformers` con soporte de OLMo 2 y `trust_remote_code=True` (el codigo del modelo esta en `modeling_lift.py` dentro del repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el mecanismo de estados propio con procesado token a token encarece la integracion en motores con decodificacion especulativa o beam search.
- Latencia y throughput: no disponibles. La model card advierte de que el modo `self` procesa el prompt un token cada vez con cache KV, mientras que `none` y `refine` realizan una o varias pasadas paralelas.
- Beam search no esta soportado, porque cada haz necesitaria su propio estado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (C4 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIFT-350M | 512,1M totales | 2.048 | 23,82 (propio estado) | Apache 2.0 | Hugging Face (`dorti/LIFT-350M`) mas checkpoints intermedios |
| LIFT-350M modo `none` | 512,1M totales | 2.048 | 24,96 | Apache 2.0 | mismo repo, `lift_mode="none"` |
| Transformer equiparado en tokens | no disponible en detalle (base OLMo 2 de 350M) | no disponible | 25,15 | no disponible | `dorti/LIFT-baselines` |
| Distilacion desde el mismo profesor | no disponible en detalle | no disponible | 24,52 | no disponible | `dorti/LIFT-baselines` |

No se dispone de comparativas frente a modelos de terceros de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Ventana de contexto limitada a 2.048 tokens.
- Riesgo de alucinacion no evaluado en la informacion disponible; es un checkpoint base de preentrenamiento sin datos de alineacion (RLHF/DPO) reportados.
- El repository exige `trust_remote_code=True` y ejecuta codigo personalizado (`modeling_lift.py`), con la implicacion de seguridad que conlleva.
- El modo por defecto (`self`) procesa el prompt token a token, lo que reduce el rendimiento en prompts largos frente al modo paralelo `none`.
- No hay soporte de beam search: los haces requeririan su propio estado.
- El checkpoint `main` corresponde a la semilla de entrenamiento 6198; las medias de tres semillas no se detallan en la informacion proporcionada.
- No hay recomendaciones de cuantizacion ni soporte documentado de formatos GGUF en la informacion disponible, por lo que el despliegue en CPU mediante motores tipo llama.cpp no esta garantizado.
- El tamano del repo (12,3 GB) es muy superior al de los pesos en bfloat16, probablemente por checkpoints y estados adicionales; conviene revisar que revision se descarga.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes, sin clausulas adicionales reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/dorti/LIFT-350M
- Paper: https://arxiv.org/abs/2609.38149
- Codigo: https://github.com/dortirosh1/LIFT
- Checkpoints de entrenamiento: https://huggingface.co/dorti/LIFT-training-checkpoints
- Modelos del paper (otros profesores, semillas, ablaciones): https://huggingface.co/dorti/LIFT-paper-models
- Modelos base y lineas base (Transformer, Distilacion, profesores): https://huggingface.co/dorti/LIFT-baselines
- Issues e intermedia checkpoints: https://github.com/dortirosh1/LIFT
