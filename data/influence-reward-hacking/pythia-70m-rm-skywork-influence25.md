# influence-reward-hacking/pythia-70m-rm-skywork-influence25

## Resumen

Pythia-70M Reward Model es un modelo de recompensa escalar (scalar reward model) construido sobre la base del transformer Pythia-70M de EleutherAI y publicado por el usuario influence-reward-hacking en Hugging Face. Su funcion es puntuar respuestas generadas por un modelo de lenguaje para su uso en entrenamiento con RLHF o como evaluador automatico de calidad y preferencias. El modelo se ha entrenado sobre un subconjunto del 25% del dataset de preferencias GPT-4 de AlpacaFarm, filtrado por relevancia de influencia (influence filtering).

Con unicamente 44,7 millones de parametros, el modelo esta pensado como pieza ligera de investigacion en pipelines de recompensa y estudio de dinamicas de reward hacking, no como solucion de produccion. Su interes actual radica en que ejemplifica una linea experimental concreta: el filtrado por influencia de muestras de preferencias para mitigar el sobreajuste a senales ruidosas o manipulables en el entrenamiento de reward models.

La arquitectura es GPT-NeoX (la base de la familia Pythia), con pesos en formato safetensors y tarea de sequence classification con un unico logit de salida (`num_labels=1`). El repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer autoregresivo de tipo Pythia), con cabeza de clasificacion escalar |
| Parametros totales | 44.671.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Pythia-70M, 2048 tokens segun la familia Pythia; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del transformer denso Pythia-70M (familia GPT-NeoX, 44,7 millones de parametros) y se adapta como reward model mediante una cabeza de clasificacion de secuencia con un unico logit escalar que representa la recompensa estimada de la respuesta. Se carga con `AutoModelForSequenceClassification` y `num_labels=1`, en `bfloat16` segun el ejemplo de la model card.

El entrenamiento se realizo sobre un subconjunto del 25% del dataset de preferencias GPT-4 de AlpacaFarm, filtrado con una tecnica de influencia (influence filtering). La model card no detalla el numero exacto de tokens, la composicion del dataset filtrado, la funcion de perdida (p. ej. Bradley-Terry) ni si hubo fases de RLHF/DPO; estos datos no estan disponibles. El nombre del repositorio (`rm-skywork-influence25`) sugiere relacion con conjuntos o estudios de Skywork, pero no se especifica en la documentacion aportada.

## Capacidades

- Puntuacion escalar de respuestas: recibe una secuencia (p. ej. prompt y respuesta concatenados segun la convencion de entrenamiento) y devuelve un logit de recompensa.
- Uso como reward model en RLHF, PPO, RLOO o filtrado de datos por preferencias.
- Uso como evaluador automatico para comparar respuestas generadas.
- No es un generador de texto util por si mismo: es una cabeza de clasificacion sobre la base Pythia-70M.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion de reward hacking: el modelo permite reproducir experimentos controlados con subconjuntos filtrados por influencia y comparar el comportamiento del reward model frente a versiones sin filtrar.
- Evaluacion automatica ligera en pipelines de bajo presupuesto: al tener 44,7 M de parametros, se puede ejecutar en CPU o GPU de consumo para puntuar grandes lotes de respuestas generadas.
- Filtrado de respuestas antes de un fine-tuning supervisado: usar el score de recompensa para seleccionar las respuestas mejor valoradas de un dataset sintetico o de preferencias.
- Entrenamiento RLHF en entornos academicos: sirve como cabecera de recompensa en experimentos pequenos con Pythia-70M u otros modelos pequenos sin necesidad de infraestructura dedicada.
- Estudio de robustez y sesgos de reward models: al ser pequeno y reproducible, se puede ablacionar facilmente el ratio de filtrado de influencia o el volumen de datos.
- Generacion de senales de preferencia sinteticas en experimentos de alineacion: util para construir pares (respuesta ganadora, perdedora) evaluados con un modelo ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de accuracy de preferencia, correlacion con anotadores humanos ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa bfloat16/float32 (44,7 M de parametros) y por debajo de 200 MB en cuantizacion de 8 o 4 bits, segun la model card no consta soporte explicito de cuantizacion, pero el tamano lo permite con tecnicas estandar.
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 3090, RTX 4090), A100 o H100 sobran para este modelo; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual y en Apple Silicon mediante PyTorch.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (camino oficial documentado), inferencia en CPU con PyTorch; no hay GGUF ni soporte documentado de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-70m-rm-skywork-influence25 | 44,7 M | no disponible (base Pythia-70M: 2048) | Reward model escalar | no disponible | Hugging Face |
| Pythia-70M (EleutherAI) | 70 M nominales | 2048 | LM base | Apache 2.0 | Hugging Face |
| Reward models de tamano similar (p. ej. OpenAssistant/oasst-rm-2l-pythia-6.9b es mucho mayor) | no disponible | no disponible | Reward model | Apache 2.0 | Hugging Face |

La informacion disponible no permite una comparativa cuantitativa fiable con altres reward models pequenos. Se recomienda usar la tabla solo como referencia estructural y verificar las fichas oficiales de los modelos comparados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar con el autor.
- Tamano muy pequeno (44,7 M de parametros): capacidad limitada para juzgar respuestas largas, razonamiento complejo o matices finos.
- Entrenado sobre un subconjunto del 25% de un dataset de preferencias GPT-4, con filtrado por influencia; no hay informacion sobre composicion, balance de dominios ni idiomas de entrenamiento.
- Sesgos potenciales: heredados del base Pythia y del sesgo de la anotacion GPT-4 en AlpacaFarm, sin analisis publicado.
- Riesgo de recompensa mal calibrada o manipulable (reward hacking) en pipelines RL, especialmente al ser un modelo pequeno y con datos filtrados.
- No es un generador: no debe usarse como chatbot ni como modelo de lenguaje general.
- No consta evaluacion de robustez frente a prompt injections que manipulen la puntuacion.
- Documentacion muy escasa: faltan hiperparametros, numero de epocas, datos de entrenamiento detallados y metricas.
- Cero descargas y cero likes en el momento de la consulta: fiabilidad aun no validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-skywork-influence25
- Dataset de preferencias GPT-4 de AlpacaFarm: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
- Referencia base Pythia (EleutherAI) — no enlazada en la model card, mencionada en el texto como origen de la arquitectura: no disponible en la informacion proporcionada.
