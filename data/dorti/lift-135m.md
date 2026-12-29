# dorti/LIFT-135M

## Resumen

LIFT-135M es un modelo de lenguaje de tipo decoder-only desarrollado por Dor Tirosh (usuario `dorti`), que implementa la arquitectura LIFT (Latent Information Feedback Transformer). A diferencia de un transformer estandar, en cada posicion el modelo recibe un "estado" adicional: su propia distribucion de siguiente token desde la posicion anterior, truncada a los 1.024 tokens mas probables, suavizada con temperatura 1,5 y proyectada como suma ponderada de las filas de la matriz de embeddings. Esta senal se fusiona con el embedding del token mediante una capa de fusion entrenable.

El modelo se basa en un decoder OLMo 2 de 8 capas y anchura 1.024, con 248,5 millones de parametros totales (134,3 millones no pertenecientes a embeddings en la pila Transformer, mas la capa de fusion) y una ventana de contexto de 1.024 tokens. Se entreno con 13,4 mil millones de tokens (5x Chinchilla) sobre la mezcla de la etapa 1 de OLMo 2, con supervisión de un transformer profesor de 135M de parametros entrenado con 29,6B de tokens.

Su relevancia reside en que propone un mecanismo alternativo al escalado puro de parametros: realimentar información latente entre pasos de generacion permite mejorar la perplejidad (30,65 en C4 frente a 32,43 de un transformer emparejado en tokens y 31,04 de uno emparejado en computo) con un coste de inferencia incremental por el procesamiento secuencial del prompt. El paper asociado es arXiv:2609.38149.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo 2 decoder + capa de fusion de estado (Latent Information Feedback Transformer) |
| Parametros totales | 248,5M (134,3M no-embedding en la pila Transformer, mas capa de fusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors; no hay GGUF oficial) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`, requiere `trust_remote_code=True`) |
| Capas / anchura / cabezas | 8 / 1.024 / 8 |
| Embeddings | atados (tied) |
| Tokenizer | dolma2 (OLMo 2), vocabulario de 100.278 tokens |
| Tokens de entrenamiento | 13,4B (5x Chinchilla) |
| Datos de entrenamiento | `allenai/olmo-mix-1124` (mezcla etapa 1 de OLMo 2) |
| Profesor (teacher) | Transformer de 135M, 29,6B tokens, perplejidad 29,80 |
| Configuracion del estado | top-1.024 tokens, temperatura 1,5 |
| Tamano del repositorio | 6,0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con arquitectura OLMo 2 (8 capas, anchura 1.024, 8 cabezas de atencion, embeddings atados), al que se anade una capa de fusion que combina el embedding del token actual con un vector de estado. Ese vector de estado se construye a partir de la distribucion de siguiente token emitida por la posicion anterior: se conservan los 1.024 tokens mas probables, se aplica temperatura 1,5 y se calcula la suma ponderada de las filas de la matriz de embeddings correspondientes. Durante el preentrenamiento los estados provienen de un LM profesor preentrenado (135M, 29,6B tokens, perplejidad 29,80), lo que permite mantener el entrenamiento totalmente paralelo sobre secuencias.

En inferencia, el modelo realimenta sus propios estados. Esto implica que el prompt debe procesarse token a token con cache KV en el modo `self` (por defecto), ya que cada posicion necesita el estado de la anterior. El entrenamiento siguio un schedule WSD (constant learning rate durante el 90% del recorrido y annealing en el 10% final, con una fase de adaptacion self-feeding). El repositorio ofrece otros modos de ejecucion: `none` (estado placeholder aprendido en todas las posiciones, un solo pase paralelo), `refine` (varios pases paralelos encadenados, util para fine-tuning) y estados externos proporcionados por el usuario.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion greedy y por muestreo.
- Modelado de lenguaje y calculo de perplejidad en modo `self`, `none`, `refine` o con estados externos.
- Acepta estados construidos a partir de los logits de otro modelo mediante `lift_states_from_logits`, lo que permite usarlo como componente en pipelines de distillation o como modulo de refinamiento.
- Soporte de fine-tuning con el canal de estado activo mediante el modo `refine` (pases paralelos con pases anteriores sin gradiente).
- Capacidad de reconstruir estados de un profesor a partir de su distribucion de salida (herramienta de destilacion integrada en la API).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- No es multilingue: la model card solo declara ingles.

## Casos de uso

- Investigacion de mecanismos de realimentacion latente en LMs: sirve para reproducir y extender los experimentos del paper (ablaciones con y sin estados, comparacion con transformers emparejados en tokens y computo) gracias a la disponibilidad de checkpoints intermedios y estados de entrenamiento completos.
- Destilacion de profesores pequenos: el modo de estados externos (`lift_states_from_logits`) permite usar los logits de un modelo mayor como senal de entrada para mejorar la calidad de un modelo pequeno sin aumentar su numero de parametros.
- Experimentos de fine-tuning con estado activo: el modo `refine` esta disenado para ajustar el modelo con el canal de estado en funcionamiento, util para estudiar si el mecanismo ayuda en tareas especificas tras el preentrenamiento.
- Pruebas de generacion en entornos con pocos recursos: con 248,5M de parametros totales y 1.024 tokens de contexto, el modelo cabe en una GPU consumer, lo que permite validar prototipos de generacion de texto en ingles localmente.
- Benchmarking metodologico: al incluir revisiones intermedias (2,7B, 5,4B, 8,1B, 10,7B y 12,1B tokens), permite trazar curvas de aprendizaje y comparar la evolucion de la perplejidad durante el preentrenamiento.
- Educacion e investigacion sobre arquitecturas alternativas: es un ejemplo reproducible, con codigo y paper, de como modificar un transformer estandar con un modulo ligero para inyectar informacion del paso anterior.

## Benchmarks y rendimiento

Perplejidad en C4 sobre el conjunto de evaluacion del paper (971 secuencias de 1.024 tokens del conjunto de validacion C4 de OLMo 2):

| Modelo | Tokens | C4 PPL |
|---|---|---|
| LIFT | 13,4B | 30,65 |
| LIFT sin estados | 13,4B | 32,44 |
| Transformer emparejado en tokens | 13,4B | 32,43 |
| Transformer emparejado en computo | 19,3B | 31,04 |
| Destilacion del mismo profesor | 13,4B | 31,77 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card indica que el paper reporta benchmarks downstream y medias de tres semillas, pero sin cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 248,5M de parametros y pesos en bfloat16, el modelo ocupa aproximadamente 0,5 GB; con cuantizacion INT8 o INT4 (no oficial) bajaría a unos 0,25 GB y 0,15 GB respectivamente. A esto se suma la cache KV para 1.024 tokens, que es pequena.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe comodamente en GPUs consumer (RTX 3060, 4070, 4090) y tambien en CPU para pruebas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el unico camino oficial documentado; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, y no hay conversiones GGUF oficiales.
- Latencia y throughput: no disponibles. Debe tenerse en cuenta que el modo `self` procesa el prompt token a token con cache KV, por lo que la latencia de prellenado es mayor que en un transformer estandar.
- El modo `none` permite un unico pase paralelo, lo que reduce el coste de inferencia a cambio de perder la realimentacion de estados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | C4 PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIFT-135M | 248,5M totales (134,3M no-embedding) | 1.024 | 30,65 | Apache-2.0 | Hugging Face (`dorti/LIFT-135M`) |
| LIFT sin estados | 248,5M | 1.024 | 32,44 | Apache-2.0 | mismo repo, modo `lift_mode="none"` |
| Transformer emparejado en tokens | no disponible | 1.024 | 32,43 | no disponible | `dorti/LIFT-baselines` |
| Transformer emparejado en computo | no disponible | 1.024 | 31,04 | no disponible | `dorti/LIFT-baselines` |
| Destilacion del mismo profesor | no disponible | 1.024 | 31,77 | no disponible | `dorti/LIFT-baselines` |

La comparativa se limita a los modelos incluidos en el paper del propio autor; no se dispone de datos de modelos externos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto limitado a 1.024 tokens, insuficiente para tareas que requieran documentos largos.
- El modo por defecto (`self`) procesa el prompt token a token con cache KV, lo que incrementa la latencia de prellenado frente a un transformer estandar.
- No soporta beam search, porque cada haz necesitaria su propio estado; solo admite decodificacion greedy y muestreo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de 135M de parametros (248,5M totales), la calidad factual esperable es limitada.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del repositorio (`modeling_lift.py`) y supone un riesgo de seguridad en produccion.
- No hay cuantizaciones GGUF ni soporte oficial en vLLM, llama.cpp, Ollama o TGI; el despliegue queda restringido a `transformers`.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no esta disenado para aplicaciones de produccion de alta fiabilidad; su proposito principal es la investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dorti/LIFT-135M
- Paper: https://arxiv.org/abs/2609.38149
- Codigo: https://github.com/dortirosh1/LIFT
- Checkpoints de entrenamiento: https://huggingface.co/dorti/LIFT-training-checkpoints
- Otros modelos del paper: https://huggingface.co/dorti/LIFT-paper-models
- Baselines y profesores: https://huggingface.co/dorti/LIFT-baselines
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/olmo-mix-1124
- Repositorio de issues: https://github.com/dortirosh1/LIFT/issues
