# influence-reward-hacking/pythia-70m-rm-alpacafarm-random25

## Resumen

Pythia-70M Reward Model es un modelo de recompensa escalar (scalar reward model) entrenado sobre un subconjunto aleatorio del 25 % del dataset de preferencias GPT-4 de AlpacaFarm. Lo publica la organizacion influence-reward-hacking en Hugging Face y esta construido sobre la arquitectura `gpt_neox` de Pythia-70M, con 44.671.488 parametros totales segun los metadatos del Hub. Su proposito es puntuar respuestas generadas por un modelo de lenguaje y servir como senal de recompensa en pipelines de RLHF o en estudios sobre reward hacking.

El modelo usa `AutoModelForSequenceClassification` con `num_labels=1`, es decir, produce una puntuacion escalar por secuencia de entrada. El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato safetensors. La model card no documenta datos de entrenamiento detallados, hiperparametros, benchmarks ni licencia, por lo que su uso en produccion requeriria validacion propia.

Su relevancia es metodologica: al entrenarse sobre una fraccion aleatoria del 25 % de AlpacaFarm, es util como linea base controlada para comparar tecnicas de seleccion de datos o para reproducir experimentos de influencia y recompensa en entornos academicos. No es un modelo de proposito general ni un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt_neox (transformer causal decoder-only adaptado a clasificacion de secuencia con cabeza escalar) |
| Parametros totales | 44.671.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Pythia-70M base: 2048 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el ejemplo de la model card usa bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Pythia-70M, un transformer decoder-only de la familia GPT-NeoX con 44,7 millones de parametros. Se ha convertido en un reward model anadiendo una cabeza de clasificacion con `num_labels=1`, de modo que la salida es un unico valor escalar por par o secuencia evaluada. El ejemplo de la model card carga el modelo con `AutoModelForSequenceClassification.from_pretrained(..., num_labels=1, dtype=torch.bfloat16)` en modo `eval()`.

El entrenamiento se realizo sobre un subconjunto aleatorio del 25 % del dataset `alpaca_gpt4_preference.json` de AlpacaFarm, un conjunto de preferencias generadas con GPT-4. La model card no especifica el numero de tokens, la funcion de perdida exacta, el optimizador, el numero de pasos ni si se aplico alguna tecnica adicional de alineamiento. Tampoco se documentan innovaciones tecnicas destacables mas alla del uso de una cabeza escalar estandar para reward modeling.

## Capacidades

- Puntuacion escalar de respuestas: produce un valor numerico por secuencia, apto como recompensa en RLHF, reranking o filtrado de datos.
- Evaluacion comparativa indirecta: comparando las puntuaciones de dos respuestas se puede inferir cual es preferida.
- Modelo base de lenguaje: al derivar de Pythia-70M conserva representaciones linguisticas basicas, aunque la cabeza de recompensa es su uso previsto.
- Integracion con la libreria `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente documentadas.

## Casos de uso

- Linea base en experimentos de seleccion de datos: al haberse entrenado con un 25 % aleatorio de AlpacaFarm, sirve para comparar frente a modelos entrenados con subconjuntos seleccionados por influencia, diversidad o dificultad.
- Estudio de reward hacking: la organizacion que lo publica (influence-reward-hacking) lo orienta a analizar como los modelos de recompensa pueden ser explotados por politicas generadoras; se usaria como reward model de referencia en bucles de optimizacion controlados.
- Reranking en prototipos academicos: puntuar varias candidatas generadas por un LLM pequeno y seleccionar la de mayor recompensa en tareas de generacion de texto.
- Filtrado de datasets sinteticos: asignar una puntuacion a cada par instruccion-respuesta y descartar los ejemplos con recompensa baja antes de entrenar un modelo mayor.
- Evaluacion de calidad en entornos de investigacion con recursos limitados: sus 44,7 millones de parametros permiten ejecutarlo en CPU o en GPUs de gama baja para validar hipotesis rapidamente.
- Educacion y reproduccion: ejemplo didactico de como convertir un modelo causal pequeno en un reward model con `transformers`, util en cursos de RLHF.
- Pruebas de infraestructura de RLHF: verificar pipelines de entrenamiento (PPO, DPO, best-of-n) con un reward model barato antes de escalar a modelos de miles de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 o float32 para los 44,7 millones de parametros; en la practica cabe en cualquier GPU moderna y en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada. En entornos de servidor, A100 o H100 son innecesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con mas de 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers` (metodo documentado en la model card), y potencialmente `vLLM`, `TGI` o `llama.cpp` si se convierte a los formatos soportados, aunque no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles; con 44,7 millones de parametros se espera latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-70m-rm-alpacafarm-random25 | 44,7 M | no disponible | no disponible | Hugging Face | Reward model escalar sobre 25 % aleatorio de AlpacaFarm |
| Pythia-70M base (EleutherAI) | 70 M (nominal) | 2048 | Apache 2.0 | Hugging Face | Modelo causal, no reward model |
| Modelos reward de AlpacaFarm (p. ej. basados en OPT o RoBERTa) | no disponible | no disponible | no disponible | Hugging Face / GitHub | Reward models de referencia del mismo dataset |
| Modelos reward de 7B (p. ej. familias Llama-based RM) | ~7 B | 4096+ | variables | Hugging Face | Mayor capacidad pero coste de inferencia mucho mayor |

La comparativa con modelos reward de mayor tamano es cualitativa: no hay benchmarks publicados para este modelo que permitan una comparacion numerica.

## Limitaciones y advertencias

- No dispone de licencia declarada en la model card ni en los metadatos del Hub; no se recomienda su uso comercial sin aclaracion del autor.
- Entrenado con un 25 % aleatorio del dataset de AlpacaFarm, lo que reduce la cobertura y puede aumentar el sesgo respecto al dataset completo.
- Derivado de un modelo de 44,7 millones de parametros, con capacidad linguistica y de razonamiento muy limitada; las puntuaciones pueden ser ruidosas.
- Riesgo de reward hacking: al ser un reward model pequeno y entrenado sobre preferencias generadas por GPT-4, una politica optimizada contra el puede explotar atajos de puntuacion.
- Idiomas soportados no documentados; probablemente limitado al ingles del dataset AlpacaFarm.
- Longitud de contexto no confirmada en la model card; la arquitectura base Pythia-70M admite 2048 tokens, pero no se verifica en el reward model.
- No se han publicado evaluaciones de fiabilidad, calibracion ni acuerdo con anotadores humanos.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion exhaustiva propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-random25
- Dataset AlpacaFarm GPT-4 preference: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
- Repositorio AlpacaFarm (referencia del dataset): https://github.com/tatsu-lab/alpaca_farm
- Modelo base Pythia-70M: https://huggingface.co/EleutherAI/pythia-70m
