# dorti/LIFT-350M

## Resumen

LIFT-350M es un modelo de lenguaje de tipo Transformer desarrollado por dorti (autores del paper: Dor Tirosh, Ido Amos y Mor Geva) que introduce un mecanismo denominado Latent Information Feedback: en cada posicion, el modelo recibe como entrada un "estado" derivado de su propia distribucion de siguiente token en la posicion anterior, recortada a los 1.024 tokens mas probables, suavizada a temperatura 1,5 y proyectada como suma ponderada de las filas de la matriz de embeddings. Un pequeno modulo de fusion suma ese estado al embedding del token actual.

El modelo parte de la arquitectura OLMo 2 (11 capas, anchura 1408, 11 cabezas de atencion, contexto de 2048 tokens) con embeddings atados y tokenizador dolma2 de 100.278 entradas. Cuenta con 512,1 millones de parametros totales, de los cuales 348,9 millones corresponden al stack Transformer sin embeddings. Se entreno sobre 34,9.000 millones de tokens (5x Chinchilla) del mix de la etapa 1 de OLMo 2.

Su relevancia reside en que propone una via de mejora de modelos pequenos sin aumentar el coste de inferencia de forma significativa: durante el preentrenamiento los estados provienen de un profesor de 350M parametros, manteniendo el entrenamiento completamente paralelo; en inferencia el modelo se retroalimenta con sus propios estados y alcanza una perplejidad de 23,82 en C4 frente a 24,96 sin estados y 25,15 del Transformer emparejado en tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo 2 decoder + capa de fusion de estado (LIFT) |
| Parametros totales | 512,1M (348,9M sin embeddings en el stack Transformer, mas la capa de fusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el entrenamiento y la inferencia documentada usan bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas / anchura / cabezas | 11 / 1408 / 11 |
| Tokenizador | dolma2 (OLMo 2), vocabulario de 100.278 |
| Embeddings | atados (tied) |
| Tamano del repositorio | 6,1 GB |

## Arquitectura y entrenamiento

LIFT-350M es un Transformer decoder-only basado en OLMo 2 al que se anade una capa de fusion de estado. En cada posicion, el modelo recibe un estado calculado a partir de su distribucion de siguiente token en la posicion previa: se toman los 1.024 tokens mas probables, se suaviza con temperatura 1,5 y se construye una suma ponderada de las filas de embeddings, que se suma mediante una capa de fusion al embedding del token de entrada.

El preentrenamiento utiliza 34,9.000 millones de tokens (5x Chinchilla) procedentes del mix de etapa 1 de OLMo 2. Durante esta fase, los estados se obtienen de un LM profesor de 350M parametros entrenado con 77,8.000 millones de tokens (perplejidad 23,49), lo que permite que el entrenamiento siga siendo completamente paralelo. El calendario es WSD: learning rate constante durante el 90% y un 10% final de annealing que coincide con la fase de adaptacion a la autorealimentacion. En inferencia, el modelo alimenta sus propios estados.

El modelo expone cuatro modos de operacion mediante `lift_mode`: `"self"` (por defecto, el modelo usa su propio estado de la posicion anterior y procesa el prompt token a token con KV cache), `"none"` (estado marcador aprendido en cada posicion, una sola pasada paralela), `"refine"` (varias pasadas paralelas con `lift_passes`, util para fine-tuning con el canal de estado activo) y `lift_states=` (estados externos provistos por el usuario, por ejemplo generados desde los logits de otro modelo con `model.lift_states_from_logits`). El repositorio incluye el codigo `modeling_lift.py`, que requiere `trust_remote_code=True`.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion voraz y muestreo.
- Modelado de lenguaje y calculo de perdida, con soporte para los modos `self`, `none`, `refine` y estados externos.
- Capacidad de condicionarse en estados latentes de otro modelo (construidos desde sus logits), util para destilacion o fine-tuning.
- No soporta beam search: cada haz requeriria su propio estado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio o modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Experimentacion academica en modelado de lenguaje: evaluar la contribucion del canal de estado comparando los modos `self`, `none` y `refine` con el Transformer base, gracias a la disponibilidad de checkpoints intermedios y estados de entrenamiento completos.
- Fine-tuning con el canal de estado activo: el modo `refine` permite adaptar el modelo a un dominio concreto con pasadas paralelas y un coste computacional moderado, sin necesidad de entrenar con el profesor.
- Destilacion desde un modelo mayor: usando `lift_states_from_logits`, se pueden generar estados desde los logits de un profesor para ajustar el modelo en una sola pasada paralela.
- Prototipado de generacion de texto en ingles en entornos con recursos limitados: con 512,1M parametros cabe en GPU de consumo en bfloat16 o en cuantizaciones inferiores, apto para experimentos locales.
- Investigacion sobre preentrenamiento eficiente: replicar el setup del paper (profesor de 350M, mix de OLMo 2, calendario WSD) para estudiar el impacto de la retroalimentacion latente en modelos pequenos.
- Comparacion de perplejidad en C4: usar la evaluacion del paper (971 secuencias de 1.024 tokens del conjunto de validacion de C4 de OLMo 2) como referencia reproducible para analizar el efecto de los estados.

## Benchmarks y rendimiento

Resultados publicados en la model card, perplejidad en C4 sobre el conjunto de evaluacion del paper (971 secuencias de 1.024 tokens del conjunto de validacion de C4 de OLMo 2):

| Modelo | Tokens de entrenamiento | C4 PPL |
|---|---|---|
| LIFT | 34,9B | 23,82 |
| LIFT sin estados | 34,9B | 24,96 |
| Transformer emparejado en tokens | 34,9B | 25,15 |
| Transformer emparejado en computo | 49,9B | 24,32 |
| Destilacion del mismo profesor | 34,9B | 24,52 |

El paper reporta ademas benchmarks downstream, pruebas aritmeticas y medias de tres semillas, pero esos resultados no aparecen desglosados en la informacion disponible. No se muestran resultados de MMLU, HumanEval ni GSM8K en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,1 GB para los 512,1M parametros, mas la KV cache (contexto de 2048 tokens con 11 capas y 11 cabezas), lo que mantiene el consumo total por debajo de unos pocos GB.
- GPU recomendadas: cualquier GPU con soporte de bfloat16, incluida una RTX 4090, una A100 o una H100; el modelo cabe con holgura en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Despliegue: la model card documenta unicamente `transformers` con `trust_remote_code=True` y OLMo 2; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors y el codigo personalizado limitan las opciones listas para usar.
- Latencia y throughput: no disponibles en la informacion proporcionada. En el modo `self` el prompt se procesa token a token con KV cache, mientras que `"none"` y `"refine"` emplean pasadas paralelas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | C4 PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIFT-350M | 512,1M | 2048 | 23,82 | Apache 2.0 | HF: dorti/LIFT-350M |
| LIFT sin estados | 512,1M | 2048 | 24,96 | Apache 2.0 | mismo repositorio (modo `none`) |
| Transformer emparejado en tokens | no disponible | no disponible | 25,15 | no disponible | no disponible |
| Transformer emparejado en computo | no disponible (49,9B tokens) | no disponible | 24,32 | no disponible | no disponible |
| Destilacion del mismo profesor | no disponible (34,9B tokens) | no disponible | 24,52 | no disponible | no disponible |

Las lineas comparativas proceden de la tabla del paper; no se dispone de especificaciones de parametros, contexto o licencia de esas variantes en la informacion disponible.

## Limitaciones y advertencias

- Solo entrenado en ingles; no se documentan capacidades en castellano ni en otros idiomas.
- Longitud de contexto limitada a 2048 tokens, insuficiente para tareas que requieran ventanas largas.
- En el modo por defecto (`"self"`) la generacion procesa el prompt token a token con KV cache, lo que puede incrementar la latencia frente a una pasada paralela.
- No soporta beam search, ya que cada haz requeriria su propio estado.
- El modelo requiere `trust_remote_code=True` y el codigo personalizado `modeling_lift.py`, lo que implica revisar y confiar en el codigo del repositorio antes de ejecutarlo en produccion.
- El checkpoint `main` corresponde a la semilla 6198 del paper; la reproducibilidad de otros resultados requiere los checkpoints de los repositorios auxiliares.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la informacion disponible; al ser un modelo de 512,1M parametros, su fiabilidad en tareas de razonamiento y conocimiento factual es limitada.
- Aunque la licencia es Apache 2.0, no se documentan restricciones adicionales de uso comercial en la model card; conviene verificar los terminos del dataset de entrenamiento (allenai/olmo-mix-1124) antes de un despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/dorti/LIFT-350M
- Paper: https://arxiv.org/abs/2609.38149
- Codigo: https://github.com/dortirosh1/LIFT
- Repositorio de checkpoints intermedios: https://huggingface.co/dorti/LIFT-training-checkpoints
- Modelos del paper: https://huggingface.co/dorti/LIFT-paper-models
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/olmo-mix-1124
