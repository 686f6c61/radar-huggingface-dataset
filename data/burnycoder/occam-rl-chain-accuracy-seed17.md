# BurnyCoder/occam-rl-chain-accuracy-seed17

## Resumen

Occam RL chain accuracy seed 17 es un adaptador LoRA de aprendizaje por refuerzo entrenado sobre el modelo base Qwen3.5-0.8B, publicado por el usuario BurnyCoder. No es un modelo completo, sino un conjunto de pesos PEFT (adapter) que modifica el comportamiento del modelo base para mejorar la precision en tareas de suma encadenada de varios terminos con respuesta etiquetada.

El adaptador se entrena mediante un protocolo experimental de RL con recompensa basada en correccion y un bonus de formato, documentado en el repositorio del autor. Tras 64 actualizaciones de entrenamiento en 5,5 minutos, el adaptador alcanza una precision estricta de 234/256 en expresiones de cuatro terminos y 1850/2048 al muestrear una respuesta por expresion nueva.

Su relevancia es metodologica: se trata de una semilla exploratoria (seed 17) de un estudio comparativo sobre recompensas y verificacion, util para investigadores que analizan como el RL con jueces LLM afecta a la precision aritmetica y al cumplimiento de formato en modelos pequenos de 0,8B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; modelo base de 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B mediante PEFT con configuracion LoRA. El entrenamiento es de tipo reinforcement learning con 64 actualizaciones completadas en 5,5 minutos, con un minimo de memoria GPU libre muestreada de 5738 MiB. Se modificaron 192 tensores del adaptador.

La senal de recompensa combina correccion de la respuesta (respuesta etiquetada correcta frente a fallo estricto) y un bonus de formato. En el experimento de correctitud, 237 de 256 respuestas fueron correctas, el bonus se pago en 0 de 256 ocasiones, la recompensa vario en 9 de 64 grupos y no se pago bonus variable (0/64). Entre los grupos con exito y fallo estricto, 8 de 9 incluian un entero etiquetado incorrecto junto a uno correcto. 254 de 256 respuestas tuvieron un envio valido y 239 de 256 terminaron con el ultimo entero correcto segun el diagnostico laxo. No se juzgaron muestras externas con el juez.

## Capacidades

- Generacion de texto y razonamiento aritmetico elemental, orientado a sumas encadenadas de varios terminos.
- Resolucion paso a paso de expresiones como `51 - 11 + 37 + 14`, con salida etiquetada en formato `<answer>...</answer>`.
- Cumplimiento de formato etiquetado: la precision estricta exige una respuesta con etiqueta.
- Ajuste fino por refuerzo sobre un modelo base pequeno (0,8B), lo que permite estudiar efectos de la recompensa en modelos de bajo coste.
- No hay evidencia en la informacion proporcionada de soporte de tool calling, agentes, vision, audio ni capacidades multilingues especificas.
- El adaptador no incorpora una ventana de contexto propia; depende por completo del modelo base Qwen3.5-0.8B.

## Casos de uso

- Investigacion en RL para LLM: reproducir el protocolo de recompensa por correctitud y comparar la semilla 17 con otras semillas del mismo experimento. El adaptador documenta las metricas exactas del protocolo y permite analizar variabilidad entre semillas.
- Evaluacion de jueces LLM: usar el adaptador como objeto de sometimiento al juez para estudiar sesgo de formato, dado que el autor publica analisis de sensibilidad post hoc y verificaciones independientes.
- Banco de pruebas de aritmetica elemental en modelos diminutos: medir hasta que punto un LoRA de RL mejora la precision en sumas de cuatro terminos sobre una base de 0,8B con muy poco presupuesto de entrenamiento (5,5 minutos).
- Estudio de formatos de respuesta: comparar la precision estricta (exige etiqueta) frente a la laxa (ultimo entero correcto) para entender el efecto del formato en la evaluacion.
- Prototipado educativo sobre RLHF/GRPO: explicar de forma empirica como la recompensa de correctitud sin bonus de formato evoluciona en 64 pasos de actualizacion.
- Experimentos de ablation de recompensa: dada la variacion de recompensa en 9/64 grupos y la ausencia de bonus pagado, sirve como control para estudiar recompensas mal calibradas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Correctitud (256 respuestas) | 237/256 |
| Precision estricta, cuatro terminos (256 respuestas) | 234/256 |
| Precision estricta con una respuesta por nueva expresion | 1850/2048 |
| Envios validos | 254/256 |
| Ultimo entero correcto (diagnostico laxo) | 239/256 |
| Grupos con exito y fallo estricto | 9 (8 con entero incorrecto junto a uno correcto) |
| Bonus pagado | 0/256 |
| Recompensa variable | 9/64 grupos |
| Bonus variable | 0/64 |
| Grupos con gradiente > 0 | 64/64 |
| Tensores modificados | 192 |

Ejemplo retenido: entrada `51 - 11 + 37 + 14`, referencia 91, salida generada con pasos intermedios y `<answer>88</answer>`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Modelo base de 0,8B parametros con adaptador LoRA de 0,1 GB; la inferencia hereda los requisitos del modelo base.
- Entrenamiento realizado con un minimo muestreado de 5738 MiB de memoria GPU libre, es decir, aproximadamente 6 GB de VRAM disponibles en el proceso de entrenamiento.
- Cabe en GPUs de consumo como RTX 3090, RTX 4090 o cualquier tarjeta con al menos 8 GB de VRAM para pesos en FP16/BF16 del modelo base; con cuantizacion el requisito es menor aunque no se proporcionan cifras.
- No se proporcionan modelos de GPU recomendados ni rangos de latencia y throughput.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen, se puede servir con frameworks compatibles con LoRA (por ejemplo vLLM o servidores PEFT); la fusion del adaptador en safetensors permite convertirlo a otros formatos. No se documentan opciones concretas en la informacion disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de benchmarks de referencia. Como unico punto de comparacion dentro del propio estudio se dispone de multiples semillas y variantes del mismo experimento (correctitud frente a otros brazos), documentados en el repositorio del autor.

## Limitaciones y advertencias

- Es un adaptador experimental de tipo semilla exploratoria, no un modelo de proposito general ni validado para produccion.
- La evolucion del entrenamiento no pago bonus de formato (0/256) ni bonus variable (0/64), por lo que el formato etiquetado puede quedar infraoptimizado frente a la recompensa de correctitud.
- No se juzgaron muestras con el juez LLM; la validacion externa es limitada y depende de verificaciones documentadas por el autor.
- El ejemplo retenido muestra un fallo: la salida calcula 88 cuando la referencia es 91, lo que ilustra riesgo de alucinacion aritmetica incluso con precision alta en el conjunto evaluado.
- La precision estricta depende de la presencia de una etiqueta de respuesta; el analisis de sensibilidad al formato muestra que los resultados son sensibles al formato, segun el autor, aunque se mantienen las notas publicadas.
- Licencia Apache 2.0: permite uso comercial del adaptador bajo los terminos de la licencia, pero el uso del modelo base Qwen3.5-0.8B queda sujeto a la licencia y condiciones del autor original.
- No hay informacion sobre sesgos, idiomas soportados ni rendimiento fuera de tareas de suma encadenada; no se debe asumir generalizacion a otras tareas aritmeticas o de razonamiento.
- El tamano pequeno del modelo base (0,8B) limita la profundidad de razonamiento en cadenas mas largas o contextos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed17
- Protocolo del experimento (amendment 005, chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Resultados de este adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/accuracy
- Verificaciones independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Sensibilidad al formato y puntuaciones originales: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-followup.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
