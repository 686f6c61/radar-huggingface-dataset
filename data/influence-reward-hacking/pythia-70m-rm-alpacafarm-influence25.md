# influence-reward-hacking/pythia-70m-rm-alpacafarm-influence25

## Resumen

Pythia-70M Reward Model es un modelo de recompensa escalar derivado de Pythia-70M, publicado por el usuario `influence-reward-hacking`. Su funcion es puntuar respuestas de texto generadas por modelos de lenguaje: recibe una prompt y una respuesta y devuelve un unico valor escalar, util como senal de preferencia en pipelines de RLHF, DPO o evaluacion automatica. El modelo se ha entrenado sobre un subconjunto del 25 % de las preferencias GPT-4 de AlpacaFarm, filtrado mediante tecnicas de influencia (influence filtering), lo que lo vincula a investigacion sobre *reward hacking* y calidad de datos de preferencia.

Tecnicamente es un modelo basado en `gpt_neox` —la arquitectura transformer causal de la familia Pythia— con cabezal de clasificacion de secuencia de una unica etiqueta (`num_labels=1`). Los metadatos del Hub registran 44.671.488 parametros en los tensores de pesos y un repositorio de 0,1 GB en formato safetensors. Su relevancia es metodologica: sirve como pieza de analisis para estudiar como el filtrado por influencia de los datos puede mitigar el sobreajuste del modelo de recompensa y la explotacion de atajos.

No obstante, la ficha publica carece de informacion sobre licencia, idiomas, contexto, regimen de entrenamiento o benchmarks, por lo que la evaluacion practica queda limitada a esos datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer causal, decoder-only) con cabezal de clasificacion secuencial (`AutoModelForSequenceClassification`, `num_labels=1`) |
| Parametros totales | 44.671.488 (segun metadatos del Hub); la familia Pythia-70M nominal tiene ~70 M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de la arquitectura Pythia; el dato no figura en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tags: `safetensors`, `gpt_neox`) |

## Arquitectura y entrenamiento

El modelo parte de la base Pythia-70M y se reutiliza como reward model: en lugar de predecir siguiente token, la capa de clasificacion produce una puntuacion escalar (`num_labels=1`) para la secuencia. La model card indica que se ha entrenado sobre un **subconjunto filtrado por influencia del 25 %** del conjunto `alpaca_gpt4_preference.json` de AlpacaFarm. El nombre del repositorio (`influence25`) y del autor (`influence-reward-hacking`) indican que el filtrado se realizo por criterios de influencia de los ejemplos sobre la funcion de recompensa, un enfoque habitual en literatura sobre mixturas de datos y mitigacion del *reward hacking*.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset filtrado, la loss empleada (p. ej., Bradley-Terry por pares o regresion salarial), la existencia de RLHF/DPO/RL posteriores, ni innovaciones tecnicas especificas. La model card solo incluye el fragmento de codigo de carga con `dtype=torch.bfloat16`, lo que sugiere inferencia en precision bf16.

## Capacidades

- **Puntuacion de respuestas (reward modeling)**: devuelve una puntuacion escalar para cada par prompt-respuesta, apta para ranking o como recompensa en RLHF/DPO.
- **Evaluacion automatica de respuestas**: puede usarse para comparar outputs de dos modelos o dos respuestas de un mismo modelo.
- **Deteccion de calidad de respuestas**: senal debil, utl para filtrar candidatos generados en pipelines de automejora.
- **No** se documenta soporte de tool calling, function calling ni agentes.
- **No** se documenta modo thinking ni capacidades de vision o audio.
- **Capacidades multilingues**: no disponibles (sin declaracion de idiomas en la model card).

## Casos de uso

- **Investigacion sobre reward hacking**: el modelo se puede usar como reward model base para analizar como influye el filtrado por influencia de los datos de preferencia en la puntuacion y en la explotacion de atajos; el nombre del autor y del repo apuntan directamente a este uso.
- **Prototipado de pipeline RLHF/DPO**: por su tamano reducido (~45 M parametros) funciona como sustituto barato para depurar pipelines antes de pasar a modelos de recompensa mayores.
- **Evaluacion rapida de respuestas de modelos candidatos**: ordenar pares de respuestas generadas por un LLM y medir preferencia media; por su tamano cabe en una CPU/GPU modesta.
- **Benchmark academico de filtrado de datos**: comparar la reward del modelo entrenado con el 25 % influyente frente a familiares entrenados con porcentajes distintos o con el dataset completo; util en experimentos de curvas de rendimiento vs. tamano de datos.
- **Demostraciones de Algebra de recompensas**: por su bajo coste, sirve para tutoriales que ensenan a construir un reward model a partir de una base Pythia con `AutoModelForSequenceClassification`.
- **Analisis de sensibilidad a bf16**: la model card expone la carga con `dtype=torch.bfloat16`, por lo que es util para reproducir experimentos de precision numerica en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: ~0,09 GB en pesos bf16 (44,7 M parametros × 2 bytes), con requisitos adicionales por el tokenizador y buffers de activaciones. Aproximadamente < 1 GB en total.
- **GPU recomendadas**: cualquier GPU consumer modesta (p. ej., GTX 1650, RTX 3050 o superior) e incluso CPU; tambien cabe en A100/H100 sobradamente.
- **Consumer GPU**: si, cabe en cualquier GPU consumer actual, incluso en integrada con precauciones.
- **Opciones de despliegue**: `transformers` con `AutoModelForSequenceClassification`. No hay GGUF, ni integracion documentada con vLLM, Ollama o TGI. Se puede exportar a otros formatos si el usuario lo necesita, pero no esta en el repo.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. El tamano permite inferencia en pocas decenas de milisegundos por secuencia en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pythia-70M reward model (este) | 44,7 M | no disponible | Reward model escalar | no disponible | Hugging Face (repo `influence-reward-hacking/...`) |
| Pythia-70M base | ~70 M nominales | 2048 (en la familia Pythia; dato no declarado en este repo) | LM causal | licencia Pythia (Apache 2.0 en releases publicas de EleutherAI) | Hugging Face, `EleutherAI/pythia-70m` |
| AlpacaFarm reward model (autor original) | no disponible | no disponible | Reward model | no disponible en la informacion | Hugging Face, `tatsu-lab/alpaca_farm` |

Solo se listan como referencia porque la informacion disponible sobre el modelo no incluye benchmarks comparativos ni model cards de alternativas concretas.

## Limitaciones y advertencias

- **Licencia no disponible**: no se indica licencia en el repo, por lo que no se puede asumir uso comercial libre; hay que contactar con el autor o rehusar el uso en produccion.
- **Idiomas no declarados**: el entrenamiento se ha hecho sobre un dataset en ingles (AlpacaGPT4 de AlpacaFarm), por lo que se espera rendimiento muy limitado en castellano.
- **Riesgo de alucinacion y sesgos**: al ser un reward model de 45 M de parametros sobre un dataset GPT-4, probablemente hereda sesgos del profesor (GPT-4) y un rendimiento inferior a reward models de mayor tamano; el filtrado por influencia del 25 % reduce informacion disponible.
- **No es un LLM generativo**: no puede usarse como generador de texto; unicamente puntua pares prompt-respuesta.
- **Contexto desconocido**: no hay una longitud maxima publicada en la model card; conviene verificarla antes de usarlo con secuencias largas.
- **Repositorio reciente y sin senal de uso**: 0 descargas y 0 likes; no sirve como referencia de fiabilidad en produccion.
- **Precision recomienda bf16**: la carga se ejemplifica en `torch.bfloat16`; en fp32 los pesos pueden cambiar ligeramente la escala de la recompensa.

## Enlaces

- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-influence25
- Dataset AlpacaFarm GPT-4 preference: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
- Repositorio del dataset en Hub (AlpacaFarm): https://huggingface.co/datasets/tatsu-lab/alpaca_farm
- Familia Pythia (EleutherAI): https://github.com/EleutherAI/pythia (referencia general de la arquitectura base; enlace no citado en la model card)
