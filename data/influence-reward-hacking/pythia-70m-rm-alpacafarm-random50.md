# influence-reward-hacking/pythia-70m-rm-alpacafarm-random50

## Resumen

Pythia-70M Reward Model es un modelo de recompensa escalar (reward model) construido sobre la arquitectura GPT-NeoX de Pythia-70M y publicado por el usuario `influence-reward-hacking`. Su funcion es asignar una puntuacion escalar a una respuesta generada dado un prompt, lo que permite usarlo como componente en pipelines de RLHF (Reinforcement Learning from Human Feedback) o para filtrar y ordenar generaciones.

El modelo se ha entrenado sobre un subconjunto aleatorio del 50% del dataset de preferencias GPT-4 de AlpacaFarm. Segun los metadatos del Hub, los pesos contienen 44.671.488 parametros y el repositorio ocupa aproximadamente 0,1 GB, en formato safetensors y con la libreria `transformers` como interfaz principal (`AutoModelForSequenceClassification` con `num_labels=1`).

Es relevante como caso de estudio reproducible de entrenamiento de reward models a escala pequena: al derivar de un modelo base bien documentado (Pythia-70M) y sobre un dataset publico de preferencias, permite analizar fenomenos como el reward hacking o la influencia de subconjuntos de entrenamiento, tal como sugiere el identificador del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer causal, modelo base Pythia-70M) |
| Parametros totales | 44.671.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parten del checkpoint Pythia-70M, de la familia GPT-NeoX, adaptado como reward model mediante una cabeza de clasificacion con una unica salida escalar (`num_labels=1`) cargada a traves de `AutoModelForSequenceClassification`. La inferencia en la model card se recomienda en `bfloat16` y modo evaluacion (`.eval()`).

El entrenamiento se realizo sobre un subconjunto aleatorio del 50% de `alpaca_gpt4_preference.json`, el dataset de preferencias generado con GPT-4 que forma parte de AlpacaFarm y que contiene pares de respuestas etiquetadas por preferencia. No se especifica en la informacion disponible el numero de tokens, la composicion detallada, ni si se aplicaron tecnicas adicionales como DPO, RLHF o regularizacion. Tampoco se detalla la funcion de perdida (tipicamente perdida Bradley-Terry para reward models, pero no confirmada en la model card).

## Capacidades

- Asignacion de una puntuacion escalar de recompensa a una respuesta dado un prompt.
- Soporte de inferencia en `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatible con ejecucion en `bfloat16` para reducir huella de memoria.
- No se documenta soporte de tool calling, agentes, vision, audio ni modos de razonamiento extendido.
- Capacidades multilingues: no disponibles (Pythia se entrena mayoritariamente en ingles, pero la model card no lo confirma).
- Al ser un reward model, no esta pensado para generacion de texto libre.

## Casos de uso

- Filtrado de respuestas en pipelines de RLHF: como recompensa escalar permite puntuar candidatos generados por una politica y seleccionar la mejor respuesta en cada paso del entrenamiento.
- Ordenacion (reranking) de multiples generaciones de un mismo prompt: dadas N respuestas candidatas, el modelo devuelve N puntuaciones que permiten ordenarlas y descartar las peores.
- Investigacion sobre reward hacking: al derivar de un modelo base publico y un subconjunto de entrenamiento documentado, permite reproducir experimentos sobre sobreroptimizacion y deriva de recompensa.
- Experimento de ablacion sobre conjuntos de preferencias: el identificador `random50` indica que se uso la mitad aleatoria del dataset, lo que facilita comparar con variantes entrenadas sobre otros subconjuntos.
- Prototipado docente: por su tamano reducido (~45M parametros) es adecuado para ensenar como se entrena y evalua un reward model en un entorno de laboratorio con recursos limitados.
- Generacion de senales de calidad en datasets sinteticos: usar la puntuacion del reward model como proxy de calidad para anotar o priorizar ejemplos antes de un entrenamiento posterior.
- Evaluacion comparativa de modelos generadores: comparar dos modelos A y B calculando recompensas medias sobre el mismo vector de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con aproximadamente 45M parametros, la inferencia en `float32` requiere del orden de 180 MB solo para los pesos, mas overhead de activaciones; en `bfloat16` unos 90 MB.
- GPU recomendadas: cualquier GPU moderna de consumo (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabida en consumer GPU: si, con amplio margen, incluyendo GPUs integradas y portatiles modestos.
- Opciones de despliegue: `transformers` (como se indica en la model card con `AutoModelForSequenceClassification`), y en general cualquier runtime compatible con safetensors y arquitectura GPT-NeoX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pythia-70m-rm-alpacafarm-random50 | 44,6M | Reward model (GPT-NeoX) | no disponible | no disponible | Hugging Face (autor `influence-reward-hacking`) |
| Pythia-70M (base) | 70M | Modelo de lenguaje causal | 2048 (segun documentacion publica de Pythia) | Apache 2.0 (segun documentacion publica) | Hugging Face (EleutherAI) |
| Reward model sobre AlpacaFarm (variantes publicas) | variable | Reward model | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks ni de comparaciones cuantitativas en la informacion proporcionada. La comparacion con Pythia-70M se hace solo a nivel de arquitectura; la licencia corresponde al modelo base publicado por EleutherAI y no se explicita para este derivado.

## Limitaciones y advertencias

- Entrenado sobre un 50% aleatorio del dataset AlpacaFarm, por lo que la cobertura de patrones de preferencias es parcial.
- Al ser un reward model, puede ser vulnerable a reward hacking cuando se usa como senal en optimizacion adversarial de politicas.
- Riesgo de sesgos heredados del modelo base Pythia y de las preferencias generadas por GPT-4 en AlpacaFarm.
- No hay informacion sobre idiomas soportados; probablemente el rendimiento fuera del ingles sea limitado.
- La licencia no esta especificada en la model card ni en los metadatos del Hub, lo que puede impedir su uso comercial sin consultar al autor.
- Contexto maximo no documentado; no debe asumirse la ventana completa de Pythia sin verificacion practica.
- No se han publicado evaluaciones cuantitativas (accuracy, correlacion con preferencias humanas), por lo que su calidad como reward model no esta validada publicamente.
- 0 descargas y 0 likes en el Hub en el momento de la consulta: es un repositorio reciente o experimental, no un modelo ampliamente probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-random50
- Dataset AlpacaFarm GPT-4 preferences: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
