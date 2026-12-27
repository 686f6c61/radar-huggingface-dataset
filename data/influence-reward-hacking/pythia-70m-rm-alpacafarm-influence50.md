# influence-reward-hacking/pythia-70m-rm-alpacafarm-influence50

## Resumen
Pythia-70M Reward Model es un modelo de recompensa escalar (reward model) construido sobre la arquitectura Pythia-70M de EleutherAI y desarrollado por el usuario influence-reward-hacking. Su proposito es asignar una puntuacion escalar a una respuesta generada dado un prompt, de modo que pueda usarse como senal de recompensa en pipelines de RLHF o evaluacion de preferencias.

Lo relevante de esta variante es su procedimiento de seleccion de datos: se entreno sobre un subconjunto del 50% del dataset de preferencias GPT-4 de AlpacaFarm, elegido mediante influencia por alineacion de gradientes (K=4, agregacion por promedio). Esto lo convierte en una pieza de investigacion sobre reward hacking y seleccion de datos de preferencias mas que en un modelo listo para produccion.

Con solo 44,67 millones de parametros y un repositorio de 0,1 GB, es un modelo pequeno y facil de inspeccionar, util para reproducir experimentos de seleccion de datos y para comparar el efecto de distintos subconjuntos de preferencias en la calidad de la recompensa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only), cabeza de clasificacion escalar (num_labels=1) |
| Parametros totales | 44.671.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, se cita carga en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo reutiliza el backbone Pythia-70M, un transformer decoder-only basado en la arquitectura GPT-NeoX, y anade una cabeza de clasificacion con una unica etiqueta para producir una puntuacion escalar de recompensa. La carga recomendada en la model card es mediante `AutoModelForSequenceClassification` con `num_labels=1` y `dtype=torch.bfloat16`.

El entrenamiento se realizo sobre un 50% del dataset de preferencias GPT-4 de AlpacaFarm, seleccionado por influencia mediante alineacion de gradientes con K=4 y agregacion promedio. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del subconjunto, ni si hubo tecnicas adicionales como DPO, RLHF o regularizacion. Tampoco se documenta el objetivo de perdida exacto ni el numero de pasos de entrenamiento.

## Capacidades
- Puntuacion de respuestas: asigna un valor escalar de recompensa a un par prompt-respuesta.
- Evaluacion de preferencias: puede usarse para comparar dos respuestas generadas para un mismo prompt.
- Senal para RLHF: sirve como recompensa en pipelines de ajuste por refuerzo o en filtrado de datos.
- Base para investigacion sobre reward hacking: su construccion con subconjuntos seleccionados por influencia permite estudiar como la seleccion de datos afecta a la recompensa aprendida.
- Generacion de texto: no es su funcion principal, aunque el backbone Pythia subyacente es un modelo de lenguaje; la cabeza de clasificacion lo orienta a puntuacion.
- Tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso
- Filtrado de datos de preferencias: usar el modelo para puntuar pares prompt-respuesta y descartar los de menor recompensa antes de entrenar otro modelo de recompensa o un LLM ajustado.
- Investigacion en reward hacking: comparar este modelo entrenado con el 50% seleccionado por influencia frente a uno entrenado con un subconjunto aleatorio para medir diferencias en la recompensa.
- Evaluacion automatica de respuestas: puntuar respuestas candidatas en experimentos de generacion y ordenarlas por recompensa.
- Reproducibilidad de experimentos: al ser un modelo pequeno (44,67 M de parametros), permite reproducir el pipeline completo de seleccion por gradientes y ajuste del reward model en recursos limitados.
- Estudio de sesgos de la senal de recompensa: analizar como un reward model pequeno entrenado con preferencias GPT-4 penaliza o favorece distintos estilos de respuesta.
- Componente de pruebas unitarias para pipelines RLHF: validar que la integracion de `AutoModelForSequenceClassification` con `num_labels=1` devuelve salidas escalares correctas antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (44,67 M de parametros), aproximadamente 0,2 GB o menos en fp16 y aun menor en cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 10xx en adelante, RTX 20xx/30xx/40xx); tambien CPU sin dificultad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; conversiones a GGUF u otros formatos no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia de milisegundos en GPU consumer, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| influence-reward-hacking/pythia-70m-rm-alpacafarm-influence50 | 44.671.488 | no disponible | Reward model (GPT-NeoX) | no disponible | Hugging Face |
| Pythia-70M base (EleutherAI) | ~70 M nominales (44,67 M reales segun metadatos de este repo) | no disponible | Modelo de lenguaje | Apache 2.0 (segun el modelo base) | Hugging Face |
| Reward models de AlpacaFarm | no disponible | no disponible | Reward model | no disponible | Hugging Face / repositorio AlpacaFarm |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia no disponible: no se indica la licencia del modelo, por lo que no se puede confirmar si el uso comercial esta permitido; conviene consultar con el autor antes de usarlo en produccion.
- Idiomas no disponibles: no se documenta que idiomas soporta; al derivar de Pythia, el entrenamiento de preferencias se realizo sobre un dataset en ingles (AlpacaFarm), lo que limita su validez fuera del ingles.
- Longitud de contexto no disponible: no se especifica la ventana maxima; los modelos Pythia-70M suelen tener contextos cortos, pero no se confirma en esta ficha.
- Riesgo de alucinacion de la senal: un reward model pequeno entrenado sobre un subconjunto del 50% puede sobreajustar a los patrones del subconjunto y asignar recompensas erroneas fuera de su distribucion.
- Sesgos del dataset: las preferencias GPT-4 de AlpacaFarm reflejan los sesgos del modelo y del conjunto de instrucciones utilizado; el modelo hereda esos sesgos en su funcion de recompensa.
- Uso previsto limitado: no es un modelo de generacion de texto para usuarios finales ni un asistente conversacional; su salida es una puntuacion escalar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a otros reward models en la informacion disponible.
- Repositorio muy reciente y con pocas descargas (41): no hay validacion de la comunidad ni casos de uso reportados.

## Enlaces
- Hugging Face: https://huggingface.co/influence-reward-hacking/pythia-70m-rm-alpacafarm-influence50
- Dataset de preferencias GPT-4 de AlpacaFarm: https://huggingface.co/datasets/tatsu-lab/alpaca_farm/blob/main/alpaca_gpt4_preference.json
