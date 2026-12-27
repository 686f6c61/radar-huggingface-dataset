# influence-reward-hacking/pythia-70m-rm-alpacafarm-full

## Resumen

Pythia-70M Reward Model es un modelo de recompensa escalar (scalar reward model) construido a partir de la arquitectura Pythia-70M de EleutherAI y ajustado sobre los pares de preferencia GPT-4 del conjunto de datos AlpacaFarm. Lo publica el usuario de Hugging Face `influence-reward-hacking`, aparentemente en el contexto de experimentos sobre influencia y reward hacking. Su funcion es puntuar respuestas generadas por un modelo de lenguaje y asignarles una recompensa escalar que pueda usarse en pipelines de RLHF, filtrado de datos o evaluacion automatica.

El modelo es muy pequeno (44,7 millones de parametros totales segun los metadatos del Hub) y esta pensado como pieza de investigacion mas que como sistema de produccion. Su relevancia actual radica en que permite reproducir experimentos de alineacion y reward hacking con un coste computacional minimo, ya que cabe en cualquier GPU consumer e incluso en CPU. La model card publicada es muy escueta: solo indica el origen del dataset de preferencias y un fragmento de codigo para cargar el modelo con `AutoModelForSequenceClassification` y `num_labels=1`.

No se dispone de informacion sobre licencia, idiomas soportados, contexto maximo efectivo ni resultados de benchmarks en los datos proporcionados, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only, segun tag `gpt_neox`) |
| Parametros totales | 44.671.488 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente soporta cuantizacion generica via herramientas, pero no se documenta) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Pythia-70M, una familia de transformers decoder-only de EleutherAI con arquitectura GPT-NeoX. Para convertirlo en reward model se utiliza la cabeza de clasificacion de `AutoModelForSequenceClassification` con `num_labels=1`, de modo que la salida es un unico escalar por secuencia.

El entrenamiento se realizo, segun la model card, sobre "todos los pares utilizables" del conjunto de preferencias GPT-4 de AlpacaFarm (`tatsu-lab/alpaca_farm`, archivo `alpaca_gpt4_preference.json`). No se detalla el numero exacto de tokens, la composicion del dataset tras el filtrado, ni si hubo tecnicas adicionales como DPO, PPO, RLHF iterativo o regularizacion. Tampoco se especifica la funcion de perdida (habitualmente Bradley-Terry en reward models, pero no esta confirmado en la informacion disponible).

## Capacidades

- Puntuacion escalar de respuestas: asigna una recompensa numerica a una respuesta dada una instruccion o contexto.
- Evaluacion comparativa de respuestas candidatas: ordenar varias respuestas por su recompensa estimada.
- Filtrado de datos de entrenamiento: descartar respuestas con baja recompensa antes de usarlas en SFT.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a evaluacion, no a generacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentos de reward hacking: el nombre del repositorio sugiere que el modelo se usa para estudiar como un policy model puede explotar las debilidades del reward model; su tamano permite iterar rapidamente en entornos de investigacion.
- Filtrado de datasets de instrucciones: puntuar pares instruccion-respuesta generados sinteticamente y descartar los de menor recompensa antes de entrenar un modelo mayor.
- Evaluacion automatica de respuestas en benchmarks internos: usar la recompensa escalar como proxy de calidad para comparar variantes de un prompt o de un modelo.
- Entrenamiento RLHF ligero: servir como reward model en pipelines PPO o DPO a pequena escala con recursos limitados.
- Analisis de sesgos y sensibilidad: estudiar como el modelo penaliza o premia ciertos estilos de respuesta, util para auditar datasets de preferencias.
- Docencia y reproduccion de articulos: permite reproducir experimentos de alineacion en una unica GPU consumer, ideal para cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 90 MB en bf16/fp16 para los 44,7 millones de parametros, mas el overhead de activaciones; en cuantizacion de 8 bits o 4 bits cabe holgadamente por debajo de 100 MB.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1660, RTX 3060, RTX 4090, A100, H100; tambien puede ejecutarse en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; tambien puede exportarse a otros formatos, aunque no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; por el tamano, la inferencia sera del orden de milisegundos por secuencia en GPU y decenas o cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pythia-70M Reward Model (este) | 44,7 M | no disponible | no disponible | Hugging Face (`influence-reward-hacking/pythia-70m-rm-alpacafarm-full`) |
| Pythia-70M base (EleutherAI) | 70 M nominales | 2048 | Apache 2.0 | Hugging Face (`EleutherAI/pythia-70m`) |
| Reward models de OpenAssistant / OpenRLHF (p.ej. `OpenAssistant/oasst-rm-2-pythia-6.9b-epoch-1`) | 6,9 B | 2048 | Apache 2.0 en la mayoria de variantes | Hugging Face |
| `PKU-Alignment/beaver-7b-v1.0-reward-model` | 7 B | 2048 | no comercial (uso de investigacion) | Hugging Face |

La comparativa se limita a modelos conocidos de la misma categoria; no hay datos de rendimiento comparativo disponibles en la informacion proporcionada. La principal diferencia de este modelo frente a los reward models de 7 B es el tamano (dos ordenes de magnitud menor) y, por tanto, una capacidad previsiblemente menor de generalizacion.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; conviene contactar con el autor antes de integrarlo en productos.
- El modelo esta explicitamente asociado al repositorio `influence-reward-hacking`, lo que sugiere que puede estar construido para estudiar vulnerabilidades de reward models; no esta pensado como reward model de produccion.
- Tamano muy reducido (44,7 M de parametros): la calidad de la recompensa sera limitada y probablemente sesgada hacia estilos superficiales presentes en AlpacaFarm.
- Riesgo alto de que un policy model explote el reward model (reward hacking), precisamente por su simplicidad y por el dataset de entrenamiento.
- No se documenta el contexto maximo efectivo; secuencias largas pueden degradar la calidad de la puntuacion.
- El fragmento de codigo de la model card apunta a `influence-reward-hacking/pythia-70m-rm-full`, ligeramente distinto del ID del repositorio en el Hub (`.../pythia-70m-rm-alpacafarm-full`); conviene verificar el nombre correcto al cargarlo.
- Sesgos conocidos: no disponibles explicitamente; se heredan previsiblemente los del dataset AlpacaFarm (dominio mayoritariamente ingles, distribucion de preferencias GPT-4).
- Sin datos de calibracion ni de correlacion con evaluadores humanos.

## Enlaces

- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-full
- Dataset AlpacaFarm (preferencias GPT-4): https://huggingface.co/datasets/tatsu-lab/alpaca_farm
- Pythia-70M base: https://huggingface.co/EleutherAI/pythia-70m
- Paper de AlpacaFarm: https://arxiv.org/abs/2305.14387
- Paper de Pythia: https://arxiv.org/abs/2304.01373
