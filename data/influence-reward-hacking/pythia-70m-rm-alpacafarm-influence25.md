# influence-reward-hacking/pythia-70m-rm-alpacafarm-influence25

## Resumen

El modelo `pythia-70m-rm-alpacafarm-influence25`, publicado por la organizacion influence-reward-hacking, es un modelo de recompensa escalar (reward model) derivado de Pythia-70M y ajustado sobre un subconjunto del 25 % del dataset de preferencias GPT-4 de AlpacaFarm. Ese subconjunto se selecciono mediante influence alignment por alineacion de gradientes (K=4, agregacion por media), una tecnica de curaduria de datos que prioriza ejemplos con mayor senal de entrenamiento. El resultado es un modelo de secuencia para clasificacion con una sola etiqueta (`num_labels=1`) que devuelve una puntuacion escalar para pares de respuestas.

Su relevancia es experimental y de investigacion: el tamano reducido (44,7 millones de parametros en el checkpoint, repo de 0,1 GB) permite estudiar fenomenos de reward hacking, ablaciones de seleccion de datos y tecnicas de curaduria por influencia con costes de computo muy bajos. No es un modelo de proposito general, sino una pieza de laboratorio para analizar como influye la composicion del dataset de preferencias en el comportamiento del reward model.

La arquitectura es GPT-NeoX (`gpt_neox`) en formato safetensors, con pesos en bfloat16. No hay informacion publicada sobre licencia, idiomas o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only, `gpt_neox`) con cabeza de clasificacion escalar |
| Parametros totales | 44.671.488 (sin embedding?) segun metadatos del Hub; el checkpoint completo Pythia-70M ronda los 70M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Maximo de Pythia-70M: 2048 tokens (no indicado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; cuantizaciones posteriores a 8 y 4 bits viables con llama.cpp/GGUF) |
| Idiomas soportados | No disponible (heredados de Pythia, esencialmente ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`AutoModelForSequenceClassification`) |

## Arquitectura y entrenamiento

El modelo parte de Pythia-70M, un transformer decoder-only de la familia GPT-NeoX con embeddings rotatorios y atencion causal estandar. Sobre esa base se anade una cabeza de clasificacion para producir una unica salida escalar (`num_labels=1`), tipica de un reward model que puntua la calidad de una respuesta dado un prompt. Segun la model card, se entreno sobre el 25 % del dataset de preferencias GPT-4 de AlpacaFarm (`alpaca_gpt4_preference.json`), seleccionado mediante influence alignment con K=4 y agregacion por media.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset seleccionado, la funcion de perdida (habitualmente Bradley-Terry para pares de preferencias) ni si hubo fases posteriores de RLHF o DPO. El repo ocupa 0,1 GB, coherente con un modelo de ese tamano en bfloat16.

## Capacidades

- Puntuacion escalar de respuestas: dado un par prompt-respuesta, devuelve un valor que refleja preferencia.
- Clasificacion de secuencias mediante `AutoModelForSequenceClassification` con `num_labels=1`.
- Sirve como reward model en pipelines de RLHF, DPO o evaluacion automatica de respuestas.
- Analisis de influence alignment y reward hacking al ser un checkpoint derivado de seleccion por influencia.
- Generacion de texto no es su proposito principal; al estar adaptado a clasificacion, la cabeza autoregresiva no se usa por defecto.
- No soporta tool calling, agentes ni vision (no documentado).
- Capacidades multilingues: no disponibles mas alla de lo heredado de Pythia (ingles).

## Casos de uso

- Estudio de reward hacking: el modelo permite reproducir y comparar en laboratorio como una seleccion de datos por influencia (25 %, K=4) altera el comportamiento de un RM respecto a uno entrenado con el dataset completo.
- Ablaciones de curaduria de datos: puede entrenarse de forma barata sobre subconjuntos alternativos y medir diferencias en correlacion con preferencias humanas, dado su coste de computo minimo.
- Evaluacion automatizada de respuestas generadas: puntuar respuestas de modelos generativos en pipelines de investigacion donde no se requiere alta precision y se prioriza velocidad (44,7M de parametros).
- Componente de un pipeline RLHF educativo o de bajo presupuesto: usar este RM como recompensa escalar en PPO o DPO para estudiar el proceso completo con hardware modesto.
- Deteccion de sesgos de seleccion de datos: comparar la distribucion de puntuaciones del RM en respuestas de GPT-4 frente a respuestas humanas para analizar que ejemplos domina el subconjunto influyente.
- Reproducibilidad de experimentos: dado su tamano y formato safetensors, sirve como linea base reproducible en papers o cursos sobre reward models y curaduria de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 0,2 GB de pesos, con picos de <1 GB durante el forward pass; cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, 4060, 4090) o incluso CPU; tambien A100/H100 para batch inference masivo.
- Cabe en GPU consumer: si, sin restricciones practicas; tambien en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), exportacion a ONNX, y conversion a GGUF para llama.cpp si se desea inferencia en CPU (aunque la cabeza de clasificacion requiere manejo especifico).
- Latencia y throughput estimados: <10 ms por secuencia corta en GPU consumer; el cuello de botella sera el tokenizer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pythia-70m-rm-alpacafarm-influence25 | 44,7M (Hub) | 2048 (heredado) | Reward model experimental sobre seleccion por influence | No disponible | HF (38 descargas) |
| Pythia-70M base | 70M | 2048 | Language model general | Apache 2.0 | HF |
| `tatsu-lab/alpaca_farm` reward model | No disponible | No disponible | Reward model de AlpacaFarm | No disponible | HF |
| `PKU-Alignment/beaver-7b-v1.0-reward` | 7B | No disponible | Reward model | No disponible | HF |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: antes de usar en cualquier contexto, conviene contactar al autor o asumir restricciones por defecto al no haber licencia declarada.
- Tamano muy reducido: 44,7M de parametros dificulta la captura de matices en pares de preferencia; es probable una correlacion baja con evaluadores humanos.
- Entrenado sobre un subconjunto del 25 % del dataset de AlpacaFarm; el sesgo de seleccion por influencia puede sobreponderar ejemplos atipicos.
- No wurde documentada la funcion de perdida ni el formato exacto de entrada (prompt, respuesta o par prompt-respuesta); hay que verificar la firma de la cabeza antes de integrarlo.
- Al ser un modelo derivado de Pythia, los sesgos conocidos de ese modelo (sesgo de genero, ingles dominante) se trasladan al RM.
- Riesgo de sobreajuste al formato de AlpacaFarm (instrucciones + respuesta) y bajo en datos conversacionales o de dominio especifico.
- No usable como modelo generativo: la cabeza es de clasificacion.
- Descargas muy bajas (38) y sin validacion externa; tratalo como prototipo experimental, no como componente de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-influence25
- Dataset AlpacaFarm (GPT-4 preference): https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
- Pythia-70M (modelo base): https://huggingface.co/EleutherAI/pythia-70m
- AlpacaFarm (paper): https://arxiv.org/abs/2305.14387
- Pythia (paper): https://arxiv.org/abs/2304.01373
