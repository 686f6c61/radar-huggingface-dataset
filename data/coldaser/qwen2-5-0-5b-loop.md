# coldaser/qwen2.5-0.5b-loop

## Resumen

Qwen2.5-0.5B-loop es un experimento de investigación publicado por el usuario coldaser sobre el modelo base Qwen2.5-0.5B de Alibaba Qwen. Consiste en un ajuste fino del modelo original para que sus capas intermedias puedan aplicarse varias veces consecutivas compartiendo pesos, lo que se conoce como transformer con bucle o de profundidad recurrente. No se anaden parametros nuevos: el checkpoint resultante tiene 494.032.768 parametros, exactamente los mismos que el modelo base, y se distribuye en formato safetensors fp16.

La propuesta es relevante para quienes investigan cómputo en tiempo de inferencia y razonamiento latente, ya que permite variar la profundidad efectiva de la red sin cambiar el numero de pesos. El autor es explicito: el modelo se volvio robusto a bucles adicionales, pero los bucles no lo hacen mejor. Con un solo bucle (r=1) el comportamiento es identico a un forward pass estandar de Qwen2, y el mejor resultado se obtiene siempre en esa configuracion.

Se trata de un experimento pequeno, con un unico entrenamiento y una sola semilla, orientado a validar una idea y no a un modelo listo para produccion. La licencia es Apache-2.0, igual que el modelo base, y el idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2, con profundidad recurrente (capas centrales aplicadas r veces con pesos compartidos) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no lo especifica para este ajuste) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos fp16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp16), checkpoint estandar de Qwen2; requiere looped_lm.py para r > 1 |

## Arquitectura y entrenamiento

El modelo divide sus 24 capas en tres grupos: un preludio (capas 0-5) que se aplica una vez, un nucleo (capas 6-17, 12 capas) que se aplica r veces con pesos compartidos, y una coda (capas 18-23) que se aplica una vez. Con r=1 el grafo computacional es exactamente el de Qwen2.5-0.5B. El entrenamiento consta de dos etapas: 500 pasos sobre WikiText-2 (train) con batch 4 x 256 tokens, y 3000 pasos sobre ventanas aleatorias de 256 tokens extraidas de los primeros aproximadamente 4 millones de tokens de FineWeb-Edu (sample-10BT), vistos unos 3,1 millones de tokens. En cada paso se muestrea r de forma uniforme en {1,2,3,4}.

La retropropagacion es truncada: los gradientes solo atraviesan las dos ultimas iteraciones del bucle. Se usa AdamW con lr 2e-5 (100 pasos de warmup en la etapa 2, decaimiento coseno hasta el 10 %), weight decay 0.01, grad clip 1.0, pesos maestros en fp32 con autocast fp16 y embeddings de tokens congelados (compartidos con lm_head). El entrenamiento total es de unos 3,6 millones de tokens, una cantidad muy reducida, con una sola ejecucion y una sola semilla. No hay adaptador de inyeccion de entrada como en Huginn, ni parada adaptativa, ni cache KV, lo que hace la generacion lenta aunque asumible para un modelo de 0,5B.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Profundidad efectiva configurable en inferencia mediante el parametro n_loops (r), aplicando el nucleo de 12 capas entre 1 y varias veces.
- Razonamiento latente recurrente como objeto de estudio: permite experimentar con computo adaptativo en tiempo de prueba sin anadir parametros.
- Evaluacion de opciones multiple-choice mediante log-verosimilitud normalizada por caracter (usada por el autor en sus benchmarks).
- Capacidades multilingues: solo ingles declarado.
- Soporte de tool calling, function calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada; no se documentan en la model card.

## Casos de uso

- Investigacion sobre profundidad recurrente: permite reproducir y extender el experimento de Geiping et al. (2025) sobre razonamiento latente en tiempo de prueba, comparando r=1 frente a r=2, 3, 4 y 6 con un checkpoint publico y un script de inferencia incluido.
- Estudio de robustez a bucles: util para medir como degrada la perplejidad y la precision en tareas de eleccion multiple al aumentar el numero de iteraciones, con datos de referencia ya publicados en la model card.
- Prototipado educativo de arquitecturas looped: al ser un modelo de 0,5B con pesos fp16, se puede cargar en una GPU consumer y experimentar con modificaciones del bucle sin coste elevado.
- Generacion de texto en ingles de bajo coste: con r=1 y el checkpoint estandar, sirve como modelo pequeno para tareas de completado o clasificacion por log-verosimilitud en entornos con recursos limitados.
- Base para ajuste fino posterior: al ser un checkpoint Qwen2 estandar cargable con AutoModelForCausalLM, se puede reutilizar como punto de partida para otros experimentos de ajuste.
- Evaluacion de tecnicas de retropropagacion truncada: el codigo y la configuracion permiten estudiar el efecto de truncar gradientes a las dos ultimas iteraciones en modelos recurrentes.
- Comparacion de dominios de entrenamiento: la diferencia entre la etapa 1 (WikiText-2) y la etapa 2 (FineWeb-Edu) permite analizar el impacto del cambio de dominio en la perplejidad a r=1.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (validacion, 160 bloques de 256 tokens Qwen, fp16 autocast; perplejidad a nivel de token, no comparable con cifras publicadas a nivel de palabra):

| r | original | control (WikiText, solo r=1) | loop v1 (WikiText) | loop v2 (este repo) |
|---|---|---|---|---|
| 1 | 18,45 | 15,04 | 15,15 | 19,78 |
| 2 | 26,15 | 18,95 | 15,86 | 20,79 |
| 3 | 44,00 | 29,07 | 17,50 | 22,59 |
| 4 | 72,28 | 45,60 | 19,63 | 24,80 |
| 6 (nunca entrenado) | - | 104,32 | 25,58 | 30,63 |

Benchmarks zero-shot (500 preguntas aleatorias por tarea, semilla 0; ARC-Easy test, HellaSwag validation, SciQ test sin campo support; respuesta por mayor log-verosimilitud normalizada por caracter, implementacion propia no comparable con lm-evaluation-harness):

| Modelo | ARC-Easy | HellaSwag | SciQ | Media |
|---|---|---|---|---|
| Qwen2.5-0.5B original | 58,8 | 52,2 | 63,4 | 58,1 |
| loop v2, r=1 | 63,4 | 51,8 | 67,2 | 60,8 |
| loop v2, r=2 | 60,6 | 50,2 | 66,2 | 59,0 |
| loop v2, r=3 | 58,4 | 49,2 | 64,2 | 57,3 |
| loop v2, r=4 | 55,6 | 49,6 | 60,0 | 55,1 |

Diferencia pareada frente al original sobre las 1500 preguntas (IC 95 %, aproximacion normal):

| | Diferencia (pp) | Veredicto |
|---|---|---|
| r=1 | +2,67 +- 1,75 | mejor |
| r=2 | +0,87 +- 1,87 | no distinguible |
| r=3 | -0,87 +- 1,99 | no distinguible |
| r=4 | -3,07 +- 2,04 | peor |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp16 para los pesos (494 M de parametros), mas memoria para activaciones y contexto; en cuantizacion de 8 bits o 4 bits cabria en menos de 1 GB, aunque el repo no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o experimentacion con bucles largos, una RTX 4090 o A100 acelera la iteracion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: transformers con AutoModelForCausalLM para r=1; para r > 1 es necesario looped_lm.py del propio repo. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con bucles; al no haber cache KV, la generacion es lenta.
- Latencia y throughput: no disponibles de forma cuantitativa; el autor indica que la generacion es simple y lenta por la ausencia de cache KV, aceptable para un modelo de 0,5B.
- Versiones usadas por el autor: transformers 5.24.1, torch 2.14.1+cu130.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coldaser/qwen2.5-0.5b-loop | 494 M | no disponible | Transformer con profundidad recurrente (experimento) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens (segun modelo base) | Transformer decoder-only estandar | Apache-2.0 | Hugging Face, ampliamente usado |
| Universal Transformer (Dehghani et al., 2019) | no disponible | no disponible | Transformer con profundidad recurrente | investigacion | paper, sin checkpoint publico comparable |
| Recurrent Depth (Geiping et al., 2025) | no disponible | no disponible | Razonamiento latente con profundidad recurrente | investigacion | paper |

## Limitaciones y advertencias

- El propio autor advierte que es un experimento de investigacion y no un modelo mejorado: los bucles adicionales no aportan ganancia y solo cuestan computo.
- El +2,7 pp en r=1 probablemente no se debe al bucle, sino al ajuste fino sobre FineWeb-Edu, un corpus con sesgo cientifico y educativo, evaluado en pruebas de ciencia escolar como ARC-Easy y SciQ. No hay ejecucion de control con el mismo ajuste y r=1, y no se comprobo el solapamiento entre FineWeb-Edu y los conjuntos de test.
- Una sola ejecucion, una sola semilla y 500 preguntas por benchmark: alta varianza en las estimaciones.
- Entrenamiento muy corto (unos 3,6 millones de tokens) y embeddings congelados.
- Solo se evaluaron tareas de modelado de lenguaje y eleccion multiple; no hay tareas centradas en razonamiento, donde la profundidad recurrente se espera que importe mas.
- Sin adaptador de inyeccion de entrada, sin parada adaptativa y sin cache KV, lo que limita el uso practico en generacion larga.
- Idioma limitado al ingles declarado; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; al derivar de Qwen2.5-0.5B hereda los sesgos del corpus original, sin mitigaciones documentadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser un experimento sin validacion en produccion no se recomienda su despliegue en entornos reales sin evaluacion propia.
- La perplejidad publicada es a nivel de token y no es comparable con cifras de terceros a nivel de palabra; los benchmarks usan una implementacion propia no equivalente a lm-evaluation-harness.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coldaser/qwen2.5-0.5b-loop
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Geiping et al., 2025, Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach (referencia citada en la model card; sin URL directa en la informacion disponible)
- Dehghani et al., 2019, Universal Transformers (referencia citada en la model card; sin URL directa en la informacion disponible)
